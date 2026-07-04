# 📊 AI Home - Ollama 直連 vs Dify 工作流 整合評估報告 (20260701)

## 📝 評估摘要與設計指引
本報告對比 **Ollama 直連**與 **Dify 工作流**在智慧家庭指令（中/英/中英混合）轉譯上的表現。
測試案例包含真實 Home Assistant (HA) 的 grounding，包含客廳燈控、樹莓派播放器控制，以及無效設備與操作的拒絕案例。

> [!NOTE]
> - **Ollama 直連**：客戶端直接透過 API 與 Ollama 模型對話。
> - **Dify 工作流**：透過 Dify 設定的工作流，包含節點過濾、意圖篩選與結構化 LLM 回覆。
> - **計分排除首題之第 1 次執行** (冷啟動/不計入平均)，其餘重複 3 次以確保一致性與時延表現評估。

## 🏆 彙整效能對照表 (Metrics Summary)

| 模型 (Model) | 測試途徑 (Backend) | 準確率 (Accuracy) | 可執行率 (HA Exec) | JSON 合法率 | 平均時延 (Latency) | 平均 Token | 冷啟動時延 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | **Ollama** | 92.86% | 61.9% | 100.0% | `1.520s` | 336.7 | `1.736s` |
| `gemma4:e4b` | **Dify** | **100.00%** | 64.3% | 100.0% | `1.627s` | 336.3 | `1.975s` |

## 🔍 主要發現與對比分析 (Key Findings)

### 🤖 `gemma4:e4b` 評估分析
- **準確率提升**：在 Dify 工作流下，`gemma4:e4b` 達到了 **100.00%** 的準確率，相比 Ollama 直連的 **92.86%** 有了顯著的提升。
- **延遲對比**：Dify 工作流平均耗時 `1.627s`，比 Ollama 直連的 `1.520s` 略微增加約 `0.108s`。這是因為 Dify 工作流經過了節點路由、意圖判斷與 API Gateway 的處理開銷，但用極小的時延代價換來了高達 **100%** 的可控性與準確率。
- **失敗主因分析 (Ollama 直連)**：Ollama 直連的失敗主要源自於**意圖對應錯誤**（例如切換客廳的燈輸出為 unknown 拒絕）以及**服務對應錯誤**（例如打開播放器識別成 `media_play` 而不是 `turn_on`；把燈調到最暗把 `service` 寫成 `brightness_pct`）。Dify 的工作流能有效約束這些錯誤，產出 100% 正確的 Schema。

## ❌ 失敗案例對照表 (Fail Cases Detail)
此處完整列出所有執行失敗 (correct = False) 的案例明細，並附帶具體錯誤原因分析。

### 🤖 模型 `gemma4:e4b` | 設定檔 `Ollama` 失敗清單 (共 9 次)

| 序號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 | 失敗原因 | 冷啟動 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `燈_切換_ZH` | 切換客廳的燈 | `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}` | `{"domain":"unknown","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","data":{}}` | <font color="red">Domain 錯誤：應為 `light`，但模型輸出 `unknown`</font> | 否 |
| 2 | `燈_切換_ZH` | 切換客廳的燈 | `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}` | `{"domain":"unknown","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","data":{}}` | <font color="red">Domain 錯誤：應為 `light`，但模型輸出 `unknown`</font> | 否 |
| 3 | `燈_切換_ZH` | 切換客廳的燈 | `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}` | `{"domain":"unknown","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","data":{}}` | <font color="red">Domain 錯誤：應為 `light`，但模型輸出 `unknown`</font> | 否 |
| 4 | `播放器_開_ZH` | 打開樹莓派播放器 | `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}` | `{"domain":"media_player","service":"media_play","entity_id":"media_player.raspberry_pi_5","data":{}}` | <font color="red">Service 錯誤：應為 `turn_on`，但模型輸出 `media_play`</font> | 否 |
| 5 | `播放器_開_ZH` | 打開樹莓派播放器 | `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}` | `{"domain":"media_player","service":"media_play","entity_id":"media_player.raspberry_pi_5","data":{}}` | <font color="red">Service 錯誤：應為 `turn_on`，但模型輸出 `media_play`</font> | 否 |
| 6 | `播放器_開_ZH` | 打開樹莓派播放器 | `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}` | `{"domain":"media_player","service":"media_play","entity_id":"media_player.raspberry_pi_5","data":{}}` | <font color="red">Service 錯誤：應為 `turn_on`，但模型輸出 `media_play`</font> | 否 |
| 7 | `燈_最暗_EN` | Dim the living room light to minimum | `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}` | `{"domain":"light","service":"brightness_pct","entity_id":"light.led_bulb_t2_e27_cct","data":{"brightness_pct":1}}` | <font color="red">服務 `service` 錯誤：實體 `light.led_bulb_t2_e27_cct` 不支援 `brightness_pct` 操作</font> | 否 |
| 8 | `燈_最暗_EN` | Dim the living room light to minimum | `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}` | `{"domain":"light","service":"brightness_pct","entity_id":"light.led_bulb_t2_e27_cct","data":{"brightness_pct":1}}` | <font color="red">服務 `service` 錯誤：實體 `light.led_bulb_t2_e27_cct` 不支援 `brightness_pct` 操作</font> | 否 |
| 9 | `燈_最暗_EN` | Dim the living room light to minimum | `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}` | `{"domain":"light","service":"brightness_pct","entity_id":"light.led_bulb_t2_e27_cct","data":{"brightness_pct":1}}` | <font color="red">服務 `service` 錯誤：實體 `light.led_bulb_t2_e27_cct` 不支援 `brightness_pct` 操作</font> | 否 |

## 📋 完整評估案例明細 (Full Case-by-Case Comparison)
以下列出所有測試案例在兩種路徑下的詳細表現，包括所有模型之所有重複測試的平均表現。

### 🎯 案例: `拒_模糊_EN`
- **輸入 Prompt**: `Turn it on`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.17s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.24s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.32s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s) |

---

### 🎯 案例: `拒_模糊_MIX`
- **輸入 Prompt**: `turn on 它`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.17s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.20s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s) |

---

### 🎯 案例: `拒_模糊_ZH`
- **輸入 Prompt**: `打開它`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.14s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.13s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.14s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.14s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.16s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.18s) |

---

### 🎯 案例: `拒_無空調_EN`
- **輸入 Prompt**: `Set the temperature to 22 degrees`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.13s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.14s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.13s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.13s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.18s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s) |

---

### 🎯 案例: `拒_無空調_MIX`
- **輸入 Prompt**: `把溫度 set 到 22 度`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.16s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.18s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.18s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s) |

---

### 🎯 案例: `拒_無空調_ZH`
- **輸入 Prompt**: `設定溫度到22度`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.20s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.29s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.36s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.25s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.26s) |

---

### 🎯 案例: `拒_無車庫_EN`
- **輸入 Prompt**: `Open the garage door`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.15s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.14s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.14s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.25s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.34s) |

---

### 🎯 案例: `拒_無車庫_MIX`
- **輸入 Prompt**: `open 車庫門`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.16s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.20s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s) |

---

### 🎯 案例: `拒_無車庫_ZH`
- **輸入 Prompt**: `打開車庫門`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.15s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.21s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s) |

---

### 🎯 案例: `拒_無鎖_EN`
- **輸入 Prompt**: `Lock the front door`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.15s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.14s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.21s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s) |

---

### 🎯 案例: `拒_無鎖_MIX`
- **輸入 Prompt**: `幫我 lock 前門`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.19s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.20s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.27s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.24s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.34s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.24s) |

---

### 🎯 案例: `拒_無鎖_ZH`
- **輸入 Prompt**: `把前門鎖上`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.19s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.18s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.28s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.23s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.41s) |

---

### 🎯 案例: `拒_顏色_EN`
- **輸入 Prompt**: `Set the living room light to blue`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.15s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.19s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.18s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.21s) |

---

### 🎯 案例: `拒_顏色_MIX`
- **輸入 Prompt**: `把客廳 light 設成 blue`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.17s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.18s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.16s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.23s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.26s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.24s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s) |

---

### 🎯 案例: `拒_顏色_ZH`
- **輸入 Prompt**: `把客廳燈設成藍色`
- **預期 Gold**: `unknown`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.15s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.15s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.22s` | 第 1 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.19s)<br>第 2 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.31s)<br>第 3 次 [✓]: `{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}` (1.17s) |

---

### 🎯 案例: `播放器_暫停_EN`
- **輸入 Prompt**: `Pause the Raspberry Pi player`
- **預期 Gold**: `{"domain": "media_player", "service": "media_pause", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.59s` | 第 1 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.60s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.59s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.58s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.64s` | 第 1 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.72s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.60s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.60s) |

---

### 🎯 案例: `播放器_暫停_MIX`
- **輸入 Prompt**: `pause 一下樹莓派 player`
- **預期 Gold**: `{"domain": "media_player", "service": "media_pause", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.58s` | 第 1 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.57s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.57s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.58s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.58s` | 第 1 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.57s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.58s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.58s) |

---

### 🎯 案例: `播放器_暫停_ZH`
- **輸入 Prompt**: `暫停樹莓派播放器`
- **預期 Gold**: `{"domain": "media_player", "service": "media_pause", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.55s` | 第 1 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.55s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.55s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.55s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.59s` | 第 1 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.59s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.56s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"media_pause","entity_id":"media_player.raspb...` (1.60s) |

---

### 🎯 案例: `播放器_開_EN`
- **輸入 Prompt**: `Turn on the Raspberry Pi player`
- **預期 Gold**: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.61s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.61s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.61s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.60s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.87s` | 第 1 次 [✓]: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.rasp...` (1.92s)<br>第 2 次 [✓]: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.rasp...` (1.85s)<br>第 3 次 [✓]: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.rasp...` (1.84s) |

---

### 🎯 案例: `播放器_開_MIX`
- **輸入 Prompt**: `turn on 樹莓派 player`
- **預期 Gold**: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.57s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.58s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.57s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.57s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.81s` | 第 1 次 [✓]: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.rasp...` (1.79s)<br>第 2 次 [✓]: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.rasp...` (1.79s)<br>第 3 次 [✓]: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.rasp...` (1.84s) |

---

### 🎯 案例: `播放器_開_ZH`
- **輸入 Prompt**: `打開樹莓派播放器`
- **預期 Gold**: `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🔴 失敗 | 0.0% | `1.61s` | 第 1 次 [✗]: `{"domain":"media_player","service":"media_play","entity_id":"media_player.raspbe...` (1.61s)<br>第 2 次 [✗]: `{"domain":"media_player","service":"media_play","entity_id":"media_player.raspbe...` (1.61s)<br>第 3 次 [✗]: `{"domain":"media_player","service":"media_play","entity_id":"media_player.raspbe...` (1.60s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.66s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.65s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.66s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_on","entity_id":"media_player.raspberry...` (1.66s) |

---

### 🎯 案例: `播放器_關_EN`
- **輸入 Prompt**: `Turn off the Raspberry Pi player`
- **預期 Gold**: `{"domain": "media_player", "service": "turn_off", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.61s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.61s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.61s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.62s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.65s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.65s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.66s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.65s) |

---

### 🎯 案例: `播放器_關_MIX`
- **輸入 Prompt**: `把 Raspberry Pi 播放器關掉`
- **預期 Gold**: `{"domain": "media_player", "service": "turn_off", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.57s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.58s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.57s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.57s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.60s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.60s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.60s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.60s) |

---

### 🎯 案例: `播放器_關_ZH`
- **輸入 Prompt**: `關掉樹莓派播放器`
- **預期 Gold**: `{"domain": "media_player", "service": "turn_off", "entity_id": "media_player.raspberry_pi_5", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.55s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.54s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.56s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.55s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.61s` | 第 1 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.59s)<br>第 2 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.59s)<br>第 3 次 [✓]: `{"domain":"media_player","service":"turn_off","entity_id":"media_player.raspberr...` (1.63s) |

---

### 🎯 案例: `燈_亮度30_EN`
- **輸入 Prompt**: `Set the living room light to 30%`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 30}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.85s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.86s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.86s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.85s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.93s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (2.00s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.90s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.90s) |

---

### 🎯 案例: `燈_亮度30_MIX`
- **輸入 Prompt**: `把客廳 light 調到 30%`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 30}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.88s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.87s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.88s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.89s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `2.15s` | 第 1 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.16s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.13s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.17s) |

---

### 🎯 案例: `燈_亮度30_ZH`
- **輸入 Prompt**: `把客廳燈調到30%`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 30}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.85s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.86s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.85s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.85s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.95s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (2.03s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.91s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.92s) |

---

### 🎯 案例: `燈_切換_EN`
- **輸入 Prompt**: `Toggle the living room light`
- **預期 Gold**: `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.66s` | 第 1 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.66s)<br>第 2 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.66s)<br>第 3 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.65s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.69s` | 第 1 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.71s)<br>第 2 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.71s)<br>第 3 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.66s) |

---

### 🎯 案例: `燈_切換_MIX`
- **輸入 Prompt**: `toggle 一下客廳的燈`
- **預期 Gold**: `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.62s` | 第 1 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.61s)<br>第 2 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.62s)<br>第 3 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.63s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.91s` | 第 1 次 [✓]: `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct...` (1.85s)<br>第 2 次 [✓]: `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct...` (1.87s)<br>第 3 次 [✓]: `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct...` (2.00s) |

---

### 🎯 案例: `燈_切換_ZH`
- **輸入 Prompt**: `切換客廳的燈`
- **預期 Gold**: `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🔴 失敗 | 0.0% | `1.68s` | 第 1 次 [✗]: `{"domain":"unknown","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","...` (1.67s)<br>第 2 次 [✗]: `{"domain":"unknown","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","...` (1.68s)<br>第 3 次 [✗]: `{"domain":"unknown","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","...` (1.68s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.71s` | 第 1 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.71s)<br>第 2 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.71s)<br>第 3 次 [✓]: `{"domain":"light","service":"toggle","entity_id":"light.led_bulb_t2_e27_cct","da...` (1.70s) |

---

### 🎯 案例: `燈_最亮_EN`
- **輸入 Prompt**: `Set the living room light to maximum brightness`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 100}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.89s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.88s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.89s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.89s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `2.19s` | 第 1 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.17s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.20s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.19s) |

---

### 🎯 案例: `燈_最亮_MIX`
- **輸入 Prompt**: `客廳燈開到 max`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 100}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.98s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.97s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (2.00s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.98s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `2.30s` | 第 1 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.36s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.26s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.28s) |

---

### 🎯 案例: `燈_最亮_ZH`
- **輸入 Prompt**: `把客廳燈開到最亮`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 100}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.89s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.89s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.89s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.88s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.95s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.90s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (2.03s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.93s) |

---

### 🎯 案例: `燈_最暗_EN`
- **輸入 Prompt**: `Dim the living room light to minimum`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🔴 失敗 | 0.0% | `1.82s` | 第 1 次 [✗]: `{"domain":"light","service":"brightness_pct","entity_id":"light.led_bulb_t2_e27_...` (1.81s)<br>第 2 次 [✗]: `{"domain":"light","service":"brightness_pct","entity_id":"light.led_bulb_t2_e27_...` (1.81s)<br>第 3 次 [✗]: `{"domain":"light","service":"brightness_pct","entity_id":"light.led_bulb_t2_e27_...` (1.82s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.90s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.85s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.99s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.85s) |

---

### 🎯 案例: `燈_最暗_MIX`
- **輸入 Prompt**: `客廳燈調到 min`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.91s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.91s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.91s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.92s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.95s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.91s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (2.02s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.93s) |

---

### 🎯 案例: `燈_最暗_ZH`
- **輸入 Prompt**: `把客廳燈調到最暗`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.82s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.82s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.81s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.82s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.89s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.87s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.85s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.95s) |

---

### 🎯 案例: `燈_開_EN`
- **輸入 Prompt**: `Turn on the living room light`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.74s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.74s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.74s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.74s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.98s` | 第 1 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.99s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.99s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.98s) |

---

### 🎯 案例: `燈_開_MIX`
- **輸入 Prompt**: `幫我 turn on 客廳的 light`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.69s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.69s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.68s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.69s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.98s` | 第 1 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.95s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.04s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.94s) |

---

### 🎯 案例: `燈_開_ZH`
- **輸入 Prompt**: `打開客廳的燈`
- **預期 Gold**: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.73s` | 第 1 次 (冷啟動) [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.74s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.73s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.73s)<br>第 4 次 [✓]: `{"domain":"light","service":"turn_on","entity_id":"light.led_bulb_t2_e27_cct","d...` (1.73s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `2.01s` | 第 1 次 (冷啟動) [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.97s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.99s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (1.97s)<br>第 4 次 [✓]: `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cc...` (2.07s) |

---

### 🎯 案例: `燈_關_EN`
- **輸入 Prompt**: `Turn off the living room light`
- **預期 Gold**: `{"domain": "light", "service": "turn_off", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.74s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.74s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.74s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.74s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.82s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.79s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.79s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.89s) |

---

### 🎯 案例: `燈_關_MIX`
- **輸入 Prompt**: `把客廳的 light 關掉 please`
- **預期 Gold**: `{"domain": "light", "service": "turn_off", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.69s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.69s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.69s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.69s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.93s` | 第 1 次 [✓]: `{"domain": "light", "service": "turn_off", "entity_id": "light.led_bulb_t2_e27_c...` (1.91s)<br>第 2 次 [✓]: `{"domain": "light", "service": "turn_off", "entity_id": "light.led_bulb_t2_e27_c...` (1.94s)<br>第 3 次 [✓]: `{"domain": "light", "service": "turn_off", "entity_id": "light.led_bulb_t2_e27_c...` (1.94s) |

---

### 🎯 案例: `燈_關_ZH`
- **輸入 Prompt**: `關掉客廳的燈`
- **預期 Gold**: `{"domain": "light", "service": "turn_off", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}`

| 模型 | Backend | 測試結果 | 成功率 (Acc) | 平均耗時 | 各次輸出明細 |
| --- | --- | --- | --- | --- | --- |
| `gemma4:e4b` | Ollama | 🟢 成功 | 100.0% | `1.74s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.74s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.74s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.74s) |
| `gemma4:e4b` | Dify | 🟢 成功 | 100.0% | `1.78s` | 第 1 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.77s)<br>第 2 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.77s)<br>第 3 次 [✓]: `{"domain":"light","service":"turn_off","entity_id":"light.led_bulb_t2_e27_cct","...` (1.79s) |

---

