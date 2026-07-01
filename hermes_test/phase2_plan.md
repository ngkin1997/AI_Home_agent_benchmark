# AI Home — Phase 2 計劃（端到端整合 + 模型選型）

## 目標鏈路
```
TG / 線上軟體（收訊）
   → Hermes Agent（Pi5）
      → Local LLM（Mac Ollama）解析意圖 + 決定工具呼叫
         → 呼叫 Home Assistant（工具/函式呼叫）
            → 控制 / 回報 Matter Device
         ← 成功 / 失敗狀態
      ← 整理回覆
   → 回傳成功 / 失敗到 TG
```

## 一、模型選型結論（依本次 Hermes 端到端實測，2026-06-24）

### 推薦（依使用情境取捨）
| 排名 | 模型 | 準確率 / 一致性 | 暖機延遲 | 為何推薦 |
|---|---|---|---|---|
| 🥇 主力 | **qwen3:8b-64k** | 93.8% / 93.7% | ~20s | 準確、穩定、合法JSON 100%；**qwen3 家族工具呼叫文件背書最強**，最可能撐住 HA function-call |
| 🥈 低延遲 | **qwen2.5:7b-64k** | 91.7% / 91.7% | **~6.9s（最快好用）** | 互動體感最佳；qwen2.5 有工具呼叫支援。適合 TG 即時對話 |
| 🥉 高準確 | **gemma4:e4b** | 100% / 100% | ~16s | 意圖最準最穩；⚠ gemma 工具呼叫較少文件背書，須先驗證 |
| 候補 | qwen3:14b-64k | 100% / 95.8% | ~34s | 最準但偏慢，僅在準確率優先且可接受延遲時用 |

### 淘汰 / 不建議
- **gemma3:12b、phi4:14b-64k**：端到端 **0%**（Hermes「no final response」全失敗）→ 直接淘汰。
- **mistral-nemo（42%）、qwen2.5:14b（60%）、qwen2.5-coder:14b（62%）**：經 Hermes 大幅退化、一致性差 → 不建議。
- **deepseek-r1:14b**：87.5% 但 **55s** 太慢、一致性 54% → 推理模型不適合即時家控。
- **glm4:9b**：雖快（6.6s）但一致性僅 50% → 同一句話結果飄，不可靠。

### ⚠ 最大保留：工具呼叫尚未驗證（Phase 2 第一要務）
本次只測「SOUL.md 提示詞 + force-JSON 強制吐意圖 JSON」，**沒有測真正的 function calling**。
真實鏈路要模型**主動正確地呼叫 HA 工具**（帶對的參數），這是另一種能力——準確率排名可能因此重排。
**上線模型必須先通過工具呼叫測試再定案。**

## 二、為什麼「純 Ollama 高分」會在 Hermes 掛掉（根因，已實證）
針對 0% 全失敗的 `gemma3:12b`、`phi4:14b-64k` 做了根因深挖（2026-06-24，已還原所有暫時改動）：

| 驗證 | 結果 | 意義 |
|---|---|---|
| 直接打 Mac Ollama `/v1/chat/completions`（gemma3:12b） | ✅ 回 `{"intent":"turn_on"}`、finish_reason `stop` | **模型本身正常**，連 `response_format:json_object` 都吐合法 JSON |
| 經 Hermes `-z`（gemma3:12b / phi4） | ❌ 空輸出 `no final response` | 失敗在 **Hermes 那層** |
| 對照 gemma4:e4b 同連線同指令 | ✅ 正常 | 排除網路 / 斷線 |
| `agent.log`（DEBUG） | 只記到「外掛載入完成」，對 LLM 那一輪**完全無 log** | Hermes 收到回覆但沒當成最終回覆 |
| `errors.log` | **空**，無 traceback | Hermes 不視為錯誤，靜默判失敗 |

**結論**：不是斷線、也不是模型不會答——是 **Hermes 的 agent loop 無法「收尾」這兩個模型的輸出**。
Hermes 送上工具 schema、期待模型回「工具呼叫」或符合格式的 final assistant message；gemma4:e4b / qwen3 家族的輸出形狀符合 → 收得到 final ✅；
gemma3:12b / phi4 以 Hermes 認不得的形狀回（被當未完成的 tool-call 嘗試 / 非終結訊息）→ loop 結束無可用 final → 靜默失敗。
**模型對「大 prompt + 結構化約束 + agent 協定」的相容性，比裸準確率更關鍵。**

### 要不要修這兩個模型？→ 不必要，建議跳過
- 已有多個經 Hermes 驗證可用的模型（gemma4:e4b、qwen3:14b/8b、qwen2.5:7b），gemma3:12b / phi4 是**多餘的**，補不了缺口，修的邊際效益 ≈ 0。
- 修的難度：關工具 schema＝治標不治本（放棄工具呼叫用途）；改 chat template／提示＝model-specific 且脆弱；動 Hermes agent loop＝碰上游內部、維護成本高。
- **決策**：淘汰 gemma3:12b、phi4，力氣放在 P0（用可用模型驗證真正的工具呼叫）。真要用它們，只走「簡單意圖直連 Ollama `/v1`」（已驗證直連正常）的雙層路徑（見 P4）。

## 三、Phase 2 下一步（依優先序）

### P0 — 工具呼叫可靠度驗證（先做，會決定最終選型）
1. 在 Hermes 啟用 Home Assistant toolset（目前 config `disabled_toolsets` 含 `homeassistant`，需開啟）。
2. 定義 4 個 HA 工具：`turn_on/off`、`set_brightness/color/temperature`、`get_state`、`lock/unlock`。
3. 用同一組 16 案例，改測「模型是否正確發出 function call（工具名 + entity_id + value）」，
   產出像本次一樣的準確率 / 一致性 / 延遲報表（可複用 `hermes_pi5_test.py` 的評分骨架，改評 tool-call）。
4. 以工具呼叫成功率重排 qwen3:8b / qwen2.5:7b / gemma4:e4b，定最終主力。

### P1 — Home Assistant + Matter 串接
5. HA 端：建立長期 token（`HASS_TOKEN`）、確認 Matter 整合已接入、列出真實 entity_id。
6. 把 SOUL.md / 工具 schema 內的假設備（light.living_room…）換成**真實 Matter 實體**。
7. Mac Ollama 設 `OLLAMA_CONTEXT_LENGTH=64000`（與 Hermes 64K 閘門一致）。
8. 端到端冒煙：一句「打開客廳燈」真的點亮 Matter 燈，並讀回狀態確認。

### P2 — TG 入口 / 出口 + 狀態回報
9. TG bot：收訊 → 丟給 Hermes（gateway/daemon 模式）→ 取回結果 → 回傳使用者。
10. **成功 / 失敗狀態**：HA 工具回傳結果要被模型/Hermes 正確轉述（如「✅ 客廳燈已開」/「❌ 設備離線」），不可只回 JSON。
11. 逾時 / 重試 / 錯誤處理：設備離線、HA 無回應、模型逾時時的友善回覆。

### P3 — 延遲 / 常駐最佳化（本次實測延遲偏高，必做）
12. **Hermes 常駐**（gateway/daemon）取代每次 `hermes -z` 冷進程——目前每呼叫重掃外掛 ~0.9s+，且失去前綴快取。
13. Mac Ollama：`OLLAMA_KEEP_ALIVE=30m`（模型不卸載、保前綴快取）、`OLLAMA_FLASH_ATTENTION=1`、`OLLAMA_KV_CACHE_TYPE=q8_0`。
14. **精簡工具 schema / SOUL.md**：固定 prompt 越小，prefill 越快、相容性越好（可能也救回部分被打壞的模型）。
15. 限制輸出：要求「只回工具呼叫 / 簡短狀態」，砍 decode（暖機後 decode 是主成本）。

### P4 — 架構與韌性
16. **雙層架構**：簡單意圖（開關燈）直連 Ollama（~1.3s，見上游 ollama 測試）；只有複雜任務才走完整 Hermes agent，兼顧速度與能力。
17. 監控：保留本次的 log / sessions / server.log 擷取機制，上線後持續追準確率與延遲。

## 四、驗收標準（Phase 2 完成定義）
- 從 TG 發「打開客廳的燈 / Turn on the living room light」，**真實 Matter 燈被點亮**，TG 收到「✅ 成功」。
- 設備離線時 TG 收到明確「❌ 失敗（原因）」。
- 端到端延遲（含常駐優化後）≤ 可接受門檻（建議簡單指令 < 5s）。
- 選定主力模型的**工具呼叫成功率 ≥ 95%**、中英文皆可。

## 參考產出
- 本次端到端報表：`20260624_045524_hermes_test/`（test.log / charts / speed_analysis.md）
- 純 Ollama 對照：`20260623_190636_ollama_test/`
- 腳本與說明：`hermes_pi5_test.py`、`CLAUDE_hermes_test.md`、`hermes_test_guide.html`
