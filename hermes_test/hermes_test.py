#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pi5 Hermes 端到端意圖辨識評估腳本（速度 + 準確率 + 多模型）
================================================================
與 `ollama_ssh_test.py` 的差異：
  - 原腳本：SSH 進 Mac → curl 打 Ollama `/api/generate`，量「純 Ollama」表現。
  - 本腳本：SSH 進 Pi5 → 用 Hermes CLI（`hermes -z chat -q ... -m ...`）→ Hermes 再轉打
            Mac 的 Ollama，量「Pi5 Hermes → Mac Ollama」的真實端到端鏈路。

鏈路：Windows(本機) → paramiko SSH → Pi5(Hermes CLI) → Mac(Ollama) → 回 JSON → 本地解析評分。

------------------------------------------------------------------
【設計重點（與使用者確認）】
1. 連線：SSH 進 Pi5，Hermes 自動化模式 `-z`（純文字、不互動）+ `chat -q`（單次提問）+ `-m`（指定模型）。
2. 回應形式：仍是 {intent, entity_id, value} JSON → 評分邏輯沿用原腳本。
3. 系統提示詞：寫進 Hermes 的 SOUL.md（每次發訊息即時讀取）；測試前備份、測試後還原。
4. Blank Slate：Hermes 無任何 Skills/Tools，僅基本檔案讀寫 → 連線後先蒐集並印出此狀態。
5. 速度數據：Hermes CLI 拿不到 Ollama 奈秒欄位 → 改以「Pi5 端端到端牆鐘時間」為主要速度指標；
            TTFT/TPS/token 數無法取得，標記 N/A（詳細可另用 `hermes dashboard` 看）。
6. 次數：每案例跑 4 次；算平均時排除第 1 次（冷啟動），但第 1 次仍完整保留並印出。
7. 評估矩陣縮為 MODELS × TEST_CASES（移除原本的 OPTION_PROFILES 維度，因 Hermes CLI
   無法逐請求帶 Ollama options）。
------------------------------------------------------------------
"""

import os
import re
import sys
import time
import csv
import json
import shlex
import datetime
import paramiko

# ==================== 使用者設定區 ====================
# ========== Hermes 跑在哪一台？ ==========
# "pi5" = 原本的 PC → Pi5(Hermes) → Mac(Ollama) 跨機鏈路
# "mac" = Hermes 與 Ollama 同在 MacBook Air（PC → Mac(Hermes+Ollama)），量「同機」性能
HERMES_TARGET = "mac"   # "pi5" 或 "mac"

# ---- Pi5 上的 Hermes 設定（保留，不刪除）----
PI5_HERMES = {
    "ssh_host": "192.168.150.61", "ssh_port": 22,
    "ssh_user": "Kin_pi", "ssh_pass": "62173050",   # ⚠ Pi5 登入密碼
    "soul_path": "/home/Kin_pi/.hermes/SOUL.md",
    "hermes_bin": "/home/Kin_pi/.local/bin/hermes",
    "hermes_home": "/home/Kin_pi/.hermes",
    "venv_py": "/home/Kin_pi/.hermes/hermes-agent/venv/bin/python",
    "epoch_ns": "date +%s%N",                        # Linux date 支援奈秒 %N
    "source_ip": "192.168.150.61",                   # server.log 篩「來自 Pi5」的請求
}

# ---- MacBook Air 上的 Hermes 設定（與 Ollama 同機）----
# ⚠ 以下路徑請以煙霧測試確認（macOS 家目錄為 /Users/<user>）；Hermes 須已安裝於 Mac 且
#    其 config base_url 指向本機 Ollama（http://localhost:11434/v1）。
MAC_HERMES = {
    "ssh_host": "192.168.150.114", "ssh_port": 22,
    "ssh_user": "luxshare", "ssh_pass": "luxshare",
    "soul_path": "/Users/luxshare/.hermes/SOUL.md",
    "hermes_bin": "/Users/luxshare/.local/bin/hermes",   # ⚠ 確認 Mac 上 hermes 實際路徑
    "hermes_home": "/Users/luxshare/.hermes",
    "venv_py": "/Users/luxshare/.hermes/hermes-agent/venv/bin/python",
    "epoch_ns": "python3 -c 'import time;print(int(time.time()*1e9))'",  # macOS date 無 %N，改用 python3
    "source_ip": "127.0.0.1",                            # 本機呼叫 → server.log 來源為 loopback
}

# ---- 依 HERMES_TARGET 選出本次實際使用的設定 ----
_HCFG = MAC_HERMES if HERMES_TARGET == "mac" else PI5_HERMES
SSH_HOST = _HCFG["ssh_host"]
SSH_PORT = _HCFG["ssh_port"]
SSH_USER = _HCFG["ssh_user"]
SSH_PASS = _HCFG["ssh_pass"]
SOUL_PATH = _HCFG["soul_path"]
HERMES_BIN = _HCFG["hermes_bin"]
HERMES_HOME = _HCFG["hermes_home"]
HERMES_CONFIG = f"{HERMES_HOME}/config.yaml"
HERMES_LOGS_DIR = f"{HERMES_HOME}/logs"
HERMES_VENV_PY = _HCFG["venv_py"]
HERMES_EPOCH_NS = _HCFG["epoch_ns"]   # 取奈秒時戳的指令（依平台不同）

# 測試過程是否「開啟 Hermes 全部 Log（DEBUG）並把 Hermes 自身的 log 一併存到本機」供 debug。
# 開啟後：暫時把 config.yaml 的 logging.level 改為 DEBUG（測試後還原），
#         並擷取 agent.log / errors.log 在「測試視窗」內新增的內容存成本機檔。
CAPTURE_HERMES_LOGS = True
HERMES_LOG_LEVEL = "DEBUG"          # 想更安靜可改 "INFO"
HERMES_LOG_MAX_MB = 200            # 暫時放大單檔上限，避免長時間 DEBUG 觸發輪替丟失行
# 要擷取的 Hermes 內建 log 名稱（檔案位於 HERMES_LOGS_DIR）
HERMES_LOG_FILES = ["agent.log", "errors.log"]

# ---- Pi5 每呼叫 token / turns（用 `hermes sessions export` 取得每個 session 的 token 統計）----
CAPTURE_SESSION_TOKENS = True

# ---- Mac Ollama 端擷取（唯讀；把 LLM 時間拆成 prefill/decode、確認 GPU 駐留與調校）----
# 帳密沿用舊腳本 ollama_ssh_test.py。Mac 為唯讀擷取，不做任何還原。
CAPTURE_MAC_OLLAMA = True
MAC_HOST = "192.168.150.114"
MAC_PORT = 22
MAC_USER = "luxshare"
MAC_PASS = "luxshare"
MAC_OLLAMA_LOG = "~/.ollama/logs/server.log"   # macOS Ollama app 的伺服器 log
MAC_OLLAMA_BIN = "zsh -lc"                       # 透過登入 shell 找到 ollama（非互動 SSH 無 PATH）
PI5_IP = _HCFG["source_ip"]                      # server.log 篩「來自 Hermes 主機」的請求（Pi5=其IP / Mac=loopback）

# ---- 測試期間「強制 JSON 輸出」（暫時切到 custom_provider 並加 extra_body，測試後還原）----
# 經實測：唯有切到 custom_providers 內的具名 provider，Hermes 才會把 extra_body(response_format)
# 傳給 Ollama，強制輸出合法 JSON（去掉 markdown 圍欄/雜訊）。⚠ 只在測試視窗暫時生效並還原，
# 不可長期開啟，否則所有 Hermes 互動都會被強制輸出 JSON。
# 註：response_format 只保證「合法 JSON」，無法保證符合我們的 intent schema（工具模型仍可能回 tool-call JSON）。
FORCE_JSON_OUTPUT = True
FORCE_JSON_PROVIDER = "MacBookAir"               # custom_providers 內要切過去的具名 provider
FORCE_JSON_EXTRA_BODY = {"temperature": 0, "response_format": {"type": "json_object"}}
# 每個受測 model 在該 provider 下宣告的 context_length：小於 64K 的填 64000 過閘門，大模型可填真實值。
# ⚠ 原生上下文 <64K 的模型（qwen3/qwen2.5/phi4）須用自建 `-64k` 變體（num_ctx 65536），
#    光在此宣告 64000 無效；變體會在測試前由 ensure_mac_model_variants() 自動於 Mac 建立。
FORCE_JSON_DEFAULT_CTX = 64000
FORCE_JSON_MODEL_CTX = {
    # ≥64K 原生模型：填真實值讓它發揮全力
    "gemma4:e2b": 131072,
    "gemma4:e4b": 131072,
    "glm4:9b": 131072,
    "gemma3:12b": 131072,
    "mistral-nemo:latest": 131072,
    "deepseek-r1:14b": 131072,
    # 自建 -64k 變體：宣告 64000 過閘門
    "qwen3:4b-64k": 64000,
    "qwen2.5:7b-64k": 64000,
    "qwen3:8b-64k": 64000,
    "qwen3:14b-64k": 64000,
    "phi4:14b-64k": 64000,
    "qwen2.5-coder:14b-64k": 64000,
    "qwen2.5:14b-64k": 64000,
}

# 要評估的模型清單（Hermes 透過 -m 指定，tag 需與 Mac `ollama list` 一致），依「參數量」分三組。
# 內容＝在 ollama_ssh_test.py 評估中準確率 >80% 的 13 個模型；原生上下文 <64K 者改用 `-64k`
# 變體（num_ctx 65536）跨過 Hermes 64K 閘門，變體由 ensure_mac_model_variants() 測試前自動建立。
# gemma4:e2b/e4b 按「有效參數(2B/4B)」歸到 ≤4B。想煙霧測試可暫時每組各留 1 個。
from collections import OrderedDict
# First test
'''
MODEL_GROUPS = OrderedDict([
    ("≤4B",  ["gemma4:e2b", "gemma4:e4b", "qwen3:4b-64k"]),
    ("4~8B", ["qwen2.5:7b-64k", "qwen3:8b-64k"]),
    ("8~14B", ["glm4:9b", "gemma3:12b", "mistral-nemo:latest", "deepseek-r1:14b",
               "qwen3:14b-64k", "phi4:14b-64k", "qwen2.5-coder:14b-64k", "qwen2.5:14b-64k"]),
])
'''
# Second Test：只留「第一次 Hermes 端到端準確率 ≥80%」的 8 個模型。
# 淘汰 gemma3:12b(0%) / phi4:14b-64k(0%) / mistral-nemo(41.7%) / qwen2.5-coder:14b-64k(62.5%) / qwen2.5:14b-64k(60.4%)。
# ⚠ 保留但品質有疑慮：glm4:9b（85.4% 但一致性 50%）、deepseek-r1:14b（87.5% 但 ~55s、一致性 54%）。
MODEL_GROUPS = OrderedDict([
    ("≤4B",  ["gemma4:e2b", "gemma4:e4b", "qwen3:4b-64k"]),
    ("4~8B", ["qwen2.5:7b-64k", "qwen3:8b-64k"]),
    ("8~14B", ["glm4:9b", "deepseek-r1:14b", "qwen3:14b-64k"]),
])
# 由 MODEL_GROUPS 自動衍生：扁平模型清單 + 模型→組別對照（供報表/圖表標色分類）
MODELS = [m for ms in MODEL_GROUPS.values() for m in ms]
MODEL_TO_GROUP = {m: g for g, ms in MODEL_GROUPS.items() for m in ms}

# 組別 → 檔名安全字串（Windows 檔名不能有 ≤ ~ 等字元）
GROUP_FILE_SAFE = {"≤4B": "le4B", "4~8B": "4to8B", "8~14B": "8to14B"}

# 大小組別 → 顏色（整合圖標色用）；準確率分色（overview / per_model 用）
GROUP_COLORS = {"≤4B": "#3fb96b", "4~8B": "#4C72B0", "8~14B": "#C44E52"}
ACC_BAND_COLORS = OrderedDict([
    ("100%",   "#2e9e4f"),  # 綠：滿分
    ("80~99%", "#4C72B0"),  # 藍：良好
    ("60~80%", "#e0a93b"),  # 橘：普通
    ("<60%",   "#C44E52"),  # 紅：差
])

# 系統提示詞：精簡、只輸出 JSON，並內嵌小型設備清單(讓離線也能評意圖識別)。
# 本腳本會把它「寫進 Hermes 的 SOUL.md」，而非放在 API payload。
SYSTEM_PROMPT = (
    "你是智慧家庭指令解析器。將用戶指令（中文或英文）轉成單一 JSON，只輸出 JSON，不要其他文字。\n"
    "欄位：intent(字串)、entity_id(字串或 null)、value(字串或 null)。\n"
    '無法對應已知設備時輸出 {"intent":"unknown","entity_id":null,"value":null}。\n'
    "可用設備：light.living_room(客廳燈)、light.bedroom(臥室燈)、light.kitchen(廚房燈)、"
    "climate.main(主空調)、lock.front_door(前門鎖)、cover.garage(車庫門)。\n"
    "可用 intent：turn_on, turn_off, set_brightness, set_color, set_temperature, "
    "get_state, lock, unlock, unknown。"
)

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

# 每個（模型,案例）組合的重複執行次數，與「平均時排除前幾次（冷啟動）」
RUN_COUNT_PER_CASE = 4
WARMUP_EXCLUDED = 1   # 算平均時排除最前面的 N 次（冷啟動）；該次仍完整保留並印出

# 失敗自動重試設定（避免偶發的 SSH/CLI/逾時錯誤導致該次測試沒有有效回復）
MAX_RETRIES = 3        # 單次測試最多重試次數（含首次共執行 MAX_RETRIES 次）
RETRY_DELAY = 1.0      # 每次重試前的等待秒數
CMD_TIMEOUT = 120      # 單次 Hermes 呼叫的 SSH 逾時秒數（Hermes 首跑/載入模型較久）

# ---- 限縮 toolset（-t）：意圖解析不需工具，砍掉預設的 28 個工具 schema(~48KB) ----
# ⚠ 根因：小模型（如 gemma4:e4b）被預設 ~67KB 大 prompt（系統提示 + 28 工具）灌爆 → token 退化
#    成重複字元（「III」）。限縮成最小 toolset 後 prompt 大幅縮小，模型即可正常回乾淨 JSON（已於 Mac 實測）。
# 設為 "" / None 則沿用 config 完整 toolsets（不加 -t）。
HERMES_TOOLSETS = "file"

# ---- 方案 A：Hermes Gateway 常駐 API 模式 ----
# "cli"  = 原本的 hermes -z（每次都重啟進程）
# "gateway" = 先啟動 hermes gateway → 透過 HTTP API 送請求（省去每次 CLI 進程 / plugin 掃描開銷）
# ⚠ gateway 模式下不能用 API payload 指定模型，改為「每個模型輪次修改 config.yaml → 重啟 gateway」
HERMES_MODE = "gateway"   # "cli" 或 "gateway"

# Gateway API 設定（當 HERMES_MODE == "gateway" 時使用）
GATEWAY_API_KEY = "hermes-test-api-key-secure-32char-long"   # 任意字串，用於 API 認證（需大於等於16字元）
GATEWAY_API_PORT = 8642               # 預設 Hermes API server 端口
GATEWAY_API_HOST = "0.0.0.0"          # 綁定位址（0.0.0.0 讓 SSH 端口轉發可達）
GATEWAY_STARTUP_TIMEOUT = 30          # 等待 gateway 啟動的秒數
GATEWAY_HEALTH_INTERVAL = 1.0         # 健康檢查間隔秒數

# ---- 方案 B：Ollama 環境調校（測試後還原）----
# 測試前在 Mac 上設定 launchctl 環境變數加速 Ollama，測試後一律 unsetenv 還原。
# ⚠ 設定後需重啟 Ollama app 才生效；還原後也需重啟才恢復原狀。
APPLY_OLLAMA_TUNING = True
OLLAMA_TUNING_VARS = {
    "OLLAMA_FLASH_ATTENTION": "1",      # 啟用 Flash Attention → prefill 加速 ~30-50%
    "OLLAMA_KV_CACHE_TYPE": "q8_0",     # 量化 KV cache → 記憶體減半
    "OLLAMA_KEEP_ALIVE": "30m",         # 模型駐留 30 分鐘 → 消除模型載入冷啟動
}
# ====================================================


def build_hermes_command(model, prompt):
    """
    組出「在 Hermes 主機上跑一次 Hermes、並在該端計時」的 shell 命令。

    使用頂層自動化旗標 `-z <prompt>`（最乾淨純文字、不互動、單次、stderr 也不印 session）
    + `-m`（指定模型）+ `-t`（限縮 toolset，避免小模型被大 prompt 灌爆而退化）。回應全部走 stdout。
    命令前後取奈秒時戳（HERMES_EPOCH_NS，依平台不同），於 stdout 末尾印出計時標記行，
    讓本機可切出「純 Hermes 端端到端時間」（排除 SSH/網路往返雜訊）。
    """
    inner = f"{shlex.quote(HERMES_BIN)} -z {shlex.quote(prompt)} -m {shlex.quote(model)}"
    if HERMES_TOOLSETS:
        inner += f" -t {shlex.quote(HERMES_TOOLSETS)}"
    # __ELAPSED_NS__ 標記行供本機解析；放在最後，前面才是 Hermes 的回應本體
    return (
        f"S=$({HERMES_EPOCH_NS}); {inner}; E=$({HERMES_EPOCH_NS}); "
        f"printf '\\n__ELAPSED_NS__%s\\n' \"$((E-S))\""
    )


_ELAPSED_RE = re.compile(r"^__ELAPSED_NS__(\d+)\s*$", re.MULTILINE)


def _split_elapsed(raw_stdout):
    """
    從遠端 stdout 切出計時標記，回傳 (response_text, elapsed_seconds)。
    找不到標記時 elapsed 為 None（上層改用本機牆鐘時間）。
    """
    m = _ELAPSED_RE.search(raw_stdout)
    if not m:
        return raw_stdout.strip(), None
    elapsed_s = int(m.group(1)) / 1e9
    response_text = (raw_stdout[:m.start()] + raw_stdout[m.end():]).strip()
    return response_text, elapsed_s


def run_remote_hermes_test(ssh_client, model, prompt):
    """
    透過 SSH 在 Pi5 上執行 Hermes CLI 並取回回應。
    一律回傳 dict（不丟例外），方便上層完整紀錄「送出命令 / 原始回應 / 失敗原因」：
      {
        "sent_payload" : 送出的完整 shell 命令,
        "raw_stdout"   : 遠端原始 stdout（含計時標記，未切割）,
        "raw_stderr"   : 遠端 stderr,
        "response"     : 切掉計時標記後的回應本體文字,
        "elapsed_s"    : Pi5 端端到端秒數（取不到時為 None）,
        "error"        : 失敗原因字串（成功為 None）,
      }
    """
    cmd = build_hermes_command(model, prompt)
    result = {"sent_payload": cmd, "raw_stdout": "", "raw_stderr": "",
              "response": "", "elapsed_s": None, "error": None}

    try:
        stdin, stdout, stderr = ssh_client.exec_command(cmd, timeout=CMD_TIMEOUT)
        result["raw_stdout"] = stdout.read().decode("utf-8", errors="ignore")
        result["raw_stderr"] = stderr.read().decode("utf-8", errors="ignore").strip()
    except Exception as e:
        result["error"] = f"SSH/Hermes 執行失敗: {e}"
        return result

    response_text, elapsed_s = _split_elapsed(result["raw_stdout"])
    result["response"] = response_text
    result["elapsed_s"] = elapsed_s

    if not response_text:
        result["error"] = f"遠端執行無有效輸出（可能逾時或 Hermes 未回應）。stderr: {result['raw_stderr']}"
    return result


def _extract_json(text):
    """
    從 Hermes 回應中萃取出 JSON 物件字串（因失去 Ollama format:json 的 GBNF 約束，
    回應可能被包在 ```json fence 或夾雜說明文字）。
    步驟：① 直接試 json.loads ② 去除 code fence ③ 抓第一個平衡的 {...}。
    回傳可被 json.loads 的字串；找不到則回傳原字串（讓上層判為非法 JSON）。
    """
    if not text:
        return text
    s = text.strip()

    # ① 直接就是合法 JSON
    try:
        json.loads(s)
        return s
    except (json.JSONDecodeError, TypeError):
        pass

    # ② 去除 ```json ... ``` 或 ``` ... ``` 圍欄
    fence = re.search(r"```(?:json)?\s*(.*?)```", s, re.DOTALL | re.IGNORECASE)
    if fence:
        inner = fence.group(1).strip()
        try:
            json.loads(inner)
            return inner
        except (json.JSONDecodeError, TypeError):
            s = inner  # 繼續往下嘗試抓平衡括號

    # ③ 抓第一個平衡的 {...}
    start = s.find("{")
    if start != -1:
        depth = 0
        for i in range(start, len(s)):
            c = s[i]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    candidate = s[start:i + 1]
                    try:
                        json.loads(candidate)
                        return candidate
                    except (json.JSONDecodeError, TypeError):
                        break
    return text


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
    比對模型輸出與 Gold Answer（先以 _extract_json 萃取 JSON 再評分）。
    回傳 dict: {valid_json, correct, parsed}
      - valid_json : 萃取後能否被 json.loads 解析為 dict
      - correct    : 是否與 gold 完全匹配（intent/entity_id/value 正規化後相等）
                     gold 為 None 時，只要 intent == "unknown" 即算正確（優雅拒絕）
      - parsed     : 解析後的 dict（解析失敗為 None）
    """
    try:
        parsed = json.loads(_extract_json(llm_response))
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


# ==================== Pi5 / Hermes 環境輔助 ====================
def _ssh_run(ssh_client, command, timeout=30):
    """執行單一遠端命令，回傳 (stdout字串, stderr字串)；失敗時 stderr 帶例外訊息。"""
    try:
        stdin, stdout, stderr = ssh_client.exec_command(command, timeout=timeout)
        out = stdout.read().decode("utf-8", errors="ignore").strip()
        err = stderr.read().decode("utf-8", errors="ignore").strip()
        return out, err
    except Exception as e:
        return "", f"[執行失敗] {e}"


def collect_blank_slate(ssh_client):
    """
    蒐集並回傳 Pi5 Hermes 的「Blank Slate 狀態」資訊（供報表表頭列出）。
    以 best-effort 方式嘗試多個指令，取不到就標記 (取不到)。
    回傳 dict[標題] -> 輸出字串。
    """
    probes = {
        "hermes 版本":        f"{HERMES_BIN} --version",
        "預設模型/Provider":  "grep -A4 '^model:' ~/.hermes/config.yaml",
        "啟用 toolsets":      "grep -A3 '^toolsets:' ~/.hermes/config.yaml",
        "no-bundled-skills":  "cat ~/.hermes/.no-bundled-skills 2>/dev/null || echo '(無此檔)'",
        "Skills 清單":        f"{HERMES_BIN} skills list 2>&1 | head -30",
        "Tools 清單":         f"{HERMES_BIN} tools list 2>&1 | head -30",
        "uname":              "uname -a",
    }
    info = {}
    for title, cmd in probes.items():
        out, err = _ssh_run(ssh_client, cmd)
        info[title] = out if out else f"(取不到{(' / ' + err) if err else ''})"
    return info


def backup_and_write_soul(ssh_client, soul_path, system_prompt):
    """
    備份現有 SOUL.md → 寫入評估用系統提示詞。
    回傳 (ok, message)；ok=False 時上層應中止（避免污染未備份的設定）。
    """
    q_path = shlex.quote(soul_path)
    q_bak = shlex.quote(soul_path + ".bak")

    # 1) 備份：若 .bak 已存在（前次中斷殘留）則保留它＝真正的原始檔，不覆蓋；
    #    否則有現存 SOUL.md 才備份。避免重跑時把「已被改過的 SOUL.md」當原始檔。
    out, err = _ssh_run(
        ssh_client,
        f"if [ -f {q_bak} ]; then echo BAKEXISTS; "
        f"elif [ -f {q_path} ]; then cp {q_path} {q_bak} && echo BACKED; "
        f"else echo NOFILE; fi"
    )
    if not any(tag in out for tag in ("BAKEXISTS", "BACKED", "NOFILE")):
        return False, f"SOUL.md 備份失敗：{err or out}"
    had_original = ("BACKED" in out) or ("BAKEXISTS" in out)

    # 2) 確保目錄存在並寫入系統提示詞（用 heredoc 避免逸出問題）
    dir_path = os.path.dirname(soul_path) or "."
    write_cmd = (
        f"mkdir -p {shlex.quote(dir_path)} && "
        f"cat > {q_path} <<'__SOUL_EOF__'\n{system_prompt}\n__SOUL_EOF__\n"
        f"echo WROTE"
    )
    out, err = _ssh_run(ssh_client, write_cmd)
    if "WROTE" not in out:
        return False, f"SOUL.md 寫入失敗：{err or out}"
    return True, ("已備份原 SOUL.md → .bak 並寫入評估用系統提示詞"
                  if had_original else "原無 SOUL.md，已寫入評估用系統提示詞（還原時將刪除）")


def restore_soul(ssh_client, soul_path):
    """還原 SOUL.md：有 .bak 就還原並刪 .bak；原本無檔則刪除我們寫入的檔。回傳訊息字串。"""
    q_path = shlex.quote(soul_path)
    q_bak = shlex.quote(soul_path + ".bak")
    cmd = (
        f"if [ -f {q_bak} ]; then mv -f {q_bak} {q_path} && echo RESTORED; "
        f"else rm -f {q_path} && echo REMOVED; fi"
    )
    out, err = _ssh_run(ssh_client, cmd)
    if "RESTORED" in out:
        return "已從 .bak 還原原始 SOUL.md"
    if "REMOVED" in out:
        return "原本無 SOUL.md，已刪除評估期間寫入的檔"
    return f"⚠ SOUL.md 還原可能失敗：{err or out}（請手動檢查 {soul_path}）"


# ==================== config.yaml 暫時修改（共用備份 / 還原）====================
def _ensure_config_backup(ssh_client):
    """
    整檔備份 config.yaml 成 *.hermestest.bak（已存在則保留＝最早原始檔，不覆蓋）。
    供「DEBUG log 等級」與「force-JSON provider」共用，最後一律從此 .bak 還原。
    回傳 (ok, had_cfg)。
    """
    q_cfg = shlex.quote(HERMES_CONFIG)
    q_bak = shlex.quote(HERMES_CONFIG + ".hermestest.bak")
    out, _ = _ssh_run(
        ssh_client,
        f"if [ -f {q_bak} ]; then echo BAKEXISTS; "
        f"elif [ -f {q_cfg} ]; then cp {q_cfg} {q_bak} && echo BACKED; "
        f"else echo NOCFG; fi"
    )
    if "NOCFG" in out:
        return False, False
    return True, True


def enable_hermes_debug_logging(ssh_client):
    """
    暫時把 config.yaml 的 logging.level 改為 DEBUG 並放大單檔上限。
    用 Hermes venv 的 PyYAML 做安全 round-trip。還原由 restore_hermes_config() 統一處理。
    回傳 (ok, message)。
    """
    ok, _ = _ensure_config_backup(ssh_client)
    if not ok:
        return False, f"找不到 config.yaml（{HERMES_CONFIG}）"
    
    py = (
        "import yaml, json\n"
        f"cfg = {json.dumps(HERMES_CONFIG)}\n"
        "d = yaml.safe_load(open(cfg))\n"
        "log_cfg = d.setdefault('logging', {})\n"
        f"log_cfg['level'] = {json.dumps(HERMES_LOG_LEVEL)}\n"
        f"log_cfg['max_size_mb'] = {int(HERMES_LOG_MAX_MB)}\n"
        "yaml.safe_dump(d, open(cfg, 'w'), allow_unicode=True, sort_keys=False)\n"
        "print('OK logging: %s' % json.dumps(log_cfg))\n"
    )
    out, err = _ssh_run(ssh_client, f"{shlex.quote(HERMES_VENV_PY)} - <<'__PY__'\n{py}__PY__")
    if "OK logging:" not in out:
        return False, f"設定 DEBUG log 失敗：{err or out}"
    log_cfg_str = out.split("OK logging:")[1].strip()
    return True, f"已開啟 Hermes DEBUG log：{log_cfg_str}"


def apply_force_json(ssh_client, models):
    """
    暫時把 Hermes 切到指定 custom_provider 並加上 extra_body（temperature 0 + response_format
    json_object），同時為每個受測 model 在該 provider 的 models 下宣告 context_length（≥64K 過閘門）。
    用 Hermes venv 的 PyYAML 做安全 round-trip。還原由 restore_hermes_config() 統一處理。
    ⚠ 此設定只在測試視窗暫時生效並還原；不可長期開啟（會強制所有 Hermes 互動都輸出 JSON）。
    回傳 (ok, message)。
    """
    ok, _ = _ensure_config_backup(ssh_client)
    if not ok:
        return False, f"找不到 config.yaml（{HERMES_CONFIG}）"

    eb_json = json.dumps(FORCE_JSON_EXTRA_BODY, ensure_ascii=False)
    ctx_json = json.dumps({m: FORCE_JSON_MODEL_CTX.get(m, FORCE_JSON_DEFAULT_CTX) for m in models},
                          ensure_ascii=False)
    # gateway 模式不吃 CLI 的 `-t TOOLSETS`，API server 平台會 fallback 到 config 的完整 toolsets
    # (`toolsets: [hermes-cli]` = 28 工具/~48KB)，灌爆小模型(e4b 退化成 "III")。這裡把 config 的
    # 啟用 toolsets 限縮成 HERMES_TOOLSETS（對齊 CLI `-t file`），測試後由 .hermestest.bak 還原。
    ts_list = [t.strip() for t in HERMES_TOOLSETS.split(",") if t.strip()] if HERMES_TOOLSETS else []
    ts_json = json.dumps(ts_list, ensure_ascii=False)
    py = (
        "import yaml, json\n"
        f"cfg = {json.dumps(HERMES_CONFIG)}\n"
        "d = yaml.safe_load(open(cfg))\n"
        f"prov = {json.dumps(FORCE_JSON_PROVIDER)}\n"
        f"eb = json.loads({json.dumps(eb_json)})\n"
        f"ctx = json.loads({json.dumps(ctx_json)})\n"
        f"ts = json.loads({json.dumps(ts_json)})\n"
        "d.setdefault('model', {})['provider'] = prov\n"
        "cps = d.get('custom_providers') or []\n"
        "entry = next((p for p in cps if p.get('name') == prov), None)\n"
        "if entry is None:\n"
        "    entry = {'name': prov, 'base_url': d['model'].get('base_url',''), 'model': d['model'].get('default','')}\n"
        "    cps.append(entry); d['custom_providers'] = cps\n"
        "entry['extra_body'] = eb\n"
        "m = entry.get('models') or {}\n"
        "for name, c in ctx.items():\n"
        "    md = m.get(name) or {}\n"
        "    md['context_length'] = c\n"
        "    m[name] = md\n"
        "entry['models'] = m\n"
        # toolset 限縮：頂層 toolsets + 各 gateway 平台名都設成最小集（多設無害，確保 api server 命中）
        "if ts:\n"
        "    d['toolsets'] = list(ts)\n"
        "    pt = d.get('platform_toolsets') or {}\n"
        "    for plat in ('api', 'api_server', 'gateway', 'cli'):\n"
        "        pt[plat] = list(ts)\n"
        "    d['platform_toolsets'] = pt\n"
        "yaml.safe_dump(d, open(cfg, 'w'), allow_unicode=True, sort_keys=False)\n"
        "print('OK provider=%s models=%s toolsets=%s' % (prov, list(ctx.keys()), ts))\n"
    )
    out, err = _ssh_run(ssh_client, f"{shlex.quote(HERMES_VENV_PY)} - <<'__PY__'\n{py}__PY__")
    if "OK provider=" not in out:
        return False, f"force-JSON 設定失敗：{err or out}"
    ts_note = f"；toolsets 限縮為 {ts_json}（對齊 CLI -t）" if ts_list else ""
    return True, (f"已暫時切到 provider「{FORCE_JSON_PROVIDER}」並加 extra_body={eb_json}；"
                  f"各 model context_length 宣告 {ctx_json}{ts_note}（測試後還原）")


def restore_hermes_config(ssh_client):
    """從 *.hermestest.bak 整檔還原 config.yaml（同時復原 log 等級與 force-JSON provider）。"""
    q_cfg = shlex.quote(HERMES_CONFIG)
    q_bak = shlex.quote(HERMES_CONFIG + ".hermestest.bak")
    out, err = _ssh_run(ssh_client, f"if [ -f {q_bak} ]; then mv -f {q_bak} {q_cfg} && echo RESTORED; else echo NOBAK; fi")
    if "RESTORED" in out:
        return "已從 .hermestest.bak 還原 config.yaml（log 等級 + provider 設定復原）"
    return f"⚠ config.yaml 還原可能失敗：{err or out}（請手動檢查 {HERMES_CONFIG}）"


def mark_log_start(ssh_client):
    """記錄各 Hermes log 目前的行數，作為「測試視窗」起點。回傳 dict[檔名]->起始行數。"""
    starts = {}
    for name in HERMES_LOG_FILES:
        path = f"{HERMES_LOGS_DIR}/{name}"
        out, _ = _ssh_run(ssh_client, f"wc -l < {shlex.quote(path)} 2>/dev/null || echo 0")
        try:
            starts[name] = int(out.strip().split()[0]) if out.strip() else 0
        except (ValueError, IndexError):
            starts[name] = 0
    return starts


def save_hermes_logs(ssh_client, start_lines, out_dir):
    """
    擷取「測試視窗」內 Hermes 各 log 新增的內容，存到本次測試資料夾 out_dir。
    若期間發生輪替（現行行數 < 起點），則改抓整個現行檔（並註明）。
    另存 `hermes prompt-size`（系統提示詞位元組拆解，協助診斷大 prompt 造成的延遲）。
    回傳已儲存的本機檔案路徑清單。
    """
    saved = []
    for name in HERMES_LOG_FILES:
        path = f"{HERMES_LOGS_DIR}/{name}"
        start = start_lines.get(name, 0)
        cur_out, _ = _ssh_run(ssh_client, f"wc -l < {shlex.quote(path)} 2>/dev/null || echo 0")
        try:
            cur = int(cur_out.strip().split()[0]) if cur_out.strip() else 0
        except (ValueError, IndexError):
            cur = 0

        if cur >= start and start > 0:
            note = f"# 擷取自 {path} 第 {start+1} 行起（測試視窗內新增）\n"
            fetch = f"tail -n +{start + 1} {shlex.quote(path)}"
        else:
            note = f"# ⚠ 偵測到輪替或起點不明，改抓整個現行檔 {path}\n"
            fetch = f"cat {shlex.quote(path)}"
        body, err = _ssh_run(ssh_client, fetch, timeout=60)

        local = os.path.join(out_dir, f"hermes_runtime_{name}")
        with open(local, "w", encoding="utf-8") as f:
            f.write(note)
            f.write(body if body else "(此視窗內無新增內容)")
            if err:
                f.write(f"\n# [擷取 stderr] {err}\n")
        saved.append(local)

    # 附帶：系統提示詞位元組拆解（解釋為何 Hermes 端延遲遠高於直連 Ollama）
    ps_out, ps_err = _ssh_run(ssh_client, f"{HERMES_BIN} prompt-size 2>&1 | head -80", timeout=60)
    local_ps = os.path.join(out_dir, "hermes_prompt_size.txt")
    with open(local_ps, "w", encoding="utf-8") as f:
        f.write(ps_out if ps_out else f"(取不到 prompt-size){(' / ' + ps_err) if ps_err else ''}")
    saved.append(local_ps)
    return saved


# ==================== Pi5：每呼叫 token / turns（sessions export）====================
def export_and_parse_sessions(pi_ssh, since_id, out_dir):
    """
    用 `hermes sessions export` 匯出所有 session → SFTP 取回 → 解析「測試視窗內」(id >= since_id)
    的 cli session，依 id（時間序）排序。把篩選後的原始 JSONL 也存進 out_dir 供查。
    回傳 list[dict]：每筆含 id/model/prompt/input_tokens/output_tokens/cache_read_tokens/
    message_count/tool_call_count/api_call_count。
    """
    remote = f"/tmp/hermes_export_{since_id}.jsonl"
    out, err = _ssh_run(pi_ssh, f"{shlex.quote(HERMES_BIN)} sessions export {shlex.quote(remote)} 2>&1 | tail -2")
    local_raw = os.path.join(out_dir, "hermes_sessions.jsonl")
    try:
        sftp = pi_ssh.open_sftp()
        tmp_all = local_raw + ".all"
        sftp.get(remote, tmp_all)
        sftp.remove(remote)
        sftp.close()
    except Exception as e:
        return [], f"sessions 匯出/下載失敗：{e}（hermes 輸出：{out or err}）"

    def _first_user_prompt(msgs):
        if isinstance(msgs, list):
            for m in msgs:
                if isinstance(m, dict) and m.get("role") == "user":
                    c = m.get("content")
                    if isinstance(c, list):  # 可能是 [{type,text}]
                        c = " ".join(str(p.get("text", "")) for p in c if isinstance(p, dict))
                    return str(c or "").strip()
        return ""

    sessions = []
    kept_lines = []
    with open(tmp_all, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            sid = str(d.get("id", ""))
            # 只取測試視窗內 + cli 來源（id 為 YYYYMMDD_HHMMSS_xxx，可與 since_id 字串比較）
            if sid < since_id or d.get("source") != "cli":
                continue
            kept_lines.append(line)
            sessions.append({
                "id": sid,
                "model": d.get("model"),
                "prompt": _first_user_prompt(d.get("messages")),
                "input_tokens": d.get("input_tokens"),
                "output_tokens": d.get("output_tokens"),
                "cache_read_tokens": d.get("cache_read_tokens"),
                "message_count": d.get("message_count"),
                "tool_call_count": d.get("tool_call_count"),
                "api_call_count": d.get("api_call_count"),
            })
    sessions.sort(key=lambda s: s["id"])
    with open(local_raw, "w", encoding="utf-8") as f:
        f.write("\n".join(kept_lines) + ("\n" if kept_lines else ""))
    try:
        os.remove(tmp_all)
    except OSError:
        pass
    return sessions, f"已匯出並解析 {len(sessions)} 個測試視窗內 session（存：{local_raw}）"


def attach_token_metrics(results, sessions):
    """
    把 sessions（時間序）對齊到 results 內「依序產生的成功 run」，併入 token/turns 欄位。
    對齊策略：維護 sessions 指標，對每個成功 run 依序找「下一個 prompt 相符」的 session。
    對不到者欄位留 None。回傳 (matched_n, total_success_n)。
    """
    # 依執行順序展開所有成功 run
    ordered_runs = [r for cases in results.values() for c in cases.values()
                    for r in c["runs"] if not r.get("failed")]
    used = [False] * len(sessions)
    matched = 0
    for run in ordered_runs:
        prompt = None
        # run 沒存 prompt，改由其所屬 case 取（這裡用回掃方式較麻煩，故在 main 先把 prompt 塞進 run）
        prompt = run.get("prompt")
        idx = None
        for i, s in enumerate(sessions):
            if used[i]:
                continue
            if prompt is None or s["prompt"] == prompt:
                idx = i
                break
        if idx is not None:
            used[idx] = True
            s = sessions[idx]
            run["input_tokens"] = s["input_tokens"]
            run["output_tokens"] = s["output_tokens"]
            run["cache_read_tokens"] = s["cache_read_tokens"]
            run["turns"] = s["message_count"]
            run["tool_calls"] = s["tool_call_count"]
            run["api_calls"] = s["api_call_count"]
            matched += 1
    return matched, len(ordered_runs)


# ==================== Mac Ollama 端擷取（唯讀）====================
def collect_mac_ollama_env(mac_ssh):
    """蒐集 Mac Ollama 版本、launchctl 調校旗標、ollama ps、硬體。回傳 list[(標題, 內容)]。"""
    info = []
    out, _ = _ssh_run(mac_ssh, f"{MAC_OLLAMA_BIN} 'ollama --version' 2>&1")
    info.append(("ollama 版本", out or "(取不到)"))
    # macOS app 的環境變數是用 launchctl setenv 設定，要用 launchctl getenv 查
    keys = ["OLLAMA_FLASH_ATTENTION", "OLLAMA_KV_CACHE_TYPE", "OLLAMA_KEEP_ALIVE",
            "OLLAMA_NUM_PARALLEL", "OLLAMA_CONTEXT_LENGTH", "OLLAMA_MAX_LOADED_MODELS"]
    lines = []
    for k in keys:
        v, _ = _ssh_run(mac_ssh, f"launchctl getenv {k}")
        lines.append(f"{k} = {v if v else '(未設定)'}")
    info.append(("Ollama 調校旗標 (launchctl getenv)", "\n".join(lines)))
    out, _ = _ssh_run(mac_ssh, "sysctl -n hw.memsize 2>/dev/null; uname -a")
    info.append(("硬體", out or "(取不到)"))
    return info


def ensure_mac_model_variants(mac_ssh, models, num_ctx=65536):
    """
    在 Mac Ollama 上確保「`-64k` 變體」存在（供 Hermes 64K 閘門）。
    對每個 tag 結尾為 `-64k` 的模型：去掉後綴得 base → 確認 base 已安裝、變體未存在 →
    用 `FROM <base> + PARAMETER num_ctx <num_ctx>` 的 Modelfile（寫檔再 `ollama create -f`，
    stdin 管線在此版 Ollama 會 400 unknown type）建立變體。base 缺失則略過並回報。
    這是「導入模型 / 出問題即修」步驟。回傳 (ok, message)；只要沒有 FAIL 即 ok。
    """
    # 先取一次已安裝清單（NAME 欄）
    out, err = _ssh_run(mac_ssh, f"{MAC_OLLAMA_BIN} 'ollama list'", timeout=30)
    installed = {ln.split()[0] for ln in out.splitlines()[1:] if ln.strip()}
    if not installed:
        return False, f"無法取得 Mac `ollama list`（{err or out}）"

    variants = [m for m in models if m.endswith("-64k")]
    if not variants:
        return True, "無需建立變體（受測模型皆使用原生 tag）"

    created, exists, nobase, failed = [], [], [], []
    for tag in variants:
        base = tag[:-len("-64k")]
        if tag in installed:
            exists.append(tag)
            continue
        if base not in installed:
            nobase.append(f"{tag}(缺 base {base})")
            continue
        # 寫 Modelfile 到 /tmp 再 create（檔案法；stdin -f - 在此版 Ollama 會失敗）
        cmd = (f"{MAC_OLLAMA_BIN} "
               f"'printf \"FROM {base}\\nPARAMETER num_ctx {num_ctx}\\n\" > /tmp/hermes_mf64k && "
               f"ollama create {tag} -f /tmp/hermes_mf64k && echo __CREATE_OK__'")
        cout, cerr = _ssh_run(mac_ssh, cmd, timeout=180)
        if "__CREATE_OK__" in cout:
            created.append(tag)
        else:
            failed.append(f"{tag}({(cerr or cout).splitlines()[-1] if (cerr or cout) else '未知'})")

    parts = []
    if created: parts.append(f"已建立 {len(created)}：{', '.join(created)}")
    if exists:  parts.append(f"已存在 {len(exists)}：{', '.join(exists)}")
    if nobase:  parts.append(f"略過(base 缺) {len(nobase)}：{', '.join(nobase)}")
    if failed:  parts.append(f"❌ 失敗 {len(failed)}：{', '.join(failed)}")
    ok = not failed and not nobase
    return ok, "；".join(parts) if parts else "（無動作）"


def mac_log_start(mac_ssh):
    """記錄 Mac server.log 目前行數作為測試視窗起點。"""
    out, _ = _ssh_run(mac_ssh, f"wc -l < {MAC_OLLAMA_LOG} 2>/dev/null || echo 0")
    try:
        return int(out.strip().split()[0]) if out.strip() else 0
    except (ValueError, IndexError):
        return 0


def save_mac_ollama_data(mac_ssh, start_line, out_dir):
    """
    擷取 Mac：ollama ps 快照 + server.log 測試視窗。存進 out_dir。
    回傳 (saved_files, server_window_text)。
    """
    saved = []
    ps_out, _ = _ssh_run(mac_ssh, f"{MAC_OLLAMA_BIN} 'ollama ps' 2>&1")
    ps_path = os.path.join(out_dir, "mac_ollama_ps.txt")
    with open(ps_path, "w", encoding="utf-8") as f:
        f.write(ps_out or "(取不到 ollama ps)")
    saved.append(ps_path)

    cur_out, _ = _ssh_run(mac_ssh, f"wc -l < {MAC_OLLAMA_LOG} 2>/dev/null || echo 0")
    try:
        cur = int(cur_out.strip().split()[0]) if cur_out.strip() else 0
    except (ValueError, IndexError):
        cur = 0
    if cur >= start_line and start_line > 0:
        note = f"# 擷取自 {MAC_OLLAMA_LOG} 第 {start_line+1} 行起（測試視窗內新增）\n"
        fetch = f"tail -n +{start_line + 1} {MAC_OLLAMA_LOG}"
    else:
        note = f"# ⚠ 偵測到輪替或起點不明，改抓末 5000 行 {MAC_OLLAMA_LOG}\n"
        fetch = f"tail -n 5000 {MAC_OLLAMA_LOG}"
    body, err = _ssh_run(mac_ssh, fetch, timeout=90)
    log_path = os.path.join(out_dir, "mac_ollama_server.log")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write(note + (body if body else "(此視窗內無新增內容)"))
        if err:
            f.write(f"\n# [擷取 stderr] {err}\n")
    saved.append(log_path)
    return saved, (body or "")


# 解析 server.log 內每請求的 prefill / decode 指標
_RE_PREFILL = re.compile(r"prompt eval time =\s*([\d.]+) ms /\s*(\d+) tokens.*?([\d.]+) tokens per second")
_RE_DECODE = re.compile(r"\|\s+eval time =\s*([\d.]+) ms /\s*(\d+) tokens.*?([\d.]+) tokens per second")
_RE_NCTX = re.compile(r"n_ctx_slot = (\d+),.*?task\.n_tokens = (\d+)")


def parse_ollama_server_metrics(server_text, pi5_ip):
    """
    從 server.log 視窗文字解析彙整指標（非逐 run 對齊；逐 run token 走 sessions export）。
    回傳 dict 摘要：請求數、prefill/decode 的 token 與 t/s 分布、快取命中、n_ctx。
    """
    prefill = _RE_PREFILL.findall(server_text)     # [(ms, tokens, tps), ...]
    decode = _RE_DECODE.findall(server_text)
    nctx = _RE_NCTX.findall(server_text)
    gin = re.findall(rf'\[GIN\].*?\|\s*200\s*\|\s*([\d.]+)(m?s|µs)\s*\|\s*{re.escape(pi5_ip)}\s*\|\s*POST\s*"/v1/chat/completions"', server_text)

    def _f(lst, i):
        return [float(x[i]) for x in lst] if lst else []

    pf_tokens = [int(x[1]) for x in prefill]
    pf_tps = _f(prefill, 2)
    dc_tokens = [int(x[1]) for x in decode]
    dc_ms = _f(decode, 0)
    dc_tps = _f(decode, 2)
    cache_hits = sum(1 for t in pf_tokens if t <= 1)

    def _avg(x):
        return (sum(x) / len(x)) if x else 0.0

    # GIN 總時間（轉秒）
    gin_s = []
    for val, unit in gin:
        v = float(val)
        gin_s.append(v / 1000 if unit == "ms" else (v / 1e6 if unit == "µs" else v))

    return {
        "n_requests_from_pi5": len(gin_s),
        "n_print_timing": len(prefill),
        "prefill_tokens_avg": _avg(pf_tokens), "prefill_tokens_max": max(pf_tokens) if pf_tokens else 0,
        "prefill_tps_avg": _avg(pf_tps),
        "decode_tokens_avg": _avg(dc_tokens), "decode_tokens_max": max(dc_tokens) if dc_tokens else 0,
        "decode_ms_avg": _avg(dc_ms), "decode_tps_avg": _avg(dc_tps),
        "cache_hit_requests": cache_hits,
        "n_ctx_slot": int(nctx[0][0]) if nctx else None,
        "gin_total_s_avg": _avg(gin_s),
    }


# ==================== 方案 B：Ollama 環境調校（測試後還原）====================
def apply_ollama_tuning(mac_ssh):
    """
    在 Mac 上透過 launchctl setenv 設定 Ollama 加速旗標，然後重啟 Ollama app。
    ⚠ 會先記錄各變數原始值（用 launchctl getenv），以便還原時不是盲目 unsetenv。
    回傳 (ok, message, original_values_dict)。original_values_dict 供 restore 使用。
    """
    originals = {}
    set_cmds = []
    for key, val in OLLAMA_TUNING_VARS.items():
        # 先記錄原始值（若有）
        cur, _ = _ssh_run(mac_ssh, f"launchctl getenv {key}")
        originals[key] = cur.strip() if cur.strip() else None
        set_cmds.append(f"launchctl setenv {key} {shlex.quote(val)}")
    # 批次設定
    combined = " && ".join(set_cmds) + " && echo __TUNING_OK__"
    out, err = _ssh_run(mac_ssh, combined, timeout=15)
    if "__TUNING_OK__" not in out:
        return False, f"launchctl setenv 失敗：{err or out}", originals

    # 重啟 Ollama（macOS app：先 quit 並 kill 殘留進程，再 open）
    restart_cmd = (
        "osascript -e 'tell application \"Ollama\" to quit' 2>/dev/null; "
        "pkill -f 'ollama serve' 2>/dev/null; "
        "pkill -f 'llama-server' 2>/dev/null; "
        "sleep 2; "
        "open -a Ollama; "
        "sleep 3; "  # 等 Ollama server 啟動
        "echo __RESTART_OK__"
    )
    rout, rerr = _ssh_run(mac_ssh, restart_cmd, timeout=30)
    if "__RESTART_OK__" not in rout:
        return False, f"Ollama 重啟可能失敗：{rerr or rout}", originals

    parts = [f"{k}={v}" for k, v in OLLAMA_TUNING_VARS.items()]
    return True, f"已設定 Ollama 調校旗標（{', '.join(parts)}）並重啟 Ollama app", originals


def restore_ollama_tuning(mac_ssh, original_values):
    """
    還原 Mac Ollama 環境變數：有原始值的 setenv 回去，原本沒有的 unsetenv。
    然後重啟 Ollama app 使還原生效。
    回傳 message 字串。
    """
    cmds = []
    for key in OLLAMA_TUNING_VARS:
        orig = original_values.get(key)
        if orig is not None:
            cmds.append(f"launchctl setenv {key} {shlex.quote(orig)}")
        else:
            cmds.append(f"launchctl unsetenv {key}")
    combined = " && ".join(cmds) + " && echo __RESTORE_OK__"
    out, err = _ssh_run(mac_ssh, combined, timeout=15)

    # 重啟 Ollama（還原設定後也需重啟才生效，清乾淨 cli 進程）
    restart_cmd = (
        "osascript -e 'tell application \"Ollama\" to quit' 2>/dev/null; "
        "pkill -f 'ollama serve' 2>/dev/null; "
        "pkill -f 'llama-server' 2>/dev/null; "
        "sleep 2; "
        "open -a Ollama; "
        "sleep 3; "
        "echo __RESTART_OK__"
    )
    rout, _ = _ssh_run(mac_ssh, restart_cmd, timeout=30)

    if "__RESTORE_OK__" in out:
        restored = [f"{k}={'→'+original_values[k] if original_values.get(k) else '(移除)'}"
                    for k in OLLAMA_TUNING_VARS]
        return f"已還原 Ollama 調校旗標（{', '.join(restored)}）並重啟 Ollama app"
    return f"⚠ Ollama 調校旗標還原可能失敗：{err or out}"


# ==================== 方案 A：Hermes Gateway 常駐 API 模式 ====================
def _setup_gateway_env(ssh_client):
    """
    備份 .env → 寫入 API_SERVER 設定。
    回傳 (ok, message)。
    """
    env_path = f"{HERMES_HOME}/.env"
    q_env = shlex.quote(env_path)
    q_bak = shlex.quote(env_path + ".gatewaytest.bak")

    # 備份（已存在 .bak 則保留 = 最早原始檔）
    out, _ = _ssh_run(ssh_client,
        f"if [ -f {q_bak} ]; then echo BAKEXISTS; "
        f"elif [ -f {q_env} ]; then cp {q_env} {q_bak} && echo BACKED; "
        f"else touch {q_env} && cp {q_env} {q_bak} && echo CREATED; fi")
    if not any(tag in out for tag in ("BAKEXISTS", "BACKED", "CREATED")):
        return False, f".env 備份失敗：{out}"

    # 移除舊的 API_SERVER 行，再 append 新的
    remove_cmd = (
        f"grep -v '^API_SERVER_' {q_env} | grep -v '^GATEWAY_ALLOW_ALL_USERS' > {q_env}.tmp 2>/dev/null; "
        f"mv {q_env}.tmp {q_env} 2>/dev/null; "
        f"echo 'API_SERVER_ENABLED=true' >> {q_env}; "
        f"echo 'API_SERVER_KEY={GATEWAY_API_KEY}' >> {q_env}; "
        f"echo 'API_SERVER_HOST={GATEWAY_API_HOST}' >> {q_env}; "
        f"echo 'API_SERVER_PORT={GATEWAY_API_PORT}' >> {q_env}; "
        f"echo 'GATEWAY_ALLOW_ALL_USERS=true' >> {q_env}; "
        f"echo __ENV_OK__"
    )
    out, err = _ssh_run(ssh_client, remove_cmd)
    if "__ENV_OK__" not in out:
        return False, f".env API_SERVER 寫入失敗：{err or out}"
    return True, f"已備份 .env 並寫入 API_SERVER 設定（port={GATEWAY_API_PORT}）"


def _restore_gateway_env(ssh_client):
    """從 .gatewaytest.bak 還原 .env。"""
    env_path = f"{HERMES_HOME}/.env"
    q_env = shlex.quote(env_path)
    q_bak = shlex.quote(env_path + ".gatewaytest.bak")
    out, err = _ssh_run(ssh_client,
        f"if [ -f {q_bak} ]; then mv -f {q_bak} {q_env} && echo RESTORED; else echo NOBAK; fi")
    if "RESTORED" in out:
        return "已從 .gatewaytest.bak 還原 .env"
    return f"⚠ .env 還原可能失敗：{err or out}"


def switch_gateway_model(ssh_client, model):
    """
    修改 config.yaml 的 model.default 為指定模型（gateway 模式下切換模型用）。
    ⚠ config.yaml 備份由 _ensure_config_backup() 統一管理，此處只改 model.default。
    回傳 (ok, message)。
    """
    py = (
        "import yaml, json\n"
        f"cfg = {json.dumps(HERMES_CONFIG)}\n"
        "d = yaml.safe_load(open(cfg))\n"
        f"d.setdefault('model', {{}})['default'] = {json.dumps(model)}\n"
        "yaml.safe_dump(d, open(cfg, 'w'), allow_unicode=True, sort_keys=False)\n"
        f"print('OK model=%s' % {json.dumps(model)})\n"
    )
    out, err = _ssh_run(ssh_client,
        f"{shlex.quote(HERMES_VENV_PY)} - <<'__PY__'\n{py}__PY__")
    if "OK model=" in out:
        return True, f"已切換 config.yaml model.default → {model}"
    return False, f"切換模型失敗：{err or out}"


def start_hermes_gateway(ssh_client):
    """
    在 Hermes 主機上背景啟動 hermes gateway，等待 API server 就緒。
    回傳 (ok, message)。
    """
    # 先確保沒有殘留的 gateway 進程
    _ssh_run(ssh_client, "pkill -f 'hermes gateway' 2>/dev/null || true", timeout=5)
    time.sleep(1)

    # 背景啟動 gateway（nohup + 重導 stdout/stderr）
    gw_log = f"{HERMES_HOME}/logs/gateway_test.log"
    start_cmd = (
        f"nohup {shlex.quote(HERMES_BIN)} gateway "
        f"> {shlex.quote(gw_log)} 2>&1 & "
        f"echo $!"
    )
    pid_out, err = _ssh_run(ssh_client, start_cmd, timeout=10)
    pid = pid_out.strip().split()[-1] if pid_out.strip() else ""
    if not pid.isdigit():
        return False, f"gateway 啟動失敗（PID 取不到）：{err or pid_out}"

    # 輪詢等待 API server 就緒（health check）
    api_url = f"http://127.0.0.1:{GATEWAY_API_PORT}/v1/models"
    for i in range(int(GATEWAY_STARTUP_TIMEOUT / GATEWAY_HEALTH_INTERVAL)):
        time.sleep(GATEWAY_HEALTH_INTERVAL)
        check_out, _ = _ssh_run(ssh_client,
            f"curl -s -o /dev/null -w '%{{http_code}}' "
            f"-H 'Authorization: Bearer {GATEWAY_API_KEY}' "
            f"'{api_url}' 2>/dev/null || echo 000", timeout=5)
        code = check_out.strip()[-3:] if check_out.strip() else "000"
        if code == "200":
            return True, f"gateway 已啟動（PID={pid}，API 端口={GATEWAY_API_PORT}）"

    # 超時：嘗試讀取 log 尾端協助診斷
    tail_out, _ = _ssh_run(ssh_client, f"tail -20 {shlex.quote(gw_log)} 2>/dev/null")
    return False, (f"gateway 啟動逾時（{GATEWAY_STARTUP_TIMEOUT}s）。"
                   f"PID={pid}，最後 log：\n{tail_out}")


def stop_hermes_gateway(ssh_client):
    """關閉 hermes gateway 進程。回傳 message 字串。"""
    out, _ = _ssh_run(ssh_client,
        "pkill -f 'hermes gateway' 2>/dev/null && echo KILLED || echo NOPROC", timeout=10)
    time.sleep(1)
    if "KILLED" in out:
        return "已關閉 hermes gateway 進程"
    return "gateway 進程未找到（可能已自行結束）"


def restart_hermes_gateway(ssh_client):
    """重啟 gateway（用於切換模型後重新載入 config）。回傳 (ok, message)。"""
    stop_msg = stop_hermes_gateway(ssh_client)
    time.sleep(1)
    ok, start_msg = start_hermes_gateway(ssh_client)
    return ok, f"{stop_msg}；{start_msg}"


def run_gateway_hermes_test(ssh_client, model, prompt):
    """
    透過 Hermes Gateway API 送請求（取代 run_remote_hermes_test 的 CLI 模式）。
    使用 SSH 在遠端用 curl 打本機 API（避免 SSH 端口轉發問題）。
    回傳格式與 run_remote_hermes_test() 一致：
      {"sent_payload", "raw_stdout", "raw_stderr", "response", "elapsed_s", "error"}
    """
    api_url = f"http://127.0.0.1:{GATEWAY_API_PORT}/v1/chat/completions"
    payload = {
        "model": "hermes-agent",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }
    payload_json = json.dumps(payload, ensure_ascii=False)

    # 用遠端 curl 送請求，前後取時戳計時
    curl_cmd = (
        f"S=$({HERMES_EPOCH_NS}); "
        f"curl -s -X POST '{api_url}' "
        f"-H 'Authorization: Bearer {GATEWAY_API_KEY}' "
        f"-H 'Content-Type: application/json' "
        f"-d {shlex.quote(payload_json)}; "
        f"E=$({HERMES_EPOCH_NS}); "
        f"printf '\\n__ELAPSED_NS__%s\\n' \"$((E-S))\""
    )

    result = {"sent_payload": curl_cmd, "raw_stdout": "", "raw_stderr": "",
              "response": "", "elapsed_s": None, "error": None, "usage": None}

    try:
        stdin, stdout, stderr = ssh_client.exec_command(curl_cmd, timeout=CMD_TIMEOUT)
        result["raw_stdout"] = stdout.read().decode("utf-8", errors="ignore")
        result["raw_stderr"] = stderr.read().decode("utf-8", errors="ignore").strip()
    except Exception as e:
        result["error"] = f"Gateway API 呼叫失敗: {e}"
        return result

    raw_out = result["raw_stdout"]
    # 切出計時標記
    response_text, elapsed_s = _split_elapsed(raw_out)
    result["elapsed_s"] = elapsed_s

    # 嘗試解析 OpenAI 格式回應
    try:
        api_resp = json.loads(_extract_json(response_text))
        if isinstance(api_resp, dict):
            # 標準 OpenAI 回應格式
            choices = api_resp.get("choices", [])
            if choices:
                msg = choices[0].get("message", {})
                content = msg.get("content", "")
                result["response"] = content.strip()
                # gateway 模式：token 統計直接取自回應的 usage（sessions export 只認 cli source）
                if isinstance(api_resp.get("usage"), dict):
                    result["usage"] = api_resp["usage"]
            elif "error" in api_resp:
                result["error"] = f"API 回傳錯誤：{api_resp['error']}"
            else:
                result["response"] = response_text
        else:
            result["response"] = response_text
    except (json.JSONDecodeError, TypeError):
        # 非 JSON 回應（可能是純文字或錯誤）
        result["response"] = response_text

    if not result["response"] and not result["error"]:
        result["error"] = f"Gateway API 無有效回應。raw: {raw_out[:500]}"

    return result


# ==================== 統計輔助 ====================
def _avg(values):
    return (sum(values) / len(values)) if values else 0.0


def summarize_model(cases):
    """
    彙整單一模型（含其所有案例 runs）的統計。
    平均與指標計算會排除標記為冷啟動 (is_cold == True) 的 run。
    """
    all_runs = [r for c in cases.values() for r in c["runs"]]
    warm_valid = []
    cold_runs = []
    for r in all_runs:
        if r.get("is_cold"):
            cold_runs.append(r)
        else:
            if not r.get("failed"):
                warm_valid.append(r)

    # 準確率/合法JSON率：以「熱身後」全部次數為母數（含答錯，但不含冷啟動與失敗）
    warm_all = [r for r in all_runs if not r.get("is_cold")]
    denom = len(warm_all) if warm_all else 1
    correct_n = sum(1 for r in warm_all if r.get("correct"))
    validjson_n = sum(1 for r in warm_all if r.get("valid_json"))

    # 一致性率：每案例「熱身後」最常見輸出佔比，再對所有案例平均
    consistencies = []
    for c in cases.values():
        outs = [r["response"] for r in c["runs"]
                if not r.get("is_cold") and not r.get("failed")]
        if outs:
            top = max(set(outs), key=outs.count)
            consistencies.append(outs.count(top) / len(outs))
    consistency = _avg(consistencies)

    return {
        "accuracy": correct_n / denom,
        "valid_json_rate": validjson_n / denom,
        "consistency": consistency,
        "avg_total": _avg([r["total_duration"] for r in warm_valid]),
        "cold_total": _avg([r["total_duration"] for r in cold_runs if not r.get("failed")]),
        "total_runs": len(all_runs),
        "warm_valid_runs": len(warm_valid),
        "cold_runs": len(cold_runs),
    }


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


def _disp(s):
    """圖表字型缺 ≤ / ↔ 字符會變成方框，顯示前換成相容寫法。"""
    return s.replace("≤", "<=").replace("↔", "vs")


def _acc_band(acc_pct):
    """準確率(%) → 分色級距標籤。100 / 80~99 / 60~80 / <60。"""
    if acc_pct >= 100:
        return "100%"
    if acc_pct >= 80:
        return "80~99%"
    if acc_pct >= 60:
        return "60~80%"
    return "<60%"


def _safe_model_name(model):
    """模型 tag → 檔名安全字串（: / 換成 _）。"""
    return model.replace(":", "_").replace("/", "_")


def generate_chart(summary, models, title, chart_filename):
    """
    單一大小組別的雙子圖（皆以「熱身後平均」為準）：
      (1) 該組各模型「平均端到端時間(長條)」+「準確率(折線)」
      (2) 該組各模型「時間 ↔ 準確率」散點（左上角最佳）
    summary: dict[model] -> 統計 dict；models: 要畫的模型子集。
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None
    models = [m for m in models if m in summary]
    if not models:
        return None

    fig, (ax_a, ax_c) = plt.subplots(1, 2, figsize=(max(16, 0.85 * len(models)), 7))
    fig.suptitle(_disp(f"Pi5 Hermes AI Home — {title}: End-to-End Speed vs Accuracy"),
                 fontsize=15, fontweight="bold")

    a_time = [summary[m]["avg_total"] for m in models]
    a_acc = [summary[m]["accuracy"] * 100 for m in models]
    x = list(range(len(models)))
    bars = ax_a.bar(x, a_time, color="#4C72B0", width=0.55, label="Avg end-to-end time (s)")
    ax_a.set_ylabel("Avg end-to-end time (s)", color="#4C72B0")
    ax_a.tick_params(axis="y", labelcolor="#4C72B0")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(models, rotation=20, ha="right", fontsize=9)
    ax_a.set_title(_disp(f"Per-model ({title}, Pi5 Hermes end-to-end)"), fontsize=11)
    for i, v in enumerate(a_time):
        ax_a.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color="#4C72B0")

    ax_a2 = ax_a.twinx()
    ln = ax_a2.plot(x, a_acc, color="#C44E52", marker="o", linewidth=2, label="Accuracy (%)")
    ax_a2.set_ylabel("Accuracy (%)", color="#C44E52")
    ax_a2.set_ylim(0, 105)
    ax_a2.tick_params(axis="y", labelcolor="#C44E52")
    for i, v in enumerate(a_acc):
        ax_a2.text(i, v, f"{v:.0f}%", ha="center", va="bottom", fontsize=8, color="#C44E52")
    ax_a.legend([bars, ln[0]], [bars.get_label(), ln[0].get_label()], loc="upper right", fontsize=8)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)

    for m in models:
        ax_c.scatter(summary[m]["avg_total"], summary[m]["accuracy"] * 100, s=90, alpha=0.85)
        ax_c.annotate(m, (summary[m]["avg_total"], summary[m]["accuracy"] * 100),
                      fontsize=8, xytext=(5, 5), textcoords="offset points")
    ax_c.set_xlabel("Avg end-to-end time (s) — lefter is faster")
    ax_c.set_ylabel("Accuracy (%) — higher is better")
    ax_c.set_ylim(0, 105)
    ax_c.set_title("Speed vs Accuracy trade-off (top-left is best)", fontsize=11)
    ax_c.grid(linestyle="--", alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def generate_combined_chart(summary, models, model_to_group, chart_filename):
    """
    整合圖（全部模型一張）：
      (左) 水平長條：準確率由高到低排序，長條顏色 = 所屬大小組
      (右) 散點：x=平均端到端時間、y=準確率，顏色=組、標模型名（速度↔準確率權衡）
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None
    rows = [(m, model_to_group.get(m, "?"), summary[m]["accuracy"] * 100, summary[m]["avg_total"])
            for m in models if m in summary]
    if not rows:
        return None

    fig, (ax_bar, ax_sc) = plt.subplots(1, 2, figsize=(17, max(6, 0.42 * len(rows))))
    fig.suptitle(f"Pi5 Hermes AI Home — All {len(rows)} models combined (end-to-end)",
                 fontsize=15, fontweight="bold")

    rows_bar = sorted(rows, key=lambda r: r[2])  # low→high so barh puts highest on top
    names = [r[0] for r in rows_bar]
    accs = [r[2] for r in rows_bar]
    cols = [GROUP_COLORS.get(r[1], "#888888") for r in rows_bar]
    y = list(range(len(names)))
    ax_bar.barh(y, accs, color=cols)
    ax_bar.set_yticks(y)
    ax_bar.set_yticklabels(names, fontsize=8)
    ax_bar.set_xlabel("Accuracy (%)")
    ax_bar.set_xlim(0, 105)
    ax_bar.set_title("Accuracy ranking (color = size group)", fontsize=11)
    for i, v in enumerate(accs):
        ax_bar.text(v + 1, i, f"{v:.0f}%", va="center", fontsize=7)
    ax_bar.grid(axis="x", linestyle="--", alpha=0.4)

    seen = set()
    for m, g, acc, t in rows:
        label = _disp(g) if g not in seen else None
        seen.add(g)
        ax_sc.scatter(t, acc, s=70, color=GROUP_COLORS.get(g, "#888888"), alpha=0.85, label=label)
        ax_sc.annotate(m, (t, acc), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
    ax_sc.set_xlabel("Avg end-to-end time (s) — lefter is faster")
    ax_sc.set_ylabel("Accuracy (%) — higher is better")
    ax_sc.set_ylim(0, 105)
    ax_sc.set_title("Speed vs Accuracy (top-left is best)", fontsize=11)
    ax_sc.legend(title="Size group", fontsize=8)
    ax_sc.grid(linestyle="--", alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def generate_overview_chart(summary, models, chart_filename):
    """全部模型整合圖（依準確率分 4 色，柱狀圖與散點同步上色）：
      (左) 柱=平均端到端時間、顏色=準確率級距；折線標出準確率，標記同色
      (右) 散點 時間 vs 準確率，顏色=準確率級距
    """
    plt = _setup_matplotlib()
    if plt is None:
        return None
    from matplotlib.patches import Patch

    models = [m for m in models if m in summary]
    if not models:
        return None

    times = [summary[m]["avg_total"] for m in models]
    accs = [summary[m]["accuracy"] * 100 for m in models]
    cols = [ACC_BAND_COLORS[_acc_band(a)] for a in accs]

    fig, (ax_a, ax_c) = plt.subplots(1, 2, figsize=(max(16, 0.85 * len(models)), 7))
    fig.suptitle("Pi5 Hermes AI Home — All models (accuracy bands: 100% / 80-99% / 60-80% / <60%)",
                 fontsize=15, fontweight="bold")
    band_handles = [Patch(facecolor=c, label=b) for b, c in ACC_BAND_COLORS.items()]

    x = list(range(len(models)))
    ax_a.bar(x, times, color=cols, width=0.62)
    ax_a.set_ylabel("Avg end-to-end time (s)")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(models, rotation=40, ha="right", fontsize=7)
    ax_a.set_title("Per-model: time bars (color = accuracy band) + accuracy line", fontsize=10)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)

    ax_a2 = ax_a.twinx()
    ax_a2.plot(x, accs, color="#888888", linewidth=1.0, zorder=1)
    ax_a2.scatter(x, accs, color=cols, s=42, zorder=2, edgecolors="white", linewidths=0.5)
    ax_a2.set_ylabel("Accuracy (%)")
    ax_a2.set_ylim(0, 105)
    ax_a.legend(handles=band_handles, title="Accuracy band", loc="upper left", fontsize=8)

    for m, t, a in zip(models, times, accs):
        ax_c.scatter(t, a, color=ACC_BAND_COLORS[_acc_band(a)], s=72, alpha=0.9,
                     edgecolors="white", linewidths=0.5)
        ax_c.annotate(m, (t, a), fontsize=6.5, xytext=(3, 3), textcoords="offset points")
    ax_c.set_xlabel("Avg end-to-end time (s) — lefter is faster")
    ax_c.set_ylabel("Accuracy (%) — higher is better")
    ax_c.set_ylim(0, 105)
    ax_c.set_title("Speed vs Accuracy (color = accuracy band, top-left is best)", fontsize=10)
    ax_c.legend(handles=band_handles, title="Accuracy band", fontsize=8)
    ax_c.grid(linestyle="--", alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def generate_model_compare_chart(summary, model, cases, chart_filename):
    """單一模型一張圖（Hermes 無 profile 維度，改看暖機/冷啟動與 token/turns）：
      (左) 準確率(折線) + 暖機/冷啟動端到端時間(柱)
      (右) 平均輸入/輸出 tokens(柱) + 平均 turns(折線)
    """
    plt = _setup_matplotlib()
    if plt is None or model not in summary:
        return None
    s = summary[model]
    tok = _token_aggregate(cases) or {}

    fig, (ax_a, ax_t) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle(f"{model} — end-to-end time / accuracy / tokens", fontsize=14, fontweight="bold")

    # ---- left: warm vs cold time (bars) + accuracy (line) ----
    labels = ["Warm avg", "Cold start"]
    times = [s["avg_total"], s["cold_total"]]
    xi = list(range(len(labels)))
    bars = ax_a.bar(xi, times, color=["#4C72B0", "#9ec3e6"], width=0.5, label="End-to-end time (s)")
    ax_a.set_ylabel("End-to-end time (s)", color="#4C72B0")
    ax_a.tick_params(axis="y", labelcolor="#4C72B0")
    ax_a.set_xticks(xi)
    ax_a.set_xticklabels(labels)
    ax_a.set_title("Time + Accuracy", fontsize=11)
    ax_a.grid(axis="y", linestyle="--", alpha=0.4)
    for i, v in enumerate(times):
        ax_a.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color="#4C72B0")
    ax_a2 = ax_a.twinx()
    ln = ax_a2.plot([0, 1], [s["accuracy"] * 100] * 2, color="#C44E52", marker="o",
                    linewidth=2, label="Accuracy (%)")
    ax_a2.set_ylabel("Accuracy (%)", color="#C44E52")
    ax_a2.tick_params(axis="y", labelcolor="#C44E52")
    ax_a2.set_ylim(0, 105)
    ax_a2.text(0.5, s["accuracy"] * 100, f"{s['accuracy']*100:.0f}%", ha="center",
               va="bottom", fontsize=9, color="#C44E52")
    ax_a.legend([bars, ln[0]], [bars.get_label(), ln[0].get_label()], loc="upper right", fontsize=8)

    # ---- right: input/output tokens (bars) + turns (line) ----
    tl = ["Input tokens", "Output tokens", "Cache read"]
    tv = [tok.get("input_tokens", 0), tok.get("output_tokens", 0), tok.get("cache_read_tokens", 0)]
    ti = list(range(len(tl)))
    b2 = ax_t.bar(ti, tv, color="#2e9e4f", width=0.5, label="Avg tokens")
    ax_t.set_ylabel("Avg tokens", color="#2e9e4f")
    ax_t.tick_params(axis="y", labelcolor="#2e9e4f")
    ax_t.set_xticks(ti)
    ax_t.set_xticklabels(tl)
    ax_t.set_title("Per-call tokens + turns", fontsize=11)
    ax_t.grid(axis="y", linestyle="--", alpha=0.4)
    for i, v in enumerate(tv):
        ax_t.text(i, v, f"{v:.0f}", ha="center", va="bottom", fontsize=8, color="#2e9e4f")
    ax_t2 = ax_t.twinx()
    turns = tok.get("turns", 0)
    l2 = ax_t2.plot(ti, [turns] * len(ti), color="#7a5195", marker="o", linewidth=2, label="Avg turns")
    ax_t2.set_ylabel("Avg turns", color="#7a5195")
    ax_t2.tick_params(axis="y", labelcolor="#7a5195")
    ax_t2.set_ylim(0, max(2, turns + 1))
    ax_t.legend([b2, l2[0]], [b2.get_label(), l2[0].get_label()], loc="upper right", fontsize=8)

    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(chart_filename, dpi=120)
    plt.close(fig)
    return chart_filename


def _token_aggregate(cases):
    """彙整單一模型「熱身後成功 run」的 token/turns 平均（只計有擷取到 token 的 run）。"""
    rows = [r for c in cases.values() for r in c["runs"]
            if not r.get("is_cold") and not r.get("failed") and r.get("input_tokens") is not None]
    if not rows:
        return None
    n = len(rows)
    def avg(key):
        vals = [r[key] for r in rows if r.get(key) is not None]
        return (sum(vals) / len(vals)) if vals else 0.0
    return {
        "n": n,
        "input_tokens": avg("input_tokens"), "output_tokens": avg("output_tokens"),
        "cache_read_tokens": avg("cache_read_tokens"),
        "turns": avg("turns"), "tool_calls": avg("tool_calls"), "api_calls": avg("api_calls"),
    }


def write_speed_analysis(path, summary, results, mac_env, mac_metrics, prompt_size_path):
    """產生可掃讀的速度分析報告 speed_analysis.md：瓶頸判讀 + 排序建議。"""
    ps_text = ""
    if prompt_size_path and os.path.exists(prompt_size_path):
        with open(prompt_size_path, "r", encoding="utf-8") as f:
            ps_text = f.read().strip()

    L = []
    L.append("# Pi5 Hermes AI Home — 速度最佳化分析")
    L.append(f"\n產生時間：{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}　|　"
             f"鏈路：Pi5 (Hermes CLI) → Mac Ollama")
    L.append("\n> 註：本報告只「記錄現狀並分析」，未做 A/B 加速實驗；下列槓桿的省時為依擷取資料估算，"
             "標★者建議後續實測確認。")

    # 1) 端到端時間 + token
    L.append("\n## 1. 各模型：端到端時間與每呼叫 token")
    L.append("\n| 模型 | 暖機平均(s) | 冷啟動(s) | 準確率 | 輸入tokens | 輸出tokens | 快取讀取 | turns | tool calls | API呼叫 |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for m, s in summary.items():
        t = _token_aggregate(results[m]) or {}
        def g(k):
            return f"{t[k]:.0f}" if t.get(k) is not None else "—"
        L.append(f"| {m} | {s['avg_total']:.2f} | {s['cold_total']:.2f} | {s['accuracy']*100:.0f}% | "
                 f"{g('input_tokens')} | {g('output_tokens')} | {g('cache_read_tokens')} | "
                 f"{g('turns')} | {g('tool_calls')} | {g('api_calls')} |")

    # 2) Prompt 預算
    L.append("\n## 2. 固定 Prompt 預算（每次呼叫都要 prefill）")
    L.append("\n```\n" + (ps_text or "(無 prompt-size 資料)") + "\n```")

    # 3) Mac 端 prefill/decode + 調校
    L.append("\n## 3. Mac Ollama 端：prefill / decode 與調校現況")
    if mac_metrics:
        mm = mac_metrics
        L.append(f"\n- 來自 Pi5 的 `/v1/chat/completions` 請求數：**{mm['n_requests_from_pi5']}**"
                 f"（print_timing 段：{mm['n_print_timing']}）")
        L.append(f"- **Prefill**：平均 {mm['prefill_tokens_avg']:.0f} tokens（最大 {mm['prefill_tokens_max']}），"
                 f"平均 {mm['prefill_tps_avg']:.0f} tok/s；其中 **{mm['cache_hit_requests']}** 次 prompt eval≤1（前綴快取命中）")
        L.append(f"- **Decode**：平均 {mm['decode_tokens_avg']:.0f} tokens（最大 {mm['decode_tokens_max']}），"
                 f"平均 {mm['decode_ms_avg']:.0f} ms、{mm['decode_tps_avg']:.1f} tok/s")
        L.append(f"- `n_ctx_slot`（KV 視窗）：**{mm['n_ctx_slot']}**　|　GIN 平均總時間：{mm['gin_total_s_avg']:.2f}s")
    else:
        L.append("\n(未擷取到 Mac server.log 指標)")
    if mac_env:
        L.append("\n調校與環境：")
        for title, body in mac_env:
            first = body.splitlines()[0] if body else ""
            if title.startswith("Ollama 調校"):
                L.append(f"- **{title}**:")
                for ln in body.splitlines():
                    L.append(f"    - {ln}")
            else:
                L.append(f"- {title}: {first}")

    # 4) 瓶頸判讀（依實際擷取數字）
    L.append("\n## 4. 瓶頸判讀（依本次實測）")
    pf_time = dc_time = None
    if mac_metrics and mac_metrics.get("prefill_tps_avg"):
        mm = mac_metrics
        pf_time = (mm["prefill_tokens_avg"] / mm["prefill_tps_avg"]) if mm["prefill_tps_avg"] else 0.0
        dc_time = mm["decode_ms_avg"] / 1000.0
        bigger = "decode（生成）" if dc_time >= pf_time else "prefill（前綴）"
        L.append(f"\n1. **暖機後主成本是 {bigger}**：實測 prefill 平均 {mm['prefill_tokens_avg']:.0f} tok"
                 f"（估 ~{pf_time:.1f}s）vs decode 平均 {mm['decode_tokens_avg']:.0f} tok（~{dc_time:.1f}s）。"
                 f"輸出 JSON 只需 ~30 tok，但 agent 實際生成 {mm['decode_tokens_avg']:.0f} tok（含說明文字）。")
        L.append(f"2. **前綴快取有效**：{mm['cache_hit_requests']}/{mm['n_requests_from_pi5']} 次 prompt eval≤1 token（KV 重用），"
                 f"所以暖機後 prefill 便宜；但**冷啟動/換 prompt 要重算整段固定 prompt（實測 input ~"
                 f"{(_token_aggregate(next(iter(results.values())))or{}).get('input_tokens',0):.0f} tok，約 66KB 文字）**。")
    else:
        L.append("\n1. **固定大 Prompt + agent 生成**：system+skills+工具 schema ≈ 66KB（實測 input 數見上表），"
                 "每次呼叫都附帶；輸出 JSON 雖小但 agent 常多生成說明文字。（本次無 Mac 指標，無法拆 prefill/decode）")
    L.append("3. **每次 `hermes -z` 都是冷進程**：agent.log 顯示每呼叫都重掃所有外掛（~0.9s+）才開始 LLM。")
    L.append("4. **可能多輪**：見上表 turns / API呼叫；turns>1 代表一次指令觸發多次 LLM 來回，時間加倍。")

    L.append("\n## 5. 最佳化槓桿（依預期效益排序）")
    L.append("\n1. ★**降低 decode/限制輸出**：要求「只輸出 JSON、勿任何解釋」或用更小 `max_tokens`／停止序列；"
             "暖機後 decode 是主成本，直接砍生成量最有感。")
    L.append("2. ★**精簡工具 schema**：28 tools≈48KB 是固定 prompt 大頭，冷啟動/換 prompt 時要全量 prefill。"
             "用 `-t` 限縮 toolsets（如只留必要）可大幅降冷啟動成本。")
    L.append("3. ★**讓 Hermes 常駐 + 模型 keep-alive**：常駐（gateway/daemon）省掉每次 CLI 外掛重掃；"
             "搭配 `OLLAMA_KEEP_ALIVE` 讓模型不卸載、維持前綴快取，避免每次回到冷啟動。")
    L.append("4. **縮短系統提示與 skills index**（~24KB）：精簡 SOUL.md / 關閉用不到的 skills 索引。")
    L.append("5. **Mac 端 Ollama 調校**：本次 `OLLAMA_FLASH_ATTENTION / KV_CACHE_TYPE / KEEP_ALIVE` 多為未設定（見上）；"
             "建議設 `FLASH_ATTENTION=1`、`KV_CACHE_TYPE=q8_0`、`KEEP_ALIVE=30m`，並評估下調 `context_length`(現 64K) 降 KV。")
    L.append("6. **雙層架構**：簡單意圖直連 Ollama（~1.3s），只有複雜任務才走 Hermes。")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return path


def main():
    print("=" * 60)
    print("   Pi5 Hermes 端到端評估程式（速度 + 準確率 + 多模型）")
    print("=" * 60)

    # 設定標準輸出為 UTF-8 避免 Windows 命令提示字元 (CP950) 因 Emoji 造成崩潰
    if sys.platform.startswith("win"):
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

    # 連接 SSH（Pi5）
    print(f"\n正在連線到 Pi5 {SSH_USER}@{SSH_HOST}:{SSH_PORT}...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        ssh.connect(SSH_HOST, port=SSH_PORT, username=SSH_USER, password=SSH_PASS, timeout=15)
        print("SSH 連線成功！\n")
    except Exception as e:
        print("SSH 連線失敗！請檢查 IP、帳號、密碼或網路連線。")
        print(f"錯誤詳情: {e}")
        sys.exit(1)

    # ---- Blank Slate 狀態蒐集（連線後、改動 SOUL.md 前先抓「原始」狀態）----
    print("正在蒐集 Hermes Blank Slate 狀態...")
    blank_slate = collect_blank_slate(ssh)
    print("Blank Slate（無 Skills / 無 Tools，僅基本檔案讀寫）：")
    for k, v in blank_slate.items():
        first_line = v.splitlines()[0] if v else ""
        print(f"  - {k}: {first_line}")

    # ---- 備份並寫入 SOUL.md（系統提示詞）----
    print("\n正在備份並寫入 SOUL.md（系統提示詞）...")
    soul_ok, soul_msg = backup_and_write_soul(ssh, SOUL_PATH, SYSTEM_PROMPT)
    print(f"  {soul_msg}")
    if not soul_ok:
        print("⚠ 因 SOUL.md 處理失敗而中止（避免污染未備份的設定）。")
        ssh.close()
        sys.exit(1)

    # 預先產生時間戳並建立「本次測試資料夾」，所有產出（報表/CSV/圖表/Hermes log）都放進去
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = f"{timestamp}_hermes_test"
    os.makedirs(out_dir, exist_ok=True)
    print(f"\n本次測試輸出資料夾：{out_dir}{os.sep}")

    # ---- 開啟 Hermes DEBUG log 並記錄擷取起點 ----
    config_modified = False   # 只要動過 config.yaml（log 等級 / force-JSON）就在 finally 還原
    log_start = {}
    log_enabled = False
    if CAPTURE_HERMES_LOGS:
        print("\n正在開啟 Hermes DEBUG log ...")
        log_ok, log_msg = enable_hermes_debug_logging(ssh)
        print(f"  {log_msg}")
        if log_ok:
            log_enabled = True
            config_modified = True
            log_start = mark_log_start(ssh)
            print(f"  log 擷取起點：{log_start}")
        else:
            print("  ⚠ 無法開啟 DEBUG log，將繼續測試但不擷取 Hermes log。")

    # ---- 強制 JSON 輸出（暫時切 provider + extra_body；測試後還原）----
    if FORCE_JSON_OUTPUT:
        print("\n正在套用 force-JSON 設定（暫時，測試後還原）...")
        fj_ok, fj_msg = apply_force_json(ssh, MODELS)
        print(f"  {fj_msg}")
        if fj_ok:
            config_modified = True
        else:
            print("  ⚠ force-JSON 套用失敗，將以原設定繼續測試。")

    # ---- 連線 Mac Ollama：建 `-64k` 變體（導入）→ 蒐集調校現況、記 server.log 起點 ----
    mac_ssh = None
    mac_env = []
    mac_log_start_line = 0
    mac_metrics = {}
    variant_msg = "(未連線 Mac，未處理 -64k 變體)"
    ollama_tuning_originals = {}   # 方案 B：Ollama 調校旗標原始值（供還原用）
    ollama_tuning_applied = False
    if CAPTURE_MAC_OLLAMA:
        print(f"\n正在連線 Mac Ollama {MAC_USER}@{MAC_HOST} 以建立變體、擷取 prefill/decode 與調校...")
        try:
            mac_ssh = paramiko.SSHClient()
            mac_ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            mac_ssh.connect(MAC_HOST, port=MAC_PORT, username=MAC_USER, password=MAC_PASS, timeout=15)
            print("  正在確保 Mac 上 -64k 變體存在（導入模型）...")
            v_ok, variant_msg = ensure_mac_model_variants(mac_ssh, MODELS)
            print(f"  {variant_msg}")
            if not v_ok:
                print("  ⚠ 部分變體未就緒，相關模型在 Hermes 64K 閘門可能失敗（仍會繼續測試以記錄）。")
            mac_env = collect_mac_ollama_env(mac_ssh)
            mac_log_start_line = mac_log_start(mac_ssh)
            print(f"  Mac 連線成功；server.log 起點行：{mac_log_start_line}")
        except Exception as e:
            print(f"  ⚠ Mac 連線/擷取失敗，將略過 Mac 端資料：{e}")
            mac_ssh = None

    # ---- 方案 B：Ollama 環境調校（測試後還原）----
    if APPLY_OLLAMA_TUNING and mac_ssh is not None:
        print("\n正在套用 Ollama 環境調校（方案 B）...")
        t_ok, t_msg, ollama_tuning_originals = apply_ollama_tuning(mac_ssh)
        print(f"  {t_msg}")
        if t_ok:
            ollama_tuning_applied = True
            # 重新蒐集調校狀態（套用後）以記錄到報表
            mac_env = collect_mac_ollama_env(mac_ssh)
            mac_log_start_line = mac_log_start(mac_ssh)  # Ollama 重啟後 log 位置可能變
        else:
            print("  ⚠ Ollama 調校套用失敗，將以原設定繼續測試。")

    # results[model][case_name] = {"prompt", "gold", "runs":[...]}
    results = {}
    # 第個案例測 4 次，其餘測 3 次
    runs_per_model = (len(TEST_CASES) - 1) * 3 + 4
    total_runs = len(MODELS) * runs_per_model
    current_run_idx = 0
    saved_log_files = []
    sessions = []
    gateway_started = False    # 方案 A：gateway 是否已啟動
    gateway_env_set = False    # 方案 A：.env 是否已修改

    # ---- 方案 A：Gateway 常駐模式前置設定 ----
    HERMES_MODE_EFFECTIVE = HERMES_MODE  # 預設沿用使用者設定
    if HERMES_MODE == "gateway":
        print("\n========== 方案 A：Gateway 常駐 API 模式 ==========")
        print("正在設定 .env（API_SERVER）...")
        env_ok, env_msg = _setup_gateway_env(ssh)
        print(f"  {env_msg}")
        if env_ok:
            gateway_env_set = True
        else:
            print("  ⚠ .env 設定失敗，退回 CLI 模式。")
            HERMES_MODE_EFFECTIVE = "cli"

    try:
        for model in MODELS:
            results[model] = {}
            print(f"\n=== 模型: {model} ===")

            # 方案 A：Gateway 模式下，每換模型需切換 config.yaml → 重啟 gateway
            if HERMES_MODE_EFFECTIVE == "gateway":
                print(f"  [Gateway] 切換模型 → {model}")
                sw_ok, sw_msg = switch_gateway_model(ssh, model)
                print(f"    {sw_msg}")
                if sw_ok:
                    gw_ok, gw_msg = restart_hermes_gateway(ssh)
                    print(f"    {gw_msg}")
                    if gw_ok:
                        gateway_started = True
                    else:
                        print(f"    ⚠ gateway 啟動失敗，此模型退回 CLI 模式")
                        gateway_started = False
                else:
                    print(f"    ⚠ 模型切換失敗，此模型退回 CLI 模式")
                    gateway_started = False

            for idx, (case_name, prompt, gold) in enumerate(TEST_CASES):
                results[model][case_name] = {"prompt": prompt, "gold": gold, "runs": []}
                print(f"  [{case_name}] 「{prompt}」")

                runs_to_do = 4 if idx == 0 else 3
                for run_i in range(1, runs_to_do + 1):
                    current_run_idx += 1
                    is_cold = (idx == 0 and run_i == 1)
                    cold_tag = " (冷啟動)" if is_cold else ""
                    print(f"     -> 第 {run_i}/{runs_to_do} 次{cold_tag} "
                          f"(總進度 {current_run_idx}/{total_runs})... ", end="", flush=True)

                    run_data = None
                    last_call = None
                    last_err = None
                    for attempt in range(1, MAX_RETRIES + 1):
                        wall_start = time.time()
                        # 依模式選擇 CLI 或 Gateway API
                        if HERMES_MODE_EFFECTIVE == "gateway" and gateway_started:
                            call = run_gateway_hermes_test(ssh, model, prompt)
                        else:
                            call = run_remote_hermes_test(ssh, model, prompt)
                        wall_end = time.time()
                        last_call = call

                        if call["error"] is None and call["response"]:
                            # 優先用 Pi5 端計時；取不到才退回本機牆鐘
                            total_duration = call["elapsed_s"]
                            if total_duration is None:
                                total_duration = wall_end - wall_start
                            score = score_response(call["response"], gold)

                            run_data = {
                                "run_number": run_i,
                                "is_cold": is_cold,
                                "prompt": prompt,
                                "response": call["response"],
                                "total_duration": total_duration,
                                "valid_json": score["valid_json"],
                                "correct": score["correct"],
                                "attempts": attempt,
                                "sent_payload": call["sent_payload"],
                                "raw_stdout": call["raw_stdout"],
                                "raw_stderr": call["raw_stderr"],
                                "error": None,
                            }
                            # gateway 模式：token 直接帶入（cache_read/turns API 不提供 → None）
                            usage = call.get("usage")
                            if isinstance(usage, dict):
                                run_data["input_tokens"] = usage.get("prompt_tokens")
                                run_data["output_tokens"] = usage.get("completion_tokens")
                            break

                        last_err = call["error"]
                        if attempt < MAX_RETRIES:
                            print(f" [第{attempt}次失敗，{RETRY_DELAY}秒後重試]", end="", flush=True)
                            time.sleep(RETRY_DELAY)

                    if run_data is not None:
                        results[model][case_name]["runs"].append(run_data)
                        mark = "✓" if run_data["correct"] else "✗"
                        retry_note = f" (重試{run_data['attempts']}次)" if run_data["attempts"] > 1 else ""
                        print(f" {mark}{cold_tag}{retry_note} ({run_data['total_duration']:.2f}s)")
                    else:
                        print(f" 失敗! (已重試 {MAX_RETRIES} 次仍無有效回復): {last_err}")
                        lc = last_call or {}
                        results[model][case_name]["runs"].append({
                            "run_number": run_i,
                            "is_cold": is_cold,
                            "prompt": prompt,
                            "response": f"[測試失敗(已重試{MAX_RETRIES}次)]: {last_err}",
                            "total_duration": 0.0,
                            "valid_json": False, "correct": False,
                            "attempts": MAX_RETRIES, "failed": True,
                            "sent_payload": lc.get("sent_payload", ""),
                            "raw_stdout": lc.get("raw_stdout", ""),
                            "raw_stderr": lc.get("raw_stderr", ""),
                            "error": last_err,
                        })

                    time.sleep(0.5)

    finally:
        # ---- 方案 A：關閉 Gateway ----
        if gateway_started:
            print("\n正在關閉 hermes gateway ...")
            print(f"  {stop_hermes_gateway(ssh)}")
        if gateway_env_set:
            print("正在還原 .env ...")
            print(f"  {_restore_gateway_env(ssh)}")

        # ---- 先擷取 Hermes 自身 log（趁 SSH 還開著、且 log 已寫入）----
        if log_enabled:
            print("\n正在擷取 Hermes 執行期 log（DEBUG）...")
            try:
                saved_log_files = save_hermes_logs(ssh, log_start, out_dir)
                for fn in saved_log_files:
                    print(f"  已存：{fn}")
            except Exception as e:
                print(f"  ⚠ 擷取 Hermes log 失敗：{e}")

        # ---- 每呼叫 token / turns：sessions export → 解析 → 對齊到 run ----
        # gateway 模式的 token 已在每個 run 由 API usage 直接帶入，sessions export 只認 cli source，故跳過。
        if CAPTURE_SESSION_TOKENS and HERMES_MODE_EFFECTIVE != "gateway":
            print("\n正在匯出並解析 Hermes session token/turns ...")
            try:
                sessions, msg = export_and_parse_sessions(ssh, timestamp, out_dir)
                print(f"  {msg}")
                matched, total = attach_token_metrics(results, sessions)
                print(f"  已對齊 token 指標：{matched}/{total} 個成功 run")
            except Exception as e:
                print(f"  ⚠ sessions 解析失敗：{e}")

        # ---- 還原 config.yaml（log 等級 + force-JSON provider 一次復原）----
        if config_modified:
            print("\n正在還原 Hermes 主機上的 config.yaml ...")
            print(f"  {restore_hermes_config(ssh)}")

        # ---- 無論成功失敗，都還原 SOUL.md ----
        print("\n正在還原 Hermes 主機上的 SOUL.md ...")
        print(f"  {restore_soul(ssh, SOUL_PATH)}")
        ssh.close()
        print("Hermes 主機 SSH 連線已安全關閉。")

        # ---- Mac 端：擷取資料 → 還原 Ollama 調校 → 關閉連線 ----
        if mac_ssh is not None:
            print("\n正在擷取 Mac Ollama 端資料（ollama ps + server.log 視窗）...")
            try:
                mac_saved, server_text = save_mac_ollama_data(mac_ssh, mac_log_start_line, out_dir)
                for fn in mac_saved:
                    print(f"  已存：{fn}")
                mac_metrics = parse_ollama_server_metrics(server_text, PI5_IP)
                # 另存 Mac 環境/調校摘要
                env_path = os.path.join(out_dir, "mac_ollama_env.txt")
                with open(env_path, "w", encoding="utf-8") as f:
                    for title, body in mac_env:
                        f.write(f"== {title} ==\n{body}\n\n")
                print(f"  已存：{env_path}")
                print(f"  Mac 指標：來自 Pi5 請求 {mac_metrics.get('n_requests_from_pi5')} 次、"
                      f"prefill 平均 {mac_metrics.get('prefill_tokens_avg',0):.0f} tok、"
                      f"decode 平均 {mac_metrics.get('decode_tokens_avg',0):.0f} tok @ "
                      f"{mac_metrics.get('decode_tps_avg',0):.1f} tok/s")
            except Exception as e:
                print(f"  ⚠ Mac 端擷取失敗：{e}")

            # ---- 方案 B：還原 Ollama 環境調校 ----
            if ollama_tuning_applied:
                print("\n正在還原 Ollama 環境調校（方案 B）...")
                print(f"  {restore_ollama_tuning(mac_ssh, ollama_tuning_originals)}")

            mac_ssh.close()
            print("Mac SSH 連線已關閉。")

    # ==================== 統計、報表與圖表 ====================
    print("\n正在生成與保存評估報表...")
    log1_filename = os.path.join(out_dir, f"{timestamp}_test.log")
    log2_filename = os.path.join(out_dir, f"{timestamp}_output.log")
    log3_filename = os.path.join(out_dir, f"{timestamp}_raw.log")
    csv_filename = os.path.join(out_dir, f"{timestamp}_summary.csv")

    summary = {model: summarize_model(cases) for model, cases in results.items()}
    # 僅含有結果的模型（保序），供分組報表/圖表用
    present_models = [m for m in MODELS if m in summary]

    def _write_common_header(f, title):
        f.write("=" * 80 + "\n")
        f.write(f"{title}\n")
        f.write("=" * 80 + "\n")
        f.write(f"評估時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("硬體鏈路 : Pi5 (Hermes CLI) + MacBook Air (Ollama)\n")
        f.write(f"Pi5 主機 : {SSH_USER}@{SSH_HOST}:{SSH_PORT}\n")
        for g in MODEL_GROUPS:
            gm = [m for m in present_models if MODEL_TO_GROUP[m] == g]
            if gm:
                f.write(f"  {g:<6}: {', '.join(gm)}\n")
        f.write(f"變體導入 : {variant_msg}\n")
        f.write(f"案例數   : {len(TEST_CASES)} 條（{len(_CASES)} 中文 + {len(_CASES)} 英文），第一個案例測 4 次且排除第 1 次冷啟動計算，其餘測 3 次\n")

    # ---- test.log（速度 + 準確率摘要 + Blank Slate）----
    with open(log1_filename, "w", encoding="utf-8") as f1:
        _write_common_header(f1, "        PI5 HERMES AI HOME 端到端評估報告（速度 + 準確率）")
        f1.write("=" * 80 + "\n")
        f1.write("【Blank Slate 狀態】Hermes 無任何 Skills / Tools，僅基本檔案讀寫路徑。\n")
        f1.write("-" * 80 + "\n")
        for k, v in blank_slate.items():
            f1.write(f"  ● {k}:\n")
            for line in (v.splitlines() or ["(空)"]):
                f1.write(f"      {line}\n")
        f1.write("-" * 80 + "\n")
        f1.write("【系統提示詞 SYSTEM_PROMPT（評估期間寫入 SOUL.md，測試後已還原）】\n")
        f1.write("-" * 80 + "\n")
        f1.write(SYSTEM_PROMPT + "\n")
        f1.write("=" * 80 + "\n")
        if FORCE_JSON_OUTPUT:
            f1.write(f"【Force-JSON】測試期間暫時切到 provider「{FORCE_JSON_PROVIDER}」並加 "
                     f"extra_body={json.dumps(FORCE_JSON_EXTRA_BODY, ensure_ascii=False)}（強制合法 JSON，測試後已還原）。\n")
        f1.write("【速度量測說明】速度為「Pi5 端端到端牆鐘時間」；每呼叫 token/turns 取自 hermes sessions export；\n")
        f1.write("              prefill/decode 拆解取自 Mac Ollama server.log。詳見 speed_analysis.md。\n")
        if mac_env:
            f1.write("=" * 80 + "\n")
            f1.write("【Mac Ollama 端調校現況】\n")
            for title, body in mac_env:
                f1.write(f"  ● {title}:\n")
                for line in (body.splitlines() or ["(空)"]):
                    f1.write(f"      {line}\n")
        if mac_metrics:
            mm = mac_metrics
            f1.write("-" * 80 + "\n")
            f1.write(f"  prefill 平均 {mm.get('prefill_tokens_avg',0):.0f} tok @ {mm.get('prefill_tps_avg',0):.0f} tok/s"
                     f"（快取命中 {mm.get('cache_hit_requests',0)} 次）；"
                     f"decode 平均 {mm.get('decode_tokens_avg',0):.0f} tok @ {mm.get('decode_tps_avg',0):.1f} tok/s；"
                     f"n_ctx_slot={mm.get('n_ctx_slot')}\n")
        if saved_log_files:
            f1.write("=" * 80 + "\n")
            f1.write(f"【Hermes 執行期 Log（DEBUG，供 debug）】logging.level={HERMES_LOG_LEVEL}（測試後已還原）\n")
            for fn in saved_log_files:
                f1.write(f"  ● {fn}\n")
        f1.write("=" * 80 + "\n")
        f1.write("★ 速度最佳化分析請見同資料夾的 speed_analysis.md\n")
        f1.write("=" * 80 + "\n\n")

        for group_label in MODEL_GROUPS:
            g_models = [m for m in present_models if MODEL_TO_GROUP[m] == group_label]
            if not g_models:
                continue
            f1.write("\n" + "#" * 80 + "\n")
            f1.write(f"#####  {group_label} Model（{len(g_models)} 個）  #####\n")
            f1.write("#" * 80 + "\n\n")
            for model in g_models:
                s = summary[model]
                f1.write("-" * 80 + "\n")
                f1.write(f"[{group_label}] 模型: {model}\n")
                f1.write("-" * 80 + "\n")
                f1.write(f"  📊 準確率(完全匹配): {s['accuracy']*100:5.1f}%  (目標 ≥90%)\n")
                f1.write(f"  📊 一致性率        : {s['consistency']*100:5.1f}%  (目標 ≥95%)\n")
                f1.write(f"  📊 合法 JSON 率    : {s['valid_json_rate']*100:5.1f}%  (目標 ≥99%)\n")
                f1.write(f"  ⏱  平均端到端時間  : {s['avg_total']:.3f} 秒  (已排除冷啟動)\n")
                f1.write(f"  ❄  冷啟動平均時間  : {s['cold_total']:.3f} 秒  (第 1 次，僅供參考)\n")
                f1.write(f"  ⏱  TTFT / ⚡ TPS   : N/A (Hermes CLI 無法取得)\n")
                f1.write(f"  (熱身後有效 {s['warm_valid_runs']} 次 / 冷啟動 {s['cold_runs']} 次 / 總 {s['total_runs']} 次)\n")
                f1.write("  逐案例（每格一次 run，✓/✗；冷啟動以 [ ] 標示）：\n")
                for case_name, c in results[model].items():
                    marks = "".join(
                        (f"[{'✓' if r.get('correct') else '✗'}]" if r.get("is_cold")
                         else ("✓" if r.get("correct") else "✗"))
                        for r in c["runs"]
                    )
                    f1.write(f"    - {case_name:<8} {marks}  「{c['prompt']}」\n")
                f1.write("\n")

    # ---- output.log（完整回覆 + ✓/✗）----
    with open(log2_filename, "w", encoding="utf-8") as f2:
        f2.write("=" * 80 + "\n")
        f2.write("            PI5 HERMES 完整回覆紀錄（標註 ✓/✗ 是否匹配 Gold）\n")
        f2.write("=" * 80 + "\n")
        f2.write(f"評估時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        for model, cases in results.items():
            f2.write("=" * 80 + "\n")
            f2.write(f"[{MODEL_TO_GROUP.get(model, '?')}] 模型: {model}\n")
            f2.write("=" * 80 + "\n")
            for case_name, c in cases.items():
                gold_str = json.dumps(c["gold"], ensure_ascii=False) if c["gold"] is not None else "unknown(優雅拒絕)"
                f2.write(f"\n--- [{case_name}] 「{c['prompt']}」  Gold: {gold_str} ---\n")
                for r in c["runs"]:
                    mark = "✓" if r.get("correct") else "✗"
                    cold_tag = " (冷啟動)" if r.get("is_cold") else ""
                    f2.write(f"  {mark} 第{r['run_number']}次{cold_tag}: {r['response']}\n")

    # ---- raw.log（送出命令 / 原始回應，失敗含原因）----
    with open(log3_filename, "w", encoding="utf-8") as f3:
        f3.write("=" * 80 + "\n")
        f3.write("        PI5 HERMES 原始輸入/輸出紀錄（RAW）— 含失敗診斷\n")
        f3.write("=" * 80 + "\n")
        f3.write(f"評估時間 : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f3.write("說明：每一次 run 都記錄「送出的 Hermes 命令」與「遠端原始 stdout（含計時標記）」。\n")
        f3.write("      失敗的 run 會額外列出『失敗原因』與遠端 stderr，方便排查。\n")
        f3.write("=" * 80 + "\n\n")
        for model, cases in results.items():
            for case_name, c in cases.items():
                for r in c["runs"]:
                    if r.get("failed"):
                        status = "❌ 失敗"
                    else:
                        status = "✓ 正確" if r.get("correct") else "✗ 答錯(但有回應)"
                    cold_tag = " (冷啟動)" if r.get("is_cold") else ""
                    f3.write("#" * 80 + "\n")
                    f3.write(f"# [{MODEL_TO_GROUP.get(model, '?')}] {model} | {case_name} | "
                             f"第{r['run_number']}次{cold_tag}  →  {status}\n")
                    f3.write(f"# 指令(prompt): {c['prompt']}\n")
                    f3.write("#" * 80 + "\n")
                    f3.write("--- ① 送出的命令 COMMAND ---\n")
                    f3.write((r.get("sent_payload") or "(空)") + "\n\n")
                    f3.write("--- ② 收到的原始回應 RAW STDOUT（含計時標記）---\n")
                    f3.write((r.get("raw_stdout") or "(空)") + "\n\n")
                    if r.get("failed") or r.get("error"):
                        f3.write("--- ③ 失敗原因 ERROR ---\n")
                        f3.write(f"{r.get('error') or '(無)'}\n")
                        if r.get("raw_stderr"):
                            f3.write(f"遠端 stderr: {r['raw_stderr']}\n")
                        f3.write("\n")
                    f3.write("\n")

    # ---- summary.csv（一列=一次 run）----
    with open(csv_filename, "w", newline="", encoding="utf-8-sig") as fc:
        writer = csv.writer(fc)
        writer.writerow([
            "group", "model", "case", "run", "is_cold", "prompt",
            "total_duration_s", "input_tokens", "output_tokens", "cache_read_tokens",
            "turns", "tool_calls", "api_calls",
            "valid_json", "correct", "response"
        ])
        for model, cases in results.items():
            for case_name, c in cases.items():
                for r in c["runs"]:
                    def _v(k):
                        return r[k] if r.get(k) is not None else "N/A"
                    writer.writerow([
                        MODEL_TO_GROUP.get(model, "?"), model, case_name, r["run_number"],
                        bool(r.get("is_cold")),
                        c["prompt"],
                        f"{r['total_duration']:.4f}",
                        _v("input_tokens"), _v("output_tokens"), _v("cache_read_tokens"),
                        _v("turns"), _v("tool_calls"), _v("api_calls"),
                        r["valid_json"], r["correct"],
                        r["response"].replace("\n", "\\n"),
                    ])

    # ---- 圖表：每組一張 + 全部整合 + 準確率分色概覽 + 每模型一張 ----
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
    c = generate_combined_chart(summary, present_models, MODEL_TO_GROUP,
                                os.path.join(out_dir, f"{timestamp}_chart_ALL.png"))
    if c:
        saved_charts.append(c)
    c = generate_overview_chart(summary, present_models,
                                os.path.join(out_dir, f"{timestamp}_chart_ALL_overview.png"))
    if c:
        saved_charts.append(c)

    per_model_dir = os.path.join(out_dir, "per_model")
    os.makedirs(per_model_dir, exist_ok=True)
    n_model_charts = 0
    for model in present_models:
        fname = os.path.join(per_model_dir, f"{timestamp}_{_safe_model_name(model)}.png")
        if generate_model_compare_chart(summary, model, results[model], fname):
            n_model_charts += 1

    # ---- 速度最佳化分析報告 ----
    analysis_path = os.path.join(out_dir, "speed_analysis.md")
    try:
        prompt_size_path = os.path.join(out_dir, "hermes_prompt_size.txt")
        write_speed_analysis(analysis_path, summary, results, mac_env, mac_metrics, prompt_size_path)
    except Exception as e:
        print(f"⚠ 速度分析報告產生失敗：{e}")
        analysis_path = None

    # ---- 各模型失敗案例明細（沿用既有 analyze_logs.py）----
    fail_details_path = None
    try:
        import analyze_logs
        analyze_logs.process_folder(out_dir)   # 讀 out_dir 內 *_output.log → 寫 model_fail_cases_details.md
        fail_details_path = os.path.join(out_dir, "model_fail_cases_details.md")
    except Exception as e:
        print(f"⚠ 失敗案例明細產生失敗：{e}")

    print(f"速度+準確率摘要保存完成! 檔案: {log1_filename}")
    print(f"完整回覆紀錄保存完成! 檔案: {log2_filename}")
    print(f"原始輸入/輸出保存完成! 檔案: {log3_filename}")
    print(f"逐次明細 CSV 保存完成! 檔案: {csv_filename}")
    for sc in saved_charts:
        print(f"結果圖表保存完成! 檔案: {sc}")
    if n_model_charts:
        print(f"每模型比較圖: per_model/ （{n_model_charts} 張）")
    if saved_log_files:
        print(f"Hermes 執行期 Log 擷取完成! 檔案: {', '.join(saved_log_files)}")
    if analysis_path:
        print(f"★ 速度最佳化分析報告: {analysis_path}")
    if fail_details_path:
        print(f"★ 各模型失敗案例明細: {fail_details_path}")
    print(f"\n本次所有產出都在資料夾：{out_dir}{os.sep}")
    print("=" * 60)


if __name__ == "__main__":
    main()
