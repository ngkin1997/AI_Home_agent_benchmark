# Pi5 Hermes 端到端評估：對齊 ollama_ssh_test.py 報告格式並只測 >80% 模型

## Context（為什麼做這件事）
`ollama_ssh_test.py` 量「純 Ollama」在 Mac 上的意圖辨識速度/準確率（20 模型 × 3 設定檔），
結果存於 `20260623_190636_ollama_test/`。下一階段要在 Pi5 上跑 **Hermes Agent → Mac Ollama**
的真實端到端鏈路，只挑「在 Ollama 測試中準確率 >80%」的模型，驗證它們經過 Hermes（大 system
prompt + 工具 schema + 64K 上下文閘門）後是否仍可用。`hermes_pi5_test.py` 已存在且能端到端跑通，
但 (a) 模型清單是寫死的 3 個候選、(b) 報告檔名/圖表結構與 `ollama_ssh_test.py` 不一致。
本次要把它對齊，並把通過門檻的 13 個模型導入測試。

預期成果：跑一次 `python hermes_pi5_test.py`，產出與 ollama 報告同結構的檔案（依大小分組、
ALL/overview/per_model 圖、時間戳檔名），涵蓋 13 個 >80% 模型。

## 既有事實（已 SSH 唯讀確認，2026-06-23）
- Mac (192.168.150.114, luxshare/luxshare)：20 個 base 模型全裝；**無任何 `-64k` 變體**（含腳本引用的 `qwen3:14b-64k` 已不存在）。Ollama 0.30.6，調校旗標全未設定。
- Pi5 (192.168.150.61, Kin_pi/62173050)：Hermes v0.17.0，`~/.hermes/config.yaml` provider=custom → `http://192.168.150.114:11434/v1`，`context_length: 64000`，toolsets 僅 hermes-cli（Blank Slate）。
- `hermes_pi5_test.py` 上次（3 模型）跑通：gemma4:e4b 100%、qwen3:14b-64k 95.8%、mistral-nemo 31.2%。腳本的 SOUL.md 備份/還原、force-JSON provider 切換、sessions token 對齊、Mac server.log 擷取都正常。

## 入選模型（best-of-any-profile >80%，取自 20260623_190636_ollama_test）
13 個。原生上下文 <64K 者改用自建 `-64k` 變體（`num_ctx 65536`）跨過 Hermes 64K 閘門。

| 大小組 | 測試用 tag | 來源 base | 原生 ctx | 需建 -64k |
|---|---|---|---|---|
| ≤4B | gemma4:e2b | — | 131072 | 否 |
| ≤4B | gemma4:e4b | — | 131072 | 否 |
| ≤4B | qwen3:4b-64k | qwen3:4b | 40960 | **是** |
| 4~8B | qwen2.5:7b-64k | qwen2.5:7b | 32768 | **是** |
| 4~8B | qwen3:8b-64k | qwen3:8b | 40960 | **是** |
| 8~14B | glm4:9b | — | 131072 | 否 |
| 8~14B | gemma3:12b | — | 131072 | 否 |
| 8~14B | mistral-nemo:latest | — | 1024000 | 否 |
| 8~14B | deepseek-r1:14b | — | 131072 | 否 |
| 8~14B | qwen3:14b-64k | qwen3:14b | 40960 | **是** |
| 8~14B | phi4:14b-64k | phi4:14b | 16384 | **是** |
| 8~14B | qwen2.5-coder:14b-64k | qwen2.5-coder:14b | 32768 | **是** |
| 8~14B | qwen2.5:14b-64k | qwen2.5:14b | 32768 | **是** |

共需在 Mac 建 **7 個 `-64k` 變體**：qwen3:4b/8b/14b、qwen2.5:7b/14b、qwen2.5-coder:14b、phi4:14b。

## 要改的檔案：`hermes_pi5_test.py`（唯一改動檔）

### 1. 模型設定區（取代現有 `MODELS`）
- 改用 `MODEL_GROUPS = OrderedDict([("≤4B",[...]),("4~8B",[...]),("8~14B",[...])])`，內容＝上表「測試用 tag」。
- 衍生 `MODELS`、`MODEL_TO_GROUP`、`GROUP_FILE_SAFE`（直接照抄 `ollama_ssh_test.py:57-70`）。
- `FORCE_JSON_MODEL_CTX`：為 13 個 tag 全部宣告 `context_length`（≥64K 模型可填真實值，其餘填 64000）；保留 `FORCE_JSON_DEFAULT_CTX=64000`。

### 2. Mac 端自動建 `-64k` 變體（新函式，測試前執行）
- 新增 `ensure_mac_model_variants(mac_ssh, models)`：對每個 tag 結尾 `-64k`：
  - 推回 base 名（去掉 `-64k`），先 `ollama list` 確認 base 存在、變體不存在；
  - 不存在則寫 Modelfile 到 `/tmp` 再 `ollama create <tag> -f /tmp/hermes_mf64k`（`FROM <base>` + `PARAMETER num_ctx 65536`，透過 `zsh -lc`，沿用 `MAC_OLLAMA_BIN`）。
    ⚠ 實測：此版 Ollama 0.30.6 用 stdin 管線 `-f -` 會 `400 Bad Request: unknown type`，**必須寫實體檔**；
  - 回傳建立/已存在/略過(base 缺) 的清單並印出。**這是使用者要求的「導入模型 / 出問題就修」步驟。**
- 在 `main()` 連到 Mac 後、開始測試前呼叫。Mac 連線失敗則中止並提示（因變體是測試前置條件）。
- 變體屬「導入測試資產」，預設**不刪除**（保留供重跑）；於報表表頭註明已建立哪些變體。

### 3. 報告格式對齊 ollama（Full match）
從 `ollama_ssh_test.py` 移植下列（Hermes summary 以 `summary[model]` 為鍵，無 profile 維度，對應調整）：
- **檔名加時間戳**：`{ts}_test.log` / `{ts}_output.log` / `{ts}_raw.log` / `{ts}_summary.csv`（取代現用無前綴檔名）。
- **共用工具**：`_setup_matplotlib`、`_disp`、`GROUP_COLORS`、`ACC_BAND_COLORS`、`_acc_band`、`_safe_model_name`（照抄 `ollama_ssh_test.py:247-271,407-435,559-561`）。
- **每組圖** `{ts}_chart_{le4B|4to8B|8to14B}.png`：柱=平均端到端時間 + 折線=準確率（移植 `generate_chart`，去掉 profile 子圖，第二子圖改為該組「時間↔準確率散點」）。
- **整合圖** `{ts}_chart_ALL.png`：準確率排名長條（依大小組著色）+ 時間↔準確率散點（移植 `generate_combined_chart`，summary 改 model 鍵）。
- **概覽圖** `{ts}_chart_ALL_overview.png`：依準確率 4 色（100/80~99/60~80/<60）（移植 `generate_overview_chart`）。
- **per_model/** `{ts}_{model}.png`：因 Hermes 無 profile 維度，改畫「左=準確率+暖機/冷啟動時間、右=輸入/輸出 tokens + turns」（用既有 `_token_aggregate`）。
- **test.log/output.log/raw.log/csv 加組別**：依大小組分區段（`#### {group} Model ####`），逐模型標 `[group]`；csv 首欄加 `group`（對齊 `ollama_ssh_test.py:954,963`）。
- **保留 Hermes 專屬產出**（ollama 沒有，當作加值）：`speed_analysis.md`、`hermes_runtime_*.log`、`hermes_prompt_size.txt`、`hermes_sessions.jsonl`、`mac_ollama_*`。

### 4. 不改動的既有邏輯（沿用）
SOUL.md 備份/寫入/還原、`apply_force_json`/`restore_hermes_config`、DEBUG log 擷取、`export_and_parse_sessions`/`attach_token_metrics`、`summarize_model`、`score_response`/`_extract_json`、4 次/案例且排除冷啟動。

## 執行順序
1. 改 `hermes_pi5_test.py`：模型設定區 → 移植圖表/檔名/分組 → 新增 `ensure_mac_model_variants`。
2. SSH 到 Mac 建 7 個 `-64k` 變體（或由腳本首段自動建；先手動跑一個驗證 `ollama create` 成功）。
3. 跑 `python hermes_pi5_test.py`（13 模型 × 16 案例 × 4 次 ≈ 832 次呼叫，Hermes 端較慢，預留時間）。
4. 出問題即時修（常見：64K 閘門仍拒絕→確認變體 num_ctx；force-json provider 名不符→對齊 config 的 custom_providers）。

## 驗證
- 跑完檢查 `{ts}_hermes_test/` 內有：`{ts}_test.log`、`{ts}_output.log`、`{ts}_raw.log`、`{ts}_summary.csv`、`{ts}_chart_le4B/4to8B/8to14B.png`、`{ts}_chart_ALL.png`、`{ts}_chart_ALL_overview.png`、`per_model/`（13 張）、`speed_analysis.md`、Hermes/Mac log。
- `test.log` 依大小組分段、每模型有準確率/一致性/合法JSON/端到端時間，且涵蓋 13 個模型（無 64K 閘門拒絕的失敗）。
- 對照 `20260623_190636_ollama_test/` 的檔案集合，確認結構一致（差別僅：無 profile 維度、TTFT/TPS 為 N/A、多出 Hermes 診斷檔）。
- 冒煙：可先把 `MODEL_GROUPS` 暫時每組留 1 個跑一輪確認管線，再放全量。

## 計劃檔位置
本檔（`AI_Home/plan.md`）為可執行的 canonical 計劃；後續調整在此檔進行。
