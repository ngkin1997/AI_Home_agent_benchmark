# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `qwen2.5:7b-64k` (4~8B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 351](20260628_194943_output.log#L351) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 352](20260628_194943_output.log#L352) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 353](20260628_194943_output.log#L353) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` (4~8B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 395](20260628_194943_output.log#L395) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 435](20260628_194943_output.log#L435) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>[測試失敗(已重試3次)]: SSH/Hermes 執行失敗:</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 3 | [Line 437](20260628_194943_output.log#L437) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` (8~14B)
- **準確率 (Accuracy)**: **89.80%** (44/49 成功)
- **失敗次數 (Fail Count)**: **5**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 746](20260628_194943_output.log#L746) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 2 | [Line 758](20260628_194943_output.log#L758) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 3 | [Line 848](20260628_194943_output.log#L848) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 879](20260628_194943_output.log#L879) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 882](20260628_194943_output.log#L882) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |

---

## 🤖 模型: `glm4:9b` (8~14B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 480](20260628_194943_output.log#L480) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 481](20260628_194943_output.log#L481) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 507](20260628_194943_output.log#L507) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":null} | 實體欄位缺失：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 525](20260628_194943_output.log#L525) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 563](20260628_194943_output.log#L563) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 6 | [Line 565](20260628_194943_output.log#L565) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 573](20260628_194943_output.log#L573) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[HERMES-AGENT] hermes-agent --request lock.get_state(front_door)</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
