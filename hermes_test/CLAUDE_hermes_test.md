# AI Home — Pi5 Hermes 端到端意圖識別評估

驗證「在 Ollama 純模型測試中準確率 >80% 的模型」，經過 **Pi5 Hermes Agent → Mac Ollama** 的真實鏈路後，
是否仍可用。延續 `ollama_ssh_test.py`（量純 Ollama），本腳本量「Hermes 端到端」。

## 檔案
- **`hermes_pi5_test.py`** — 主評估腳本（SSH 連 Pi5 跑 Hermes CLI）
- **`hermes_test_guide.html`** — 圖解說明（怎麼測/評/看圖），瀏覽器開
- **`CLAUDE_ollama_test.md`** — 上游純 Ollama 測試（本測的模型清單來源）
- **`{時間}_hermes_test/`** — 每次執行的產出資料夾（log/csv/png + Hermes/Mac 診斷全在裡面）

## 怎麼跑
```
python hermes_pi5_test.py
```
不需參數。頂部「使用者設定區」改 Pi5/Mac 連線與 `MODEL_GROUPS`。煙霧測試：每組各留 1 個模型。
腳本會自動：連 Pi5 → 備份並寫入 SOUL.md（系統提示詞）→ 連 Mac 建 `-64k` 變體 → 跑測試 → 還原設定 → 出報表。

## 架構（鏈路）與拓樸

```
[PC 控制端]   Windows + WSL2 · 跑 hermes_pi5_test.py · paramiko 收發 + 評分
    │
    │  ① SSH (paramiko)：送 hermes 指令
    ▼
[Raspberry Pi 5 · Hermes]   Hermes Agent v0.17.0 · aarch64/Debian · 192.168.150.61
    │   執行：hermes -z "<指令>" -m <model>   ← Agent 編排層（本測重點）
    │  ② HTTP POST /v1/chat/completions
    ▼
[MacBook Air · Ollama]   Ollama 0.30.6 · Apple M4 · 24GB 統一記憶體 · Metal GPU · 192.168.150.114
    │  ③ LLM 推論（Prefill → Decode）
    ▼
回應沿原路返回：Mac (Ollama) ──▶ Pi5 (Hermes) ──▶ PC（解析 + 評分 + 出報表）
```

### 規格
| 角色 | 機器 | 規格 | 位址 |
|---|---|---|---|
| 控制 / 評分 | PC | Windows + WSL2，跑 `hermes_pi5_test.py`（paramiko SSH 收發 + 評分） | — |
| Agent 編排 | Raspberry Pi 5 | Hermes Agent v0.17.0 · aarch64 / Debian bookworm(kernel 6.12) · Python 3.11.2 | 192.168.150.61 |
| LLM 推論 | MacBook Air | Ollama 0.30.6 · Apple M4 · 24GB 統一記憶體 · Metal GPU · macOS(Darwin 25) | 192.168.150.114 |

> 對比：`ollama_ssh_test.py` 是 PC 直接 SSH 進 Mac `curl` 打 Ollama，**不經 Pi5/Hermes**（少了中間 Agent 編排層）。

## 評估矩陣
**MODEL_GROUPS(≤4B/4~8B/8~14B 共 13 個) × TEST_CASES(16) × RUN_COUNT(4) = 832 次**。
（無 ollama 版的 OPTION_PROFILES 維度——Hermes CLI 無法逐請求帶 Ollama options。）

- **模型**：取自 `ollama_ssh_test.py` 最近一次測試「準確率 >80%」的 13 個，依參數量分三組。
- **案例**：8 條家居指令，先全中文(_ZH) 再全英文(_EN)=16 條，各有 Gold Answer。
- **冷啟動**：每案例跑 4 次；算平均時排除第 1 次（含模型載入），但第 1 次仍完整保留並印出。

## ⚠ 64K 上下文閘門 + 自建 `-64k` 變體（關鍵）
Hermes 啟動模型時要求上下文 ≥64K。**原生上下文 <64K 的模型必須先在 Mac 上建 `num_ctx 65536` 的 `-64k` 變體**
（光在 config 宣告 64000 無效，因架構上限沒到）。共 7 個：qwen3:4b/8b/14b、qwen2.5:7b/14b、qwen2.5-coder:14b、phi4:14b。

**腳本會自動建立**（`ensure_mac_model_variants()`，連 Mac 後、測試前）。若要手動建，在 Mac 上：
```bash
# ⚠ 必須寫實體 Modelfile 再 create；此版 Ollama(0.30.6) 用 stdin「-f -」會回 400 unknown type
printf 'FROM qwen3:14b\nPARAMETER num_ctx 65536\n' > /tmp/mf64k
ollama create qwen3:14b-64k -f /tmp/mf64k
# 其餘 6 個把 FROM 的 base 與輸出 tag 換掉即可，例如：
#   FROM phi4:14b        → ollama create phi4:14b-64k -f /tmp/mf64k
#   FROM qwen2.5:7b      → ollama create qwen2.5:7b-64k -f /tmp/mf64k
ollama list | grep 64k     # 驗證
```
原生上下文 ≥64K 的模型（gemma4:e2b/e4b、glm4:9b、gemma3:12b、mistral-nemo、deepseek-r1:14b）直接用原 tag，免變體。

## 強制 JSON 輸出（force-JSON）
Hermes 沒有 Ollama 的 `format:json` 護欄，模型可能回 markdown 圍欄或多嘴。測試期間腳本**暫時**把 Hermes 切到
具名 provider 並加 `extra_body={temperature:0, response_format:{type:json_object}}`，並逐模型宣告 `context_length`（過閘門）。
**測試後自動還原** config.yaml 與 SOUL.md（從 .bak）。評分前再用 `_extract_json()` 去圍欄/抓平衡括號保險。

## 評分（與 ollama 版一致）
`score_response()` 比對：① 合法 JSON ② intent ③ entity_id ④ value（正規化去 %/度/degrees）。四項全中=✓。
gold=None 的模糊指令 → 回 `unknown` 才算對（優雅拒絕）。
**指標**：準確率(≥90%) / 一致性率(≥95%) / 合法JSON率(≥99%) / 端到端時間（暖機 vs 冷啟動）。
> TTFT/TPS 在 Hermes CLI 取不到 → 標 N/A。改由 `hermes sessions export` 取每呼叫 token/turns，
> 由 Mac `server.log` 拆 prefill/decode（見 `speed_analysis.md`）。

## 系統提示詞（寫進 SOUL.md，非 API payload）
與 ollama 版同一份：智慧家庭指令解析器，只輸出 `{intent, entity_id, value}` JSON，內嵌 6 個設備 + 9 個 intent。
測試前備份原 SOUL.md → 寫入評估用提示詞 → 測試後還原（無原檔則刪除）。

## 產出（皆在 `{時間}_hermes_test/`，命名對齊 ollama 版）
- `{時間}_test.log` — 依大小組分區段的每模型摘要 + Blank Slate + 系統提示詞 + Mac 調校 + 逐案例 ✓✗
- `{時間}_output.log` — 完整回覆標 ✓✗（含組別）
- `{時間}_raw.log` — 原始送出命令/回應，失敗含原因+stderr
- `{時間}_summary.csv` — 一列=一次 run（含 group、is_cold、token/turns 欄）
- `{時間}_chart_{le4B|4to8B|8to14B}.png` — 每組：柱(端到端時間)+準確率折線 ＋ 速度↔準確率散點
- `{時間}_chart_ALL.png` — 全部模型：準確率排名長條(依大小組著色) ＋ 散點
- `{時間}_chart_ALL_overview.png` — 全部模型：依準確率分 4 色（100% / 80~99% / 60~80% / <60%）
- `per_model/{模型}.png` — 每模型一張：左=準確率+暖機/冷啟動時間、右=輸入/輸出 tokens + turns
- `speed_analysis.md` — 速度瓶頸判讀 + 最佳化槓桿（Hermes 專屬）
- `hermes_runtime_*.log` / `hermes_prompt_size.txt` / `hermes_sessions.jsonl` / `mac_ollama_*` — 診斷資料

## 🔑 實戰重要發現（2026-06-26）

### 0. 兩個入口腳本（依 Hermes 跑在哪台）
- `hermes_pi5_test.py` — `HERMES_TARGET="pi5"`，PC→Pi5(Hermes)→Mac(Ollama) 跨機。
- `hermes_mac_test.py` — `HERMES_TARGET="mac"`，Hermes 與 Ollama 同在 Mac，走 localhost。
（同一份邏輯，只差 target 與顯示字串。兩檔都支援 `HERMES_SMOKE=1` 只測 e4b。）

### 1. ⚠ Mac Ollama 預設只綁 `127.0.0.1` → 跨機(Pi5)連不到
症狀：Pi5 端 `API call failed after 3 retries: Connection error`、Mac server.log「來自 Pi5 請求 0 次」、**所有 case 開頭就全 fail**。
- macOS Ollama **GUI app 不吃 `OLLAMA_HOST`**（`launchctl setenv` 設了仍綁 loopback）。
- 跨機解：Mac 上改跑 headless serve 綁 0.0.0.0（先 `killall Ollama ollama`）：
  ```
  OLLAMA_HOST=0.0.0.0:11434 OLLAMA_FLASH_ATTENTION=1 OLLAMA_CONTEXT_LENGTH=65536 \
  OLLAMA_KEEP_ALIVE=30m nohup ollama serve >/tmp/ollama_lan.log 2>&1 &
  ```
  驗證：`lsof -nP -iTCP:11434 -sTCP:LISTEN` 要看到 `*:11434`；Pi5 `curl .../api/tags` 回 200。
- **Mac 測試走 localhost，不需 LAN**，用 GUI app 即可。永久解：Ollama app → Settings 開「網路連線」讓 GUI app 自綁 0.0.0.0。

### 2. ⚠ headless serve 預設 Flash Attention = OFF → 慢約 1.8x
GUI app 預設 `--flash-attn auto`(開)；裸 `ollama serve` 預設 `OLLAMA_FLASH_ATTENTION:false`。沒補調校時 e4b 暖機 ~28s；補 `OLLAMA_FLASH_ATTENTION=1` + `OLLAMA_CONTEXT_LENGTH=65536` 後指令類回到 ~15s。

### 3. ⚠⚠ 「III」亂碼根因 = context 截斷（不是 prompt 大小/機器/模型壞）
Hermes prompt ~57–66KB ≈ 1.4 萬+ tokens。模型被載成**小 context**(headless 預設 num_ctx 4096)時 prompt 被截斷 → token 退化吐 `III`。設 `OLLAMA_CONTEXT_LENGTH=65536`(prompt 塞得下)即不再 III。「只有 Mac 要砍工具」是當時 Mac 載成小 context 的假象——推論皆跑同一台 Mac Ollama，非機器本質差異。

### 4. ⭐ `-t file`(HERMES_TOOLSETS)應拿掉
`-t file` 只是「縮小 prompt 塞進小 context」的權宜，**有大 context 就不需要、且有害**。實測(Pi5 e4b, ctx 65536)：
| 設定 | 準確率 | III | 暖機平均 |
|---|---|---|---|
| 無 `-t file` | **49/49 100%** | 0 | **23.8s** |
| 有 `-t file` | ~78% | 0 | 28.4s(查詢類被 file 工具拖到 46s) |

預設：`hermes_mac_test.py` = `HERMES_TOOLSETS=""`；`hermes_pi5_test.py` = `"file"`(可用環境變數 `HERMES_TOOLSETS=""` 覆寫)。

### 5. 其他韌性修正
- SSH 加 TCP keepalive(15s) + 死連線自動重連 → 長測試不再閒置被斷線、避免重試打死 socket。
- 啟動先初始化：`pkill -x hermes` 只清殘留 **agent CLI**(不碰 `~/.hermes/bin` 的 HA daemon)、`ollama stop` 卸載已載入模型。
- 每模型背景取樣兩端行程 CPU/RAM → `{時間}_chart_resources.png` + `resource_usage.md`。
- force-JSON 寫進 config.yaml **最底部** `custom_providers: MacBookAir.extra_body`(`temperature:0` + `response_format:json_object`)；上半部只看到 `provider: MacBookAir` 易誤判為「沒設定」。

## 下一步（範圍外）
接 Home Assistant + 真實工具呼叫；伺服器端加速（Mac 設 `OLLAMA_FLASH_ATTENTION=1`、`OLLAMA_KV_CACHE_TYPE=q8_0`、
`OLLAMA_KEEP_ALIVE=30m`）；Hermes 常駐（gateway/daemon）省去每次 CLI 冷啟動重掃外掛。詳見 `speed_analysis.md`。
