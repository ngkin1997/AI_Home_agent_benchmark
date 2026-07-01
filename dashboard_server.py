#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import datetime
import urllib.parse
import shlex
from http.server import HTTPServer, BaseHTTPRequestHandler

# 預設連接埠
PORT = 8080
RUNS_DIR = "dashboard_runs"

# 確保輸出目錄存在
os.makedirs(RUNS_DIR, exist_ok=True)

class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # 覆寫日誌，避免終端機被詳細的靜態檔案連線洗版，只印出重要請求
        msg = format % args
        if "POST /upload" in msg or "GET / " in msg:
            sys.stderr.write(f"\033[36m[SERVER] {msg}\033[0m\n")

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        
        # 1. 首頁：回傳 session_dashboard.html
        if path == "/" or path == "/index.html":
            template_path = "session_dashboard.html"
            if os.path.exists(template_path):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                with open(template_path, 'r', encoding='utf-8') as f:
                    self.wfile.write(f.read().encode('utf-8'))
            else:
                self.send_error(404, "Template session_dashboard.html not found.")
            return

        # 2. 靜態檔案服務：提供 dashboard_runs 目錄下的存檔瀏覽
        if path.startswith("/runs/"):
            rel_path = path[6:] # 去掉 "/runs/"
            rel_path = urllib.parse.unquote(rel_path)
            
            target_path = os.path.join(RUNS_DIR, rel_path)
            if os.path.isdir(target_path):
                target_path = os.path.join(target_path, "index.html")
                
            if os.path.exists(target_path) and os.path.isfile(target_path):
                self.send_response(200)
                if target_path.endswith(".html"):
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                elif target_path.endswith(".txt"):
                    self.send_header("Content-Type", "text/plain; charset=utf-8")
                elif target_path.endswith(".jsonl") or target_path.endswith(".json"):
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                else:
                    self.send_header("Content-Type", "application/octet-stream")
                self.end_headers()
                with open(target_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, f"File {rel_path} not found.")
            return

        # 3. 獲取歷史紀錄 API
        if path == "/api/history":
            history_path = os.path.join(RUNS_DIR, "history.json")
            if os.path.exists(history_path):
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                with open(history_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_json_response(200, [])
            return

        # 其他 404
        self.send_error(404, "Page not found.")

    def do_POST(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        
        # 1. 處理上傳介面
        if path == "/upload":
            query_params = urllib.parse.parse_qs(parsed_url.query)
            filename = query_params.get("filename", ["hermes_sessions.jsonl"])[0]
            
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length <= 0:
                self.send_json_response(400, {"success": False, "error": "Empty body"})
                return
                
            file_data = self.rfile.read(content_length).decode('utf-8', errors='ignore')
            
            # 解析數據並提取提示詞
            sessions = []
            lines = file_data.split('\n')
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    sessions.append(self.parse_session_prompt(data))
                except Exception:
                    pass
                    
            if not sessions:
                self.send_json_response(400, {"success": False, "error": "No valid sessions found"})
                return
                
            # 依 ID 排序 (新的在前)
            sessions.sort(key=lambda s: s.get("id", ""), reverse=True)
            
            # 建立時間戳資料夾
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            run_name = f"run_{timestamp}"
            run_dir_path = os.path.join(RUNS_DIR, run_name)
            os.makedirs(run_dir_path, exist_ok=True)
            
            # A. 儲存原始 jsonl
            raw_jsonl_path = os.path.join(run_dir_path, "hermes_sessions.jsonl")
            with open(raw_jsonl_path, 'w', encoding='utf-8') as f:
                f.write(file_data)
                
            # B. 寫入 prompts_breakdown.txt
            txt_path = os.path.join(run_dir_path, "prompts_breakdown.txt")
            self.write_prompts_txt(txt_path, sessions)
            
            # C. 編譯產生靜態 HTML 儀表板 (index.html)
            self.compile_html(run_dir_path, sessions)
            
            # D. 更新歷史紀錄
            run_env = "Unknown"
            for s in sessions:
                if s.get("env") and s["env"] != "Unknown":
                    run_env = s["env"]
                    break
            models = list(sorted(set(s.get("model", "unknown") for s in sessions)))
            
            self.update_history(run_name, filename, run_env, len(sessions), models)
            
            # 響應成功
            self.send_json_response(200, {
                "success": True, 
                "run_id": run_name,
                "run_dir": f"runs/{run_name}",
                "env": run_env
            })
            return

        self.send_json_response(404, {"success": False, "error": "API not found"})

    def send_json_response(self, code, data):
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

    def parse_session_prompt(self, data):
        input_text = ""
        thinking_text = ""
        output_text = ""
        
        messages = data.get("messages", [])
        if isinstance(messages, list):
            for msg in messages:
                role = msg.get("role")
                if role == "user":
                    content = msg.get("content", "")
                    if isinstance(content, list):
                        input_text = " ".join(str(item.get("text", "")) for item in content if isinstance(item, dict))
                    else:
                        input_text = str(content)
                elif role == "assistant":
                    if msg.get("content"):
                        output_text = str(msg.get("content", "")).strip()
                    thinking_text = str(msg.get("reasoning") or msg.get("reasoning_content") or msg.get("reasoning_details") or "").strip()

        if not output_text and data.get("tool_call_count", 0) > 0:
            output_text = f"[Tool Call Count: {data.get('tool_call_count')}]"

        sys_prompt = data.get("system_prompt", "")
        sys_core = sys_prompt
        sys_framework = ""
        
        framework_tag = "You run on Hermes"
        idx = sys_prompt.find(framework_tag)
        if idx != -1:
            sys_core = sys_prompt[:idx].strip()
            sys_framework = sys_prompt[idx:].strip()

        started_at_str = "N/A"
        if data.get("started_at"):
            try:
                started_at_str = datetime.datetime.fromtimestamp(data.get("started_at")).strftime('%Y-%m-%d %H:%M:%S')
            except Exception:
                pass

        # 智慧辨識運行環境
        uname = data.get("uname", "")
        env = "Unknown"
        if "Darwin" in sys_prompt or "Darwin" in uname or "MacBook" in sys_prompt or "MacBook" in uname or "macOS" in sys_prompt or "macOS" in uname:
            env = "Mac"
        elif "Linux" in sys_prompt or "Linux" in uname or "rpi" in sys_prompt or "rpi" in uname or "Raspberry" in sys_prompt or "Raspberry" in uname:
            env = "Pi5"

        return {
            "id": data.get("id", "N/A"),
            "model": data.get("model", "unknown"),
            "input": input_text.strip(),
            "thinking": thinking_text.strip(),
            "output": output_text.strip(),
            "sysCore": sys_core.strip(),
            "sysFramework": sys_framework.strip(),
            "env": env,
            "uname": uname,
            "input_tokens": data.get("input_tokens", 0),
            "output_tokens": data.get("output_tokens", 0),
            "cache_read_tokens": data.get("cache_read_tokens", 0),
            "started_at": started_at_str,
            "message_count": data.get("message_count", 0),
            "tool_call_count": data.get("tool_call_count", 0)
        }

    def write_prompts_txt(self, path, sessions):
        with open(path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("             HERMES AGENT RUNS PROMPT BREAKDOWN REPORT\n")
            f.write(f"產出時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"共包含   : {len(sessions)} 筆評估 Runs 記錄\n")
            f.write("=" * 80 + "\n\n")
            
            for idx, s in enumerate(reversed(sessions), 1):
                f.write(f"#" * 80 + "\n")
                f.write(f"# [{idx}/{len(sessions)}] Session ID: {s['id']} | 時間: {s['started_at']}\n")
                f.write(f"# Model: {s['model']} | Tokens: In {s['input_tokens']} / Out {s['output_tokens']} / Cache {s['cache_read_tokens']}\n")
                f.write(f"#" * 80 + "\n\n")
                
                f.write("--------------------------------------------------------------------------------\n")
                f.write("1. CORE SYSTEM PROMPT (系統核心指令提示詞)\n")
                f.write("--------------------------------------------------------------------------------\n")
                f.write(s['sysCore'] + "\n\n")
                
                if s['sysFramework']:
                    f.write("--------------------------------------------------------------------------------\n")
                    f.write("2. HERMES FRAMEWORK & SKILLS GUIDELINES (框架與內置技能指引提示詞)\n")
                    f.write("--------------------------------------------------------------------------------\n")
                    f.write(s['sysFramework'] + "\n\n")
                    
                f.write("--------------------------------------------------------------------------------\n")
                f.write("3. USER PROMPT (使用者輸入指令提示詞)\n")
                f.write("--------------------------------------------------------------------------------\n")
                f.write(s['input'] + "\n\n")
                
                if s['thinking']:
                    f.write("--------------------------------------------------------------------------------\n")
                    f.write("4. MODEL THINKING PROCESS (模型思考推理過程)\n")
                    f.write("--------------------------------------------------------------------------------\n")
                    f.write(s['thinking'] + "\n\n")
                    
                f.write("--------------------------------------------------------------------------------\n")
                f.write("5. MODEL OUTPUT RESPONSE (模型回覆)\n")
                f.write("--------------------------------------------------------------------------------\n")
                f.write(s['output'] + "\n\n")
                f.write("\n" + "=" * 80 + "\n\n")

    def compile_html(self, target_dir, sessions):
        template_path = "session_dashboard.html"
        if os.path.exists(template_path):
            with open(template_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
                
            json_data = json.dumps(sessions, ensure_ascii=False, indent=8)
            html_content = html_content.replace(
                "let allSessions = [];",
                f"let allSessions = {json_data};"
            )
            # 關閉靜態頁面上的同步 Banner
            html_content = html_content.replace(
                'id="syncBanner"',
                'id="syncBanner" style="display:none;"'
            )
            
            with open(os.path.join(target_dir, "index.html"), 'w', encoding='utf-8') as f:
                f.write(html_content)

    def update_history(self, run_id, filename, env, run_count, models):
        history_path = os.path.join(RUNS_DIR, "history.json")
        history = []
        if os.path.exists(history_path):
            try:
                with open(history_path, 'r', encoding='utf-8') as f:
                    history = json.load(f)
            except Exception:
                history = []
                
        # 移除重複的 id
        history = [item for item in history if item.get("id") != run_id]
        
        # 新增此紀錄
        new_entry = {
            "id": run_id,
            "filename": filename,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "env": env,
            "run_count": run_count,
            "models": models
        }
        # 新的放在最前面
        history.insert(0, new_entry)
        
        try:
            with open(history_path, 'w', encoding='utf-8') as f:
                json.dump(history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            sys.stderr.write(f"[ERROR] Failed to write history.json: {e}\n")

def rebuild_history_if_needed():
    history_path = os.path.join(RUNS_DIR, "history.json")
    if os.path.exists(history_path):
        return
    
    # 掃描 dashboard_runs
    history = []
    if not os.path.exists(RUNS_DIR):
        return
        
    for name in os.listdir(RUNS_DIR):
        run_dir = os.path.join(RUNS_DIR, name)
        if not os.path.isdir(run_dir) or not name.startswith("run_"):
            continue
            
        # 試圖讀取該 run 的 raw jsonl
        jsonl_path = os.path.join(run_dir, "hermes_sessions.jsonl")
        if not os.path.exists(jsonl_path):
            continue
            
        # 讀取並分析環境與數量
        sessions = []
        try:
            with open(jsonl_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        data = json.loads(line)
                        sys_prompt = data.get("system_prompt", "")
                        uname = data.get("uname", "")
                        env = "Unknown"
                        if "Darwin" in sys_prompt or "Darwin" in uname or "MacBook" in sys_prompt or "MacBook" in uname or "macOS" in sys_prompt or "macOS" in uname:
                            env = "Mac"
                        elif "Linux" in sys_prompt or "Linux" in uname or "rpi" in sys_prompt or "rpi" in uname or "Raspberry" in sys_prompt or "Raspberry" in uname:
                            env = "Pi5"
                        model = data.get("model", "unknown")
                        sessions.append({"env": env, "model": model})
                    except Exception:
                        pass
        except Exception:
            continue
            
        if not sessions:
            continue
            
        # 確定環境
        run_env = "Unknown"
        for s in sessions:
            if s.get("env") and s["env"] != "Unknown":
                run_env = s["env"]
                break
        models = list(sorted(set(s.get("model", "unknown") for s in sessions)))
        
        # 建立時間戳 (從資料夾名稱 run_YYYYMMDD_HHMMSS 轉換)
        created_at = "N/A"
        if len(name) >= 19:
            try:
                date_str = name[4:12]
                time_str = name[13:19]
                created_at = f"{date_str[0:4]}-{date_str[4:6]}-{date_str[6:8]} {time_str[0:2]}:{time_str[2:4]}:{time_str[4:6]}"
            except Exception:
                pass
                
        history.append({
            "id": name,
            "filename": "hermes_sessions.jsonl",
            "created_at": created_at,
            "env": run_env,
            "run_count": len(sessions),
            "models": models
        })
        
    # 排序 (以 id 反序，即最新的在前面)
    history.sort(key=lambda x: x["id"], reverse=True)
    
    try:
        with open(history_path, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
        print(f"\033[1;36m[INFO] 已自動掃描並重建歷史記錄歷史檔: history.json ({len(history)} 筆)\033[0m")
    except Exception as e:
        sys.stderr.write(f"[ERROR] Failed to rebuild history.json: {e}\n")

def run_server():
    rebuild_history_if_needed()
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, DashboardHandler)
    print("=" * 80)
    print(f"\033[1;32m[SUCCESS] Hermes Dashboard 伺服器已啟動！\033[0m")
    print(f"本機瀏覽網址: \033[4m\033[1;34mhttp://localhost:{PORT}\033[0m")
    print(f"運行記錄輸出目錄: \033[33m{os.path.abspath(RUNS_DIR)}/\033[0m")
    print("請保持此終端機視窗開啟以維持服務連通。")
    print("=" * 80)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n正在關閉伺服器...")
        httpd.server_close()
        print("伺服器已安全停止。")

if __name__ == '__main__':
    run_server()
