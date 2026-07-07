# AI Home — Dify vs Ollama 直連 同題整合評估（本機版）

`CLAUDE_dify_test.md` 的本機版：原本打**遠端 MacBook Air**（SSH + 該機 Dify/Ollama），這台 WSL2 PC 現在自己就有 Ollama（systemd 服務）和 Dify（Docker），不再需要 SSH 或跨機器連線。對「**同一個模型、同一批題目**」分別跑兩條路徑並整合比較：**Ollama 直連**（PC→HTTP→本機 Ollama）與 **Dify 工作流**（PC→HTTP streaming→本機 Dify，Dify 內部再呼叫本機 Ollama）。

## 檔案
- **`dify_test_local.py`** — 主腳本（本機版，複製自 `dify_test.py`，拿掉 SSH，改直接打 localhost/本機服務）
- **`ollama_ssh_test_local.py`** — 被 import 重用（`run_local_ollama_test`/`build_options`/`BASE_PAYLOAD`/圖表字型/`MODEL_TO_GROUP`），複製自 `ollama_ssh_test.py`，把「SSH 連遠端執行 curl」換成「urllib 直接打本機 `http://localhost:11434`」
- **`ha_grounding.py`** — 真實 HA 領域邏輯，與遠端版共用，未修改
- **`analyze_logs.py`** — 被 import 重用，與遠端版共用，未修改
- 原本打遠端 Mac 的 `dify_test.py` / `ollama_ssh_test.py` **保持不動**，當作參考／未來還要測那台 Mac 時用

## 怎麼跑
```
python3 dify_test_local.py              # 正式跑（依 MODELS 清單）
python3 dify_test_local.py --selftest   # 純 assert 自我檢查（計分契約 + SSE 解析），不連線
```
不需參數。設定都在頂部「使用者設定區」。

> ⚠️ **已知未解問題**：`ha_grounding.load_catalog()` 預設讀 `ha_data/ha_real_data/home_assistant_state_by_template_v2.json`，這台機器上目前**沒有這個檔案**（repo 的 `.gitignore` 只追蹤 `.py`/`.md`，這份真實 HA 狀態 dump 是資料檔，沒有隨 git 帶過來）。這會讓 `--selftest` 和正式執行在 import 階段就失敗（`FileNotFoundError`）。這跟本文件要處理的「SSH/port/model」問題無關——要嘛從舊環境（那台 Mac 或備份）把這份 dump 複製過來放到同樣路徑，要嘛重新從實際 Home Assistant 匯出一份。在補上這個檔案前，`dify_test_local.py` 無法執行。

## 架構與拓樸
兩條路徑都打本機，不再有 SSH 那一躍：

```
(A) Ollama 直連（基準線）：
[PC] ──① 直接 HTTP──▶ [本機 Ollama :11434] ──▶ LLM
  跑 dify_test_local.py  ◀── ② JSON（含奈秒計時）────┘

(B) Dify 工作流（受測層）：
[PC] ──① HTTP POST streaming──▶ [10.10.0.2:18180 relay] ──▶ [本機 Dify(Docker)] ──② 內部呼叫──▶ [本機 Ollama :11434] ──▶ LLM
  跑 dify_test_local.py                                  ◀──── ③ SSE 事件串流（節點級：提示詞/raw/tokens）────┘
```

### 規格
| 角色 | 機器 | 位址 |
|---|---|---|
| 控制 / 評分 | 這台 PC（WSL2），跑 `dify_test_local.py` | — |
| Dify 編排 | 同一台 PC，Docker（`docker-nginx-1` 等容器） | Dify 原生 port `localhost:8180`；另有一個 relay process 綁在 WireGuard 介面轉發，走 `10.10.0.2:18180`（本腳本固定用這個） |
| LLM 推論 | 同一台 PC，Ollama 0.31.1（systemd 服務） | `localhost:11434` |

> 兩條路徑都打同一台機器的 Ollama，唯一差別是「中間有沒有 Dify」——跟遠端版一樣是乾淨的 apples-to-apples 對照，只是不用跨機器了。

## 怎麼設定（`dify_test_local.py` 頂部「使用者設定區」）
- `DIFY_URL` — `http://10.10.0.2:18180/v1/workflows/run`（本機另有 `localhost:8180` 也通，兩者都是同一個 Dify，固定用 18180 這條）
- `DIFY_API_KEY` — 這台機器上**已經有**一個對應這個測試用的 Dify Workflow App（`workflow_id=04fe7184-...`），實際 key 不寫進文件（public repo）；執行前 `export DIFY_API_KEY=app-xxxx`（已驗證可用，見下方「怎麼確認」）
- `DIFY_USER` — 呼叫者識別字串，隨意命名
- `MODELS` — 要測的模型清單。**這個 Dify app 的 `model` 輸入是固定下拉選單**（沿用遠端 Mac 那份 app 的舊選項），只接受：
  ```
  gemma4:e4b, gemma4:e2b, qwen2.5:7b-64k, glm4:9b, qwen3:8b-64k, qwen3:14b-64k, deepseek-r1:14b
  ```
  本機 `ollama list` 已安裝的模型是 `qwen3:14b`、`qwen3:8b`、`qwen2.5:7b`、`gemma3n:e4b`、`gemma3n:e2b`——跟下拉選單的 tag 對不上。對得上的 3 個用 `ollama cp`（同一份模型檔案建別名，不佔額外空間）解決：
  ```
  ollama cp qwen2.5:7b qwen2.5:7b-64k
  ollama cp qwen3:8b   qwen3:8b-64k
  ollama cp qwen3:14b  qwen3:14b-64k
  ```
  （這台機器上已經建好這 3 個別名。）`gemma4:e4b/e2b`、`glm4:9b`、`deepseek-r1:14b` 本機沒裝對應模型——想測就 `ollama pull` 對應模型再 `ollama cp` 成同名，或去 **Dify 工作流編輯器**把下拉選單改成本機真正裝的 tag（例如 `gemma3n:e4b`）。目前 `MODELS` 只放已驗證能跑的 3 個：`qwen3:14b-64k`、`qwen3:8b-64k`、`qwen2.5:7b-64k`。
- `OLLAMA_PROFILE` — Ollama 半段速度設定檔（預設 `"Optimized"`）
- `RUN_COUNT_PER_CASE` / `MAX_RETRIES` — 沿用 `ollama_ssh_test_local.py` 的值
- 不再有 SSH 設定——`ollama_ssh_test_local.py` 直接 `urllib` 打 `http://localhost:11434`

## 怎麼確定「真的有經過 Dify」（不是偷打 Ollama）
跟遠端版邏輯一致（見 `CLAUDE_dify_test.md` 對應章節），本機已手動驗證過：
```
curl -sS -X POST 'http://10.10.0.2:18180/v1/workflows/run' \
  -H 'Authorization: Bearer app-xxxx' -H 'Content-Type: application/json' \
  --data-raw '{"inputs":{"user":"打開客廳的燈","model":"qwen2.5:7b-64k"},"response_mode":"blocking","user":"ai-home-test"}'
```
回應帶 `task_id`/`workflow_run_id`/`workflow_id`、`total_steps:5`、`status:"succeeded"`，且 `outputs.response` 是正確的結構化 JSON——代表這條 18180 relay → Dify → 本機 Ollama 的路徑是通的。

> ⚠️ **Dify 半段對等性**（同遠端版）：Dify workflow 的 LLM 節點提示詞在 Dify UI 內定義，非本腳本。要讓 Dify 半段公平對比 `ha_grounding.build_system_prompt()` 產出的真實 grounding 提示詞，須到 Dify 編輯器把該節點提示詞換成同一份（或改 workflow 讓 `inputs` 吃 `system`——`dify_test_local.py` 已經會送 `inputs.system`，前提是 workflow 的提示詞範本有引用這個變數）。

## 評分 / 產出 / 圖表
與 `CLAUDE_dify_test.md` 完全一致（同一套 `ha_grounding.score_service_call` 計分、同一套產出檔案結構 `_test.log`/`_output.log`/`_raw.log`/`_summary.csv`/`_dify_nodes.jsonl`/圖表），只是輸出資料夾名稱沿用腳本檔名邏輯（`{時間}_dify_test/`）。詳見 `CLAUDE_dify_test.md` 對應章節，此處不重複。
