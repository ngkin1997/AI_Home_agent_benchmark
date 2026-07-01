#!/usr/bin/env python3
import os
import re
import json
import sys

def compare_and_highlight(gold_str, output_str):
    """
    Compares the model output with the gold standard and highlights mismatched fields in HTML red/bold.
    Also returns a detailed reason for the mismatch.
    """
    if "unknown" in gold_str:
        gold_dict = {"intent": "unknown", "entity_id": None, "value": None}
        is_refusal = True
    else:
        try:
            gold_dict = json.loads(gold_str)
            is_refusal = False
        except Exception:
            return output_str, "預期 Gold 格式解析錯誤"
            
    clean_out = output_str.strip()
    if clean_out.startswith("```json"):
        clean_out = clean_out.split("```json")[1]
    if "```" in clean_out:
        clean_out = clean_out.split("```")[0]
    clean_out = clean_out.strip()
    
    try:
        out_dict = json.loads(clean_out)
    except Exception:
        # Invalid JSON formatting
        highlighted = f'<font color="red"><b>{output_str}</b></font>'
        if clean_out == "{" or not clean_out:
            reason = "JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{`"
        else:
            reason = "JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字"
        return highlighted, reason
        
    mismatches = []
    highlighted_parts = {}
    
    # Check the standard fields
    for k in ["intent", "entity_id", "value"]:
        g_val = gold_dict.get(k)
        o_val = out_dict.get(k)
        
        if g_val != o_val:
            # intent check
            if k == "intent":
                if is_refusal:
                    mismatches.append("意圖錯誤：應回傳拒絕意圖 `unknown`")
                else:
                    mismatches.append(f"意圖錯誤：應為 `{g_val}`")
            # entity_id check
            elif k == "entity_id":
                if o_val is None or o_val == "null" or o_val == "":
                    mismatches.append(f"實體欄位缺失：應為 `{g_val}`")
                elif g_val and o_val and g_val.split(".")[-1] == o_val.split(".")[-1]:
                    mismatches.append(f"缺少網域字首：應為 `{g_val}`")
                else:
                    mismatches.append(f"實體錯誤：應為 `{g_val}`")
            # value check
            elif k == "value":
                if g_val is None and o_val is not None:
                    mismatches.append(f"數值多餘：應為 `null`，但模型填入了 `{json.dumps(o_val)}`")
                elif g_val is not None and o_val is None:
                    mismatches.append(f"數值缺失：應為 `{json.dumps(g_val)}`")
                elif str(g_val).replace("%", "") == str(o_val).replace("%", ""):
                    mismatches.append(f"數值單位多餘：應為 `{g_val}`")
                else:
                    mismatches.append(f"數值錯誤：應為 `{json.dumps(g_val)}`")
            
            highlighted_parts[k] = f'<font color="red"><b>{json.dumps(o_val)}</b></font>'
        else:
            highlighted_parts[k] = json.dumps(o_val)
            
    # Check for extra keys in output schema
    extra_keys = set(out_dict.keys()) - {"intent", "entity_id", "value"}
    if extra_keys:
        mismatches.append(f"包含未定義的多餘欄位: {list(extra_keys)}")
        for ek in extra_keys:
            highlighted_parts[ek] = f'<font color="red"><b>{json.dumps(out_dict[ek])}</b></font>'
            
    parts = []
    ordered_keys = ["intent", "entity_id", "value"] + sorted(list(extra_keys))
    for k in ordered_keys:
        if k in out_dict or k in highlighted_parts:
            val_str = highlighted_parts.get(k, "null")
            parts.append(f'"{k}":{val_str}')
            
    highlighted_json = "{" + ", ".join(parts) + "}"
    reason_str = " ； ".join(mismatches)
    
    return highlighted_json, reason_str

def process_folder(folder_path):
    if not os.path.exists(folder_path):
        print(f"目錄 {folder_path} 不存在。跳過。")
        return
        
    log_file = None
    for f in os.listdir(folder_path):
        if f.endswith("_output.log"):
            log_file = os.path.join(folder_path, f)
            break
            
    if not log_file:
        print(f"錯誤：在 {folder_path} 下找不到評估日誌 (*_output.log)。")
        return
        
    output_md_path = os.path.join(folder_path, "model_fail_cases_details.md")
    print(f"\n正在分析：{log_file} ──▶ {output_md_path}")
    
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    data = {}
    
    # Matches: [≤4B] 模型: qwen3:1.7b  |  設定檔: Baseline  OR  [≤4B] 模型: gemma4:e2b
    model_profile_pattern = re.compile(r"^\[([^\]]+)\]\s*模型:\s*(\S+)(?:\s*\|\s*設定檔:\s*(.+))?$")
    test_case_pattern = re.compile(r"^---\s*\[([^\]]+)\]\s*「([^」]+)」\s*Gold:\s*(.+)\s*---$")
    # Matches: ✓ 第1次 (冷啟動): ... OR ✗ 第1次 [冷啟動/不計入平均]: ... OR ✓ 第2次: ...
    run_pattern = re.compile(r"^\s*([✓✗])\s*第(\d+)次\s*([\(\[][^\]\)]*冷啟動[^\]\)]*[\)\]])?:?\s*(.*)$")
    
    current_model = None
    current_profile = None
    current_category = None
    current_case_id = None
    current_prompt = None
    current_gold = None
    log_basename = os.path.basename(log_file)
    
    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue
            
        m_mp = model_profile_pattern.match(line)
        if m_mp:
            current_category = m_mp.group(1).strip()
            current_model = m_mp.group(2).strip()
            current_profile = m_mp.group(3).strip() if m_mp.group(3) else "N/A"
            key = (current_model, current_profile, current_category)
            if key not in data:
                data[key] = {}
            continue
            
        m_tc = test_case_pattern.match(line)
        if m_tc:
            current_case_id = m_tc.group(1).strip()
            current_prompt = m_tc.group(2).strip()
            current_gold = m_tc.group(3).strip()
            key = (current_model, current_profile, current_category)
            if current_case_id not in data[key]:
                data[key][current_case_id] = {
                    "prompt": current_prompt,
                    "gold": current_gold,
                    "runs": []
                }
            continue
            
        m_run = run_pattern.match(line)
        if m_run:
            status = m_run.group(1)
            run_idx = int(m_run.group(2))
            is_cold = bool(m_run.group(3))
            output_str = m_run.group(4).strip()
            
            key = (current_model, current_profile, current_category)
            data[key][current_case_id]["runs"].append({
                "run_idx": run_idx,
                "is_cold": is_cold,
                "status": status,
                "output": output_str,
                "line_num": line_num
            })
            
    with open(output_md_path, 'w', encoding='utf-8') as out:
        out.write("# 每個模型的評估結果與 Fail Cases 清單\n\n")
        out.write("本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。\n")
        out.write(f"表中**模型輸出**欄位內 <font color=\"red\"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。\n\n")
        
        sorted_keys = sorted(data.keys(), key=lambda x: (x[2], x[0], x[1]))
        
        for key in sorted_keys:
            model, profile, category = key
            cases = data[key]
            
            total_runs = 0
            failed_runs = []
            
            for case_id, info in cases.items():
                for r in info["runs"]:
                    total_runs += 1
                    if r["status"] == "✗":
                        failed_runs.append({
                            "case_id": case_id,
                            "prompt": info["prompt"],
                            "gold": info["gold"],
                            "run_idx": r["run_idx"],
                            "output": r["output"],
                            "line_num": r["line_num"],
                            "is_cold": r["is_cold"]
                        })
                        
            success_runs = total_runs - len(failed_runs)
            accuracy = (success_runs / total_runs * 100) if total_runs else 0
            
            profile_str = f" | 設定檔: `{profile}`" if profile != "N/A" else ""
            out.write(f"## 🤖 模型: `{model}`{profile_str} ({category})\n")
            out.write(f"- **準確率 (Accuracy)**: **{accuracy:.2f}%** ({success_runs}/{total_runs} 成功)\n")
            out.write(f"- **失敗次數 (Fail Count)**: **{len(failed_runs)}**\n\n")
            
            if failed_runs:
                out.write("| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |\n")
                out.write("| --- | --- | --- | --- | --- | --- | --- |\n")
                for idx, f_run in enumerate(failed_runs, 1):
                    gold_esc = f_run["gold"].replace('|', '\\|')
                    
                    highlighted_output, error_reason = compare_and_highlight(f_run["gold"], f_run["output"])
                    highlighted_output = highlighted_output.replace('|', '\\|')
                    
                    cold_tag = " [冷啟動]" if f_run["is_cold"] else ""
                    out.write(f"| {idx} | [Line {f_run['line_num']}]({log_basename}#L{f_run['line_num']}) | `{f_run['case_id']}` | {f_run['prompt']} | `{gold_esc}` | {highlighted_output} | {error_reason} (第 {f_run['run_idx']} 次測試{cold_tag}) |\n")
                out.write("\n")
            else:
                out.write("🎉 **無任何 Fail Cases，100% 成功！**\n\n")
            out.write("---\n\n")
            
    print(f"成功為 {folder_path} 產生 Fail Case 對照報表。")

if __name__ == "__main__":
    # If paths are provided in arguments, use them
    if len(sys.argv) > 1:
        for folder in sys.argv[1:]:
            process_folder(folder)
    else:
        # Otherwise, scan current directory and process any subdirectories ending with "_test" that contain *_output.log
        cwd = os.getcwd()
        processed_any = False
        for root, dirs, files in os.walk(cwd):
            # Skip hidden folders and __pycache__
            dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
            for d in dirs:
                if d.endswith('_test'):
                    dir_path = os.path.join(root, d)
                    # Check if contains *_output.log
                    has_output_log = any(f.endswith('_output.log') for f in os.listdir(dir_path) if os.path.isfile(os.path.join(dir_path, f)))
                    if has_output_log:
                        process_folder(dir_path)
                        processed_any = True
        
        if not processed_any:
            print("未在引數中提供目錄，且目前工作目錄下未找到包含 *_output.log 的 *_test 資料夾。")
            print("使用方式： python3 analyze_logs.py /path/to/test_folder")
