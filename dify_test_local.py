#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dify vs Ollama 直連 — 同題整合測試（本機版）
====================================================
dify_test.py 的本機版：Ollama 與 Dify 都已是這台機器上的服務，不再需要 SSH 連到遠端 Mac。
對「同一個模型、同一批題目」分別跑兩條路徑並整合比較：
  (A) Ollama 直連   ：PC → 直接 HTTP → 本機 Ollama API（重用 ollama_ssh_test_local.py）
  (B) Dify 工作流   ：PC → HTTP(streaming) → 本機 Dify（內部再呼叫本機 Ollama）

流程為「逐模型迴圈」：for model → 先跑 Ollama 全 16 題 → 再跑 Dify 全 16 題 → 下一個模型。
最後產出一張整合圖 `{ts}_chart_ollama_vs_dify.png`（準確率 + 平均延遲，兩 backend 並排）。

【如何取得 Dify 的 Log / raw data / 提示詞】
  用 response_mode="streaming"，逐行解析 SSE：
    - node_finished(LLM 節點).process_data.prompts → 實際送進 LLM 的「提示詞」
    - node_finished(LLM 節點).outputs.text          → 原始 LLM 文字（raw）
    - node_finished.execution_metadata.total_tokens → 逐節點 tokens
    - workflow_finished.outputs.response            → 結構化結果（計分用）
    - workflow_finished.total_tokens / elapsed_time → 總 token / 耗時
  逐節點明細落地到 `{ts}_dify_nodes.jsonl`（這就是 Log/raw/提示詞 的存檔）。

重用 ollama_ssh_test_local.py：TEST_CASES / SYSTEM_PROMPT / score_response / run_local_ollama_test
                        / build_options / _setup_matplotlib。
"""

import os
import sys
import csv
import json
import time
import datetime
import subprocess
import urllib.request
import urllib.error

import ollama_ssh_test_local as oll
import os


def _hw_info():
    """偵測本機硬體規格（GPU 型號+VRAM、CPU 型號、系統記憶體），供圖表標註用。
    WSL2 下 GPU 走 Windows 端 nvidia-smi.exe，原生 Linux 走 PATH 上的 nvidia-smi；
    CPU/RAM 讀 /proc。偵測不到的欄位直接省略，不中斷圖表產生。"""
    parts = []
    for cmd in (["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                ["/mnt/c/Windows/System32/nvidia-smi.exe", "--query-gpu=name,memory.total", "--format=csv,noheader"]):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=5, check=True)
            name, mem = [s.strip() for s in out.stdout.strip().splitlines()[0].split(",")]
            mib = float(mem.split()[0])
            parts.append(f"GPU: {name} ({mib / 1024:.0f}GB)")
            break
        except Exception:
            continue
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("model name"):
                    parts.append(f"CPU: {line.split(':', 1)[1].strip()}")
                    break
    except Exception:
        pass
    try:
        with open("/proc/meminfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("MemTotal"):
                    kb = float(line.split()[1])
                    parts.append(f"RAM: {kb / 1024 / 1024:.0f}GB")
                    break
    except Exception:
        pass
    return " | ".join(parts) if parts else "hardware unknown"


# 圖表右下角標註用：這台機器主要跑推論的 GPU/CPU/記憶體（只偵測一次，全部圖表共用）
MACHINE_INFO = _hw_info()


def _stamp_machine(fig):
    """在圖表右下角蓋上機器/GPU 小字標註，方便日後跨機器（例如那台 Mac）比較時分得清楚。"""
    fig.text(0.995, 0.005, MACHINE_INFO, ha="right", va="bottom", fontsize=7, color="#888888")


try:
    import matplotlib
    import matplotlib.font_manager as fm
    # 嘗試載入 Windows 的微軟正黑體/微軟微黑體，解決 WSL/Linux 環境缺乏中文字型導致圖表中文亂碼的問題
    for font_path in [
        "/mnt/c/Windows/Fonts/msjh.ttc",
        "/mnt/c/Windows/Fonts/msyh.ttc",
        "/mnt/c/Windows/Fonts/msjh.ttf",
        "/mnt/c/Windows/Fonts/msyh.ttf",
    ]:
        if os.path.exists(font_path):
            try:
                fm.fontManager.addfont(font_path)
            except Exception:
                pass
except ImportError:
    pass

import ha_grounding

# 真實 2-device catalog（LED 燈 + Raspberry Pi 5）。
# 要換成 20-device 合成 fixture：CATALOG = ha_grounding.load_catalog(ha_grounding.DEFAULT_SYNTHETIC_JSON,
# domain_services=ha_grounding.SYNTHETIC_DOMAIN_SERVICES)、TEST_CASES = ha_grounding.SYNTHETIC_TEST_CASES
# （兩處要一起換，SYNTHETIC_TEST_CASES 的 gold entity_id 只在合成 catalog 存在，混用會全部判不可執行）。
CATALOG = ha_grounding.load_catalog()
# 同一份 grounded 提示詞，兩條路徑共用，確保 apples-to-apples。
GROUNDED_SYSTEM_PROMPT = ha_grounding.build_system_prompt(CATALOG)
# ponytail: runtime 覆寫共用模組的 system prompt，而非改 ollama_ssh_test.py —— 保住它獨立 benchmark
# 的舊 schema 不受影響；Ollama 直連半段的 payload 會吃這份真實 grounding 提示詞。
oll.BASE_PAYLOAD["system"] = GROUNDED_SYSTEM_PROMPT
TEST_CASES = ha_grounding.REAL_TEST_CASES

# ==================== 使用者設定區 ====================
# Dify Workflow API。relay 已移除，改回直打 Dify nginx 原生 port 8180。
# DIFY_API_KEY 不寫死進檔案（public repo）：執行前先 `export DIFY_API_KEY=app-xxxx`。
DIFY_URL = "http://10.10.0.2:8180/v1/workflows/run"
DIFY_API_KEY = os.environ.get("DIFY_API_KEY", "app-REPLACE_ME")
DIFY_USER = "ai-home-test"

# 要測的模型：只測本機原生 tag（不再用 -64k 別名 workaround）。
# 這個 Dify app 的 `model` 輸入原本是固定下拉選單（沿用遠端 Mac 那份 app 的舊選項，只認 -64k/gemma4
# 這類舊 tag），要用原生 tag 得先去 Dify 工作流編輯器把下拉選單改成接受這 3 個名字，否則 Dify 半段
# 會回 invalid_param（Ollama 直連半段不受影響，一定能跑）。
# 想先單一模型快速驗證：改成 MODELS = ["qwen2.5:7b"]

MODELS = [
        "gemma3:1b",
        "gemma3:4b",
        "gemma4:e2b",
        "gemma4:e4b",
        "qwen2.5:1.5b",
        "qwen2.5:3b",
        "qwen2.5:7b",
        "qwen3:1.7b",
        "qwen3:4b",
        "qwen3:8b",
        "qwen3:14b",
    ]
# Ollama 直連用哪個速度設定檔（與 Dify 同題對比，固定一個即可）
OLLAMA_PROFILE = "Optimized"

RUN_COUNT_PER_CASE = oll.RUN_COUNT_PER_CASE  # 沿用：每案例重複次數（第一案例 4 次、排除冷啟動）
MAX_RETRIES = 3
RETRY_DELAY = 1.0

BACKENDS = ["Ollama", "Dify"]               # 也是 output.log 的「設定檔」維度
BACKEND_COLORS = {"Ollama": "#4C72B0", "Dify": "#e0a93b"}

# 準確率分色：6 級距（無重複綠色）— overview 整合圖用。(標籤, 下限門檻%, 顏色)
ACC_BANDS = [
    ("100%",    100.0, "#22c55e"),  # 🟢 綠
    ("95~99%",   95.0, "#a855f7"),  # 🟣 紫
    ("90~95%",   90.0, "#3b82f6"),  # 🔵 藍
    ("85~90%",   85.0, "#eab308"),  # 🟡 黃/金
    ("80~85%",   80.0, "#f97316"),  # 🟠 橘
    ("<80%",      0.0, "#dc2626"),  # 🔴 紅
]


def _acc_color(acc_pct):
    """準確率(%) → 6 級距顏色（由高到低取第一個 >= 門檻者）。"""
    for _lbl, thr, col in ACC_BANDS:
        if acc_pct >= thr:
            return col
    return ACC_BANDS[-1][2]
# ====================================================


def _extract_system_prompt(dify_prompt_json):
    """從 Dify 實際提示詞（process_data.prompts 的 JSON 字串）抽出 system role 的文字，
    讓 raw.log 一眼看出 Dify 這次到底用了哪一份 system prompt。"""
    if not dify_prompt_json:
        return "(無)"
    try:
        prompts = json.loads(dify_prompt_json)
    except (json.JSONDecodeError, TypeError):
        return dify_prompt_json
    if isinstance(prompts, list):
        for p in prompts:
            if isinstance(p, dict) and str(p.get("role", "")).lower() == "system":
                return p.get("text") or p.get("content") or "(system 無文字)"
    return dify_prompt_json


def _to_response_str(response_obj):
    """Dify outputs.response 可能是 dict 或 JSON 字串 → 統一成可被 score_response 解析的字串。"""
    if isinstance(response_obj, dict):
        return json.dumps(response_obj, ensure_ascii=False)
    if isinstance(response_obj, str):
        return response_obj
    return ""


def run_dify_test(model, prompt, system=None):
    """POST Dify workflow（streaming），解析 SSE 取齊提示詞/raw/tokens/結構化結果。
    傳入 system 時，作為 Dify workflow 的 `system` 入參覆寫掉工作流內建的預設系統提示詞
    （已實測 Dify 的 LLM 節點會吃這個變數）→ 兩條路徑用同一份 grounded 提示詞比較才公平。
    永不丟例外，回傳 dict：
      {sent_payload, response_str, prompt_text, raw_text, total_tokens,
       elapsed_time, status, error, node_events}
    """
    inputs = {"user": prompt, "model": model}
    if system:
        inputs["system"] = system
    body = {
        "inputs": inputs,
        "response_mode": "streaming",
        "user": DIFY_USER,
    }
    body_json = json.dumps(body, ensure_ascii=False)
    out = {
        "sent_payload": body_json, "response_str": "", "prompt_text": "", "raw_text": "",
        "total_tokens": 0, "elapsed_time": 0.0, "status": None, "error": None, "node_events": [],
        "workflow": None,  # 完整 workflow_finished 物件（task_id/workflow_run_id/data 全記錄）
    }
    req = urllib.request.Request(
        DIFY_URL, data=body_json.encode("utf-8"), method="POST",
        headers={"Authorization": f"Bearer {DIFY_API_KEY}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            for raw_line in resp:                       # HTTPResponse 可逐行 iterate（SSE）
                line = raw_line.decode("utf-8", "ignore").strip()
                if not line.startswith("data:"):
                    continue
                payload = line[len("data:"):].strip()
                if not payload or payload == "[DONE]":
                    continue
                try:
                    event = json.loads(payload)
                except json.JSONDecodeError:
                    continue
                ev = event.get("event")
                d = event.get("data", {}) or {}
                if ev == "node_finished":
                    out["node_events"].append(d)
                    if d.get("node_type") == "llm":
                        pd = d.get("process_data") or {}
                        prompts = pd.get("prompts", pd)
                        out["prompt_text"] = json.dumps(prompts, ensure_ascii=False)
                        outputs = d.get("outputs") or {}
                        if outputs.get("text") is not None:
                            out["raw_text"] = str(outputs.get("text"))
                elif ev == "workflow_finished":
                    out["status"] = d.get("status")
                    out["total_tokens"] = d.get("total_tokens", 0) or 0
                    out["elapsed_time"] = d.get("elapsed_time", 0.0) or 0.0
                    out["error"] = d.get("error")
                    outputs = d.get("outputs") or {}
                    out["response_str"] = _to_response_str(outputs.get("response"))
                    # 完整工作流層級結果（與 blocking 回應同結構，全部留存供後期分析）
                    out["workflow"] = {
                        "task_id": event.get("task_id"),
                        "workflow_run_id": event.get("workflow_run_id"),
                        "data": d,
                    }
                elif ev == "error":
                    out["error"] = d.get("message") or event.get("message") or "Dify error event"
    except urllib.error.HTTPError as e:
        body_txt = e.read().decode("utf-8", "ignore") if hasattr(e, "read") else ""
        out["error"] = f"HTTP {e.code}: {body_txt[:300]}"
    except Exception as e:                              # noqa: BLE001 — 對齊「永不 raise」契約
        out["error"] = f"Dify 請求失敗: {e}"

    if not out["response_str"] and out["error"] is None:
        out["error"] = f"Dify 無 response 輸出（status={out['status']}）"
    return out


def _invoke_ollama(model, prompt, gold, options, run_i, is_cold):
    """跑一次 Ollama 直連，重用 oll.run_local_ollama_test + ha_grounding.score_service_call。"""
    last_call, last_err = None, None
    for attempt in range(1, MAX_RETRIES + 1):
        t0 = time.time()
        call = oll.run_local_ollama_test(model, prompt, options)
        t1 = time.time()
        last_call = call
        if call["error"] is None and call["parsed"] is not None:
            resp = call["parsed"]
            total = resp.get("total_duration", 0) / 1e9 or (t1 - t0)
            tokens = (resp.get("eval_count", 0) or 0) + (resp.get("prompt_eval_count", 0) or 0)
            llm_response = resp.get("response", "")
            score = ha_grounding.score_service_call(llm_response, gold, CATALOG)
            return {
                "run_number": run_i, "response": llm_response, "total_duration": total,
                "total_tokens": tokens, "valid_json": score["valid_json"], "correct": score["correct"],
                "executable": score["executable"],
                "ha_payload": ha_grounding.to_ha_payload(score["parsed"] or {}, CATALOG),
                "cold_start": is_cold, "attempts": attempt, "error": None,
                "sent_payload": call["sent_payload"], "raw": call["raw_stdout"],
            }
        last_err = call["error"]
        if attempt < MAX_RETRIES:
            time.sleep(RETRY_DELAY)
    lc = last_call or {}
    return {
        "run_number": run_i, "response": f"[Ollama 測試失敗]: {last_err}", "total_duration": 0.0,
        "total_tokens": 0, "valid_json": False, "correct": False, "cold_start": is_cold,
        "attempts": MAX_RETRIES, "failed": True, "error": last_err,
        "sent_payload": lc.get("sent_payload", ""), "raw": lc.get("raw_stdout", ""),
    }


def _invoke_dify(model, prompt, gold, run_i, is_cold):
    """跑一次 Dify，用 ha_grounding.score_service_call 對結構化結果計分。"""
    last_call, last_err = None, None
    for attempt in range(1, MAX_RETRIES + 1):
        t0 = time.time()
        call = run_dify_test(model, prompt, system=GROUNDED_SYSTEM_PROMPT)
        wall = time.time() - t0
        last_call = call
        if call["error"] is None and call["response_str"]:
            score = ha_grounding.score_service_call(call["response_str"], gold, CATALOG)
            return {
                "run_number": run_i, "response": call["response_str"],
                # Dify 的 workflow_finished.elapsed_time 偶爾會是負數（其 created_at/finished_at 時間戳
                # 本身不一致，非我方計算誤差；約 6.5% 呼叫會發生），`x or wall` 對負數視為真值不會 fallback，
                # 故需明確檢查 >0 才採信，否則退回本地量到的 wall-clock 時間。
                "total_duration": call["elapsed_time"] if call["elapsed_time"] and call["elapsed_time"] > 0 else wall,
                "total_tokens": call["total_tokens"],
                "valid_json": score["valid_json"], "correct": score["correct"], "cold_start": is_cold,
                "executable": score["executable"],
                "ha_payload": ha_grounding.to_ha_payload(score["parsed"] or {}, CATALOG),
                "attempts": attempt, "error": None, "sent_payload": call["sent_payload"],
                "raw": call["raw_text"], "dify_prompt": call["prompt_text"],
                "node_events": call["node_events"], "workflow": call["workflow"],
            }
        last_err = call["error"]
        if attempt < MAX_RETRIES:
            time.sleep(RETRY_DELAY)
    lc = last_call or {}
    return {
        "run_number": run_i, "response": f"[Dify 測試失敗]: {last_err}", "total_duration": 0.0,
        "total_tokens": 0, "valid_json": False, "correct": False, "cold_start": is_cold,
        "attempts": MAX_RETRIES, "failed": True, "error": last_err,
        "sent_payload": lc.get("sent_payload", ""), "raw": lc.get("raw_text", ""),
        "dify_prompt": lc.get("prompt_text", ""), "node_events": lc.get("node_events", []),
        "workflow": lc.get("workflow"),
    }


def run_backend(backend, model, options):
    """對全 16 題跑某 backend，回傳 {case_name: {prompt, gold, runs:[...]}}。"""
    cases = {}
    for idx, (case_name, prompt, gold) in enumerate(TEST_CASES):
        cases[case_name] = {"prompt": prompt, "gold": gold, "runs": []}
        runs_to_do = 4 if idx == 0 else RUN_COUNT_PER_CASE
        print(f"  [{backend}][{case_name}] 「{prompt}」")
        for run_i in range(1, runs_to_do + 1):
            is_cold = (idx == 0 and run_i == 1)
            if backend == "Ollama":
                rd = _invoke_ollama(model, prompt, gold, options, run_i, is_cold)
            else:
                rd = _invoke_dify(model, prompt, gold, run_i, is_cold)
            cases[case_name]["runs"].append(rd)
            mark = "✓" if rd["correct"] else ("❌" if rd.get("failed") else "✗")
            print(f"     -> 第{run_i}/{runs_to_do}次{' [冷]' if is_cold else ''} {mark} "
                  f"({rd['total_duration']:.2f}s, {rd['total_tokens']}tok)")
            time.sleep(0.3)
    return cases


def summarize(cases):
    """單一 (model, backend) 的摘要：accuracy / consistency / valid_json / avg_total / avg_tokens。
    排除「第一案例第 1 次」冷啟動。"""
    first = TEST_CASES[0][0]
    calc, valid, consistencies = [], [], []
    for name, c in cases.items():
        outs = []
        for r in c["runs"]:
            if name == first and r["run_number"] == 1:
                continue
            calc.append(r)
            if not r.get("failed"):
                valid.append(r)
                outs.append(r["response"])
        if outs:
            top = max(set(outs), key=outs.count)
            consistencies.append(outs.count(top) / len(outs))
    n = len(calc) or 1
    return {
        "accuracy": sum(1 for r in calc if r.get("correct")) / n,
        "executable_rate": sum(1 for r in calc if r.get("executable")) / n,
        "valid_json_rate": sum(1 for r in calc if r.get("valid_json")) / n,
        "consistency": (sum(consistencies) / len(consistencies)) if consistencies else 0.0,
        "avg_total": (sum(r["total_duration"] for r in valid) / len(valid)) if valid else 0.0,
        "avg_tokens": (sum(r["total_tokens"] for r in valid) / len(valid)) if valid else 0.0,
        "total_runs": len(calc), "valid_runs": len(valid),
    }


def generate_compare_chart(summary, models, chart_filename):
    """整合圖（單一圖表）：柱=平均延遲(秒，左軸，格線每 1 秒)、點=準確率(%，右軸)，x=模型，Ollama/Dify 並排。"""
    plt = oll._setup_matplotlib()
    if plt is None:
        return None
    import matplotlib.ticker as mticker

    x = list(range(len(models)))
    w = 0.38
    fig, ax_lat = plt.subplots(figsize=(max(11, 1.6 * len(models)), 6))
    fig.suptitle("AI Home — Ollama 直連 vs Dify 工作流（同題整合比較，柱=延遲/點=準確率）", fontsize=15, fontweight="bold")
    ax_acc = ax_lat.twinx()

    handles, labels = [], []
    for i, backend in enumerate(BACKENDS):
        off = (i - 0.5) * w
        accs = [summary.get((m, backend), {}).get("accuracy", 0.0) * 100 for m in models]
        lats = [summary.get((m, backend), {}).get("avg_total", 0.0) for m in models]
        color = BACKEND_COLORS[backend]
        xs = [xx + off for xx in x]
        bars = ax_lat.bar(xs, lats, w, color=color, alpha=0.85)
        ax_lat.bar_label(bars, fmt="%.2f", fontsize=8)
        pts = ax_acc.scatter(xs, accs, color=color, edgecolor="black", linewidth=0.6, s=70, zorder=5, marker="D")
        for xx, v in zip(xs, accs):
            ax_acc.annotate(f"{v:.0f}%", (xx, v), fontsize=8, ha="center",
                             va="bottom", xytext=(0, 6), textcoords="offset points", color=color)
        handles += [bars, pts]
        labels += [f"{backend}（延遲，柱）", f"{backend}（準確率，點）"]

    ax_lat.set_xticks(x)
    ax_lat.set_xticklabels(models, rotation=15, ha="right", fontsize=9)
    ax_lat.set_ylabel("平均延遲 (秒)")
    ax_lat.yaxis.set_major_locator(mticker.MultipleLocator(1))  # 格線每 1 秒一格，方便讀出延遲差異
    ax_lat.grid(axis="y", linestyle="--", alpha=0.4)
    ax_lat.set_ylim(bottom=0)

    ax_acc.set_ylabel("準確率 (%)")
    ax_acc.set_ylim(0, 105)
    ax_lat.legend(handles, labels, loc="upper left", fontsize=8, ncol=2)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    _stamp_machine(fig)
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def _sub(summary, backend, models):
    """抽出某 backend 的 {model: stat} 子摘要（單系列，供組別/排名/overview 圖用）。"""
    return {m: summary[(m, backend)] for m in models if (m, backend) in summary}


def gen_group_chart(sub, models, title, fname):
    """單一大小組別（某 backend）：左=延遲長條+準確率折線、右=延遲↔準確率散點。"""
    plt = oll._setup_matplotlib()
    if plt is None:
        return None
    models = [m for m in models if m in sub]
    if not models:
        return None
    times = [sub[m]["avg_total"] for m in models]
    accs = [sub[m]["accuracy"] * 100 for m in models]
    x = list(range(len(models)))
    fig, (ax_a, ax_c) = plt.subplots(1, 2, figsize=(max(12, 0.9 * len(models)), 6))
    fig.suptitle(oll._disp(f"AI Home Dify 評估 — {title}：延遲 vs 準確率"), fontsize=14, fontweight="bold")
    bars = ax_a.bar(x, times, color="#4C72B0", width=0.55, label="平均延遲 (秒)")
    ax_a.set_ylabel("平均延遲 (秒)", color="#4C72B0")
    ax_a.tick_params(axis="y", labelcolor="#4C72B0")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(models, rotation=20, ha="right", fontsize=9)
    ax_a.set_title(f"各模型（{title}）", fontsize=11)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)
    for i, v in enumerate(times):
        ax_a.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color="#4C72B0")
    ax_a2 = ax_a.twinx()
    ln = ax_a2.plot(x, accs, color="#C44E52", marker="o", linewidth=2, label="準確率 (%)")
    ax_a2.set_ylabel("準確率 (%)", color="#C44E52")
    ax_a2.set_ylim(0, 105)
    ax_a2.tick_params(axis="y", labelcolor="#C44E52")
    for i, v in enumerate(accs):
        ax_a2.text(i, v, f"{v:.0f}%", ha="center", va="bottom", fontsize=8, color="#C44E52")
    ax_a.legend([bars, ln[0]], [bars.get_label(), ln[0].get_label()], loc="upper right", fontsize=8)
    for m in models:
        ax_c.scatter(sub[m]["avg_total"], sub[m]["accuracy"] * 100, s=90, alpha=0.85)
        ax_c.annotate(m, (sub[m]["avg_total"], sub[m]["accuracy"] * 100),
                      fontsize=8, xytext=(5, 5), textcoords="offset points")
    ax_c.set_xlabel("平均延遲 (秒) — 越左越快")
    ax_c.set_ylabel("準確率 (%) — 越上越準")
    ax_c.set_ylim(0, 105)
    ax_c.set_title(oll._disp("延遲 ↔ 準確率（左上角最佳）"), fontsize=11)
    ax_c.grid(linestyle="--", alpha=0.4)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    _stamp_machine(fig)
    fig.savefig(fname, dpi=120)
    plt.close(fig)
    return fname


def gen_combined_chart(sub, models, fname):
    """全部模型整合（某 backend）：左=準確率排名水平長條(顏色=組別)、右=延遲↔準確率散點。"""
    plt = oll._setup_matplotlib()
    if plt is None:
        return None
    rows = [(m, oll.MODEL_TO_GROUP.get(m, "?"), sub[m]["accuracy"] * 100, sub[m]["avg_total"])
            for m in models if m in sub]
    if not rows:
        return None
    fig, (ax_bar, ax_sc) = plt.subplots(1, 2, figsize=(16, max(5, 0.42 * len(rows))))
    fig.suptitle(f"AI Home Dify — 全部 {len(rows)} 模型整合", fontsize=14, fontweight="bold")
    rb = sorted(rows, key=lambda r: r[2])
    names = [r[0] for r in rb]
    accs = [r[2] for r in rb]
    cols = [oll.GROUP_COLORS.get(r[1], "#888888") for r in rb]
    y = list(range(len(names)))
    ax_bar.barh(y, accs, color=cols)
    ax_bar.set_yticks(y)
    ax_bar.set_yticklabels(names, fontsize=8)
    ax_bar.set_xlabel("準確率 (%)")
    ax_bar.set_xlim(0, 105)
    ax_bar.set_title("準確率排名（顏色=參數量組別）", fontsize=11)
    for i, v in enumerate(accs):
        ax_bar.text(v + 1, i, f"{v:.0f}%", va="center", fontsize=7)
    ax_bar.grid(axis="x", linestyle="--", alpha=0.4)
    seen = set()
    for m, g, acc, t in rows:
        lab = oll._disp(g) if g not in seen else None
        seen.add(g)
        ax_sc.scatter(t, acc, s=70, color=oll.GROUP_COLORS.get(g, "#888888"), alpha=0.85, label=lab)
        ax_sc.annotate(m, (t, acc), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
    ax_sc.set_xlabel("平均延遲 (秒) — 越左越快")
    ax_sc.set_ylabel("準確率 (%) — 越上越準")
    ax_sc.set_ylim(0, 105)
    ax_sc.set_title(oll._disp("延遲 ↔ 準確率（左上角最佳）"), fontsize=11)
    ax_sc.legend(title="參數量組別", fontsize=8)
    ax_sc.grid(linestyle="--", alpha=0.4)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    _stamp_machine(fig)
    fig.savefig(fname, dpi=120)
    plt.close(fig)
    return fname


def gen_overview_chart(sub, models, fname):
    """全部模型整合（某 backend）— 依準確率分 6 色（無重複綠色）：
      (左) 延遲長條(顏色=準確率級距) + 準確率折線
      (右) 延遲 vs 準確率散點(顏色=準確率級距)
    """
    plt = oll._setup_matplotlib()
    if plt is None:
        return None
    from matplotlib.patches import Patch
    models = [m for m in models if m in sub]
    if not models:
        return None
    times = [sub[m]["avg_total"] for m in models]
    accs = [sub[m]["accuracy"] * 100 for m in models]
    cols = [_acc_color(a) for a in accs]
    fig, (ax_a, ax_c) = plt.subplots(1, 2, figsize=(max(14, 0.85 * len(models)), 7))
    fig.suptitle("AI Home Dify — 全部模型整合（準確率分色：100 / 95~99 / 90~95 / 85~90 / 80~85 / <80）",
                 fontsize=13, fontweight="bold")
    handles = [Patch(facecolor=c, label=l) for l, _t, c in ACC_BANDS]
    x = list(range(len(models)))
    ax_a.bar(x, times, color=cols, width=0.62)
    ax_a.set_ylabel("平均延遲 (秒)")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(models, rotation=40, ha="right", fontsize=7)
    ax_a.set_title("各模型：延遲長條(顏色=準確率級距) + 準確率折線", fontsize=10)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)
    ax_a2 = ax_a.twinx()
    ax_a2.plot(x, accs, color="#888888", linewidth=1.0, zorder=1)
    ax_a2.scatter(x, accs, color=cols, s=42, zorder=2, edgecolors="white", linewidths=0.5)
    ax_a2.set_ylabel("準確率 (%)")
    ax_a2.set_ylim(0, 105)
    ax_a.legend(handles=handles, title="準確率級距", loc="upper left", fontsize=8)
    for m, t, a in zip(models, times, accs):
        ax_c.scatter(t, a, color=_acc_color(a), s=72, alpha=0.9, edgecolors="white", linewidths=0.5)
        ax_c.annotate(m, (t, a), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
    ax_c.set_xlabel("平均延遲 (秒) — 越左越快")
    ax_c.set_ylabel("準確率 (%) — 越上越準")
    ax_c.set_ylim(0, 105)
    ax_c.set_title(oll._disp("延遲 ↔ 準確率（顏色=準確率級距，左上角最佳）"), fontsize=10)
    ax_c.legend(handles=handles, title="準確率級距", fontsize=8)
    ax_c.grid(linestyle="--", alpha=0.4)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    _stamp_machine(fig)
    fig.savefig(fname, dpi=120)
    plt.close(fig)
    return fname


def gen_per_model_compare(summary, model, fname):
    """單一模型：Ollama 直連 vs Dify（左=延遲柱+準確率折線、右=平均 tokens 柱）。"""
    plt = oll._setup_matplotlib()
    if plt is None:
        return None
    backs = [b for b in BACKENDS if (model, b) in summary]
    if not backs:
        return None
    xi = list(range(len(backs)))
    accs = [summary[(model, b)]["accuracy"] * 100 for b in backs]
    times = [summary[(model, b)]["avg_total"] for b in backs]
    toks = [summary[(model, b)]["avg_tokens"] for b in backs]
    cols = [BACKEND_COLORS[b] for b in backs]
    fig, (ax_a, ax_t) = plt.subplots(1, 2, figsize=(11, 5))
    fig.suptitle(f"{model} — Ollama 直連 vs Dify", fontsize=14, fontweight="bold")
    bars = ax_a.bar(xi, times, color=cols, width=0.5, label="平均延遲 (秒)")
    ax_a.set_ylabel("平均延遲 (秒)", color="#4C72B0")
    ax_a.tick_params(axis="y", labelcolor="#4C72B0")
    ax_a.set_xticks(xi)
    ax_a.set_xticklabels(backs)
    ax_a.set_title("延遲 + 準確率", fontsize=11)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)
    for i, v in enumerate(times):
        ax_a.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8)
    ax_a2 = ax_a.twinx()
    ln = ax_a2.plot(xi, accs, color="#C44E52", marker="o", linewidth=2, label="準確率 (%)")
    ax_a2.set_ylabel("準確率 (%)", color="#C44E52")
    ax_a2.set_ylim(0, 105)
    ax_a2.tick_params(axis="y", labelcolor="#C44E52")
    for i, v in enumerate(accs):
        ax_a2.text(i, v, f"{v:.0f}%", ha="center", va="bottom", fontsize=8, color="#C44E52")
    ax_a.legend([bars, ln[0]], [bars.get_label(), ln[0].get_label()], loc="upper right", fontsize=8)
    ax_t.bar(xi, toks, color=cols, width=0.5)
    ax_t.set_ylabel("平均 tokens")
    ax_t.set_xticks(xi)
    ax_t.set_xticklabels(backs)
    ax_t.set_title("平均 tokens", fontsize=11)
    ax_t.grid(axis="y", linestyle="--", alpha=0.4)
    for i, v in enumerate(toks):
        ax_t.text(i, v, f"{v:.0f}", ha="center", va="bottom", fontsize=8)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    _stamp_machine(fig)
    fig.savefig(fname, dpi=120)
    plt.close(fig)
    return fname


def generate_all_charts(summary, models, out_dir, ts):
    """產出 hermes 同款完整圖表集（每 backend 一套）+ Ollama-vs-Dify 整合圖 + 每模型比較圖。
    回傳 (saved_charts, per_model_count)。"""
    saved = []
    c = generate_compare_chart(summary, models, os.path.join(out_dir, f"{ts}_chart_ollama_vs_dify.png"))
    if c:
        saved.append(c)
    for backend in BACKENDS:
        sub = _sub(summary, backend, models)
        if not sub:
            continue
        in_sub = [m for m in models if m in sub]
        # ponytail: per-group 圖（≤4B/4to8B/8to14B）已移除，只留 ALL 總圖；要分組圖再把上面迴圈加回
        c = gen_combined_chart(sub, in_sub, os.path.join(out_dir, f"{ts}_chart_ALL_{backend}.png"))
        if c:
            saved.append(c)
        c = gen_overview_chart(sub, in_sub, os.path.join(out_dir, f"{ts}_chart_ALL_overview_{backend}.png"))
        if c:
            saved.append(c)
    per_model_dir = os.path.join(out_dir, "per_model")
    os.makedirs(per_model_dir, exist_ok=True)
    n_pm = 0
    for m in models:
        if gen_per_model_compare(summary, m, os.path.join(per_model_dir, f"{ts}_{oll._safe_model_name(m)}.png")):
            n_pm += 1
    return saved, n_pm


def write_reports(results, summary, present_models, out_dir, timestamp):
    """寫 test.log / output.log / raw.log / summary.csv / dify_nodes.jsonl。"""
    def gold_str(g):
        return json.dumps(g, ensure_ascii=False) if g is not None else "unknown(優雅拒絕)"

    # ---- test.log（摘要）----
    with open(os.path.join(out_dir, f"{timestamp}_test.log"), "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n  AI HOME — Ollama 直連 vs Dify 工作流 整合評估\n" + "=" * 80 + "\n")
        f.write(f"評估時間 : {datetime.datetime.now():%Y-%m-%d %H:%M:%S}\n")
        f.write(f"Ollama   : {oll.OLLAMA_URL}（本機直連） | 設定檔 {OLLAMA_PROFILE}\n")
        f.write(f"Dify     : {DIFY_URL}\n")
        f.write(f"模型     : {', '.join(present_models)}\n")
        f.write(f"案例數   : {len(TEST_CASES)} 條（真實 HA grounding，ZH/EN/中英混合）；第一案例測 4 次並排除冷啟動，其餘 {RUN_COUNT_PER_CASE} 次\n")
        f.write("-" * 80 + "\n【Ollama 系統提示詞（真實 HA grounding）】\n" + oll.BASE_PAYLOAD["system"] + "\n")
        f.write("【Dify 提示詞】由 Dify 工作流內部定義，實際送進 LLM 的提示詞見 dify_nodes.jsonl\n")
        f.write("=" * 80 + "\n\n")
        for model in present_models:
            for backend in BACKENDS:
                s = summary.get((model, backend))
                if not s:
                    continue
                f.write("-" * 80 + f"\n模型: {model}  |  backend: {backend}\n" + "-" * 80 + "\n")
                f.write(f"  📊 準確率(=真實可執行正解): {s['accuracy']*100:5.1f}%  (目標 ≥90%)\n")
                f.write(f"  📊 可執行率(HA 真能跑)    : {s['executable_rate']*100:5.1f}%\n")
                f.write(f"  📊 一致性率        : {s['consistency']*100:5.1f}%  (目標 ≥95%)\n")
                f.write(f"  📊 合法 JSON 率    : {s['valid_json_rate']*100:5.1f}%  (目標 ≥99%)\n")
                f.write(f"  ⏱  平均延遲        : {s['avg_total']:.3f} 秒\n")
                f.write(f"  #  平均 tokens     : {s['avg_tokens']:.1f}\n")
                f.write(f"  (有效 {s['valid_runs']}/{s['total_runs']} 次)\n\n")

    # ---- output.log（人類可讀的完整回覆紀錄，backend 當設定檔）----
    with open(os.path.join(out_dir, f"{timestamp}_output.log"), "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n  完整回覆紀錄（✓/✗ 是否匹配 Gold）\n" + "=" * 80 + "\n\n")
        for (model, backend), cases in results.items():
            f.write("=" * 80 + f"\n[{model}] 模型: {model}  |  設定檔: {backend}\n" + "=" * 80 + "\n")
            for name, c in cases.items():
                f.write(f"\n--- [{name}] 「{c['prompt']}」  Gold: {gold_str(c['gold'])} ---\n")
                for r in c["runs"]:
                    mark = "✓" if r.get("correct") else "✗"
                    cold = " [冷啟動/不計入平均]" if r.get("cold_start") else ""
                    f.write(f"  {mark} 第{r['run_number']}次{cold}: {r['response']}\n")

    # ---- raw.log（請求 + 原始回應 + Dify 提示詞）----
    with open(os.path.join(out_dir, f"{timestamp}_raw.log"), "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n  原始輸入/輸出（RAW）\n" + "=" * 80 + "\n\n")
        for (model, backend), cases in results.items():
            for name, c in cases.items():
                for r in c["runs"]:
                    st = "❌ 失敗" if r.get("failed") else ("✓ 正確" if r.get("correct") else "✗ 答錯")
                    f.write("#" * 80 + f"\n# {model} | {backend} | {name} | 第{r['run_number']}次 → {st}\n")
                    f.write(f"# 指令: {c['prompt']}\n" + "#" * 80 + "\n")
                    f.write("--- 送出請求 ---\n" + (r.get("sent_payload") or "(空)") + "\n")
                    if backend == "Dify" and r.get("dify_prompt"):
                        f.write("--- Dify 實際使用的 system prompt ---\n"
                                + _extract_system_prompt(r["dify_prompt"]) + "\n")
                        f.write("--- Dify 實際提示詞（完整 prompts 陣列）---\n" + r["dify_prompt"] + "\n")
                    if backend == "Dify" and r.get("workflow"):
                        f.write("--- Dify 工作流完整結果 (task_id/workflow_run_id/data 全記錄) ---\n"
                                + json.dumps(r["workflow"], ensure_ascii=False, indent=2) + "\n")
                    f.write("--- 原始回應 ---\n" + (r.get("raw") or "(空)") + "\n")
                    payload = r.get("ha_payload")
                    if payload:
                        f.write("--- HA 可執行 payload（dry-run，未發送）---\n"
                                + json.dumps(payload, ensure_ascii=False) + "\n")
                    else:
                        f.write("--- HA 可執行 payload（dry-run）---\n(不可執行 / 優雅拒絕)\n")
                    if r.get("error"):
                        f.write("--- 失敗原因 ---\n" + str(r["error"]) + "\n")
                    f.write("\n")

    # ---- summary.csv ----
    with open(os.path.join(out_dir, f"{timestamp}_summary.csv"), "w", newline="", encoding="utf-8-sig") as fc:
        w = csv.writer(fc)
        w.writerow(["group", "model", "backend", "case", "run", "prompt", "total_duration_s",
                    "total_tokens", "valid_json", "executable", "correct", "cold_start",
                    "ha_payload", "response"])
        for (model, backend), cases in results.items():
            for name, c in cases.items():
                for r in c["runs"]:
                    payload = r.get("ha_payload")
                    w.writerow([oll.MODEL_TO_GROUP.get(model, "?"), model, backend, name, r["run_number"],
                                c["prompt"], f"{r['total_duration']:.4f}", r["total_tokens"],
                                r["valid_json"], r.get("executable", False), r["correct"],
                                "TRUE" if r.get("cold_start") else "FALSE",
                                json.dumps(payload, ensure_ascii=False) if payload else "",
                                r["response"].replace("\n", "\\n")])

    # ---- dify_nodes.jsonl（逐節點：提示詞 / raw / tokens）----
    with open(os.path.join(out_dir, f"{timestamp}_dify_nodes.jsonl"), "w", encoding="utf-8") as fj:
        for (model, backend), cases in results.items():
            if backend != "Dify":
                continue
            for name, c in cases.items():
                for r in c["runs"]:
                    nodes = [{
                        "title": d.get("title"), "node_type": d.get("node_type"),
                        "inputs": d.get("inputs"), "process_data": d.get("process_data"),
                        "outputs": d.get("outputs"), "elapsed_time": d.get("elapsed_time"),
                        "tokens": (d.get("execution_metadata") or {}).get("total_tokens"),
                    } for d in r.get("node_events", [])]
                    wf = r.get("workflow") or {}
                    wfd = wf.get("data") or {}
                    fj.write(json.dumps({
                        "model": model, "case": name, "run": r["run_number"],
                        # 工作流層級識別/統計（後期分析用）
                        "task_id": wf.get("task_id"), "workflow_run_id": wf.get("workflow_run_id"),
                        "workflow_id": wfd.get("workflow_id"), "status": wfd.get("status"),
                        "total_steps": wfd.get("total_steps"), "error": wfd.get("error"),
                        "created_at": wfd.get("created_at"), "finished_at": wfd.get("finished_at"),
                        "prompt_text": r.get("dify_prompt"), "raw_text": r.get("raw"),
                        "response": r["response"], "total_tokens": r["total_tokens"],
                        "elapsed_time": r["total_duration"],
                        "workflow": r.get("workflow"),  # 完整原始物件全留存
                        "nodes": nodes,
                    }, ensure_ascii=False) + "\n")


def main():
    print("=" * 60 + "\n   Dify vs Ollama 直連 — 同題整合測試（本機版）\n" + "=" * 60)
    print("=" * 60 + f"\n【System Prompt】（{len(CATALOG)} 個可控 entity，{len(GROUNDED_SYSTEM_PROMPT)} 字元，"
          "兩條路徑共用同一份）\n" + "=" * 60)
    print(GROUNDED_SYSTEM_PROMPT)
    print("=" * 60)
    if sys.platform.startswith("win"):
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

    assert DIFY_API_KEY != "app-REPLACE_ME", (
        "請先照 CLAUDE_dify_test_local.md「怎麼拿本機 Dify API key」建好 workflow app，"
        "把 DIFY_API_KEY 換成真正的 key"
    )

    results = {}  # (model, backend) -> cases
    for model in MODELS:
        options = oll.build_options(oll.OPTION_PROFILES[OLLAMA_PROFILE], model)
        print("\n" + "=" * 60 + f"\n  模型 {model} — Ollama 直連（{OLLAMA_PROFILE}）\n" + "=" * 60)
        results[(model, "Ollama")] = run_backend("Ollama", model, options)
        print("\n" + "=" * 60 + f"\n  模型 {model} — Dify 工作流（streaming）\n" + "=" * 60)
        results[(model, "Dify")] = run_backend("Dify", model, None)

    summary = {key: summarize(cases) for key, cases in results.items()}

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = f"{timestamp}_dify_test"
    os.makedirs(out_dir, exist_ok=True)
    write_reports(results, summary, MODELS, out_dir, timestamp)

    saved, n_pm = generate_all_charts(summary, MODELS, out_dir, timestamp)

    print(f"\n✅ 全部產出歸檔到: {out_dir}/")
    print("  - 摘要 / 回覆 / RAW / CSV / dify_nodes.jsonl")
    for sc in saved:
        print(f"  - 圖表: {os.path.basename(sc)}")
    print(f"  - 每模型 Ollama vs Dify 比較圖: per_model/ （{n_pm} 張）")
    print("=" * 60)


def selftest():
    """無框架純 assert 自我檢查：真實 HA service-call 計分 + Dify SSE 解析 + 目前作用中的 catalog/test case 配對。"""
    # 計分邏輯本身的驗證固定用真實 2-device catalog，不受本檔目前把 CATALOG 切到哪份影響。
    real_cat = ha_grounding.load_catalog()
    light = ha_grounding._LIGHT
    # 1) 計分：真實可執行的 service call 與 gold 匹配（且真的 executable）
    gold = {"domain": "light", "service": "turn_on", "entity_id": light, "data": {}}
    s = ha_grounding.score_service_call(_to_response_str(gold), gold, real_cat)
    assert s["valid_json"] and s["executable"] and s["correct"], s
    s2 = ha_grounding.score_service_call(
        _to_response_str({"domain": "light", "service": "turn_off", "entity_id": light, "data": {}}),
        gold, real_cat)
    assert not s2["correct"], s2
    # 幻覺 entity → 不可執行
    s3 = ha_grounding.score_service_call(
        _to_response_str({"domain": "light", "service": "turn_on", "entity_id": "light.ghost", "data": {}}),
        gold, real_cat)
    assert not s3["executable"], s3

    # 2) SSE 解析：node_finished(llm) 抽提示詞/raw，workflow_finished 抽 response/tokens
    sse = "\n".join([
        'data: {"event":"node_started","data":{"node_type":"llm"}}',
        'data: {"event":"node_finished","data":{"node_type":"llm","title":"LLM",'
        '"process_data":{"prompts":[{"role":"system","text":"你是解析器"}]},'
        '"outputs":{"text":"{\\"domain\\":\\"light\\"}"},'
        '"execution_metadata":{"total_tokens":42}}}',
        'data: {"event":"workflow_finished","task_id":"TASK-1","workflow_run_id":"RUN-1",'
        '"data":{"id":"RUN-1","workflow_id":"WF-1","status":"succeeded","total_tokens":217,'
        '"total_steps":5,"created_at":1782715602,"finished_at":1782715607,'
        '"elapsed_time":6.18,"error":null,"outputs":{"response":{"domain":"light",'
        '"service":"turn_on","entity_id":"' + light + '","data":{}}}}}',
        "data: [DONE]",
    ])
    # 用假 urlopen 餵 SSE
    class _Fake:
        def __init__(self, text): self._lines = [l.encode() for l in text.split("\n")]
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def __iter__(self): return iter(self._lines)
    orig = urllib.request.urlopen
    urllib.request.urlopen = lambda *a, **k: _Fake(sse)
    try:
        r = run_dify_test("gemma4:e4b", "打開客廳的燈")
    finally:
        urllib.request.urlopen = orig
    assert r["error"] is None, r["error"]
    assert "你是解析器" in r["prompt_text"], r["prompt_text"]
    assert r["raw_text"] == '{"domain":"light"}', r["raw_text"]
    assert r["total_tokens"] == 217 and abs(r["elapsed_time"] - 6.18) < 1e-6, r
    assert ha_grounding.score_service_call(r["response_str"], gold, real_cat)["correct"], r["response_str"]
    # 工作流層級 raw_data 全留存
    assert r["workflow"]["task_id"] == "TASK-1", r["workflow"]
    assert r["workflow"]["workflow_run_id"] == "RUN-1", r["workflow"]
    assert r["workflow"]["data"]["total_steps"] == 5, r["workflow"]
    assert r["workflow"]["data"]["finished_at"] == 1782715607, r["workflow"]

    # 3) elapsed_time 為負數（Dify 自報 created_at/finished_at 不一致的已知現象，非我方誤差）時，
    # _invoke_dify 要 fallback 回 wall-clock，不能把負數原樣當成耗時（過去 `x or wall` 對負數視為真值不會退回）
    sse_neg = sse.replace('"elapsed_time":6.18', '"elapsed_time":-1.23').replace('"task_id":"TASK-1"', '"task_id":"TASK-2"')
    urllib.request.urlopen = lambda *a, **k: _Fake(sse_neg)
    try:
        rd = _invoke_dify("gemma4:e4b", "打開客廳的燈", gold, 1, False)
    finally:
        urllib.request.urlopen = orig
    assert rd["total_duration"] > 0, f"elapsed_time 為負時應 fallback 回 wall-clock，實際 {rd['total_duration']}"

    # 4) 本檔目前設定區已切回真實 2-device catalog/test case，兩者要成對，不能只換一邊
    assert len(CATALOG) == 2, f"CATALOG 應為真實 2-device catalog，實際 {len(CATALOG)} 個 entity"
    assert TEST_CASES is ha_grounding.REAL_TEST_CASES, "TEST_CASES 應指向 REAL_TEST_CASES，與 CATALOG 配對"

    print("selftest OK ✅")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        main()
