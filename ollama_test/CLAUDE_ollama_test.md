# AI Home — Ollama 智慧家居意圖識別評估

評估本地 Ollama LLM 把中/英文家居指令轉成意圖 JSON 的「速度 + 準確率」，依模型大小分組比較，為下一階段接 Home Assistant + Hermes Agent 選模型。

## 檔案
- **`ollama_ssh_test.py`** — 主評估腳本（SSH 連遠端 Mac 跑 Ollama）
- **`ollama_test_guide.html`** — 圖解說明（怎麼測/評/看圖），瀏覽器開
- **`ollama_m4_optimization_guide_zh.md`** — M4 上 Ollama 優化 + Hermes 架構指南
- **`{時間}_ollama_test/`** — 每次執行的產出資料夾（log/csv/png 全在裡面）

## 怎麼跑
```
python ollama_ssh_test.py
```
不需參數。頂部「使用者設定區」改 SSH 連線與 `MODEL_GROUPS`。煙霧測試：每組各留 1 個模型 + `RUN_COUNT_PER_CASE=1`。

## 架構與拓樸
本測試走「**PC 直連 Mac**」路徑——不經 Pi5/Hermes（那是下一階段端到端測試才用，見 `hermes_pi5_test.py`）。

```
本測路徑（純 Ollama，直連）：
[PC 控制端] ──① SSH (paramiko)──▶ [MacBook Air · Ollama] ──② curl /api/generate──▶ LLM 推論
   Win + WSL2                       Apple M4 · 24GB · Metal · 0.30.6 · 192.168.150.114
   跑 ollama_ssh_test.py    ◀────────────── ③ JSON 回應（含奈秒計時）──────────────┘

完整 AI Home 拓樸（Pi5/Hermes 在端到端測試才參與）：
[PC] ──SSH──▶ [Raspberry Pi 5 · Hermes v0.17.0 · 192.168.150.61] ──HTTP /v1──▶ [MacBook Air · Ollama]
              （本測中 Pi5/Hermes 不參與，灰階）
```

### 規格
| 角色 | 機器 | 規格 | 位址 |
|---|---|---|---|
| 控制 / 評分 | PC | Windows + WSL2，跑 `ollama_ssh_test.py`（paramiko SSH 收發 + 評分） | — |
| LLM 推論 | MacBook Air | Ollama 0.30.6 · Apple M4 · 24GB 統一記憶體 · Metal GPU · macOS(Darwin 25) | 192.168.150.114 |
| Agent 編排（本測未用） | Raspberry Pi 5 | Hermes Agent v0.17.0 · aarch64 / Debian bookworm · Python 3.11.2 | 192.168.150.61 |

**預檢**：連線後先 `ollama list`，未安裝/沒下載完的模型自動略過（不會大量失敗）。

## 評估矩陣（依大小分組）
**MODEL_GROUPS(≤4B/4~8B/8~14B) × OPTION_PROFILES(3) × TEST_CASES(16) × RUN_COUNT(3)**，依組別順序執行，每組印「Ollama AI Home 評估 — xB Model」。

- **設定檔**：`Baseline`(無 option) / `Optimized`(temp0+num_predict128+num_ctx4096+stop，推薦) / `Aggressive`(再壓 num_predict64+num_ctx2048)
- **家族規則**(`build_options`)：`qwen3*` 加 `think:false`+`num_ctx≥32000`；`deepseek-r1*` 加 `think:false`+`num_ctx≥16000`（推理模型，否則 `<think>` 壞 JSON/拖慢）；其餘沿用設定檔
- **案例**：8 條家居指令，先全中文(_ZH)再全英文(_EN)=16 條，各有 Gold Answer
- **冷啟動處理**：每個(模型×設定檔)第一個案例多跑 1 次，該「冷啟動」run（含模型載入時間）標記後不計入平均
- **LLM 怎麼知道輸出什麼**：`SYSTEM_PROMPT`(說明書，含設備+intent清單) + `format:"json"`(GBNF 強制合法 JSON)

## 關鍵參數（加速槓桿）
TPS 由記憶體頻寬決定，調參數改不動。真正能加速＝少生成/少 prefill：
`num_predict`(★★★ 限輸出) · `stop`(★★★ 提早停) · `num_ctx`(★★ prefill) · `think:false`(★★★ 限 qwen3/deepseek-r1)。
`temperature 0` 讓輸出確定可重現（變快只是輸出變短的副作用）。

## 評分
`score_response()` 比對：① 合法 JSON ② intent ③ entity_id ④ value(正規化去 %/度/degrees)。四項全中=✓。
gold=None 的模糊指令 → 回 `unknown` 才算對（優雅拒絕）。
指標：準確率(≥90%) / 一致性率(≥95%) / 合法JSON率(≥99%) / TTFT / TPS。

## 產出（皆在 `{時間}_ollama_test/`）
- `_test.log` — 依組分區段的(模型×設定檔)摘要 + 系統提示詞 + 逐案例 ✓✗
- `_output.log` — 完整回覆標 ✓✗（含組別）
- `_raw.log` — **原始請求/回應**，失敗含原因+stderr（診斷用）
- `_summary.csv` — 一列=一次 run（含 group、cold_start 欄）
- `_chart_{le4B|4to8B|8to14B}.png` — 每組：柱(時間)+準確率折線 ＋ 速度↔準確率散點
- `_chart_ALL.png` — 全部模型：準確率排名長條(依**大小組**著色) ＋ 散點
- `_chart_ALL_overview.png` — 全部模型：柱+散點**依準確率分 4 色**（100% / 80~99% / 60~80% / <60%）
- `per_model/{模型}.png` — **每模型一張**（N 模型=N 張）：左=準確率+時間、右=tokens數+時間，比較三設定差異

## 評估結論（早期 8 模型 Optimized，供快速參考）
| 模型 | 準確率 | 時間 | TPS | 備註 |
|---|---|---|---|---|
| **gemma4:e4b** | 100% | 1.29s | 31 | 🏆 又快又準 |
| gemma3:12b | 100% | 3.07s | 12 | 準但慢 |
| **qwen3:14b** | 87.5% | 1.82s | 12 | Hermes 候選 |
| **mistral-nemo:latest** | 87.5% | 1.65s | 16 | 128K, 工具呼叫 |
| llama3.1:8b | 75% | 1.18s | 22 | 工具呼叫成熟但本測偏低 |
| nemotron-mini | 31% | 0.77s | 42 | ❌ 中文崩潰，淘汰 |

**Hermes 推薦 3 個**：`gemma4:e4b`、`mistral-nemo:latest`、`qwen3:14b`。
⚠️ Hermes 另需「工具呼叫 + 64K 上下文」(本測未驗證)：qwen3/mistral 有文件背書；gemma4:e4b 工具呼叫若不穩，改用 `llama3.1:8b`。
> 註：20 模型分組大掃描已完成，最新結果見最近一次的 `{時間}_ollama_test/`（含 `_chart_ALL_overview.png` 與 `per_model/`）。

## 🔑 Ollama 伺服器實戰重點（2026-06-26，跨機/Hermes 測試時學到）
- **預設綁定**：macOS Ollama **GUI app 只聽 `127.0.0.1`，且不吃 `OLLAMA_HOST` 環境變數**（`launchctl setenv` 無效）。跨機（Pi5→Mac）會連不到、回 `Connection error`。解法：app Settings 開「網路連線」，或跑 headless `OLLAMA_HOST=0.0.0.0 ollama serve`。
- **Flash Attention**：GUI app 預設開（`--flash-attn auto`）；**裸 `ollama serve` 預設 `OLLAMA_FLASH_ATTENTION=false`** → 大 prompt 慢約 1.8x。跨機測試務必補 `OLLAMA_FLASH_ATTENTION=1`。
- **Context = 截斷/亂碼關鍵**：模型載入 context 太小（headless 預設 `num_ctx 4096`）會把大型 system+tool prompt 截斷，小模型（如 gemma4:e4b）會吐 `III` 退化字串。設 `OLLAMA_CONTEXT_LENGTH=65536` 解決——這也解釋了 Hermes 端一度需要砍工具（`-t file`），其實是 context 不足的假象。
- **跨機 serve 建議一行**：
  ```
  OLLAMA_HOST=0.0.0.0:11434 OLLAMA_FLASH_ATTENTION=1 OLLAMA_CONTEXT_LENGTH=65536 OLLAMA_KEEP_ALIVE=30m ollama serve
  ```

## 下一步（範圍外）
接 Home Assistant + Hermes Agent 端到端：`/v1` OpenAI 相容端點、`HASS_TOKEN`、4 個 HA 工具、`OLLAMA_CONTEXT_LENGTH=64000`（見 `ollama_m4_optimization_guide_zh.md` 主題四）。
伺服器端加速（遠端 Mac 設）：`OLLAMA_FLASH_ATTENTION=1`、`OLLAMA_KV_CACHE_TYPE=q8_0`、`OLLAMA_KEEP_ALIVE=30m`。
