#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dify_dashboard_server.py - Dify vs Ollama 測試分析儀後端伺服器
============================================================
啟動一個輕量級 Web 伺服器，提供互動式分析儀表板：
1. GET /: 服務網頁介面 (dify_dashboard.html)
2. GET /api/history: 自動掃描工作區下所有符合時間戳格式的 Dify 測試目錄與上傳紀錄
3. POST /api/analyze_folder: 接收本地資料夾名稱並解析
4. POST /api/analyze_data: 接收前端上傳的 CSV 與 LOG 文字內容並分析，同時存檔至歷史目錄
5. GET /api/run_detail: 讀取特定紀錄的完整解析結果
6. GET /api/image: 提供測試產生的 PNG 圖片服務
"""

import os
import sys
import json
import datetime
import urllib.parse
import csv
import io
import re
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8085
WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
DIFY_RUNS_DIR = os.path.join(WORKSPACE_DIR, "dify_runs")
os.makedirs(DIFY_RUNS_DIR, exist_ok=True)

# 嘗試加載 ha_grounding
try:
    import ha_grounding
    CATALOG = ha_grounding.load_catalog()
    GOLD_MAP = {c[0]: {"prompt": c[1], "gold": c[2]} for c in ha_grounding.REAL_TEST_CASES}
except Exception as e:
    sys.stderr.write(f"[WARN] Failed to import ha_grounding: {e}. Falling back to dynamic detection.\n")
    CATALOG = {}
    GOLD_MAP = {}

def norm_data(data):
    """將 data 結構化比對"""
    if not isinstance(data, dict):
        return {}
    normalized = {}
    for k, v in data.items():
        k_str = str(k).strip().lower()
        if v is None:
            normalized[k_str] = None
        elif isinstance(v, bool):
            normalized[k_str] = str(v).lower()
        elif isinstance(v, (int, float)):
            f = float(v)
            normalized[k_str] = str(int(f)) if f.is_integer() else str(f)
        else:
            s = str(v).strip().lower()
            for token in ("%", "度", "°", "degrees", "degree"):
                s = s.replace(token, "")
            normalized[k_str] = s.strip() if s.strip() else None
    return normalized

def determine_failure_reason(response_str, gold, catalog=CATALOG):
    """比對輸出與正解，給出失敗主因。"""
    try:
        parsed = json.loads(response_str)
    except Exception:
        if not response_str or response_str.strip() == "":
            return "模型輸出為空"
        return "JSON 格式錯誤：無法解析的無效 JSON 語法"
        
    if not isinstance(parsed, dict):
        return "JSON 格式錯誤：輸出非 JSON Object"
        
    if gold is None:
        domain = str(parsed.get("domain", "")).strip().lower()
        if domain != "unknown":
            return f"應拒絕此操作 (domain=unknown)，但模型回傳 domain=`{domain}`"
        return "未知不匹配"

    eid = parsed.get("entity_id")
    if not eid:
        return "缺少關鍵欄位 `entity_id`"
        
    if catalog and eid not in catalog:
        return f"實體 `entity_id` 錯誤：`{eid}` 不在可控清單中"
        
    service = str(parsed.get("service", "")).strip().lower()
    if catalog and eid in catalog:
        meta = catalog[eid]
        if service not in meta["services"]:
            return f"服務 `service` 錯誤：實體 `{eid}` 不支援 `{service}` 操作"
            
        data = norm_data(parsed.get("data"))
        if any(k in data for k in ("rgb_color", "color_name", "hs_color", "xy_color")):
            if not meta.get("supports_color"):
                return f"能力不支援：設備 `{eid}` 不支援顏色設定（僅支援色溫）"
        if "brightness_pct" in data or "brightness" in data:
            if not meta.get("supports_brightness"):
                return f"能力不支援：設備 `{eid}` 不支援亮度調整"

    gold_domain = str(gold["domain"]).strip().lower()
    gold_service = str(gold["service"]).strip().lower()
    gold_entity_id = str(gold["entity_id"]).strip().lower()
    
    parsed_domain = str(parsed.get("domain", "")).strip().lower()
    parsed_service = str(parsed.get("service", "")).strip().lower()
    parsed_entity_id = str(parsed.get("entity_id", "")).strip().lower()
    
    if parsed_domain != gold_domain:
        return f"Domain 錯誤：應為 `{gold_domain}`，但模型輸出 `{parsed_domain}`"
    if parsed_service != gold_service:
        return f"Service 錯誤：應為 `{gold_service}`，但模型輸出 `{parsed_service}`"
    if parsed_entity_id != gold_entity_id:
        return f"Entity ID 錯誤：應為 `{gold_entity_id}`，但模型輸出 `{parsed_entity_id}`"
        
    parsed_data = norm_data(parsed.get("data"))
    gold_data = norm_data(gold.get("data"))
    if parsed_data != gold_data:
        return f"Data 參數錯誤：預期 `{json.dumps(gold_data, ensure_ascii=False)}`，但模型輸出 `{json.dumps(parsed_data, ensure_ascii=False)}`"
        
    return "未知不匹配"

def parse_raw_log(log_content):
    """解析 raw.log 提取 Ollama 送出的請求與原始回應"""
    raw_runs = {}
    if not log_content:
        return raw_runs
        
    parts = log_content.split("################################################################################")
    header_re = re.compile(r"^\s*#\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*第(\d+)次")
    
    for i in range(len(parts)):
        part = parts[i].strip()
        if not part:
            continue
            
        lines = part.splitlines()
        m = None
        for line in lines:
            line_str = line.strip()
            if line_str.startswith("#"):
                m = header_re.match(line_str)
                if m:
                    break
        if m:
            model = m.group(1).strip()
            backend = m.group(2).strip()
            case = m.group(3).strip()
            run = int(m.group(4).strip())
            
            content_part = ""
            if i + 1 < len(parts):
                content_part = parts[i+1]
                
            content_lines = content_part.splitlines()
            req_json = None
            resp_json = None
            ha_payload = None
            
            for idx, line in enumerate(content_lines):
                if "--- 送出請求 ---" in line and idx + 1 < len(content_lines):
                    try:
                        req_json = json.loads(content_lines[idx+1].strip())
                    except Exception:
                        pass
                elif "--- 原始回應 ---" in line and idx + 1 < len(content_lines):
                    try:
                        resp_json = json.loads(content_lines[idx+1].strip())
                    except Exception:
                        pass
                elif "--- HA 可執行 payload" in line and idx + 1 < len(content_lines):
                    try:
                        json_str = content_lines[idx+1].strip()
                        if json_str:
                            ha_payload = json.loads(json_str)
                    except Exception:
                        pass
                
            data = {}
            if req_json:
                data["system"] = req_json.get("system", "")
                data["prompt"] = req_json.get("prompt", "")
                options = {k: v for k, v in req_json.items() if k not in ("system", "prompt")}
                data["options"] = options
            if resp_json:
                data["raw_response"] = resp_json.get("response", "")
                data["thinking"] = resp_json.get("reasoning_content") or resp_json.get("reasoning") or ""
                if "options" not in data:
                    data["options"] = {}
                for k in ["total_duration", "load_duration", "prompt_eval_count", "prompt_eval_duration", "eval_count", "eval_duration"]:
                    if k in resp_json:
                        data["options"][k] = resp_json[k]
            if ha_payload:
                data["ha_payload"] = ha_payload
                
            raw_runs[(model, backend, case, run)] = data
            
    return raw_runs


def parse_dify_nodes(nodes_lines):
    """解析 Dify Nodes JSONL 檔案"""
    dify_nodes_data = {}
    if not nodes_lines:
        return dify_nodes_data
        
    for line in nodes_lines:
        line = line.strip()
        if not line:
            continue
        try:
            data = json.loads(line)
            model = data.get("model")
            case = data.get("case")
            run = int(data.get("run"))
            
            system_prompt = ""
            user_prompt = ""
            options = {}
            thinking = ""
            raw_response = data.get("raw_text", "")
            
            nodes_summary = []
            for n in data.get("nodes", []):
                title = n.get("title", "")
                node_type = n.get("node_type", "")
                elapsed = n.get("elapsed_time", 0.0)
                outputs = n.get("outputs", {})
                inputs = n.get("inputs", {})
                
                nodes_summary.append({
                    "title": title,
                    "node_type": node_type,
                    "elapsed_time": elapsed,
                    "inputs": inputs,
                    "outputs": outputs
                })
                
                if node_type == "llm":
                    pd = n.get("process_data", {})
                    prompts = pd.get("prompts", [])
                    if isinstance(prompts, list):
                        for p in prompts:
                            if p.get("role") == "system":
                                system_prompt = p.get("text") or p.get("content") or ""
                            elif p.get("role") == "user":
                                user_prompt = p.get("text") or p.get("content") or ""
                    
                    options = {
                        "model_provider": inputs.get("model_provider"),
                        "model_name": inputs.get("model_name"),
                        "temperature": pd.get("temperature", 0.0),
                    }
                    
                    thinking = outputs.get("reasoning_content") or outputs.get("reasoning") or ""
            
            if not system_prompt and data.get("prompt_text"):
                try:
                    prompts = json.loads(data["prompt_text"])
                    for p in prompts:
                        if p.get("role") == "system":
                            system_prompt = p.get("text") or p.get("content") or ""
                        elif p.get("role") == "user":
                            user_prompt = p.get("text") or p.get("content") or ""
                except Exception:
                    pass
            
            dify_nodes_data[(model, case, run)] = {
                "system": system_prompt,
                "prompt": user_prompt,
                "options": options,
                "raw_response": raw_response,
                "thinking": thinking,
                "nodes": nodes_summary
            }
        except Exception:
            pass
            
    return dify_nodes_data

def parse_dify_test_data(csv_lines, log_lines=None, raw_log_content=None, dify_nodes_lines=None):
    """解析 Dify CSV 與 Log 資料，返回前端 Dashboard 所需的完整 JSON 結構。"""
    # 1. 解析 CSV 檔案
    reader = csv.DictReader(csv_lines)
    rows = []
    for row in reader:
        row['total_duration_s'] = float(row['total_duration_s']) if row.get('total_duration_s') else 0.0
        row['total_tokens'] = int(row['total_tokens']) if row.get('total_tokens') else 0
        row['valid_json'] = str(row.get('valid_json', '')).strip().lower() == 'true'
        row['executable'] = str(row.get('executable', '')).strip().lower() == 'true'
        row['correct'] = str(row.get('correct', '')).strip().lower() == 'true'
        row['cold_start'] = str(row.get('cold_start', '')).strip().lower() in ('true', 'yes', '1')
        rows.append(row)
        
    if not rows:
        raise ValueError("CSV 檔案中未發現任何有效的測試數據！")
        
    # 2. 載入並解析 Raw Log 與 Dify Nodes
    raw_runs = parse_raw_log(raw_log_content)
    dify_nodes = parse_dify_nodes(dify_nodes_lines)

    # 3. 獲取 Gold Map 對照
    local_gold_map = dict(GOLD_MAP)
    if log_lines:
        test_case_pattern = re.compile(r"^---\s*\[([^\]]+)\]\s*「([^」]+)」\s*Gold:\s*(.+)\s*---$")
        for line in log_lines:
            m = test_case_pattern.match(line.strip())
            if m:
                cid = m.group(1).strip()
                prompt = m.group(2).strip()
                gold_str = m.group(3).strip()
                if "unknown" in gold_str:
                    gold_obj = None
                else:
                    try:
                        gold_obj = json.loads(gold_str)
                    except Exception:
                        gold_obj = None
                local_gold_map[cid] = {"prompt": prompt, "gold": gold_obj}

    # 4. 取得所有模型與 Backends
    models = sorted(list(set(r['model'] for r in rows)))
    backends = sorted(list(set(r['backend'] for r in rows)), reverse=True) # Ollama, Dify
    
    # 5. 初始化指標與結構
    metrics = {}
    fails = {}
    cases = {}
    
    for m in models:
        metrics[m] = {}
        fails[m] = []
        cases[m] = {}
        
        # 5.1 計算各個 Backend 的整體指標
        for b in backends:
            m_b_runs = [r for r in rows if r['model'] == m and r['backend'] == b]
            valid_runs = [r for r in m_b_runs if not r['cold_start']]
            
            total_count = len(valid_runs)
            correct_count = sum(1 for r in valid_runs if r['correct'])
            executable_count = sum(1 for r in valid_runs if r['executable'])
            valid_json_count = sum(1 for r in valid_runs if r['valid_json'])
            
            avg_latency = sum(r['total_duration_s'] for r in valid_runs) / total_count if total_count > 0 else 0.0
            avg_tokens = sum(r['total_tokens'] for r in valid_runs) / total_count if total_count > 0 else 0.0
            
            cold_runs = [r for r in m_b_runs if r['cold_start']]
            cold_latency = cold_runs[0]['total_duration_s'] if cold_runs else 0.0
            
            metrics[m][b] = {
                "total": total_count,
                "correct": correct_count,
                "executable": executable_count,
                "valid_json": valid_json_count,
                "accuracy": (correct_count / total_count * 100) if total_count > 0 else 0.0,
                "exec_rate": (executable_count / total_count * 100) if total_count > 0 else 0.0,
                "json_rate": (valid_json_count / total_count * 100) if total_count > 0 else 0.0,
                "avg_latency": avg_latency,
                "avg_tokens": avg_tokens,
                "cold_latency": cold_latency
            }
            
            # 5.2 收集 Fail Cases
            for r in m_b_runs:
                if not r['correct']:
                    cid = r['case']
                    prompt = r['prompt']
                    resp = r['response']
                    
                    g_info = local_gold_map.get(cid, {"gold": None})
                    gold_obj = g_info["gold"]
                    gold_str = json.dumps(gold_obj, ensure_ascii=False) if gold_obj else "unknown"
                    
                    reason = determine_failure_reason(resp, gold_obj)
                    
                    fails[m].append({
                        "backend": b,
                        "case": cid,
                        "prompt": prompt,
                        "gold": gold_str,
                        "response": resp,
                        "reason": reason,
                        "cold_start": r['cold_start']
                    })

        # 5.3 收集 Case-by-case 明細
        m_runs = [r for r in rows if r['model'] == m]
        case_ids = sorted(list(set(r['case'] for r in m_runs)))
        
        for cid in case_ids:
            g_info = local_gold_map.get(cid, {"prompt": "", "gold": None})
            prompt = g_info["prompt"]
            gold_obj = g_info["gold"]
            gold_str = json.dumps(gold_obj, ensure_ascii=False) if gold_obj else "unknown"
            
            if not prompt:
                c_rows = [r for r in m_runs if r['case'] == cid]
                prompt = c_rows[0]['prompt'] if c_rows else ""
                
            cases[m][cid] = {
                "prompt": prompt,
                "gold": gold_str,
                "Ollama": {"accuracy": 0.0, "runs": []},
                "Dify": {"accuracy": 0.0, "runs": []}
            }
            
            for b in backends:
                b_c_runs = [r for r in m_runs if r['backend'] == b and r['case'] == cid]
                valid_b_c = [r for r in b_c_runs if not r['cold_start']]
                
                correct_count = sum(1 for r in valid_b_c if r['correct'])
                acc = (correct_count / len(valid_b_c) * 100) if valid_b_c else 0.0
                
                cases[m][cid][b]["accuracy"] = acc
                
                runs_list = []
                for r in b_c_runs:
                    run_num = int(r['run'])
                    
                    # 尋找延伸詳細數據
                    system_prompt = ""
                    user_prompt = r['prompt']
                    options = {}
                    raw_response = r['response']
                    thinking = ""
                    nodes = []
                    ha_payload_obj = None
                    
                    # 嘗試從 CSV 取出 ha_payload 欄位
                    ha_payload_csv = r.get('ha_payload', '').strip()
                    if ha_payload_csv:
                        try:
                            ha_payload_obj = json.loads(ha_payload_csv)
                        except Exception:
                            pass
                    
                    if b == "Ollama":
                        raw_info = raw_runs.get((m, b, cid, run_num), {})
                        if raw_info:
                            system_prompt = raw_info.get("system", "")
                            user_prompt = raw_info.get("prompt") or user_prompt
                            options = raw_info.get("options", {})
                            raw_response = raw_info.get("raw_response") or raw_response
                            thinking = raw_info.get("thinking", "")
                            if raw_info.get("ha_payload"):
                                ha_payload_obj = raw_info["ha_payload"]
                    elif b == "Dify":
                        dify_info = dify_nodes.get((m, cid, run_num), {})
                        if dify_info:
                            system_prompt = dify_info.get("system", "")
                            user_prompt = dify_info.get("prompt") or user_prompt
                            options = dify_info.get("options", {})
                            raw_response = dify_info.get("raw_response") or raw_response
                            thinking = dify_info.get("thinking", "")
                            nodes = dify_info.get("nodes", [])
                            
                    runs_list.append({
                        "run": run_num,
                        "response": r['response'],
                        "correct": r['correct'],
                        "total_duration_s": r['total_duration_s'],
                        "total_tokens": r['total_tokens'],
                        "cold_start": r['cold_start'],
                        # 豐富欄位
                        "system_prompt": system_prompt,
                        "user_prompt": user_prompt,
                        "options": options,
                        "raw_response": raw_response,
                        "thinking": thinking,
                        "nodes": nodes,
                        "ha_payload": ha_payload_obj
                    })
                runs_list.sort(key=lambda x: x['run'])
                cases[m][cid][b]["runs"] = runs_list

    return {
        "run_id": "Unknown Run",
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "run_count": len(rows),
        "models": models,
        "metrics": metrics,
        "fails": fails,
        "cases": cases
    }

def scan_images(dir_path):
    """掃描目錄與 per_model 目錄下的所有 PNG 檔名"""
    images = []
    if not os.path.exists(dir_path):
        return images
        
    for f in os.listdir(dir_path):
        if f.endswith(".png"):
            images.append(f)
            
    pm_dir = os.path.join(dir_path, "per_model")
    if os.path.exists(pm_dir) and os.path.isdir(pm_dir):
        for f in os.listdir(pm_dir):
            if f.endswith(".png"):
                images.append(f)
    return images

class DifyDashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        msg = format % args
        if "API" in msg or "POST" in msg or "GET / " in msg:
            sys.stderr.write(f"\033[35m[DIFY-SERVER] {msg}\033[0m\n")

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        
        if path == "/" or path == "/index.html":
            template_path = os.path.join(WORKSPACE_DIR, "dify_dashboard.html")
            if os.path.exists(template_path):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                with open(template_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, "dify_dashboard.html template not found.")
            return

        if path == "/api/history":
            history = self.scan_history()
            self.send_json_response(200, history)
            return

        if path == "/api/run_detail":
            query_params = urllib.parse.parse_qs(parsed_url.query)
            run_id = query_params.get("id", [""])[0]
            if not run_id:
                self.send_json_response(400, {"success": False, "error": "Missing 'id' parameter"})
                return
                
            report = self.load_run_report(run_id)
            if report:
                self.send_json_response(200, {"success": True, "report": report})
            else:
                self.send_json_response(404, {"success": False, "error": f"Run {run_id} not found"})
            return

        # 獲取圖片 API
        if path == "/api/image":
            query_params = urllib.parse.parse_qs(parsed_url.query)
            run_id = query_params.get("id", [""])[0]
            filename = query_params.get("filename", [""])[0]
            if not run_id or not filename:
                self.send_error(400, "Missing id or filename")
                return
                
            run_id = os.path.basename(run_id)
            filename = os.path.basename(filename)
            
            target_dir = os.path.join(DIFY_RUNS_DIR, run_id)
            if not os.path.exists(target_dir):
                target_dir = os.path.join(WORKSPACE_DIR, run_id)
                
            img_path = os.path.join(target_dir, filename)
            if not os.path.exists(img_path) and filename.endswith(".png"):
                img_path = os.path.join(target_dir, "per_model", filename)
                
            if os.path.exists(img_path) and os.path.isfile(img_path):
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.end_headers()
                with open(img_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, f"Image {filename} not found")
            return

        self.send_error(404, "Not Found")

    def do_POST(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8', errors='ignore') if content_length > 0 else ""
        
        # 1. 載入本地資料夾分析
        if path == "/api/analyze_folder":
            try:
                body = json.loads(post_data)
            except Exception:
                self.send_json_response(400, {"success": False, "error": "Invalid JSON body"})
                return
                
            folder_name = body.get("folder_path", "").strip()
            if not folder_name:
                self.send_json_response(400, {"success": False, "error": "Missing 'folder_path'"})
                return
                
            target_dir = folder_name if os.path.isabs(folder_name) else os.path.join(WORKSPACE_DIR, folder_name)
            if not os.path.exists(target_dir) or not os.path.isdir(target_dir):
                self.send_json_response(404, {"success": False, "error": f"Directory not found: {folder_name}"})
                return
                
            csv_file = None
            log_file = None
            raw_log_file = None
            dify_nodes_file = None
            for f in os.listdir(target_dir):
                if f.endswith("_summary.csv"):
                    csv_file = os.path.join(target_dir, f)
                elif f.endswith("_output.log"):
                    log_file = os.path.join(target_dir, f)
                elif f.endswith("_raw.log"):
                    raw_log_file = os.path.join(target_dir, f)
                elif f.endswith("_dify_nodes.jsonl"):
                    dify_nodes_file = os.path.join(target_dir, f)
                    
            if not csv_file:
                self.send_json_response(404, {"success": False, "error": f"Could not find *_summary.csv under {folder_name}"})
                return
                
            try:
                with open(csv_file, 'r', encoding='utf-8') as f:
                    csv_lines = f.readlines()
                log_lines = None
                if log_file and os.path.exists(log_file):
                    with open(log_file, 'r', encoding='utf-8') as f:
                        log_lines = f.readlines()
                raw_log_content = None
                if raw_log_file and os.path.exists(raw_log_file):
                    with open(raw_log_file, 'r', encoding='utf-8') as f:
                        raw_log_content = f.read()
                dify_nodes_lines = None
                if dify_nodes_file and os.path.exists(dify_nodes_file):
                    with open(dify_nodes_file, 'r', encoding='utf-8') as f:
                        dify_nodes_lines = f.readlines()
                        
                report = parse_dify_test_data(csv_lines, log_lines, raw_log_content, dify_nodes_lines)
                report["run_id"] = os.path.basename(target_dir)
                
                stat = os.stat(target_dir)
                report["created_at"] = datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                
                # 掃描圖片
                report["images"] = scan_images(target_dir)
                
                # 歷史備份
                history_backup_dir = os.path.join(DIFY_RUNS_DIR, report["run_id"])
                if not os.path.exists(history_backup_dir):
                    os.makedirs(history_backup_dir, exist_ok=True)
                    with open(os.path.join(history_backup_dir, os.path.basename(csv_file)), 'w', encoding='utf-8') as f:
                        f.write("".join(csv_lines))
                    if log_file:
                        with open(os.path.join(history_backup_dir, os.path.basename(log_file)), 'w', encoding='utf-8') as f:
                            f.write("".join(log_lines))
                    if raw_log_file:
                        with open(os.path.join(history_backup_dir, os.path.basename(raw_log_file)), 'w', encoding='utf-8') as f:
                            f.write(raw_log_content)
                    if dify_nodes_file:
                        with open(os.path.join(history_backup_dir, os.path.basename(dify_nodes_file)), 'w', encoding='utf-8') as f:
                            f.write("".join(dify_nodes_lines))
                
                self.send_json_response(200, {"success": True, "report": report})
            except Exception as e:
                self.send_json_response(500, {"success": False, "error": f"Failed to analyze: {e}"})
            return

        # 2. 接收前端上傳的文字資料分析
        if path == "/api/analyze_data":
            try:
                body = json.loads(post_data)
            except Exception:
                self.send_json_response(400, {"success": False, "error": "Invalid JSON body"})
                return
                
            csv_content = body.get("csv_content", "").strip()
            log_content = body.get("log_content", "").strip()
            raw_log_content = body.get("raw_log_content", "").strip()
            dify_nodes_content = body.get("dify_nodes_content", "").strip()
            filename = body.get("filename", "uploaded_summary.csv")
            
            if not csv_content:
                self.send_json_response(400, {"success": False, "error": "Missing 'csv_content'"})
                return
                
            try:
                csv_lines = csv_content.splitlines()
                log_lines = log_content.splitlines() if log_content else None
                dify_nodes_lines = dify_nodes_content.splitlines() if dify_nodes_content else None
                
                report = parse_dify_test_data(csv_lines, log_lines, raw_log_content, dify_nodes_lines)
                
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                run_id = f"{timestamp}_dify_test"
                report["run_id"] = run_id
                
                run_dir = os.path.join(DIFY_RUNS_DIR, run_id)
                os.makedirs(run_dir, exist_ok=True)
                with open(os.path.join(run_dir, f"{timestamp}_summary.csv"), 'w', encoding='utf-8') as f:
                    f.write(csv_content)
                if log_content:
                    with open(os.path.join(run_dir, f"{timestamp}_output.log"), 'w', encoding='utf-8') as f:
                        f.write(log_content)
                if raw_log_content:
                    with open(os.path.join(run_dir, f"{timestamp}_raw.log"), 'w', encoding='utf-8') as f:
                        f.write(raw_log_content)
                if dify_nodes_content:
                    with open(os.path.join(run_dir, f"{timestamp}_dify_nodes.jsonl"), 'w', encoding='utf-8') as f:
                        f.write(dify_nodes_content)
                
                report["images"] = [] # 上傳模式暫無圖片
                self.send_json_response(200, {"success": True, "report": report})
            except Exception as e:
                self.send_json_response(500, {"success": False, "error": f"Failed to analyze: {e}"})
            return

        self.send_json_response(404, {"success": False, "error": "API Not Found"})

    def send_json_response(self, code, data):
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

    def scan_history(self):
        history = []
        seen_ids = set()
        
        if os.path.exists(DIFY_RUNS_DIR):
            for name in os.listdir(DIFY_RUNS_DIR):
                d = os.path.join(DIFY_RUNS_DIR, name)
                if os.path.isdir(d):
                    self._add_to_history(name, d, history, seen_ids)
                    
        for name in os.listdir(WORKSPACE_DIR):
            d = os.path.join(WORKSPACE_DIR, name)
            if os.path.isdir(d) and re.match(r"^\d{8}_\d{6}_dify_test$", name):
                self._add_to_history(name, d, history, seen_ids)
                
        history.sort(key=lambda x: x["id"], reverse=True)
        return history

    def _add_to_history(self, name, dir_path, history_list, seen_ids):
        if name in seen_ids:
            return
            
        csv_file = None
        for f in os.listdir(dir_path):
            if f.endswith("_summary.csv"):
                csv_file = os.path.join(dir_path, f)
                break
                
        if not csv_file:
            return
            
        models = []
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                models = sorted(list(set(row['model'] for row in reader if row.get('model'))))
        except Exception:
            pass
            
        stat = os.stat(dir_path)
        created_at = datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
        
        history_list.append({
            "id": name,
            "created_at": created_at,
            "models": models
        })
        seen_ids.add(name)

    def load_run_report(self, run_id):
        target_dir = os.path.join(DIFY_RUNS_DIR, run_id)
        if not os.path.exists(target_dir):
            target_dir = os.path.join(WORKSPACE_DIR, run_id)
            
        if not os.path.exists(target_dir) or not os.path.isdir(target_dir):
            return None
            
        csv_file = None
        log_file = None
        raw_log_file = None
        dify_nodes_file = None
        for f in os.listdir(target_dir):
            if f.endswith("_summary.csv"):
                csv_file = os.path.join(target_dir, f)
            elif f.endswith("_output.log"):
                log_file = os.path.join(target_dir, f)
            elif f.endswith("_raw.log"):
                raw_log_file = os.path.join(target_dir, f)
            elif f.endswith("_dify_nodes.jsonl"):
                dify_nodes_file = os.path.join(target_dir, f)
                
        if not csv_file:
            return None
            
        with open(csv_file, 'r', encoding='utf-8') as f:
            csv_lines = f.readlines()
        log_lines = None
        if log_file and os.path.exists(log_file):
            with open(log_file, 'r', encoding='utf-8') as f:
                log_lines = f.readlines()
        raw_log_content = None
        if raw_log_file and os.path.exists(raw_log_file):
            with open(raw_log_file, 'r', encoding='utf-8') as f:
                raw_log_content = f.read()
        dify_nodes_lines = None
        if dify_nodes_file and os.path.exists(dify_nodes_file):
            with open(dify_nodes_file, 'r', encoding='utf-8') as f:
                dify_nodes_lines = f.readlines()
                
        report = parse_dify_test_data(csv_lines, log_lines, raw_log_content, dify_nodes_lines)
        report["run_id"] = run_id
        
        stat = os.stat(target_dir)
        report["created_at"] = datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
        
        report["images"] = scan_images(target_dir)
        
        return report

def run_server():
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, DifyDashboardHandler)
    print("=" * 80)
    print(f"\033[1;32m[SUCCESS] Dify vs Ollama 測試分析儀伺服器已啟動！\033[0m")
    print(f"本地瀏覽網址: \033[4m\033[1;34mhttp://localhost:{PORT}\033[0m")
    print(f"工作目錄: \033[33m{WORKSPACE_DIR}\033[0m")
    print("您可以在瀏覽器中直接鍵入/匯入測試資料夾名稱 (例如 20260701_110528_dify_test) 或上傳 CSV")
    print("=" * 80)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n正在安全關閉伺服器...")
        httpd.server_close()
        print("伺服器已停止。")

if __name__ == '__main__':
    run_server()
