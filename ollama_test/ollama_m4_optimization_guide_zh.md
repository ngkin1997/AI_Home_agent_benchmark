# 在 Apple Silicon M4（24GB）上執行 Ollama LLM 優化與基準測試指南
## 適用於 Hermas → Home Assistant 自動化控制架構

---

## 核心摘要（TL;DR）

- 在基礎款 **M4（24GB 統一記憶體）** 上，Ollama 使用 **llama.cpp Metal 後端**（而非更快的 MLX 後端）。根據 Ollama 官方部落格明確說明，MLX 後端需要 **超過 32GB 統一記憶體**（Ollama 0.19+ 版強制門檻），24GB M4 無法使用 MLX 加速。四個目標模型均可載入，但 Qwen3 14B（Q4\_K\_M 約 9GB）是低延遲意圖識別場景的實際上限。
- **最大架構風險**：NousResearch Hermes Agent 在啟動時會強制拒絕上下文長度低於 **64,000 tokens** 的模型，而 Nemotron-Mini 最大上下文僅 4,096 tokens，因此 **Nemotron-Mini 無法作為 Hermes 的推理核心**，只能在自訂管線中作為快速分類器。
- 速度優化重點：啟用 `OLLAMA_FLASH_ATTENTION=1` 與 `OLLAMA_KV_CACHE_TYPE=q8_0`，透過 `format` Schema 參數強制 JSON 輸出並設 `temperature 0`，縮短 `num_ctx`，限制 `num_predict`，關閉 Qwen3 thinking 模式，並直接從 `/api/generate` 回應欄位（`prompt_eval_duration`、`eval_count`、`eval_duration`）計算 TTFT 與 TPS。

---

## 主要發現

1. **24GB 無法使用 MLX 加速。** Ollama 0.19（2026 年 3 月 31 日發布）將 Mac 推理後端切換至 Apple MLX 框架，在 M5 Max 上將解碼速度從 58 提升至 112 tok/s，prefill 從 1,154 提升至 1,810 tok/s，但 MLX 需要 32GB+ 統一記憶體，低於此門檻則靜默回退至 llama.cpp Metal。**24GB M4 將使用成熟的 llama.cpp Metal 後端**，行為穩定，無需額外配置。

2. **記憶體頻寬是推理速度的瓶頸，而非運算量。** 基礎款 M4 統一記憶體頻寬為 120 GB/s，M4 Pro 為 273 GB/s（資料來源：Apple 2024 年 10 月新聞稿）。Token 生成速度幾乎與記憶體頻寬呈線性關係，預計 14B Q4\_K\_M 模型約為 15–20 tok/s。

3. **四個模型均可載入，但一次只能運行一個。** Q4\_K\_M 下各模型大小：Nemotron-Mini 4B ≈ 2.7GB、Llama 3.1 8B ≈ 5GB、Mistral-Nemo 12B ≈ 7GB、Qwen3 14B ≈ 9GB。考量 macOS 系統佔用與 KV 快取，24GB 上一次只應載入一個模型。

4. **Hermas = NousResearch Hermes Agent。** 透過 Ollama 的 OpenAI 相容端點（`http://localhost:11434/v1`，`provider: custom`）連線至本地 Ollama，需要支援工具呼叫的模型，並提供 HA 工具（`ha_list_entities`、`ha_get_state`、`ha_list_services`、`ha_call_service`），只需設定 `HASS_TOKEN` 即可啟用。

5. **JSON 強制輸出透過文法約束實現。** Ollama 的 `format` 參數（字串 `"json"` 或完整 JSON Schema）透過 llama.cpp GBNF 文法約束輸出，搭配 `temperature 0` 與明確的 JSON 指令，可確保輸出格式正確。

6. **內建指標讓效能量測變得極為簡便。** 每個 `/api/generate` 和 `/api/chat` 回應都包含奈秒精度的計時欄位，無需額外分析工具即可計算 TTFT 與 TPS。

---

## 詳細內容

### 主題一：硬體加速與效能優化（M4 / macOS）

**Metal 框架與統一記憶體。** 在 Apple Silicon（M1–M4）上，Ollama 自動透過 llama.cpp 的 GGML Metal 實作使用 Apple Metal GPU 後端，無需任何配置。統一記憶體架構（UMA）讓 CPU 與 GPU 共享一個高頻寬記憶體池，模型權重可被 GPU 直接存取，無需 PCIe 複製。Ollama 會根據可用記憶體動態決定在 GPU 上放置多少層；記憶體足夠時，整個模型均在 GPU 上執行。可用 `ollama ps`（查看 PROCESSOR 欄位）或「活動監視器 → GPU 歷史記錄」確認 GPU 使用情況。

**關鍵環境變數**（macOS 應用程式需用 `launchctl setenv` 設定，不可只寫在 shell 設定檔）：

| 變數 | 說明 |
|---|---|
| `OLLAMA_FLASH_ATTENTION=1` | 啟用 Flash Attention；減少 VRAM 用量並提升長上下文速度；KV 快取量化的前置條件 |
| `OLLAMA_KV_CACHE_TYPE=q8_0` | KV 快取量化，約減半記憶體佔用，品質損失可忽略；`q4_0` 可進一步節省但品質降低更多 |
| `OLLAMA_KEEP_ALIVE=30m` | 保持模型常駐；預設 5 分鐘，可設 `-1` 永遠不卸載 |
| `OLLAMA_CONTEXT_LENGTH=64000` | 全域預設上下文長度（如需配合 Hermes Agent）|
| `OLLAMA_MAX_LOADED_MODELS=1` | 24GB 上限制只載入一個模型，避免記憶體壓力 |

> **注意：** Apple Silicon Metal 後端上，部分使用者回報啟用 KV 快取量化後 token 生成速度會下降 5–10%，請針對您的工作負載實測後決定。

**macOS 應用程式設定範例：**
```bash
launchctl setenv OLLAMA_FLASH_ATTENTION 1
launchctl setenv OLLAMA_KV_CACHE_TYPE q8_0
launchctl setenv OLLAMA_KEEP_ALIVE 30m
launchctl setenv OLLAMA_MAX_LOADED_MODELS 1
# 設定完成後，退出並重新啟動 Ollama 應用程式
```

**散熱與系統穩定性建議。** 基礎款 M4 在智慧家庭短命令的推理場景下通常不會觸發熱節流。對於持續性推理場景：
- MacBook Air M4（無風扇）在 GPU 100% 持續運行約 8–30 分鐘後會節流，速度降低 15–25%
- **推薦使用 Mac mini M4**（主動散熱）作為長期運行的家庭自動化主機
- 關閉瀏覽器分頁（單個影片解碼分頁可削減 10–15% 推理速度）
- 使用 `caffeinate -i` 防止系統睡眠
- 用 `sudo powermetrics --samplers thermal -i1000` 監控是否出現 `Throttle: yes`

---

### 主題二：各模型最佳化參數設定

**量化選擇原則：** 在 Apple Silicon 上，**Q4\_K\_M 是預設最佳平衡點**（約 4 倍壓縮，品質損失可忽略）。4B 以下的小模型可考慮 Q6\_K 或 Q8\_0 以獲得更好品質。由於推理瓶頸在記憶體頻寬，`num_gpu 99`（或留空自動偵測）可將所有層推到 Metal GPU 執行。

**各模型參數對照表：**

| 模型 | 參數量 | 原生上下文 | Q4\_K\_M 大小 | 推薦量化（24GB）| 建議 `num_ctx`（家庭自動化）| 建議 `num_predict` | 備注 |
|---|---|---|---|---|---|---|---|
| **Nemotron-Mini** | 4B | **4,096** | ~2.7GB | Q8\_0（≈4GB）或 Q4\_K\_M | 2,048–4,096 | 64–128 | 上下文有 4,096 硬性上限 |
| **Llama 3.1 8B** | 8B | 128K | ~5GB | Q4\_K\_M 或 Q5\_K\_M | 4,096–8,192 | 128–256 | 通用首選；工具路由能力強 |
| **Mistral-Nemo** | 12B | 128K | ~7GB | Q4\_K\_M | 4,096–8,192 | 128–256 | 128K 上下文；量化感知訓練 |
| **Qwen3 14B** | 14.8B | 32,768 | ~9GB | Q4\_K\_M | 4,096–8,192 | 128–256 | **在 24GB Q4\_K\_M 下可載入**；須關閉 thinking 模式 |

**Qwen3 14B 是否適合 24GB？** Q4\_K\_M（約 9GB）可以裝入，剩餘空間供 KV 快取與作業系統使用。Q8\_0 約 16GB，空間餘裕較少，不建議低延遲場景使用。

**Qwen3 Thinking 模式（重要！）** Qwen3 預設輸出 `<think>` 推理鏈，會嚴重拖慢回應速度，對意圖識別毫無幫助。停用方法：
- 在 Modelfile 中修改模板層
- API 呼叫中加入 `"think": false` 參數
- 若上下文設定過小，Qwen3 會出現循環輸出（looping），`num_ctx` 至少設為 ~32,000

**Qwen3 推薦採樣參數（一般任務）：** `temperature 0.6, top_k 20, top_p 0.95, presence_penalty 1.5`
**意圖識別場景（確定性輸出）：** 全部改為 `temperature 0`

**Modelfile 範例（Llama 3.1 8B 意圖識別版本）：**
```
FROM llama3.1:8b-instruct-q4_K_M
PARAMETER num_ctx 4096
PARAMETER num_predict 200
PARAMETER num_gpu 99
PARAMETER temperature 0
PARAMETER top_k 20
PARAMETER top_p 0.9
PARAMETER stop "\n\n"
SYSTEM """你是智慧家庭指令分析器。將用戶指令轉換為 JSON 格式，包含 intent、entity_id 和 value 欄位。只輸出 JSON，不要有其他文字。"""
```

建立方式：`ollama create ha-llama -f Modelfile`
查看模型預設值：`ollama show --modelfile <模型名稱>`

---

### 主題三：提示工程與速度優化

#### (a) 強制嚴格 JSON 輸出

在 `/api/chat` 或 `/api/generate` 的 `format` 欄位傳入 `"json"`（字串）或完整 JSON Schema 物件。Ollama 會將 Schema 編譯成 llama.cpp GBNF 文法，在 token 層級強制約束輸出格式。

> **重要注意事項：**
> 1. Ollama **不會** 自動將 Schema 注入提示詞，因此必須在系統提示中**同時明確指示模型輸出 JSON**，否則可能得到空白或無效內容
> 2. Ollama **不驗證**完整回應是否符合 Schema，截斷的輸出仍可能是非法 JSON，請加入解析驗證與重試邏輯

Python 範例：
```python
import json
from pydantic import BaseModel
import requests

class HAIntent(BaseModel):
    intent: str
    entity_id: str
    value: str | None = None

response = requests.post("http://localhost:11434/api/generate", json={
    "model": "ha-llama",
    "prompt": "打開客廳的燈",
    "format": HAIntent.model_json_schema(),
    "stream": False,
    "options": {"temperature": 0, "num_predict": 200}
})
result = json.loads(response.json()["response"])
```

#### (b/c) 精簡且限定範圍的系統提示

系統提示的 token 數量直接影響 prefill 時間（即 TTFT）。建議：
- 保持系統提示簡短，例如：「將家庭指令轉換為 JSON，欄位：intent、entity、value。只輸出 JSON。」
- 使用社群常見分類器模式：`num_predict 10`、`temperature 0.1`、設定停止序列
- Home Assistant 官方建議**只暴露模型需要的實體**（acon96/home-llm 專案建議最多 ~32 個實體），過多設備清單會大幅增加 prefill 成本

#### (d) 少樣本 vs 零樣本（速度考量）

每個 few-shot 範例都會增加 prompt tokens，直接增加 prefill 延遲。對於定義明確的意圖 Schema，優先使用**零樣本**；只有在模糊指令的準確率不足時，才透過 Modelfile 的 `MESSAGE` 指令加入一到兩個範例。

#### (e) 串流（Streaming）與感知延遲

串流**不會**讓生成速度變快，總時間不變，但使用者可以立即看到第一個 token，感知延遲因此大幅改善，跟蹤的是 TTFT 而非總時間。

| 場景 | 建議 |
|---|---|
| 語音/聊天互動介面 | 使用串流（`stream: true`） |
| Hermas 機器對機器 JSON 解析 | 不使用串流（`stream: false`），需要完整 JSON 物件 |

TTFT 參考值：< 300ms 感覺即時；300–600ms 可接受；> 600ms 明顯感受到延遲。

#### (f) 其他加速技巧

- 使用 `requests.Session()` 重用 HTTP 連線，避免每次呼叫都建立新連線
- 透過 `OLLAMA_KEEP_ALIVE` 保持模型常駐，避免每次重新載入的開銷
- 在準確率允許範圍內，優先選擇最小的模型

---

### 主題四：架構分析 — User → Hermas → Ollama → LLM → Hermas → Home Assistant

#### (a) Hermes Agent 預設提示詞與 Ollama 連線方式

**「Hermas」即 NousResearch Hermes Agent**（github.com/NousResearch/hermes-agent，MIT 授權）。其系統提示在執行時由 `agent/prompt_builder.py` 動態組裝，而非儲存為單一靜態字串。

**預設身份提示（未設定 `~/.hermes/SOUL.md` 時使用）：**
> "You are Hermes Agent, an intelligent AI assistant created by Nous Research. You are helpful, knowledgeable, and direct..."（透過 `~/.hermes/SOUL.md` 自訂）

**系統提示的 10 層組裝順序：**
1. Agent 身份（SOUL.md 或預設值）
2. 工具感知行為指引
3. Honcho 記憶區塊（若啟用）
4. 可選系統訊息
5. 凍結 MEMORY 快照
6. USER 個人資料快照
7. Skills 索引
8. 上下文檔案（AGENTS.md、.cursorrules）
9. 時間戳記 / Session ID
10. 平台提示

**Ollama 連線配置（使用 OpenAI 相容端點）：**
```yaml
# ~/.hermes/config.yaml
model:
  default: qwen3:14b
  provider: custom
  base_url: http://localhost:11434/v1
  context_length: 64000
```

> **⚠️ 關鍵限制：Hermes Agent 要求至少 64,000 tokens 的上下文。** 由於透過 OpenAI 相容 `/v1` API 無法設定上下文長度，必須在**伺服器端**配置：
> ```bash
> OLLAMA_CONTEXT_LENGTH=64000 ollama serve
> ```
> 或在 Modelfile 中加入 `PARAMETER num_ctx 64000`。

**對四個模型的架構影響：**

| 模型 | 能否作為 Hermas 核心？ | 原因 |
|---|---|---|
| Nemotron-Mini 4B | ❌ 不能 | 最大上下文 4,096，遠低於 64K 要求 |
| Llama 3.1 8B | ✅ 可以 | 128K 原生上下文，足夠 |
| Mistral-Nemo 12B | ✅ 可以 | 128K 原生上下文，足夠 |
| Qwen3 14B | ⚠️ 有條件 | 原生 32K，需 YaRN 擴充至 131K，且 64K 配合 q8\_0 KV 快取記憶體吃緊 |

**替代方案：雙層架構。** 讓 Nemotron-Mini（或 Llama 3.1 8B）作為快速零樣本 JSON 分類器，直接呼叫 Ollama 處理常見短指令；複雜或多步驟請求才升級到 Qwen3 14B（透過 Hermas）。此設計可最小化中位延遲。

**Home Assistant 工具。** Hermes 提供四個 HA 工具：
- `ha_list_entities` — 列出可用設備
- `ha_get_state` — 查詢設備狀態
- `ha_list_services` — 列出可用服務
- `ha_call_service` — 呼叫服務（例如：`domain="light", service="turn_on", entity_id="light.living_room"`）

啟用方式：在 `~/.hermes/.env` 設定 `HASS_TOKEN`（長期存取權杖）與 `HASS_URL`（預設 `http://homeassistant.local:8123`）。

#### (b) 各階段執行時間量測

結合 Python `time.perf_counter()` 與 Ollama 內建回應指標（奈秒精度）：

| 指標 | 計算方式 |
|---|---|
| **TTFT（Time To First Token）** | 串流模式：從發送請求到收到第一個非空 SSE chunk 的牆鐘時間；或以 `(load_duration + prompt_eval_duration) / 1e9` 作為代理值 |
| **Prefill 速率** | `prompt_eval_count / prompt_eval_duration × 1e9`（tokens/s）|
| **生成 TPS** | `eval_count / eval_duration × 1e9`（tokens/s）|
| **TPOT（每個輸出 token 時間）** | `eval_duration / eval_count / 1e9`（秒/token）|

**各階段計時範例程式碼：**
```python
import time
import requests

def run_with_timing(model: str, prompt: str):
    # 階段 0: 整體計時開始
    t_total_start = time.perf_counter()
    
    # 階段 1: Hermas 前處理（組裝提示詞）
    t_preprocess_start = time.perf_counter()
    # ... 前處理邏輯 ...
    t_preprocess_end = time.perf_counter()
    stage1_ms = (t_preprocess_end - t_preprocess_start) * 1000
    
    # 階段 2: 呼叫 Ollama API（TTFT）
    t_api_start = time.perf_counter()
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0, "num_predict": 200}
        }
    )
    t_api_end = time.perf_counter()
    data = response.json()
    
    # 從 Ollama 回應提取指標
    ttft_proxy_ms = (data.get("load_duration", 0) + data["prompt_eval_duration"]) / 1e6
    tps = data["eval_count"] / data["eval_duration"] * 1e9
    prefill_tps = data["prompt_eval_count"] / data["prompt_eval_duration"] * 1e9
    total_ollama_ms = data["total_duration"] / 1e6
    
    # 階段 3: Hermas 後處理（JSON 解析驗證）
    t_postprocess_start = time.perf_counter()
    import json
    result = json.loads(data["response"])
    t_postprocess_end = time.perf_counter()
    stage3_ms = (t_postprocess_end - t_postprocess_start) * 1000
    
    # 階段 4: 呼叫 Home Assistant API
    t_ha_start = time.perf_counter()
    # ... ha_call_service 邏輯 ...
    t_ha_end = time.perf_counter()
    stage4_ms = (t_ha_end - t_ha_start) * 1000
    
    # 整體計時結束
    total_ms = (time.perf_counter() - t_total_start) * 1000
    
    print(f"=== 執行時間分析 ===")
    print(f"[Stage 1] Hermas 前處理:       {stage1_ms:.1f} ms")
    print(f"[Stage 2] TTFT（代理值）:       {ttft_proxy_ms:.1f} ms")
    print(f"[Stage 2] Prefill 速率:         {prefill_tps:.1f} tok/s")
    print(f"[Stage 2] 生成 TPS:             {tps:.1f} tok/s")
    print(f"[Stage 2] 輸入 tokens:          {data['prompt_eval_count']}")
    print(f"[Stage 2] 輸出 tokens:          {data['eval_count']}")
    print(f"[Stage 3] Hermas 後處理:        {stage3_ms:.1f} ms")
    print(f"[Stage 4] Home Assistant 呼叫:  {stage4_ms:.1f} ms")
    print(f"[Total]   端到端總延遲:         {total_ms:.1f} ms")
    
    return result
```

#### (c) 控制流架構圖與計時標示說明

```
┌─────────────────────────────────────────────────────────────────────┐
│  USER                                                               │
│  「打開客廳的燈」                                                     │
└─────────────────┬───────────────────────────────────────────────────┘
                  │  ⏱ t0: 開始計時
                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│  HERMES AGENT（前處理）                                              │
│  • 組裝系統提示（身份 + 工具 Schema + 記憶體 + 設備清單）             │
│  • 建構訊息格式                                                       │
│  ⏱ Stage 1: Hermas 前處理時間 = t_preprocess_end - t0              │
└─────────────────┬───────────────────────────────────────────────────┘
                  │  HTTP POST /v1/chat/completions
                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│  OLLAMA（:11434）                                                    │
│  • 模型載入（若已常駐則跳過）                                          │
│  • 接收請求，建立推理任務                                              │
│  ⏱ load_duration（已包含在 Ollama 回應中）                          │
└─────────────────┬───────────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│  LLM 推理（Metal GPU）                                               │
│  • Prefill 階段：處理輸入 tokens                                     │
│    ⏱ Stage 2a: prompt_eval_duration / 1e6 (ms)                     │
│    速率: prompt_eval_count / prompt_eval_duration × 1e9 (tok/s)    │
│  • Decode 階段：逐一生成輸出 tokens                                  │
│    ⏱ Stage 2b: eval_duration / 1e6 (ms)                            │
│    TPS: eval_count / eval_duration × 1e9                           │
│  ← TTFT = load_duration + prompt_eval_duration（代理值）            │
└─────────────────┬───────────────────────────────────────────────────┘
                  │  JSON 字串回應
                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│  HERMES AGENT（後處理）                                              │
│  • 解析 JSON 輸出                                                    │
│  • 驗證 intent / entity_id / value                                  │
│  • 決定呼叫哪個 HA 工具                                              │
│  ⏱ Stage 3: Hermas 後處理時間                                       │
└─────────────────┬───────────────────────────────────────────────────┘
                  │  ha_call_service(domain="light", service="turn_on")
                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│  HOME ASSISTANT REST/WebSocket API（:8123）                          │
│  • 驗證實體 ID 與服務                                                │
│  • 執行設備操作                                                       │
│  ⏱ Stage 4: HA API 往返時間                                         │
└─────────────────┬───────────────────────────────────────────────────┘
                  │
                  ▼
              設備執行操作（燈亮了 💡）
              ⏱ Total = t_now - t0（端到端總延遲）
```

**在架構圖上標示計時的方法（可視化建議）：** 使用 Matplotlib 的 `broken_barh` 繪製甘特圖，橫軸為時間（ms），每條代表一個階段，寬度代表該階段耗時，即可清楚看出哪個階段是瓶頸。

---

### 主題五：智慧家庭意圖識別測試案例設計

**測試類別（建議涵蓋六大類）：**

| 類別 | 範例指令 | 主要測試重點 |
|---|---|---|
| 燈光控制 | 「打開客廳的燈」「把廚房調暗到 30%」「把臥室燈設成藍色」 | 準確率、TPS |
| 溫控/空調 | 「設定溫度到 22 度」「讓室內涼一點」「現在幾度？」 | 準確率、槽位擷取 |
| 安防/門鎖 | 「前門鎖了嗎？」「把所有門鎖上」「房子安全嗎？」 | 準確率（讀取）|
| 狀態查詢 | 「辦公室現在幾度？」「有窗戶開著嗎？」 | 準確率（讀取）|
| 模糊/無效 | 「打開它」（無實體）「把車庫設成藍色」（無效屬性）| 優雅拒絕率 |
| 多設備 | 「把樓下所有的燈關掉」「執行晨間例行程序」 | 準確率、TTFT |

**核心評估指標：**

| 指標 | 量測方式 | 目標值（參考）|
|---|---|---|
| **TTFT** | 串流模式：發送請求到第一個 SSE chunk 的牆鐘時間 | < 300ms（感覺即時）|
| **TPS（生成速率）** | `eval_count / eval_duration × 1e9` | 依模型大小不同 |
| **準確率** | 意圖正確 + 實體 ID 正確 + 值正確（完全匹配）| ≥ 90%（目標）|
| **一致性率** | `temperature 0` 下 N 次執行中相同輸出的比例 | ≥ 95% |
| **合法 JSON 率** | 可解析的輸出比例（語意評分前）| ≥ 99% |

**學術依據。** Birkmose 等人的《On-Device LLMs for Home Assistant》（arXiv 2502.12923，Aalborg 大學，WNUT 2025 研討會）發現：16 位元與 8 位元量化版本保持高準確率，4 位元模型在設備-服務分類準確率上有明顯下降。這支持了在意圖識別場景中若 Q4\_K\_M 準確率不足，應考慮升級至 Q5\_K\_M 或 Q8\_0 的建議。

**現有框架參考：** `lm-evaluation-harness`、`promptbench`（可改寫評分邏輯為 JSON 完全匹配），或使用下方自訂輕量測試腳本。

---

### 主題六：效能資料收集、視覺化與報告工具

**使用 Ollama 內建指標進行程式化收集：**

```python
import time, csv, json, statistics, requests

MODELS = ["llama3.1:8b-instruct-q4_K_M", "qwen3:14b-q4_K_M", "mistral-nemo:12b-q4_K_M"]
TEST_CASES = [
    ("燈光_開啟", "打開客廳的燈"),
    ("溫控_設定", "設定溫度到 22 度"),
    ("查詢_狀態", "前門鎖了嗎？"),
    ("模糊_無效", "打開它"),
]
GOLD_ANSWERS = {
    "燈光_開啟": {"intent": "turn_on", "entity_id": "light.living_room"},
    "溫控_設定": {"intent": "set_temperature", "entity_id": "climate.main", "value": "22"},
    "查詢_狀態": {"intent": "get_state", "entity_id": "lock.front_door"},
    "模糊_無效": None,  # 預期優雅拒絕
}

def run_bench(model, prompt, runs=5):
    results = []
    for i in range(runs):
        t0 = time.perf_counter()
        r = requests.post("http://localhost:11434/api/generate", json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {"temperature": 0, "num_predict": 200}
        }).json()
        wall_ms = (time.perf_counter() - t0) * 1000
        
        tps = r["eval_count"] / r["eval_duration"] * 1e9 if r["eval_duration"] > 0 else 0
        prefill_tps = r["prompt_eval_count"] / r["prompt_eval_duration"] * 1e9 if r["prompt_eval_duration"] > 0 else 0
        ttft_ms = (r.get("load_duration", 0) + r["prompt_eval_duration"]) / 1e6
        
        try:
            output = json.loads(r["response"])
            valid_json = True
        except:
            output = {}
            valid_json = False
        
        results.append({
            "model": model, "run": i, "wall_ms": wall_ms,
            "ttft_ms": ttft_ms, "tps": tps, "prefill_tps": prefill_tps,
            "input_tokens": r["prompt_eval_count"], "output_tokens": r["eval_count"],
            "valid_json": valid_json, "output": json.dumps(output, ensure_ascii=False)
        })
    return results

# 執行基準測試並儲存為 CSV
all_results = []
for model in MODELS:
    for category, prompt in TEST_CASES:
        print(f"測試 {model} / {category}...")
        rows = run_bench(model, prompt)
        for r in rows:
            r["category"] = category
        all_results.extend(rows)

with open("ollama_bench.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
    writer.writeheader()
    writer.writerows(all_results)

print("基準測試完成！結果已儲存至 ollama_bench.csv")
```

**視覺化工具建議（分層選擇）：**

| 工具 | 適用場景 | 推薦程度 |
|---|---|---|
| **Matplotlib + Seaborn** | 靜態比較圖表（TTFT/TPS 分組長條圖、延遲分布箱形圖）| ⭐⭐⭐ 首選 |
| **Plotly + Dash** | 互動式模型比較儀表板（可滑鼠懸停、篩選類別）| ⭐⭐ 次選 |
| **Grafana + Prometheus** | 24/7 即時服務監控 | ⭐ 適合生產環境 |

**Grafana 整合（即時監控）：** 使用 `NorskHelsenett/ollama-metrics` 側車代理（透明代理，暴露 Prometheus 指標：`ollama_prompt_tokens_total`、`ollama_generated_tokens_total`、`ollama_request_duration_seconds`、`ollama_time_per_token_seconds`、`ollama_model_ram_mb`），並附帶現成 Grafana 儀表板。對家庭專案而言，Python + SQLite + Matplotlib 靜態報告的維護成本遠低於完整 Prometheus 監控棧。

**推薦使用的開源基準測試工具：**

| 工具 | GitHub | 特色 |
|---|---|---|
| `aidatatools/ollama-benchmark` | github.com/aidatatools/ollama-benchmark | 吞吐量測試 |
| `dkruyt/ollama_bench` | github.com/dkruyt/ollama_bench | 即時 TUI、p50/p95/p99 延遲、TTFT、JSON 匯出 |
| `rockyRunnr/ollama-bench` | github.com/rockyRunnr/ollama-bench | TTFT、持續負載測試、比較模式 |
| `NorskHelsenett/ollama-metrics` | github.com/NorskHelsenett/ollama-metrics | Prometheus/Grafana 整合 |

---

### 主題七：全面總結

#### 優化設定總表（24GB M4，意圖識別場景）

| 設定項目 | Nemotron-Mini 4B | Llama 3.1 8B | Mistral-Nemo 12B | Qwen3 14B |
|---|---|---|---|---|
| 量化版本 | Q8\_0 / Q4\_K\_M | Q4\_K\_M | Q4\_K\_M | Q4\_K\_M |
| `num_ctx`（自訂管線）| 2,048–4,096 | 4,096–8,192 | 4,096–8,192 | 4,096–8,192 |
| `num_ctx`（Hermas 核心）| ❌ 不支援 | 64,000 | 64,000 | 64,000（需 YaRN）|
| `num_predict` | 64–128 | 128–256 | 128–256 | 128–256 |
| `num_gpu` | 99（自動）| 99（自動）| 99（自動）| 99（自動）|
| `temperature` | 0 | 0 | 0 | 0 |
| 特殊注意 | 上下文硬限 4K | 工具呼叫能力強 | 128K 長上下文 | 須關閉 thinking |

**全域環境變數（launchctl setenv）：**
```bash
OLLAMA_FLASH_ATTENTION=1
OLLAMA_KV_CACHE_TYPE=q8_0
OLLAMA_KEEP_ALIVE=30m
OLLAMA_MAX_LOADED_MODELS=1
OLLAMA_CONTEXT_LENGTH=64000  # 如需配合 Hermas Agent
```

#### 分階段執行建議

**第一階段（本週）— 建立基線**
1. 透過 `launchctl` 設定全域環境變數（Flash Attention + q8\_0 KV 快取 + keep-alive）
2. 以 Q4\_K\_M 拉取所有模型（Nemotron-Mini 用 Q8\_0），`temperature 0`，跑六大類測試案例，記錄 TTFT/TPS/準確率/一致性
3. 用 `ollama ps` 確認 GPU 放置（24GB 上應接近 100% GPU）

**第二階段（架構決策）**
- 若使用 Hermes Agent：**排除 Nemotron-Mini 作為 Hermas 核心**，在 64K 上下文（搭配 q8\_0 KV 快取）下對比 Llama 3.1 8B vs Qwen3 14B vs Mistral-Nemo，選出通過準確率門檻且最快的模型
- **推薦雙層架構：** Llama 3.1 8B（快速直連 Ollama）處理常見指令，複雜多步驟請求升級到 Qwen3 14B（透過 Hermas）

**第三階段（延遲精調）**
- `format` Schema + `temperature 0` + 明確 JSON 指示，加入解析驗證與一次重試
- 系統提示精簡至最少，暴露 ≤32 個 HA 實體
- 對話/語音介面用串流；Hermas 機器對機器 JSON 解析用非串流

**第四階段（監控）**
- 若 24/7 常態運行：部署 ollama-metrics 側車 + Grafana
- 日常開發：CSV + Matplotlib 靜態報告即可

**觸發更換策略的門檻：**
- Q4\_K\_M 意圖準確率 < 90%：升級至 Q5\_K\_M 或 Q8\_0
- TTFT > 600ms（Hermas 模型，64K 上下文）：縮小模型或減少暴露上下文
- `powermetrics` 顯示 `Throttle: yes`（持續出現）：遷移至 Mac mini M4（主動散熱）

---

## 資料來源索引

**官方文件：**
- Ollama MLX 部落格：ollama.com/blog/mlx
- Ollama FAQ：docs.ollama.com/faq
- Ollama `/api/generate` API：docs.ollama.com/api/generate
- Ollama 結構化輸出：docs.ollama.com/capabilities/structured-outputs
- Ollama Modelfile 語法：docs.ollama.com/modelfile
- Ollama Hermes 整合：docs.ollama.com/integrations/hermes

**Ollama 原始碼：**
- 環境變數設定：github.com/ollama/ollama/blob/main/envconfig/config.go
- API 文件：github.com/ollama/ollama/blob/main/docs/api.md

**模型頁面：**
- Nemotron-Mini：ollama.com/library/nemotron-mini
- Mistral-Nemo：ollama.com/library/mistral-nemo
- Qwen3 14B：ollama.com/library/qwen3 / ollama.com/dengcao/Qwen3-14B
- Llama 3.1：ollama.com/library/llama3.1

**Hermes Agent：**
- GitHub：github.com/NousResearch/hermes-agent
- 提示詞組裝文件：hermes-agent.nousresearch.com/docs/developer-guide/prompt-assembly
- 整合文件：hermes-agent.nousresearch.com/docs/integrations/
- Home Assistant 整合：hermes-agent.ai/integrations/home-assistant

**Home Assistant 相關：**
- Ollama 整合：home-assistant.io/integrations/ollama
- 開發者 LLM API：developers.home-assistant.io/docs/core/llm
- home-llm 專案：github.com/acon96/home-llm（Setup.md、Model Prompting.md）

**效能監控工具：**
- ollama-benchmark：github.com/aidatatools/ollama-benchmark
- ollama\_bench（TUI）：github.com/dkruyt/ollama_bench
- ollama-bench（比較模式）：github.com/rockyRunnr/ollama-bench
- ollama-metrics（Prometheus）：github.com/NorskHelsenett/ollama-metrics

**學術論文：**
- 《On-Device LLMs for Home Assistant》（arXiv 2502.12923，WNUT 2025）
- 《SimuHome》（arXiv 2509.24282，ICLR 2026）— 600 場景 HA 基準，頂尖模型 GPT-4.1 僅 54% 成功率
- Apple M4 規格：apple.com/newsroom/2024/10
- Apple Silicon LLM 比較研究：arXiv 2511.05502

**技術文章：**
- KV 快取量化：smcleod.net/2024/12/bringing-k/v-context-quantisation-to-ollama
- Modelfile 實用指南：localaimaster.com/blog/ollama-modelfile-guide

---

## 重要注意事項

1. **24GB 低於 MLX 門檻**，所有 MLX 加速的速度數據不適用於此機器，本指南所有資訊均基於 llama.cpp Metal 後端。
2. **Token 速度為估算值**，實際數字依工作負載而異，請在自己的硬體上實測。
3. **Mistral-Nemo 上下文長度在部分 Ollama 版本中有錯誤回報**（GitHub issue 顯示 `ollama show` 回報 ~1,024,000 而非 128K），使用大型上下文前請驗證。
4. **Qwen3 thinking 模式停用方式請實測確認**，`/no_think` 在 Ollama 部分版本中不可靠。
5. **Hermes Agent 的 `provider: ollama` 配置形式**（見於部分第三方部落格）並未出現在 NousResearch 官方文件中，官方方式為 `provider: custom` 搭配 `base_url: http://localhost:11434/v1`。
6. Hermes Agent 為活躍開發中的專案，提示詞組裝與 Provider 配置可能隨版本更新。
