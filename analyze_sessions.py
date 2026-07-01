#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import datetime

def process_session(data):
    """
    解析單筆 Session 資料，提取 input、thinking 與 output。
    """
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

    # 格式化啟動時間
    started_at_str = "N/A"
    if data.get("started_at"):
        try:
            started_at_str = datetime.datetime.fromtimestamp(data.get("started_at")).toLocaleString()
        except AttributeError:
            started_at_str = datetime.datetime.fromtimestamp(data.get("started_at")).strftime('%Y-%m-%d %H:%M:%S')

    return {
        "id": data.get("id", "N/A"),
        "model": data.get("model", "unknown"),
        "input": input_text.strip(),
        "thinking": thinking_text.strip(),
        "output": output_text.strip(),
        "input_tokens": data.get("input_tokens", 0),
        "output_tokens": data.get("output_tokens", 0),
        "cache_read_tokens": data.get("cache_read_tokens", 0),
        "started_at": started_at_str,
        "message_count": data.get("message_count", 0),
        "tool_call_count": data.get("tool_call_count", 0)
    }

def print_terminal_report(sessions):
    """
    在終端機列印精簡易懂的報表。
    """
    C_RESET = "\033[0m"
    C_BOLD = "\033[1m"
    C_BLUE = "\033[34m"
    C_GREEN = "\033[32m"
    C_YELLOW = "\033[33m"
    C_CYAN = "\033[36m"
    C_MAGENTA = "\033[35m"
    
    print("=" * 80)
    print(f"{C_BOLD}{C_CYAN}Hermes Session 運行記錄分析報表 (共 {len(sessions)} 筆){C_RESET}")
    print("=" * 80)
    
    for idx, s in enumerate(reversed(sessions), 1): # 按時間正序印出
        print(f"\n{C_BOLD}[{idx}/{len(sessions)}] Session ID: {s['id']}{C_RESET} | 時間: {s['started_at']}")
        print(f"  {C_BOLD}Model:{C_RESET} {C_MAGENTA}{s['model']}{C_RESET}")
        print(f"  {C_BOLD}Tokens:{C_RESET} In: {s['input_tokens']} | Out: {s['output_tokens']} | Cache Read: {s['cache_read_tokens']}")
        print(f"  {C_BOLD}Input (指令):{C_RESET} {C_BLUE}{s['input']}{C_RESET}")
        
        if s['thinking']:
            thinking_preview = s['thinking']
            if len(thinking_preview) > 300:
                thinking_preview = thinking_preview[:300] + "\n... (已截斷，完整思考過程請見 HTML 儀表板)"
            print(f"  {C_BOLD}Thinking (思考過程):{C_RESET}\n{C_YELLOW}{thinking_preview}{C_RESET}")
        else:
            print(f"  {C_BOLD}Thinking (思考過程):{C_RESET} {C_YELLOW}(無思考過程){C_RESET}")
            
        print(f"  {C_BOLD}Output (回覆):{C_RESET} {C_GREEN}{s['output']}{C_RESET}")
        print("-" * 80)

def main():
    if len(sys.argv) < 2:
        print("使用說明: python3 analyze_sessions.py <hermes_sessions.jsonl 路徑>")
        sys.exit(1)
        
    jsonl_path = sys.argv[1]
    if not os.path.exists(jsonl_path):
        print(f"錯誤: 找不到檔案 {jsonl_path}")
        sys.exit(1)
        
    sessions = []
    with open(jsonl_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                sessions.append(process_session(data))
            except Exception as e:
                pass
                
    if not sessions:
        print("未在該檔案中找到任何有效 Session 記錄。")
        sys.exit(0)
        
    # 按時間戳降序排列 (新的在前)
    sessions.sort(key=lambda s: s.get("id", ""), reverse=True)
    
    # 1. 輸出終端機精簡報表
    print_terminal_report(sessions)
    
    # 2. 產出預載入資料的 HTML
    script_dir = os.path.dirname(os.path.abspath(__file__))
    template_path = os.path.join(script_dir, "session_dashboard.html")
    
    if not os.path.exists(template_path):
        template_path = "session_dashboard.html"
        
    if os.path.exists(template_path):
        with open(template_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
            
        # 替換數據
        json_data = json.dumps(sessions, ensure_ascii=False, indent=8)
        html_content = html_content.replace(
            "let allSessions = [];",
            f"let allSessions = {json_data};"
        )
        
        # 輸出檔名
        base_name = os.path.splitext(os.path.basename(jsonl_path))[0]
        out_dir = os.path.dirname(jsonl_path) or "."
        out_html_path = os.path.join(out_dir, f"{base_name}_dashboard.html")
        
        with open(out_html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        print("\n" + "=" * 80)
        print(f"\n\033[1m\033[32m已成功產出預載數據的 HTML 儀表板！\033[0m")
        print(f"檔案路徑: \033[4m{os.path.abspath(out_html_path)}\033[0m")
        print("請直接使用瀏覽器打開此 HTML 即可進行互動式分析。")
        print("=" * 80)
    else:
        print(f"\n警告: 找不到儀表板模板 {template_path}，未產生 HTML 報表。")

if __name__ == '__main__':
    main()
