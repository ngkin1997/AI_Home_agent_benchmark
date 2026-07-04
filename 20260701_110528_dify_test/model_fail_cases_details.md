# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `gemma4:e4b` | 設定檔: `Dify` (gemma4:e4b)
- **準確率 (Accuracy)**: **100.00%** (127/127 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Ollama` (gemma4:e4b)
- **準確率 (Accuracy)**: **92.91%** (118/127 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 21](20260701_110528_output.log#L21) | `燈_切換_ZH` | 切換客廳的燈 | `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}` | {"intent":null, "entity_id":"light.led_bulb_t2_e27_cct", "value":null, "data":<font color="red"><b>{}</b></font>, "domain":<font color="red"><b>"unknown"</b></font>, "service":<font color="red"><b>"toggle"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 1 次測試) |
| 2 | [Line 22](20260701_110528_output.log#L22) | `燈_切換_ZH` | 切換客廳的燈 | `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}` | {"intent":null, "entity_id":"light.led_bulb_t2_e27_cct", "value":null, "data":<font color="red"><b>{}</b></font>, "domain":<font color="red"><b>"unknown"</b></font>, "service":<font color="red"><b>"toggle"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 2 次測試) |
| 3 | [Line 23](20260701_110528_output.log#L23) | `燈_切換_ZH` | 切換客廳的燈 | `{"domain": "light", "service": "toggle", "entity_id": "light.led_bulb_t2_e27_cct", "data": {}}` | {"intent":null, "entity_id":"light.led_bulb_t2_e27_cct", "value":null, "data":<font color="red"><b>{}</b></font>, "domain":<font color="red"><b>"unknown"</b></font>, "service":<font color="red"><b>"toggle"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 3 次測試) |
| 4 | [Line 41](20260701_110528_output.log#L41) | `播放器_開_ZH` | 打開樹莓派播放器 | `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}` | {"intent":null, "entity_id":"media_player.raspberry_pi_5", "value":null, "data":<font color="red"><b>{}</b></font>, "domain":<font color="red"><b>"media_player"</b></font>, "service":<font color="red"><b>"media_play"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 1 次測試) |
| 5 | [Line 42](20260701_110528_output.log#L42) | `播放器_開_ZH` | 打開樹莓派播放器 | `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}` | {"intent":null, "entity_id":"media_player.raspberry_pi_5", "value":null, "data":<font color="red"><b>{}</b></font>, "domain":<font color="red"><b>"media_player"</b></font>, "service":<font color="red"><b>"media_play"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 2 次測試) |
| 6 | [Line 43](20260701_110528_output.log#L43) | `播放器_開_ZH` | 打開樹莓派播放器 | `{"domain": "media_player", "service": "turn_on", "entity_id": "media_player.raspberry_pi_5", "data": {}}` | {"intent":null, "entity_id":"media_player.raspberry_pi_5", "value":null, "data":<font color="red"><b>{}</b></font>, "domain":<font color="red"><b>"media_player"</b></font>, "service":<font color="red"><b>"media_play"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 3 次測試) |
| 7 | [Line 106](20260701_110528_output.log#L106) | `燈_最暗_EN` | Dim the living room light to minimum | `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}` | {"intent":null, "entity_id":"light.led_bulb_t2_e27_cct", "value":null, "data":<font color="red"><b>{"brightness_pct": 1}</b></font>, "domain":<font color="red"><b>"light"</b></font>, "service":<font color="red"><b>"brightness_pct"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 1 次測試) |
| 8 | [Line 107](20260701_110528_output.log#L107) | `燈_最暗_EN` | Dim the living room light to minimum | `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}` | {"intent":null, "entity_id":"light.led_bulb_t2_e27_cct", "value":null, "data":<font color="red"><b>{"brightness_pct": 1}</b></font>, "domain":<font color="red"><b>"light"</b></font>, "service":<font color="red"><b>"brightness_pct"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 2 次測試) |
| 9 | [Line 108](20260701_110528_output.log#L108) | `燈_最暗_EN` | Dim the living room light to minimum | `{"domain": "light", "service": "turn_on", "entity_id": "light.led_bulb_t2_e27_cct", "data": {"brightness_pct": 1}}` | {"intent":null, "entity_id":"light.led_bulb_t2_e27_cct", "value":null, "data":<font color="red"><b>{"brightness_pct": 1}</b></font>, "domain":<font color="red"><b>"light"</b></font>, "service":<font color="red"><b>"brightness_pct"</b></font>} | 包含未定義的多餘欄位: ['domain', 'service', 'data'] (第 3 次測試) |

---

