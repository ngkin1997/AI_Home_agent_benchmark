# AI Home — Dify vs Ollama 直連 同題整合評估

對「**同一個模型、同一批 16 題**」分別跑兩條路徑並整合比較：**Ollama 直連**（PC→SSH→Mac Ollama）與 **Dify 工作流**（PC→HTTP streaming→Mac Dify，Dify 內部再呼叫 Ollama）。目的：量化「加上 Dify 編排層」對準確率與延遲的影響，並完整擷取 Dify 的 Log / raw data / 提示詞。

## 檔案
- **`dify_test.py`** — 主腳本（重用 `ollama_ssh_test.py` 的測試案例/計分/Ollama 半段，新增 Dify streaming 半段與整合圖）
- **`ollama_ssh_test.py`** — 被 import 重用（`TEST_CASES`/`SYSTEM_PROMPT`/`score_response`/`run_remote_ollama_test`/`build_options`/SSH 設定/圖表字型）
- **`analyze_logs.py`** — 被 import 重用（產 `model_fail_cases_details.md`，把 backend 當「設定檔」維度）
- **`{時間}_dify_test/`** — 每次執行的產出資料夾（log/csv/png/jsonl 全在裡面）

## 怎麼跑
```
python3 dify_test.py              # 正式跑（依 MODELS 清單）
python3 dify_test.py --selftest   # 純 assert 自我檢查（計分契約 + SSE 解析），不連線
```
不需參數。設定都在頂部「使用者設定區」。

## 架構與拓樸
兩條路徑、同一批題、逐模型交錯跑：每個 model 先跑完 Ollama 16 題，再跑完 Dify 16 題，換下一個 model。

```
(A) Ollama 直連（基準線）：
[PC] ──① SSH(paramiko)──▶ [MacBook Air · Ollama :11434] ──② curl /api/generate──▶ LLM
  跑 dify_test.py        ◀──────────── ③ JSON（含奈秒計時）────────────┘

(B) Dify 工作流（受測層）：
[PC] ──① HTTP POST streaming──▶ [MacBook Air · Dify :8180] ──② 內部呼叫──▶ [Ollama :11434] ──▶ LLM
  跑 dify_test.py            ◀──── ③ SSE 事件串流（節點級：提示詞/raw/tokens）────┘
```

### 規格
| 角色 | 機器 | 規格 | 位址 |
|---|---|---|---|
| 控制 / 評分 | PC | Windows + WSL2，跑 `dify_test.py` | — |
| Dify 編排 | MacBook Air | Dify Workflow App（`workflow_id=b00747f5-...`） | 192.168.150.114:**8180** |
| LLM 推論 | MacBook Air | Ollama 0.30.6 · Apple M4 · 24GB · Metal | 192.168.150.114:**11434** |

> 兩條路徑都打同一台 Mac 的 Ollama，唯一差別是「中間有沒有 Dify」，所以是乾淨的 apples-to-apples 對照。

## 怎麼測（流程）
1. SSH 連 Mac（給 Ollama 半段用 `run_remote_ollama_test`）。
2. `for model in MODELS:`
   - **Ollama 半段**：對 16 題各跑 N 次，重用 `oll.run_remote_ollama_test()` + `oll.score_response()`。
   - **Dify 半段**：對 16 題各跑 N 次，`run_dify_test()` 打 streaming、解析 SSE、`oll.score_response()` 計分。
3. 每案例重複次數沿用 `RUN_COUNT_PER_CASE`（第一案例多跑 1 次當**冷啟動**，標記後不計入平均）；單次失敗自動重試 `MAX_RETRIES` 次。
4. 統計 → 寫 log/csv/jsonl → 產整合圖 → 呼叫 `analyze_logs.process_folder()` 產 fail-cases 報表。

## 怎麼打提示詞（兩條路徑的提示詞來源不同）
- **Ollama 直連**：提示詞由**我們**送。`oll.SYSTEM_PROMPT`（智慧家庭指令解析器說明書，含設備清單 + intent 清單）放進 `BASE_PAYLOAD["system"]`，再加 `format:"json"`（GBNF 強制合法 JSON）。使用者指令放 `prompt`。
- **Dify 工作流**：提示詞由 **Dify 工作流內部**定義（LLM 節點的 prompt 範本）。我們只送兩個入參：
  ```json
  {"inputs": {"user": "<指令>", "model": "<模型>"}, "response_mode": "streaming", "user": "ai-home-test"}
  ```
  Dify 把 `user` 填進它自己的 prompt 範本、用 `model` 選 Ollama 模型。**實際送進 LLM 的提示詞**只能從 streaming 的 `node_finished(LLM).process_data.prompts` 取得 → 已逐次落地到 `*_dify_nodes.jsonl`。
  > 實測：Dify 工作流內建的 system prompt 與 `oll.SYSTEM_PROMPT` 幾乎相同（同一份「你是智慧家庭指令解析器…」），所以兩邊提示詞對齊，比較才公平。若要改 Dify 提示詞，要去 **Dify 工作流編輯器**改 LLM 節點，不是改本腳本。

### Dify 的 Log / raw / 提示詞怎麼取得（關鍵：用 streaming）
| 需求 | 來源（SSE 事件 → 欄位） |
|---|---|
| 結構化結果（計分用） | `workflow_finished` → `data.outputs.response`（`{intent,entity_id,value}`） |
| 總 token / 耗時 / 步數 | `workflow_finished` → `data.total_tokens` / `elapsed_time` / `total_steps` |
| **實際提示詞** | `node_finished`(LLM) → `data.process_data.prompts`（list of `{role,text}`） |
| **raw LLM 原始文字** | `node_finished`(LLM) → `data.outputs.text` |
| 逐節點 tokens | `node_finished` → `data.execution_metadata.total_tokens` |

> blocking 模式（你最初的 curl）**只**拿得到 `outputs.response`+`total_tokens`+`elapsed_time`，**拿不到提示詞與 raw**。所以本腳本固定用 `streaming`。

## 怎麼設定（`dify_test.py` 頂部「使用者設定區」）
- `DIFY_URL` — `http://192.168.150.114:8180/v1/workflows/run`
- `DIFY_API_KEY` — `app-...`（**該 Dify app 專屬**的 key；換 app 要換 key）
- `DIFY_USER` — 呼叫者識別字串（Dify 用來分使用者/對話，隨意命名）
- `MODELS` — 要測的模型清單。預設 `list(oll.MODELS)`（沿用 ollama 的完整 20 個分組清單）；快速驗證可改 `["gemma4:e4b"]`
- `OLLAMA_PROFILE` — Ollama 半段用哪個速度設定檔（預設 `"Optimized"`，與 Dify 同題對照固定一個即可）
- `RUN_COUNT_PER_CASE` / `MAX_RETRIES` — 沿用 `ollama_ssh_test.py` 的值
- SSH 連線（`oll.SSH_HOST/USER/PASS`）— 改在 `ollama_ssh_test.py`，本腳本直接沿用

> 模型字串必須是 **Dify model 入參實際接受的值**；Dify 不支援 / Mac 未安裝的模型，該模型對應 backend 會被記成失敗（不中斷整體），事後從 `MODELS` 剔除即可。

## 怎麼確定「真的有經過 Dify」（不是偷打 Ollama）
1. **回應帶 Dify 專屬欄位**：每次回應都有 `task_id` + `workflow_run_id` + `workflow_id`（`b00747f5-...`）。Ollama 的 `/api/generate` **永遠不會**回這些 → 有就代表走了 Dify。
2. **走的是 Dify 的圖**：streaming 會依序發 `workflow_started → node_started/node_finished ×5 → workflow_finished`，`total_steps:5`，節點為 **start → llm → if-else → variable-aggregator → end**。這是 Dify 工作流在跑，不是裸 Ollama 呼叫。
3. **存證落地**：`*_dify_nodes.jsonl` 每行存該次 run 的 5 個節點（含每個節點的 inputs/outputs/tokens）；`*_raw.log` 存「送出的請求 + Dify 實際提示詞 + 原始回應」。事後可逐筆稽核。
4. **連接埠不同**：Dify 走 **:8180**、Ollama 走 **:11434**，本腳本 Dify 半段只打 8180。
5. **Dify 後台對照**：到 Dify 該 app 的「**監控 / Logs**」頁，用回應裡的 `workflow_run_id` 就能查到對應那一筆 run 的完整節點軌跡（輸入、每節點輸出、tokens、耗時），與本地 `*_dify_nodes.jsonl` 完全對得上。

> 快速手動驗一筆（看到 `task_id`/`workflow_run_id` 就是有過 Dify）：
> ```
> curl -sS -X POST 'http://192.168.150.114:8180/v1/workflows/run' \
>   -H 'Authorization: Bearer app-wfZoMSVTCM4Y7EIZjytKPuwh' -H 'Content-Type: application/json' \
>   --data-raw '{"inputs":{"user":"打開客廳的燈","model":"gemma4:e4b"},"response_mode":"blocking","user":"ai-home-test"}'
> ```

## 評分（與 Ollama 測試完全一致）
重用 `oll.score_response()`：① 合法 JSON ② intent ③ entity_id ④ value（正規化去 %/度/degrees）四項全中 = ✓；`gold=None` 的模糊指令要回 `unknown` 才算對（優雅拒絕）。指標：準確率(≥90%) / 一致性率(≥95%) / 合法 JSON 率(≥99%) / 平均延遲 / 平均 tokens。

## 產出（皆在 `{時間}_dify_test/`）
- `_test.log` — 每模型 × backend(Ollama/Dify) 的準確率/一致性/合法JSON率/平均延遲/平均 tokens；含 `SYSTEM_PROMPT`
- `_output.log` — 完整回覆 + ✓/✗（**backend 當設定檔維度**，故 `analyze_logs` 直接吃）
- `_raw.log` — 每次 run 的送出請求 + Dify 實際提示詞 + **Dify 工作流完整結果** + 原始回應 + 失敗原因
- `_summary.csv` — 一列=一次 run，欄位 `group,model,backend,case,run,prompt,total_duration_s,total_tokens,valid_json,correct,cold_start,response`
- `_dify_nodes.jsonl` — **每次 Dify run 的逐節點 inputs/process_data(提示詞)/outputs(raw)/tokens**，並完整留存 **工作流層級 raw_data**（見下）← Log/raw/提示詞/工作流結果 的存證

> **工作流層級 raw_data 全留存**：每次 Dify run 的 `workflow_finished` 完整物件都記錄到 `_dify_nodes.jsonl`（欄位 `workflow`）與 `_raw.log`，結構同 blocking 回應：
> `{task_id, workflow_run_id, data:{id, workflow_id, status, outputs.response, error, elapsed_time, total_tokens, total_steps, created_by, created_at, finished_at, exceptions_count, files}}`。
> `_dify_nodes.jsonl` 另把常用欄位（`task_id`/`workflow_run_id`/`workflow_id`/`status`/`total_steps`/`created_at`/`finished_at`）攤平到頂層方便查詢。可用 `workflow_run_id` 到 Dify 監控頁交叉比對。
- `model_fail_cases_details.md` — 逐模型準確率 + Fail Cases 表（紅字標錯誤欄位）

### 圖表（與 hermes_test 同款完整集，每 backend 一套）
- `_chart_ollama_vs_dify.png` — **整合圖（headline）**：左=準確率(%) 分組長條、右=平均延遲(秒) 分組長條，x=模型、兩系列 Ollama vs Dify
- `_chart_{le4B,4to8B,8to14B}_{Ollama,Dify}.png` — 各參數量組別：延遲長條 + 準確率折線 + 延遲↔準確率散點
- `_chart_ALL_{Ollama,Dify}.png` — 全部模型整合：準確率排名水平長條（顏色=組別）+ 散點
- `_chart_ALL_overview_{Ollama,Dify}.png` — 全部模型整合，**依準確率 6 級距分色**
- `per_model/{時間}_{model}.png` — 每模型一張 **Ollama 直連 vs Dify** 比較（延遲+準確率、平均 tokens）
- （hermes 的 `_chart_resources.png` 不產：Dify 路徑無行程級 CPU/RAM 取樣來源）

### 🎨 overview 圖準確率 6 級距分色（無重複綠色，`ACC_BANDS`）
| 準確率 | 顏色 | Hex |
|---|---|---|
| 🟢 100% | 綠 | `#22c55e` |
| 🟣 95~99% | 紫 | `#a855f7` |
| 🔵 90~95% | 藍 | `#3b82f6` |
| 🟡 85~90% | 黃/金 | `#eab308` |
| 🟠 80~85% | 橘 | `#f97316` |
| 🔴 <80% | 紅 | `#dc2626` |

## 首次結果（2026-06-29，單模型驗證 gemma4:e4b，16 題 × ZH/EN）
| Backend | 準確率(完全匹配) | 平均延遲 |
|---|---|---|
| Ollama 直連 | **100.0%** | 1.176 s |
| Dify 工作流 | **100.0%** | 1.730 s |

- 準確率相同；Dify 編排層約多 **~0.55 s** 開銷（5 節點圖：start→llm→if-else→variable-aggregator→end）。
- 已驗證：streaming 確實送 `node_finished(LLM).process_data.prompts`（提示詞）與 `outputs.text`（raw），且 Dify 內建 system prompt 與 `oll.SYSTEM_PROMPT` 對齊。
- 與 `phase2_plan.md` 基準一致（gemma4:e4b 100%）。

## 下一步
把 `MODELS` 換成完整 20 個分組清單跑（已預設）→ 比較各模型「直連 vs 經 Dify」的準確率/延遲差，篩出適合放進 Dify 編排的模型。
