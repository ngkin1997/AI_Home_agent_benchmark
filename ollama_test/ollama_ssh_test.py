#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ollama 遠端 SSH 評估腳本（速度 + 準確率 + 多模型）
========================================================
功能：
1. 透過 SSH 連接遠端主機並在遠端執行 Ollama API 測試
2. 三維評估矩陣：模型(MODELS) × 速度設定檔(OPTION_PROFILES) × AI Home 測試案例(TEST_CASES)
3. 每個組合重複 RUN_COUNT_PER_CASE 次，量測：
   - 速度：總流程時間、生成 Token 數、TTFT(代理值)、TPS
   - 準確率：與 Gold Answer 完全匹配(intent/entity_id/value)、一致性率、合法 JSON 率
4. 失敗自動重試，避免偶發的 SSH/curl/逾時錯誤
5. 產生報表：
   - `{Timestamp}_test.log`   : 每個(模型,設定檔)的速度與準確率摘要
   - `{Timestamp}_output.log` : 所有回覆完整文本，標註 ✓/✗(是否匹配 Gold)
   - `{Timestamp}_summary.csv`: 一列=一次 run，含速度與評分，供後續分析
   - `{Timestamp}_chart.png`  : 速度 vs 準確率視覺化

------------------------------------------------------------------
【Ollama 重要參數速查（給不熟參數的使用者）】
重要觀念：TPS(每個 token 的生成速度)主要由「記憶體頻寬」決定，調參數改不動它。
         能省的是「少生成 token」與「少 prefill」，所以真正的加速槓桿是：
         num_predict + stop + num_ctx。

  num_predict : 限制「最多輸出幾個 token」，到上限就停。  ⭐⭐⭐ 最直接的加速
  stop        : 遇到指定字串就立即停止生成。             ⭐⭐⭐ 避免模型續寫廢話
  num_ctx     : 上下文視窗大小，影響 prefill(TTFT)。     ⭐⭐  4096 通常夠用
  temperature : 隨機性；0 = 確定性貪婪解碼。             ⭐   (間接)意圖識別用 0 才可重現
  top_k/top_p : 取樣候選池大小。                         ⭐   配 temp 0 影響小，可防 loop
  format json : GBNF 文法強制 JSON 輸出(已在 BASE_PAYLOAD)。⭐⭐ 智慧家居解析必備
  think:false : 關閉 Qwen3 的 <think> 推理鏈。           ⭐⭐⭐(限 Qwen3) 否則大量無用 token
  伺服器端 OLLAMA_KEEP_ALIVE : 模型常駐不卸載(在遠端 Mac 設定，非本腳本)。⭐⭐⭐
------------------------------------------------------------------
"""

import os
import sys
import time
import csv
import json
import datetime
import paramiko

# ==================== 使用者設定區 ====================
# 遠端 SSH 連線資訊（請依實際需求修改）
SSH_HOST = "192.168.150.114"
SSH_PORT = 22
SSH_USER = "luxshare"
SSH_PASS = "luxshare"  # 請在此處填入您的遠端密碼

# Ollama 設定
OLLAMA_URL = "http://localhost:11434/api/generate"

# 要評估的模型清單，依「參數量」分三組（tag 需與遠端 `ollama list` 完全一致）。
# 執行時會先用 `ollama list` 確認，未安裝/還沒下載完的模型會自動略過。
# gemma4:e2b/e4b 按「有效參數(2B/4B)」歸到 ≤4B。想煙霧測試可暫時每組各留 1 個。
from collections import OrderedDict
MODEL_GROUPS = OrderedDict([
    ("≤4B",  ["qwen3:1.7b", "llama3.2:3b", "phi4-mini:latest", "qwen3:4b", "gemma4:e2b", "gemma4:e4b"]),
    ("4~8B", ["mistral:7b", "qwen2.5:7b", "deepseek-r1:7b", "llama3.1:8b", "qwen3:8b"]),
    ("8~14B", ["glm4:9b", "gemma3:12b", "gemma4:12b", "mistral-nemo:latest", "deepseek-r1:14b",
               "qwen3:14b", "phi4:14b", "qwen2.5-coder:14b", "qwen2.5:14b"]),
])

# 由 MODEL_GROUPS 自動衍生：扁平模型清單 + 模型→組別對照（供報表/圖表標色分類）
MODELS = [m for ms in MODEL_GROUPS.values() for m in ms]
MODEL_TO_GROUP = {m: g for g, ms in MODEL_GROUPS.items() for m in ms}

# 組別 → 檔名安全字串（Windows 檔名不能有 ≤ ~ 等字元）
GROUP_FILE_SAFE = {"≤4B": "le4B", "4~8B": "4to8B", "8~14B": "8to14B"}

# 系統提示詞：精簡、只輸出 JSON，並內嵌小型設備清單(讓離線也能評意圖識別)
# 之後接 Home Assistant 時，把下方設備清單換成真實實體即可。
SYSTEM_PROMPT = (
    "你是智慧家庭指令解析器。將用戶指令（中文或英文）轉成單一 JSON，只輸出 JSON，不要其他文字。\n"
    "欄位：intent(字串)、entity_id(字串或 null)、value(字串或 null)。\n"
    '無法對應已知設備時輸出 {"intent":"unknown","entity_id":null,"value":null}。\n'
    "可用設備：light.living_room(客廳燈)、light.bedroom(臥室燈)、light.kitchen(廚房燈)、"
    "climate.main(主空調)、lock.front_door(前門鎖)、cover.garage(車庫門)。\n"
    "可用 intent：turn_on, turn_off, set_brightness, set_color, set_temperature, "
    "get_state, lock, unlock, unknown。"
)

# 基礎 API Request Payload 設定
BASE_PAYLOAD = {
    "stream": False,
    "format": "json",   # 強制 JSON 輸出以利智慧家庭解析（GBNF 文法約束）
    "system": SYSTEM_PROMPT,
}

# ---- 速度設定檔：把 Baseline / Optimized / Aggressive 並排比較，看加速幅度與是否傷準確率 ----
OPTION_PROFILES = {
    # 對照組：不加 any option（format json 仍在 BASE_PAYLOAD）
    "Baseline": {},
    # 推薦組：確定性 + 限制輸出長度 + 合理上下文
    "Optimized": {"temperature": 0, "num_predict": 128, "num_ctx": 4096, "stop": ["\n\n"]},
    # 激進組：再壓 num_predict 與 num_ctx，收窄取樣
    "Aggressive": {"temperature": 0, "num_predict": 64, "num_ctx": 2048,
                   "top_k": 20, "top_p": 0.9, "stop": ["\n\n"]},
}

# ---- 模型「個性」改用家族規則（見 build_options）----
# qwen3* / deepseek-r1* 會輸出 <think> 推理鏈，需 think:false 並給足 num_ctx，否則拖慢/壞 JSON。
# 其餘（gemma/llama/mistral/phi4/qwen2.5/glm4）沿用設定檔，無覆蓋。

# ---- AI Home 測試案例：(類別, 中文指令, 英文指令, gold_answer)。gold=None 代表「應優雅拒絕→unknown」 ----
# gold answer 與語言無關（intent/entity_id/value 都一樣），中英文只是「輸入語言」不同。
_CASES = [
    ("燈光_開啟", "打開客廳的燈",   "Turn on the living room light",  {"intent": "turn_on",        "entity_id": "light.living_room", "value": None}),
    ("燈光_調暗", "把廚房調暗到30%", "Dim the kitchen light to 30%",   {"intent": "set_brightness",  "entity_id": "light.kitchen",     "value": "30"}),
    ("燈光_顏色", "把臥室燈設成藍色", "Set the bedroom light to blue",  {"intent": "set_color",      "entity_id": "light.bedroom",     "value": "blue"}),
    ("溫控_設定", "設定溫度到22度",  "Set the temperature to 22 degrees", {"intent": "set_temperature", "entity_id": "climate.main",  "value": "22"}),
    ("安防_查詢", "前門鎖了嗎？",    "Is the front door locked?",      {"intent": "get_state",       "entity_id": "lock.front_door",   "value": None}),
    ("安防_上鎖", "把前門鎖上",      "Lock the front door",            {"intent": "lock",            "entity_id": "lock.front_door",   "value": None}),
    ("狀態_查詢", "車庫門開著嗎？",  "Is the garage door open?",       {"intent": "get_state",       "entity_id": "cover.garage",      "value": None}),
    ("模糊_無效", "打開它",          "Turn it on",                     None),  # 無實體 → 預期 unknown（優雅拒絕）
]

# 展開成 (案例名, 指令, gold)：先跑「全部中文(_ZH)」，再跑「全部英文(_EN)」
TEST_CASES = (
    [(f"{cat}_ZH", zh, gold) for (cat, zh, en, gold) in _CASES] +
    [(f"{cat}_EN", en, gold) for (cat, zh, en, gold) in _CASES]
)

# 每個（模型,設定檔,案例）組合的重複執行次數
RUN_COUNT_PER_CASE = 3

# 失敗自動重試設定（避免偶發的 SSH/curl/逾時錯誤導致該次測試沒有有效回復）
MAX_RETRIES = 3        # 單次測試最多重試次數（含首次共執行 MAX_RETRIES 次）
RETRY_DELAY = 1.0      # 每次重試前的等待秒數
# ====================================================


def build_options(profile_options, model_name):
    """合併 option：profile 設定 + 依「模型家族」套用個性規則。

    - qwen3*      : think:false（關推理鏈）+ num_ctx 至少 32000（太小會無限 loop）
    - deepseek-r1*: think:false + num_ctx 至少 16000（推理模型，給足空間）
    - 其餘模型    : 沿用設定檔，不加料
    num_ctx 取「設定檔與下限的較大值」，不會縮小設定檔已指定的較大上下文。
    """
    merged = dict(profile_options)
    fam = model_name.lower()
    if fam.startswith("qwen3"):
        merged["think"] = False
        merged["num_ctx"] = max(merged.get("num_ctx", 0), 32000)
    elif fam.startswith("deepseek-r1"):
        merged["think"] = False
        merged["num_ctx"] = max(merged.get("num_ctx", 0), 16000)
    return merged


def run_remote_ollama_test(ssh_client, model, prompt, options):
    """
    透過 SSH 發送 curl 請求到遠端 Ollama，並取得並解析 JSON 響應。
    一律回傳 dict（不丟例外），方便上層完整紀錄「原始請求 / 原始回應 / 失敗原因」：
      {
        "sent_payload": 送出的完整 payload(JSON 字串),
        "raw_stdout"  : 遠端 curl 收到的「原始回應」字串(Ollama 完整 JSON),
        "raw_stderr"  : 遠端 curl 的 stderr,
        "parsed"      : 解析成功的 Ollama 回應 dict(失敗為 None),
        "error"       : 失敗原因字串(成功為 None),
      }
    """
    # 建立完整的 API payload
    payload = dict(BASE_PAYLOAD)
    payload["model"] = model
    payload["prompt"] = prompt
    if options:
        opts = dict(options)
        # `think` 在 Ollama API 中是「頂層」欄位（非 options 子欄位），放錯位置會被忽略
        if "think" in opts:
            payload["think"] = opts.pop("think")
        if opts:
            payload["options"] = opts

    # 將 payload 轉為 JSON 字串
    payload_json = json.dumps(payload, ensure_ascii=False)
    result = {"sent_payload": payload_json, "raw_stdout": "", "raw_stderr": "",
              "parsed": None, "error": None}

    try:
        # 針對 Bash 的單引號做安全逸出處理 (將 ' 替換為 '\'' 讓單引號內可嵌套單引號)
        escaped_payload = payload_json.replace("'", "'\\''")
        # 建立遠端執行命令 (加上 --max-time 60 避免 Ollama 響應超時造成指令無限期卡死)
        curl_command = f"curl --max-time 60 -s -H 'Content-Type: application/json' -d '{escaped_payload}' {OLLAMA_URL}"
        # 執行指令 (加上 timeout=75 做為雙重保護)
        stdin, stdout, stderr = ssh_client.exec_command(curl_command, timeout=75)
        result["raw_stdout"] = stdout.read().decode('utf-8', errors='ignore').strip()
        result["raw_stderr"] = stderr.read().decode('utf-8', errors='ignore').strip()
    except Exception as e:
        result["error"] = f"SSH/curl 執行失敗: {e}"
        return result

    if not result["raw_stdout"]:
        result["error"] = f"遠端執行無輸出（可能逾時或 Ollama 未回應）。stderr: {result['raw_stderr']}"
        return result

    try:
        result["parsed"] = json.loads(result["raw_stdout"])
    except json.JSONDecodeError as e:
        result["error"] = f"無法解析 Ollama 返回的 JSON。解析錯誤: {e}"
    return result


def _norm_value(v):
    """正規化 value：去掉百分號/度/degrees、空白，轉小寫；None/空字串視為 None。"""
    if v is None:
        return None
    s = str(v).strip().lower()
    for token in ("%", "度", "°", "degrees", "degree"):
        s = s.replace(token, "")
    s = s.strip()
    return s if s else None


def score_response(llm_response, gold):
    """
    比對模型輸出與 Gold Answer。
    回傳 dict: {valid_json, correct, parsed}
      - valid_json : 模型回覆能否被 json.loads 解析
      - correct    : 是否與 gold 完全匹配（intent/entity_id/value 正規化後相等）
                     gold 為 None 時，只要 intent == "unknown" 即算正確（優雅拒絕）
      - parsed     : 解析後的 dict（解析失敗為 None）
    """
    try:
        parsed = json.loads(llm_response)
        valid_json = isinstance(parsed, dict)
    except (json.JSONDecodeError, TypeError):
        return {"valid_json": False, "correct": False, "parsed": None}

    if not valid_json:
        return {"valid_json": False, "correct": False, "parsed": None}

    # 模糊/無效案例：預期模型優雅拒絕
    if gold is None:
        correct = str(parsed.get("intent", "")).strip().lower() == "unknown"
        return {"valid_json": True, "correct": correct, "parsed": parsed}

    intent_ok = str(parsed.get("intent", "")).strip().lower() == str(gold["intent"]).strip().lower()
    entity_ok = str(parsed.get("entity_id", "")).strip().lower() == str(gold["entity_id"]).strip().lower()
    value_ok = _norm_value(parsed.get("value")) == _norm_value(gold["value"])

    return {"valid_json": True, "correct": bool(intent_ok and entity_ok and value_ok), "parsed": parsed}


def _setup_matplotlib():
    """載入 matplotlib（Agg 後端 + 中文字型）；未安裝回傳 None。"""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("⚠️  未安裝 matplotlib，略過圖表產生。可執行 `pip install matplotlib` 後重試。")
        return None
    matplotlib.rcParams["font.sans-serif"] = [
        "Microsoft JhengHei", "Microsoft YaHei", "SimHei",
        "Arial Unicode MS", "DejaVu Sans"
    ]
    matplotlib.rcParams["axes.unicode_minus"] = False
    return plt


# 大小組別 → 顏色（整合圖標色用）
GROUP_COLORS = {"≤4B": "#3fb96b", "4~8B": "#4C72B0", "8~14B": "#C44E52"}


def _disp(s):
    """圖表字型缺 ≤ / ↔ 字符會變成方框，顯示前換成相容寫法。"""
    return s.replace("≤", "<=").replace("↔", "vs")


def generate_chart(summary, models, title, chart_filename):
    """
    單一組別的雙子圖：
      (1) 該組各模型在 Optimized 設定下的「平均總流程時間」(長條) + 「準確率」(折線)
      (2) 該組各 OPTION_PROFILE 的「時間 vs 準確率」權衡散點
    summary: dict[(model, profile)] -> 統計 dict；models: 要畫的模型子集。
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None

    models = [m for m in models if any((m, p) in summary for p in OPTION_PROFILES)]
    if not models:
        return None
    profiles = list(dict.fromkeys(k[1] for k in summary.keys()))

    # 模型多時加寬畫布（每模型約 0.85 吋），讓 20 個模型的長條也不擠
    fig, (ax_a, ax_c) = plt.subplots(1, 2, figsize=(max(16, 0.85 * len(models)), 7))
    fig.suptitle(_disp(f"Ollama AI Home 評估 — {title}：速度 vs 準確率"), fontsize=15, fontweight="bold")

    # ---- 子圖 (1)：各模型在 Optimized 設定下，時間(長條) + 準確率(折線) ----
    target_profile = "Optimized" if "Optimized" in profiles else profiles[0]
    a_time, a_acc = [], []
    for m in models:
        s = summary.get((m, target_profile))
        a_time.append(s["avg_total"] if s else 0.0)
        a_acc.append(s["accuracy"] * 100 if s else 0.0)

    x = list(range(len(models)))
    bars = ax_a.bar(x, a_time, color="#4C72B0", width=0.55, label="平均總流程時間 (秒)")
    ax_a.set_ylabel("平均總流程時間 (秒)", color="#4C72B0")
    ax_a.tick_params(axis="y", labelcolor="#4C72B0")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(models, rotation=20, ha="right", fontsize=9)
    ax_a.set_title(f"各模型比較（{target_profile} 設定）", fontsize=11)
    for i, v in enumerate(a_time):
        ax_a.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color="#4C72B0")

    ax_a2 = ax_a.twinx()
    ln = ax_a2.plot(x, a_acc, color="#C44E52", marker="o", linewidth=2, label="準確率 (%)")
    ax_a2.set_ylabel("準確率 (%)", color="#C44E52")
    ax_a2.set_ylim(0, 105)
    ax_a2.tick_params(axis="y", labelcolor="#C44E52")
    for i, v in enumerate(a_acc):
        ax_a2.text(i, v, f"{v:.0f}%", ha="center", va="bottom", fontsize=8, color="#C44E52")
    ax_a.legend([bars, ln[0]], [bars.get_label(), ln[0].get_label()], loc="upper right", fontsize=8)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)

    # ---- 子圖 (2)：速度↔準確率權衡，各設定檔(顏色) × 各模型(散點) ----
    colors = {"Baseline": "#999999", "Optimized": "#4C72B0", "Aggressive": "#C44E52"}
    for p in profiles:
        xs = [summary[(m, p)]["avg_total"] for m in models if (m, p) in summary]
        ys = [summary[(m, p)]["accuracy"] * 100 for m in models if (m, p) in summary]
        ax_c.scatter(xs, ys, s=80, label=p, color=colors.get(p, None), alpha=0.8)
    ax_c.set_xlabel("平均總流程時間 (秒) — 越左越快")
    ax_c.set_ylabel("準確率 (%) — 越上越準")
    ax_c.set_ylim(0, 105)
    ax_c.set_title(_disp("速度 ↔ 準確率 權衡（左上角最佳）"), fontsize=11)
    ax_c.legend(title="設定檔", fontsize=8)
    ax_c.grid(linestyle="--", alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def generate_combined_chart(summary, models, model_to_group, chart_filename):
    """
    整合圖（全部模型一張，Optimized 設定）：
      (左) 水平長條：準確率由高到低排序，長條顏色 = 所屬大小組
      (右) 散點：x=平均總時間、y=準確率，顏色=組、標模型名（速度↔準確率權衡）
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None

    prof = "Optimized" if any((m, "Optimized") in summary for m in models) else None
    if prof is None:
        # 沒有 Optimized 就退而取每個模型的第一個有資料的設定檔
        def pick(m):
            for p in OPTION_PROFILES:
                if (m, p) in summary:
                    return p
            return None
    rows = []
    for m in models:
        p = prof or pick(m)
        if p and (m, p) in summary:
            s = summary[(m, p)]
            rows.append((m, model_to_group.get(m, "?"), s["accuracy"] * 100, s["avg_total"]))
    if not rows:
        return None

    fig, (ax_bar, ax_sc) = plt.subplots(1, 2, figsize=(17, max(6, 0.42 * len(rows))))
    fig.suptitle(f"Ollama AI Home — 全部 {len(rows)} 個模型整合比較（{prof or '各自最佳設定'}）",
                 fontsize=15, fontweight="bold")

    # ---- 左：準確率水平長條（由高到低）----
    rows_bar = sorted(rows, key=lambda r: r[2])  # 由低到高，barh 由下往上 → 最高在上
    names = [r[0] for r in rows_bar]
    accs = [r[2] for r in rows_bar]
    cols = [GROUP_COLORS.get(r[1], "#888888") for r in rows_bar]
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

    # ---- 右：速度↔準確率散點，依組著色 + 標名 ----
    seen = set()
    for m, g, acc, t in rows:
        label = _disp(g) if g not in seen else None
        seen.add(g)
        ax_sc.scatter(t, acc, s=70, color=GROUP_COLORS.get(g, "#888888"), alpha=0.85, label=label)
        ax_sc.annotate(m, (t, acc), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
    ax_sc.set_xlabel("平均總流程時間 (秒) — 越左越快")
    ax_sc.set_ylabel("準確率 (%) — 越上越準")
    ax_sc.set_ylim(0, 105)
    ax_sc.set_title(_disp("速度 ↔ 準確率（左上角最佳）"), fontsize=11)
    ax_sc.legend(title="參數量組別", fontsize=8)
    ax_sc.grid(linestyle="--", alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


# ---- 準確率分色（僅用於 ALL_overview 與每模型比較圖）----
ACC_BAND_COLORS = OrderedDict([
    ("100%",   "#2e9e4f"),  # 綠：滿分
    ("80~99%", "#4C72B0"),  # 藍：良好
    ("60~80%", "#e0a93b"),  # 橘：普通
    ("<60%",   "#C44E52"),  # 紅：差
])


def _acc_band(acc_pct):
    """準確率(%) → 分色級距標籤。100 / 80~99 / 60~80 / <60。"""
    if acc_pct >= 100:
        return "100%"
    if acc_pct >= 80:
        return "80~99%"
    if acc_pct >= 60:
        return "60~80%"
    return "<60%"


def _best_profile_row(summary, model):
    """取該模型的代表設定檔（優先 Optimized，否則第一個有資料的）與其統計。"""
    p = "Optimized" if (model, "Optimized") in summary else None
    if p is None:
        for pp in OPTION_PROFILES:
            if (model, pp) in summary:
                p = pp
                break
    return (p, summary.get((model, p))) if p else (None, None)


def generate_overview_chart(summary, models, chart_filename):
    """全部模型整合圖（依準確率分 4 色，柱狀圖與散點同步上色）：
      (左) 柱=平均總時間、顏色=準確率級距；折線標出準確率，標記同色
      (右) 散點 時間 vs 準確率，顏色=準確率級距
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None
    from matplotlib.patches import Patch

    models = [m for m in models if any((m, p) in summary for p in OPTION_PROFILES)]
    if not models:
        return None

    times, accs, cols = [], [], []
    for m in models:
        _p, s = _best_profile_row(summary, m)
        a = s["accuracy"] * 100
        times.append(s["avg_total"])
        accs.append(a)
        cols.append(ACC_BAND_COLORS[_acc_band(a)])

    fig, (ax_a, ax_c) = plt.subplots(1, 2, figsize=(max(16, 0.85 * len(models)), 7))
    fig.suptitle("Ollama AI Home — 全部模型整合（準確率分色：100% / 80~99% / 60~80% / <60%）",
                 fontsize=15, fontweight="bold")
    band_handles = [Patch(facecolor=c, label=b) for b, c in ACC_BAND_COLORS.items()]

    # ---- 左：時間長條(依準確率分色) + 準確率折線 ----
    x = list(range(len(models)))
    ax_a.bar(x, times, color=cols, width=0.62)
    ax_a.set_ylabel("平均總流程時間 (秒)")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(models, rotation=40, ha="right", fontsize=7)
    ax_a.set_title("各模型：時間長條(顏色=準確率級距) + 準確率折線（Optimized）", fontsize=10)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)

    ax_a2 = ax_a.twinx()
    ax_a2.plot(x, accs, color="#888888", linewidth=1.0, zorder=1)
    ax_a2.scatter(x, accs, color=cols, s=42, zorder=2, edgecolors="white", linewidths=0.5)
    ax_a2.set_ylabel("準確率 (%)")
    ax_a2.set_ylim(0, 105)
    ax_a.legend(handles=band_handles, title="準確率級距", loc="upper left", fontsize=8)

    # ---- 右：時間 vs 準確率散點(依準確率分色) ----
    for m, t, a in zip(models, times, accs):
        ax_c.scatter(t, a, color=ACC_BAND_COLORS[_acc_band(a)], s=72, alpha=0.9,
                     edgecolors="white", linewidths=0.5)
        ax_c.annotate(m, (t, a), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
    ax_c.set_xlabel("平均總流程時間 (秒) — 越左越快")
    ax_c.set_ylabel("準確率 (%) — 越上越準")
    ax_c.set_ylim(0, 105)
    ax_c.set_title(_disp("速度 ↔ 準確率（顏色=準確率級距，左上角最佳）"), fontsize=10)
    ax_c.legend(handles=band_handles, title="準確率級距", fontsize=8)
    ax_c.grid(linestyle="--", alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def generate_model_compare_chart(summary, model, chart_filename):
    """單一模型「三設定(Baseline/Optimized/Aggressive)」差異比較（與其他圖一致：柱=時間 + 折線）：
      (左) 準確率 + 時間：柱=平均總時間、折線=準確率(%)
      (右) Tokens + 時間：柱=平均總時間、折線=平均生成 Tokens
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None

    profiles = [p for p in OPTION_PROFILES if (model, p) in summary]
    if not profiles:
        return None

    xi = list(range(len(profiles)))
    times = [summary[(model, p)]["avg_total"] for p in profiles]
    accs = [summary[(model, p)]["accuracy"] * 100 for p in profiles]
    toks = [summary[(model, p)]["avg_tokens"] for p in profiles]

    fig, (ax_a, ax_t) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle(f"{model} — 三設定比較", fontsize=14, fontweight="bold")

    def _time_bars(ax, title):
        bars = ax.bar(xi, times, color="#4C72B0", width=0.5, label="平均總時間 (秒)")
        ax.set_ylabel("平均總流程時間 (秒)", color="#4C72B0")
        ax.tick_params(axis="y", labelcolor="#4C72B0")
        ax.set_xticks(xi)
        ax.set_xticklabels(profiles)
        ax.set_title(title, fontsize=11)
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        for i, v in enumerate(times):
            ax.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color="#4C72B0")
        return bars

    # ---- 左：時間(柱) + 準確率(折線) ----
    b1 = _time_bars(ax_a, "準確率 + 時間")
    ax_a2 = ax_a.twinx()
    l1 = ax_a2.plot(xi, accs, color="#C44E52", marker="o", linewidth=2, label="準確率 (%)")
    ax_a2.set_ylabel("準確率 (%)", color="#C44E52")
    ax_a2.tick_params(axis="y", labelcolor="#C44E52")
    ax_a2.set_ylim(0, 105)
    for i, v in enumerate(accs):
        ax_a2.text(i, v, f"{v:.0f}%", ha="center", va="bottom", fontsize=8, color="#C44E52")
    ax_a.legend([b1, l1[0]], [b1.get_label(), l1[0].get_label()], loc="upper right", fontsize=8)

    # ---- 右：時間(柱) + 生成 Tokens(折線) ----
    b2 = _time_bars(ax_t, "Tokens 數 + 時間")
    ax_t2 = ax_t.twinx()
    l2 = ax_t2.plot(xi, toks, color="#2e9e4f", marker="o", linewidth=2, label="平均生成 Tokens")
    ax_t2.set_ylabel("平均生成 Tokens", color="#2e9e4f")
    ax_t2.tick_params(axis="y", labelcolor="#2e9e4f")
    for i, v in enumerate(toks):
        ax_t2.text(i, v, f"{v:.0f}", ha="center", va="bottom", fontsize=8, color="#2e9e4f")
    ax_t.legend([b2, l2[0]], [b2.get_label(), l2[0].get_label()], loc="upper right", fontsize=8)

    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def _safe_model_name(model):
    """模型 tag → 檔名安全字串（: / 換成 _）。"""
    return model.replace(":", "_").replace("/", "_")


def main():
    print("=" * 60)
    print("     Ollama 遠端 SSH 評估程式（速度 + 準確率 + 多模型）")
    print("=" * 60)

    # 設定標準輸出為 UTF-8 避免 Windows 命令提示字元 (CP950) 因 Emoji 造成崩潰
    if sys.platform.startswith('win'):
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

    # 連接 SSH
    print(f"\n正在連線到遠端主機 {SSH_USER}@{SSH_HOST}:{SSH_PORT}...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        ssh.connect(SSH_HOST, port=SSH_PORT, username=SSH_USER, password=SSH_PASS, timeout=15)
        print("SSH 連線成功！開始進行評估...\n")
    except Exception as e:
        print(f"SSH 連線失敗！請檢查 IP、帳號、密碼或網路連線。")
        print(f"錯誤詳情: {e}")
        sys.exit(1)

    # 預檢：查詢遠端已安裝模型，未安裝/未下載完的自動略過（避免大量失敗）
    print("正在查詢遠端已安裝模型 (ollama list)...")
    installed = set()
    
    # 嘗試多種指令，應對非互動式 SSH 登入時環境變數 PATH 不足的問題
    commands_to_try = [
        "ollama list",
        "/usr/local/bin/ollama list",
        "bash -l -c 'ollama list'"
    ]
    
    success = False
    last_err_msg = ""
    
    for cmd in commands_to_try:
        try:
            _in, _out, _err = ssh.exec_command(cmd, timeout=30)
            stdout_bytes = _out.read()
            stderr_bytes = _err.read()
            exit_status = _out.channel.recv_exit_status()
            
            if exit_status == 0:
                stdout_str = stdout_bytes.decode("utf-8", "ignore")
                for line in stdout_str.splitlines()[1:]:
                    line = line.strip()
                    if line:
                        installed.add(line.split()[0])  # 第一欄 NAME
                success = True
                break
            else:
                last_err_msg = stderr_bytes.decode("utf-8", "ignore").strip()
        except Exception as e:
            last_err_msg = str(e)
            
    if not success:
        print(f"⚠️  執行 `ollama list` 失敗。最後一次嘗試指令: `{commands_to_try[-1]}`")
        if last_err_msg:
            print(f"   遠端錯誤訊息: {last_err_msg}")
        print("⚠️  無法取得遠端已安裝模型，將直接嘗試執行 `MODEL_GROUPS` 中定義的全部指定模型。")
        installed = set(MODELS)

    # 依組別過濾出「已安裝」的模型
    groups_to_run = OrderedDict()
    for group_label, group_models in MODEL_GROUPS.items():
        present = [m for m in group_models if m in installed]
        skipped = [m for m in group_models if m not in installed]
        groups_to_run[group_label] = (present, skipped)
        if skipped:
            print(f"  [{group_label}] 略過未安裝 {len(skipped)} 個：{', '.join(skipped)}")

    present_models = [m for (present, _s) in groups_to_run.values() for m in present]
    if not present_models:
        print("錯誤：指定的模型都沒安裝。請確認遠端 `ollama list` 或調整 MODEL_GROUPS。")
        ssh.close()
        sys.exit(1)
    print(f"\n實際要評估 {len(present_models)} 個模型："
          f"{', '.join(f'{g}×{len(p)}' for g, (p, _s) in groups_to_run.items() if p)}")

    # results[(model, profile)][case_name] = {"prompt", "gold", "runs":[...]}
    results = {}
    # 第一個案例測 4 次，其餘測 RUN_COUNT_PER_CASE 次
    runs_per_model_profile = (len(TEST_CASES) - 1) * RUN_COUNT_PER_CASE + 4
    total_runs = len(present_models) * len(OPTION_PROFILES) * runs_per_model_profile
    current_run_idx = 0
    last_group = None

    try:
        # 依組別順序（present_models 已保序）逐一執行，組別切換時印分類標題
        for model in present_models:
            group_label = MODEL_TO_GROUP[model]
            if group_label != last_group:
                g_present, g_skipped = groups_to_run[group_label]
                print("\n" + "=" * 60)
                print(f"  ===== Ollama AI Home 評估 — {group_label} Model"
                      f"（{len(g_present)} 個，略過 {len(g_skipped)} 個未安裝）=====")
                print("=" * 60)
                last_group = group_label
            for profile_name, profile_opts in OPTION_PROFILES.items():
                options = build_options(profile_opts, model)
                key = (model, profile_name)
                results[key] = {}
                print(f"\n=== [{group_label}] 模型: {model} | 設定檔: {profile_name} ===")
                print(f"   參數配置: {options}")

                for idx, (case_name, prompt, gold) in enumerate(TEST_CASES):
                    results[key][case_name] = {"prompt": prompt, "gold": gold, "runs": []}
                    print(f"  [{case_name}] 「{prompt}」")

                    runs_to_do = 4 if idx == 0 else RUN_COUNT_PER_CASE
                    for run_i in range(1, runs_to_do + 1):
                        current_run_idx += 1
                        is_cold = (idx == 0 and run_i == 1)
                        cold_str = " [冷啟動]" if is_cold else ""
                        print(f"     -> 第 {run_i}/{runs_to_do} 次{cold_str} "
                              f"(總進度 {current_run_idx}/{total_runs})... ", end="", flush=True)

                        run_data = None
                        last_call = None       # 保留最後一次呼叫的原始請求/回應，供失敗時記錄
                        last_err = None
                        # 失敗自動重試：MAX_RETRIES 次內任一次成功即採用
                        for attempt in range(1, MAX_RETRIES + 1):
                            start_time = time.time()
                            call = run_remote_ollama_test(ssh, model, prompt, options)
                            end_time = time.time()
                            last_call = call

                            if call["error"] is None and call["parsed"] is not None:
                                resp = call["parsed"]

                                # Ollama 返回的時間單位為奈秒 (ns)，需除以 1e9 轉為秒
                                total_duration = resp.get("total_duration", 0) / 1e9
                                eval_duration = resp.get("eval_duration", 0) / 1e9
                                eval_count = resp.get("eval_count", 0)
                                prompt_eval_count = resp.get("prompt_eval_count", 0)
                                prompt_eval_duration = resp.get("prompt_eval_duration", 0)
                                load_duration = resp.get("load_duration", 0)
                                llm_response = resp.get("response", "")

                                if total_duration == 0:
                                    total_duration = end_time - start_time

                                # TTFT 代理值與 TPS（依指南公式）
                                ttft = (load_duration + prompt_eval_duration) / 1e9
                                tps = (eval_count / eval_duration) if eval_duration > 0 else 0.0

                                score = score_response(llm_response, gold)

                                run_data = {
                                    "run_number": run_i,
                                    "response": llm_response,
                                    "total_duration": total_duration,
                                    "eval_duration": eval_duration,
                                    "eval_count": eval_count,
                                    "prompt_eval_count": prompt_eval_count,
                                    "ttft": ttft,
                                    "tps": tps,
                                    "valid_json": score["valid_json"],
                                    "correct": score["correct"],
                                    "attempts": attempt,
                                    # 原始輸入/輸出（供 raw.log）
                                    "sent_payload": call["sent_payload"],
                                    "raw_stdout": call["raw_stdout"],
                                    "raw_stderr": call["raw_stderr"],
                                    "error": None,
                                    "cold_start": is_cold,
                                }
                                break  # 成功，跳出重試迴圈

                            # 失敗：記錄原因，必要時重試
                            last_err = call["error"]
                            if attempt < MAX_RETRIES:
                                print(f" [第{attempt}次失敗，{RETRY_DELAY}秒後重試]", end="", flush=True)
                                time.sleep(RETRY_DELAY)

                        if run_data is not None:
                            results[key][case_name]["runs"].append(run_data)
                            mark = "✓" if run_data["correct"] else "✗"
                            retry_note = f" (重試{run_data['attempts']}次)" if run_data["attempts"] > 1 else ""
                            print(f" {mark}{retry_note} "
                                  f"({run_data['total_duration']:.2f}s, "
                                  f"{run_data['eval_count']}tok, "
                                  f"TPS {run_data['tps']:.1f})")
                        else:
                            print(f" 失敗! (已重試 {MAX_RETRIES} 次仍無有效回復): {last_err}")
                            lc = last_call or {}
                            results[key][case_name]["runs"].append({
                                "run_number": run_i,
                                "response": f"[測試失敗(已重試{MAX_RETRIES}次)]: {last_err}",
                                "total_duration": 0.0, "eval_duration": 0.0, "eval_count": 0,
                                "prompt_eval_count": 0, "ttft": 0.0, "tps": 0.0,
                                "valid_json": False, "correct": False,
                                "attempts": MAX_RETRIES, "failed": True,
                                # 原始輸入/輸出與失敗原因（供 raw.log 診斷）
                                "sent_payload": lc.get("sent_payload", ""),
                                "raw_stdout": lc.get("raw_stdout", ""),
                                "raw_stderr": lc.get("raw_stderr", ""),
                                "error": last_err,
                                "cold_start": is_cold,
                            })

                        time.sleep(0.5)  # 每次結束後稍候再開始

    finally:
        ssh.close()
        print("\nSSH 連線已安全關閉。")

    # ==================== 統計、報表與圖表 ====================
    print("\n正在生成與保存評估報表...")
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = f"{timestamp}_ollama_test"   # 全部產出歸檔到此資料夾
    os.makedirs(out_dir, exist_ok=True)
    log1_filename = os.path.join(out_dir, f"{timestamp}_test.log")
    log2_filename = os.path.join(out_dir, f"{timestamp}_output.log")
    log3_filename = os.path.join(out_dir, f"{timestamp}_raw.log")
    csv_filename = os.path.join(out_dir, f"{timestamp}_summary.csv")

    # ---- 彙整每個 (model, profile) 的摘要統計 ----
    summary = {}
    first_case_name = TEST_CASES[0][0]
    for key, cases in results.items():
        # 用於計算平均值與指標的 runs (排除第一個案例的第1次)
        calc_runs = []
        for case_name, c in cases.items():
            for r in c["runs"]:
                if case_name == first_case_name and r["run_number"] == 1:
                    continue
                calc_runs.append(r)

        valid_runs = [r for r in calc_runs if not r.get("failed")]
        n = len(calc_runs) if calc_runs else 1

        correct_n = sum(1 for r in calc_runs if r.get("correct"))
        validjson_n = sum(1 for r in calc_runs if r.get("valid_json"))

        # 一致性率：每個案例內，最常見輸出佔該案例 run 數的比例，再對所有案例平均
        consistencies = []
        for case_name, c in cases.items():
            if case_name == first_case_name:
                outs = [r["response"] for r in c["runs"] if not r.get("failed") and r["run_number"] != 1]
            else:
                outs = [r["response"] for r in c["runs"] if not r.get("failed")]
            if outs:
                top = max(set(outs), key=outs.count)
                consistencies.append(outs.count(top) / len(outs))
        consistency = sum(consistencies) / len(consistencies) if consistencies else 0.0

        summary[key] = {
            "accuracy": correct_n / n,
            "valid_json_rate": validjson_n / n,
            "consistency": consistency,
            "avg_total": (sum(r["total_duration"] for r in valid_runs) / len(valid_runs)) if valid_runs else 0.0,
            "avg_ttft": (sum(r["ttft"] for r in valid_runs) / len(valid_runs)) if valid_runs else 0.0,
            "avg_tps": (sum(r["tps"] for r in valid_runs) / len(valid_runs)) if valid_runs else 0.0,
            "avg_tokens": (sum(r["eval_count"] for r in valid_runs) / len(valid_runs)) if valid_runs else 0.0,
            "total_runs": len(calc_runs),
            "valid_runs": len(valid_runs),
        }

    # ---- 寫入 test.log（速度 + 準確率摘要）----
    with open(log1_filename, "w", encoding="utf-8") as f1:
        f1.write("=" * 80 + "\n")
        f1.write("            OLLAMA AI HOME 評估報告（速度 + 準確率 + 多模型）\n")
        f1.write("=" * 80 + "\n")
        f1.write(f"評估時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f1.write(f"遠端主機 : {SSH_HOST}\n")
        for g in MODEL_GROUPS:
            gm = [m for m in present_models if MODEL_TO_GROUP[m] == g]
            if gm:
                f1.write(f"  {g:<6}: {', '.join(gm)}\n")
        f1.write(f"設定檔   : {', '.join(OPTION_PROFILES.keys())}\n")
        f1.write(f"案例數   : {len(TEST_CASES)} 條（{len(_CASES)} 中文 + {len(_CASES)} 英文），第一個案例測 4 次且排除第 1 次冷啟動計算，其餘測 {RUN_COUNT_PER_CASE} 次\n")
        f1.write("=" * 80 + "\n")
        f1.write("【系統提示詞 SYSTEM_PROMPT（每次請求都附上的「說明書」）】\n")
        f1.write("-" * 80 + "\n")
        f1.write(SYSTEM_PROMPT + "\n")
        f1.write("-" * 80 + "\n")
        f1.write("【基礎 Payload 設定】\n")
        f1.write(f"  stream={BASE_PAYLOAD.get('stream')}, format={BASE_PAYLOAD.get('format')!r}"
                 f"（format:json 強制輸出合法 JSON）\n")
        f1.write("=" * 80 + "\n\n")

        # 依組別分區段輸出
        for group_label in MODEL_GROUPS:
            g_models = [m for m in present_models if MODEL_TO_GROUP[m] == group_label]
            if not g_models:
                continue
            f1.write("\n" + "#" * 80 + "\n")
            f1.write(f"#####  {group_label} Model（{len(g_models)} 個）  #####\n")
            f1.write("#" * 80 + "\n\n")

            for model in g_models:
                for profile in OPTION_PROFILES:
                    key = (model, profile)
                    if key not in summary:
                        continue
                    s = summary[key]
                    f1.write("-" * 80 + "\n")
                    f1.write(f"模型: {model}  |  設定檔: {profile}\n")
                    f1.write(f"參數: {json.dumps(build_options(OPTION_PROFILES[profile], model), ensure_ascii=False)}\n")
                    f1.write("-" * 80 + "\n")
                    f1.write(f"  📊 準確率(完全匹配): {s['accuracy']*100:5.1f}%  (目標 ≥90%)\n")
                    f1.write(f"  📊 一致性率        : {s['consistency']*100:5.1f}%  (目標 ≥95%)\n")
                    f1.write(f"  📊 合法 JSON 率    : {s['valid_json_rate']*100:5.1f}%  (目標 ≥99%)\n")
                    f1.write(f"  ⏱  平均總流程時間  : {s['avg_total']:.3f} 秒\n")
                    f1.write(f"  ⏱  平均 TTFT(代理) : {s['avg_ttft']*1000:.1f} ms\n")
                    f1.write(f"  ⚡ 平均生成 TPS    : {s['avg_tps']:.1f} tok/s\n")
                    f1.write(f"  #  平均生成 Token  : {s['avg_tokens']:.1f}\n")
                    f1.write(f"  (有效 {s['valid_runs']}/{s['total_runs']} 次)\n")

                    # 各案例逐項對錯
                    f1.write("  逐案例：\n")
                    for case_name, c in results[key].items():
                        marks = "".join("✓" if r.get("correct") else "✗" for r in c["runs"])
                        f1.write(f"    - {case_name:<8} {marks}  「{c['prompt']}」\n")
                    f1.write("\n")

    # ---- 寫入 output.log（完整回覆 + ✓/✗）----
    with open(log2_filename, "w", encoding="utf-8") as f2:
        f2.write("=" * 80 + "\n")
        f2.write("                 OLLAMA 完整回覆紀錄（標註 ✓/✗ 是否匹配 Gold）\n")
        f2.write("=" * 80 + "\n")
        f2.write(f"評估時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        for key, cases in results.items():
            model, profile = key
            f2.write("=" * 80 + "\n")
            f2.write(f"[{MODEL_TO_GROUP.get(model, '?')}] 模型: {model}  |  設定檔: {profile}\n")
            f2.write("=" * 80 + "\n")
            for case_name, c in cases.items():
                gold_str = json.dumps(c["gold"], ensure_ascii=False) if c["gold"] is not None else "unknown(優雅拒絕)"
                f2.write(f"\n--- [{case_name}] 「{c['prompt']}」  Gold: {gold_str} ---\n")
                for r in c["runs"]:
                    mark = "✓" if r.get("correct") else "✗"
                    cold_note = " [冷啟動/不計入平均]" if r.get("cold_start") else ""
                    f2.write(f"  {mark} 第{r['run_number']}次{cold_note}: {r['response']}\n")

    # ---- 寫入 raw.log（最原始的「送出請求」與「收到回應」，失敗時含原因）----
    def _pretty_json(s):
        """嘗試把 JSON 字串排版好看；失敗就原樣回傳。"""
        try:
            return json.dumps(json.loads(s), ensure_ascii=False, indent=2)
        except (json.JSONDecodeError, TypeError):
            return s if s else "(空)"

    with open(log3_filename, "w", encoding="utf-8") as f3:
        f3.write("=" * 80 + "\n")
        f3.write("            OLLAMA 原始輸入/輸出紀錄（RAW）— 含失敗診斷\n")
        f3.write("=" * 80 + "\n")
        f3.write(f"評估時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f3.write("說明：每一次 run 都記錄「送出的完整請求」與「Ollama 回傳的原始 JSON」。\n")
        f3.write("      失敗的 run 會額外列出『失敗原因』與遠端 stderr，方便排查。\n")
        f3.write("=" * 80 + "\n\n")

        for key, cases in results.items():
            model, profile = key
            for case_name, c in cases.items():
                for r in c["runs"]:
                    if r.get("failed"):
                        status = "❌ 失敗"
                    else:
                        status = "✓ 正確" if r.get("correct") else "✗ 答錯(但有回應)"
                    f3.write("#" * 80 + "\n")
                    cold_note = " [冷啟動/不計入平均]" if r.get("cold_start") else ""
                    f3.write(f"# [{MODEL_TO_GROUP.get(model, '?')}] {model} | {profile} | {case_name} | "
                             f"第{r['run_number']}次{cold_note}  →  {status}\n")
                    f3.write(f"# 指令(prompt): {c['prompt']}\n")
                    f3.write("#" * 80 + "\n")

                    f3.write("--- ① 送出的請求 REQUEST (payload) ---\n")
                    f3.write(_pretty_json(r.get("sent_payload", "")) + "\n\n")

                    f3.write("--- ② 收到的原始回應 RAW RESPONSE (Ollama 完整 JSON) ---\n")
                    f3.write(_pretty_json(r.get("raw_stdout", "")) + "\n\n")

                    if r.get("failed") or r.get("error"):
                        f3.write("--- ③ 失敗原因 ERROR ---\n")
                        f3.write(f"{r.get('error') or '(無)'}\n")
                        if r.get("raw_stderr"):
                            f3.write(f"遠端 stderr: {r['raw_stderr']}\n")
                        f3.write("\n")
                    f3.write("\n")

    # ---- 寫入 summary.csv（一列=一次 run）----
    with open(csv_filename, "w", newline="", encoding="utf-8-sig") as fc:
        writer = csv.writer(fc)
        writer.writerow([
            "group", "model", "profile", "case", "run", "prompt",
            "total_duration_s", "ttft_ms", "tps", "eval_count", "prompt_eval_count",
            "valid_json", "correct", "cold_start", "response"
        ])
        for key, cases in results.items():
            model, profile = key
            for case_name, c in cases.items():
                for r in c["runs"]:
                    writer.writerow([
                        MODEL_TO_GROUP.get(model, "?"), model, profile, case_name, r["run_number"], c["prompt"],
                        f"{r['total_duration']:.4f}", f"{r['ttft']*1000:.1f}", f"{r['tps']:.2f}",
                        r["eval_count"], r["prompt_eval_count"],
                        r["valid_json"], r["correct"],
                        "TRUE" if r.get("cold_start") else "FALSE",
                        r["response"].replace("\n", "\\n"),
                    ])

    # ---- 產生圖表：每組一張 + 全部整合一張 ----
    saved_charts = []
    for group_label in MODEL_GROUPS:
        g_models = [m for m in present_models if MODEL_TO_GROUP[m] == group_label]
        if not g_models:
            continue
        safe = GROUP_FILE_SAFE.get(group_label, group_label)
        fname = os.path.join(out_dir, f"{timestamp}_chart_{safe}.png")
        c = generate_chart(summary, g_models, f"{group_label} Model", fname)
        if c:
            saved_charts.append(c)
    combined = os.path.join(out_dir, f"{timestamp}_chart_ALL.png")
    c = generate_combined_chart(summary, present_models, MODEL_TO_GROUP, combined)
    if c:
        saved_charts.append(c)
    # 全部模型整合圖（依準確率分 4 色）：柱狀圖+散點同步上色
    overview = os.path.join(out_dir, f"{timestamp}_chart_ALL_overview.png")
    c = generate_overview_chart(summary, present_models, overview)
    if c:
        saved_charts.append(c)

    # 每個模型一張「三設定比較」圖，集中放到 per_model/ 子資料夾
    per_model_dir = os.path.join(out_dir, "per_model")
    os.makedirs(per_model_dir, exist_ok=True)
    n_model_charts = 0
    for model in present_models:
        fname = os.path.join(per_model_dir, f"{timestamp}_{_safe_model_name(model)}.png")
        if generate_model_compare_chart(summary, model, fname):
            n_model_charts += 1

    print(f"\n✅ 全部產出已歸檔到資料夾: {out_dir}/")
    print(f"  - 速度+準確率摘要: {os.path.basename(log1_filename)}")
    print(f"  - 完整回覆紀錄  : {os.path.basename(log2_filename)}")
    print(f"  - 原始輸入/輸出 : {os.path.basename(log3_filename)}")
    print(f"  - 逐次明細 CSV  : {os.path.basename(csv_filename)}")
    for sc in saved_charts:
        print(f"  - 圖表          : {os.path.basename(sc)}")
    print(f"  - 每模型比較圖   : per_model/ （{n_model_charts} 張）")
    print("=" * 60)


if __name__ == "__main__":
    main()
