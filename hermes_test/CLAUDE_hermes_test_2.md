# Pi5 Hermes + Mac Ollama A+B 優化記錄

本文件記錄本次為了解決 Pi5 Hermes 端到端延遲過長（10s ~ 26s），在 `hermes_test.py` 中實作的 **A+B 雙效優化**與**自動還原**之成果重點。

---

## 🚀 優化重點實作 (A+B)

### 方案 A：Hermes Gateway 常駐模式 (消除進程與外掛重掃開銷)
* **自動部署**：測試前修改 `.env` 寫入 API 伺服器設定，改為 HTTP 請求（打 `http://127.0.0.1:8642`）。
* **啟動修復**：
  * 使用 **32 字元安全金鑰**，並在 `.env` 中加入 `GATEWAY_ALLOW_ALL_USERS=true`，解決 Gateway 在 `0.0.0.0` 啟動時的安全阻擋。
  * 動態修改 `config.yaml` 並重啟背景 Gateway，實現多模型自動切換。
* **還原機制**：測試後自動還原 `.env` 與 `config.yaml`，並關閉背景 Gateway 進程。

### 方案 B：Ollama 環境調校 (加速推理並保持模型駐留)
* **變數設定**：SSH 寫入 Mac 環境變數加速 Ollama：
  * `OLLAMA_FLASH_ATTENTION=1` (Prefill 加速 ~30%)
  * `OLLAMA_KV_CACHE_TYPE=q8_0` (量化快取，節省記憶體)
  * `OLLAMA_KEEP_ALIVE=30m` (模型駐留 30 分鐘，消除冷啟動)
* **進程清理**：重啟時除退出 GUI `Ollama.app` 外，一併 `pkill` 清理 Mac 上殘留的 CLI `ollama serve`，確保調校變數 100% 在 11434 端口生效。
* **指標收集**：修正日誌路徑為標準的 `~/.ollama/logs/server.log`，成功擷取 prefill/decode 數據。
* **還原機制**：測試後自動將環境變數 `unsetenv`並重啟 Ollama 回歸原狀。

---

## 📊 驗證結果 (以 `gemma4:e2b` 煙霧測試為例)

| 測試類型 | 優化前時間 | 優化後時間 (A+B) | 瓶頸與成效分析 |
| :--- | :--- | :--- | :--- |
| **冷啟動** (首次載入) | ~26.0s | **17.85s** | 包含模型載入與首次 Prefill (8.8s) |
| **熱啟動** (快取命中) | ~10.0s | **7.47s ~ 10.97s** | 速度提升，瓶頸轉移至 Decode 推理時間 |

### 💡 核心效能發現：
1. **Prefill 瓶頸完全消除**：
   * 由於常駐 Gateway 與 Ollama Keep Alive 機制發揮作用，熱啟動下的 `prompt eval time` 從 8.8s 降至 **`35.3 ms`**（快取極度命中，僅 evaluate 了 1 個 token）。
2. **Decode 成為硬性限制**：
   * 熱啟動下的平均 Decode 耗時約為 **`7.04s`**。
   * 雖 JSON 輸出極短，但 `gemma4:e2b` 內部生成了約 **180 個 reasoning/thinking tokens**，在此推理速度 (~25.5 tok/s) 下，7 秒的 Decode 為物理限制。

---

 
---
 
## 🔒 還原完整性確認
測試完成或異常中斷時，`finally` 區塊保證 100% 還原：
1. **Pi5 主機**：`SOUL.md`、`config.yaml`、`.env` 均恢復測試前原貌，背景 Gateway 關閉。
2. **Mac 主機**：`launchctl` 與 `launchd` 環境變數全數 unset，CLI 進程清空，Ollama 重啟恢復原配置。

---

## 🖥️ Web 儀表板與長期服務功能 (Web Dashboard & Daemon Service)
為了視覺化分析 `hermes_sessions.jsonl` 日誌，實作了 Port 8080 常駐的 Web 儀表板服務。

### 1. 歷史導入記錄與環境自動識別
* **歷史清單持久化**：
  * 上傳的 `.jsonl` 檔案會存檔於時間戳資料夾，並在 `dashboard_runs/history.json` 中建立索引。
  * 系統啟動時若無 `history.json`，會**自動掃描** `dashboard_runs/` 底下的所有目錄，動態重建完整的歷史清單，無須重跑測試。
* **智慧環境識別**：
  * 當導入 `.jsonl` 時，系統會自動在 System Prompt 或 `uname` 中檢索關鍵字：
    * 包含 `Darwin` / `MacBook` / `macOS` ➔ 自動判定為 **`💻 Mac`**。
    * 包含 `Linux` / `rpi` / `Raspberry` ➔ 自動判定為 **`🍓 Pi5`**。
  * 識別結果將直接呈現在儀表板頂部統計資訊、首頁「歷史導入記錄」表格與歷史下拉選單中。
* **歷史快速切換**：
  * 首頁顯示所有已導入 JSONL 檔案的時間、名稱、環境、Runs 數量與受測模型，並提供快速按鈕一鍵跳轉。

### 2. UI 文字框自由縮放支援
* 對「核心系統指令 (Core System Prompt)」、「Hermes 框架與內置技能指引 (Framework & Skills Guidance)」、「思考推理過程 (Thinking Process)」與「最終輸出回覆 (Output Response)」的文字區塊，注入 `resize: vertical;` 屬性，並放寬 `max-height` 限制，支援用戶在瀏覽器端隨意拖拽縮放高度，解決超長提示詞被阻擋或裁切的問題。

---

## 🐛 修復：gateway 模式未限縮 toolset，導致小模型（gemma4:e4b）退化

### 症狀
全量測試（`HERMES_MODE="gateway"`, `HERMES_TARGET="mac"`）跑到 `gemma4:e4b` 大量失敗（`Gateway API 呼叫失敗` 空錯誤 / `III` 垃圾輸出），但**同一顆 e4b 在 CLI 模式（含 Mac）完全正常**。

### 根因：CLI 路徑 vs gateway 路徑的 toolset 差異（非模型、非硬體、非 Mac/Pi5 差異）
* CLI 模式 `build_hermes_command()` 會帶 `-t file` 旗標，把啟用 toolset 限縮成最小集；gateway 模式走 curl `/v1/chat/completions`，**不吃 `-t`**。
* config.yaml 的 `platform_toolsets` 只定義了 `cli: [file, terminal]` 等，**沒有 api/gateway 平台條目** → API server fallback 到頂層 `toolsets: [hermes-cli]`（完整工具集）。
* 完整 toolset 下，`gemma4:e4b` 被工具使用壓力/enforcement 帶歪而退化（prompt token 前後其實都 ~2641，因 Hermes 開了 `tool_search`，工具不整包進 prompt；**真正觸發點是「可用 toolset 集合」而非 prompt 大小**）。
* 對照：`20260624_210455`（CLI `-t file`）e4b 乾淨 JSON、正確；本次 gateway 全退化。`gemma4:e2b` 較耐，故 49/49 正常。

### 修法
在 `apply_force_json()`（測試前改 config、測試後由 `.hermestest.bak` 還原的單一進出點）新增：當 `HERMES_TOOLSETS` 非空時，把 config 的 `toolsets` 與各 gateway 平台名（`api`/`api_server`/`gateway`/`cli`）都設成 `["file"]`，對齊 CLI 的 `-t file`。
* 只在有設 `HERMES_TOOLSETS` 時生效；CLI 模式行為不變；還原沿用既有 `.hermestest.bak`，免加還原邏輯。
* `switch_gateway_model()` 為整檔 YAML round-trip 只改 `model.default`，會保留此 toolset 限縮。

### 驗證（gateway 煙霧，單測 e4b，`20260625_092441_hermes_test`）
* 4/4 全部 `valid_json=True, correct=True`，輸出乾淨 `{"intent":"turn_on",...}`，無 `III`；token 有值（input 2641 / output 22）。
* 因果明確：唯一變數（toolsets→`["file"]`）使 e4b 從 0% → 100%。
* 測試後 config.yaml/.env/SOUL/Ollama 變數全數還原。

### 附帶（同次）：gateway 模式 token 擷取修復
gateway 模式下 `hermes sessions export` 的 `source != "cli"` 過濾會丟掉所有 session（`hermes_sessions.jsonl` 空、CSV token 全 N/A）。改為直接從 API 回應的 `usage` 取 `prompt_tokens→input_tokens`、`completion_tokens→output_tokens`（`run_gateway_hermes_test()` + run_data），gateway 模式跳過 sessions export。`cache_read/turns/tool_calls/api_calls` 因 `usage` 不提供仍為 N/A。
