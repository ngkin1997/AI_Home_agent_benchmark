# AI Home — Dify vs Ollama 直連 同題整合評估

對「**同一個模型、同一批 16 題**」分別跑兩條路徑並整合比較：**Ollama 直連**（PC→SSH→Mac Ollama）與 **Dify 工作流**（PC→HTTP streaming→Mac Dify，Dify 內部再呼叫 Ollama）。目的：量化「加上 Dify 編排層」對準確率與延遲的影響，並完整擷取 Dify 的 Log / raw data / 提示詞。

## 檔案
- **`dify_test.py`** — 主腳本（重用 `ollama_ssh_test.py` 的 Ollama 半段/圖表；grounding+案例+計分改用 `ha_grounding.py`，新增 Dify streaming 半段與整合圖）
- **`ha_grounding.py`** — ⭐ 真實 HA 領域邏輯（`load_catalog`/`build_system_prompt`/`REAL_TEST_CASES`/`score_service_call`/`to_ha_payload`）。詳見下方「真實 HA grounding」節
- **`ollama_ssh_test.py`** — 被 import 重用（`run_remote_ollama_test`/`build_options`/`BASE_PAYLOAD`/SSH 設定/圖表字型/`MODEL_TO_GROUP`）。其 `SYSTEM_PROMPT`/`TEST_CASES`/`score_response`（虛構設備、舊 schema）**已不再被 dify_test.py 使用**
- ~~`analyze_logs.py` — 產 `model_fail_cases_details.md`~~ **已移除**：其比對邏輯仍是舊 schema（`{intent,entity_id,value}`），從未跟上 `ha_grounding.py` 的 `{domain,service,entity_id,data}`，報表「錯誤原因」不可信（見下方「合成 fixture」節）
- **`{時間}_dify_test/`** — 每次執行的產出資料夾（log/csv/png/jsonl 全在裡面）

## 怎麼跑
```
python3 dify_test.py              # 正式跑（依 MODELS 清單）
python3 dify_test.py --selftest   # 純 assert 自我檢查（計分契約 + SSE 解析），不連線
```
不需參數。設定都在頂部「使用者設定區」。

## ⭐ 真實 HA grounding + 結構化 service call 輸出（`ha_grounding.py`）

原本 grounding 是**虛構設備**（`light.living_room`、`climate.main`…，真實 HA 根本沒有），輸出 `{intent,entity_id,value}` 也**不能直接被 HA 執行**。現改為：

- **真實 catalog（python 端）**：`load_catalog()` 從 `ha_data/ha_real_data/home_assistant_state_by_template_v2.json` 動態解析出**可控 entity**（`light`/`media_player`/`climate`/`cover`/`lock`/`switch`/`fan`）。此 HA dump **只是參考**——換一份 dump 或 HA 改設備，grounding 與可執行判定就跟著變。本機實測只有 1 盞燈（`light.led_bulb_t2_e27_cct`，客廳，只 color_temp 無 RGB）＋ 樹莓派 media_player 可控。
- **新輸出 schema（LLM 端）**：`{domain, service, entity_id, data}`。`build_system_prompt(catalog)` 把精簡設備清單＋能力（可用 service、可否調亮度/顏色）注入提示詞，縮小小模型選擇空間、降幻覺。對應不到 → `{"domain":"unknown",...}` 優雅拒絕。
- **驗證＋可執行 payload（python 端）**：`score_service_call()` 三態指標 `valid_json / executable / correct`；`executable` = entity 真存在且 service 被該 entity 支援且 data 能力對得上。`to_ha_payload()` 把合法結果組成 **dry-run** 可執行描述 `POST /api/services/<domain>/<service>`（body 帶 `entity_id`+data），**只產出、不發送**。
- **低參數量模型分工**：LLM 只做 NL→service-call 的語意對應；「事實正確性」（entity 是否存在、能不能跑）由 python 用真實 catalog 把關。
- **計分完全換新**：`correct` 以「是否等於**真實 HA 可執行的正解 command**」為準（`gold=None` 的案例須模型拒絕才算對），舊的 intent/value 比對不再使用。新增 **可執行率** 指標（見 `_test.log`／`_summary.csv` 的 `executable` 欄）。
- **測試案例擴充**：`REAL_TEST_CASES` = 14 情境 × **ZH / EN / 中英混合(code-switched)** = 42 題（原本 16），含開關/切換/亮度(30%/最亮/最暗)/媒體player，及應拒絕例（設藍色、鎖前門、開車庫、設溫度、模糊指令）。

> ⚠️ **Dify 半段對等性**：Dify workflow 的 LLM 節點提示詞在 **Dify UI** 內定義，非本腳本。要讓 Dify 半段公平對比新 schema，須到 Dify 編輯器把該節點提示詞換成同一份 grounded prompt（或改 workflow 讓 `inputs` 吃 `catalog`）。UI 未更新前，Dify 半段的準確率/可執行率會偏低。本輪已確保 **Ollama 直連半段**完整走真實 grounding。

### 22-device 合成 fixture（最差情況測試，`ha_data/ha_synthetic/ha_synthetic_20devices.json`）

真實 dump 只有 2 個可控 entity，不夠測「多 domain 最差情況」，另建一份橫跨 19 個 domain 的合成假資料
（不改真實 dump）。案例定義在 `ha_grounding_prompts.json` 的 `synthetic_test_cases`（**34 類 ×
ZH/EN/MIX = 102 題**），展開成 `ha_grounding.SYNTHETIC_TEST_CASES`。domain/service 對照官方
`ha_command_matter.md`（HA/Matter 15 個 entity platform 的完整 service 清單）。

| Domain | Entity | 涵蓋的 service |
|---|---|---|
| light | `living_room_light_1`/`_2`（同名，測歧義）、`bedroom_light` | turn_on/off/toggle |
| switch | `living_room_switch` | turn_on/off/toggle |
| fan | `living_room_fan` | turn_on/off/toggle、set_percentage、set_preset_mode、oscillate、set_direction、increase/decrease_speed |
| climate | `living_room_thermostat` | set_temperature、set_hvac_mode、set_fan_mode、set_humidity、set_preset_mode、set_swing_mode |
| media_player | `living_room_tv` | turn_on/off/toggle、media_play/pause/stop、volume_set、volume_mute、select_source |
| cover | `bedroom_blinds`、`garage_door` | open/close/stop/toggle_cover(_tilt)、set_cover_(tilt_)position |
| humidifier | `bedroom_humidifier` | turn_on/off、set_humidity |
| lock | `front_door` | lock、unlock、open（解閂） |
| valve | `garden_water_valve` | open/close/stop_valve、toggle、set_valve_position |
| vacuum | `robot_vacuum` | start/pause/stop、return_to_base、set_fan_speed、locate |
| alarm_control_panel | `home_alarm` | alarm_arm_home/away、alarm_disarm |
| water_heater | `main_water_heater` | set_temperature、set_operation_mode |
| siren | `security_siren` | turn_on/off |
| scene | `movie_night` | turn_on |
| script | `goodnight_routine` | turn_on/off |
| number | `co2_threshold` | set_value |
| select | `display_mode` | select_option、select_next/previous/first/last |
| button | `smoke_detector_test` | press |
| update | `smart_plug_firmware` | install、skip、clear_skipped |

**刻意排除**：`homeassistant.turn_on/off`（area 定址，跟現在 per-entity catalog 模型不符，需改 schema
才能支援）、Matter 配對/commissioning（非裝置控制，跟 NL→service-call 任務無關）、`binary_sensor` /
`sensor` / `event`（唯讀無 service，不放進 catalog，改用「應拒絕」案例覆蓋）。

**已知限制**：`合成_燈_歧義`（light_1/light_2 同名）目前**所有模型 100% 答錯**，即使 system prompt
已加規則「同時符合多台設備視為無法判定→輸出 unknown」——local 模型難以單靠文字規則學會這種需跨行比對
friendly_name 的邏輯（甚至讓提示詞加長後，`gemma4:e4b` 開始出現幻覺 domain）。這題會讓整體準確率統一
低估 ~4-5 個百分點，解讀報告時建議排除這題單看其餘案例。

**怎麼切換**：`dify_test.py` / `dify_test_local.py` 頂部設定區改這兩行（兩處要一起換，
`SYNTHETIC_TEST_CASES` 的 gold entity_id 只在合成 catalog 存在）：
```python
CATALOG = ha_grounding.load_catalog(
    ha_grounding.DEFAULT_SYNTHETIC_JSON, domain_services=ha_grounding.SYNTHETIC_DOMAIN_SERVICES
)
TEST_CASES = ha_grounding.SYNTHETIC_TEST_CASES
```
換回真實 2-device：改回 `ha_grounding.load_catalog()` / `ha_grounding.REAL_TEST_CASES`。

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
