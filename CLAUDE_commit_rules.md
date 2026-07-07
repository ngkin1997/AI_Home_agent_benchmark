# Git Commit Message 規則（AI 提交專用）

本檔案規範 Claude Code（或其他 AI agent）在這個 repo 建立 git commit 時的 commit message 格式，
取代 `~/.claude/rules/common/git-workflow.md` 的通用 `<type>: <description>` 慣例——本檔案是
這個專案專屬的覆寫，只在這個 repo 生效。

## 格式

```
[FEATURE|ENHANCEMENT|BUGFIX] {標題}
Customer: N/A
Product: N/A
Config: N/A
Description: {這次改了什麼、為什麼改}
Modified Symptom: {僅 BUGFIX 需要填寫實際內容；FEATURE/ENHANCEMENT 固定 N/A}
Rootcause: {僅 BUGFIX 需要填寫實際內容；FEATURE/ENHANCEMENT 固定 N/A}
Solution: {僅 BUGFIX 需要填寫實際內容；FEATURE/ENHANCEMENT 固定 N/A}
Bug ID: N/A
Related Revision: N/A
Author: Claude-{Model}
```

## 標籤（三選一）

- `[FEATURE]`：新增前所未有的功能。
- `[ENHANCEMENT]`：既有功能的改良/擴充（例如加裝置、加測試案例、調整 prompt、調整 MODELS 清單）。
- `[BUGFIX]`：修正錯誤行為。**這種情況下 `Modified Symptom`/`Rootcause`/`Solution` 三個欄位必須
  寫實際內容，不能留 N/A：**
  - `Modified Symptom`：修正前觀察到的錯誤現象。
  - `Rootcause`：根本原因。
  - `Solution`：怎麼修的。

## 各欄位規則

| 欄位 | 規則 |
|---|---|
| Customer | 固定 `N/A`（個人 benchmark repo，無外部客戶） |
| Product | 固定 `N/A` |
| Config | 固定 `N/A` |
| Description | 必填，簡述這次改了什麼、為什麼改（1-3 句） |
| Modified Symptom | 非 BUGFIX 固定 `N/A`；BUGFIX 必填 |
| Rootcause | 非 BUGFIX 固定 `N/A`；BUGFIX 必填 |
| Solution | 非 BUGFIX 固定 `N/A`；BUGFIX 必填 |
| Bug ID | 固定 `N/A`（這個專案沒有外部 issue tracker） |
| Related Revision | 通常 `N/A`；若這次改動明確承接/修正某個先前 commit，可填該 commit 短 hash |
| Author | `Claude-{Model}`，`{Model}` 填當下實際執行 commit 的模型名稱（例如 `Claude-Sonnet-5`），依實際狀況填，不要寫死 |

## 範例

```
[BUGFIX] 修正 Dify elapsed_time 為負數時未 fallback 回 wall-clock 的問題
Customer: N/A
Product: N/A
Config: N/A
Description: _invoke_dify() 在 Dify 自報 elapsed_time 為負數時，仍把負數當成有效耗時使用，未退回
本地量測的 wall-clock 時間。
Modified Symptom: summary.csv 裡偶爾出現 -1.23s 這種負數耗時。
Rootcause: `call["elapsed_time"] or wall` 在 Python 中對負數視為真值，不會觸發 fallback。
Solution: 改成 `call["elapsed_time"] if call["elapsed_time"] and call["elapsed_time"] > 0 else wall`。
Bug ID: N/A
Related Revision: N/A
Author: Claude-Sonnet-5
```

## git add 前的安全檢查

在執行 `git add` 之前，必須先檢查即將加入的檔案是否包含下列任一類型的敏感內容：

- 私鑰/憑證檔案：`*.pem`、`*.key`、`*.pfx`、`*.p12`、`id_rsa`、`id_ed25519`、`id_ecdsa`（`.pub`
  公鑰以外的私鑰本體）
- SSH 相關：`.ssh/` 目錄下的私鑰、`known_hosts`（可能洩漏內部主機清單）
- 檔案內容中含有 `BEGIN PRIVATE KEY`、`BEGIN RSA PRIVATE KEY`、`BEGIN OPENSSH PRIVATE KEY`、
  `BEGIN EC PRIVATE KEY` 等私鑰 PEM 標頭
- 機密設定檔：`.env`、`credentials.json`、雲端 service account json、`.netrc`
- 其他明顯會影響網路安全的檔案（例如寫死 API key/資料庫密碼的設定檔、內含 private key 欄位的
  WireGuard/VPN 設定檔）

**只要偵測到上述任一種情況：**

1. **禁止 `git add` 該檔案**——不把它加進暫存區。
2. **把該檔案路徑加入 `.gitignore`**（`.gitignore` 不存在就新增一個）。
3. 明確告知 User 偵測到哪個檔案、為什麼被排除，讓 User 決定後續處理（例如換成不含機密的版本，
   或本來就該只留在本機、不必進版控）。

這個檢查**每次** `git add` 之前都要做，不是只有第一次設定 `.gitignore` 時做一次。

## 跟全域規則的關係

`~/.claude/rules/common/git-workflow.md` 的 `<type>: <description>` 格式跟全域 attribution 停用
設定，在其他專案仍然適用；本檔案只在這個 repo 覆寫 commit message 的格式，並加上 git add 前的
機密檔案檢查。全域「不寫 Co-Authored-By」的設定維持不變——`Author` 欄位本身就是署名，不需要額外
加 attribution 行。
