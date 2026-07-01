# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Dify` (deepseek-r1:14b)
- **準確率 (Accuracy)**: **14.29%** (7/49 成功)
- **失敗次數 (Fail Count)**: **42**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1131](20260629_212154_output.log#L1131) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 2 | [Line 1132](20260629_212154_output.log#L1132) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 3 | [Line 1133](20260629_212154_output.log#L1133) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 4 次測試) |
| 4 | [Line 1136](20260629_212154_output.log#L1136) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"30"` (第 1 次測試) |
| 5 | [Line 1137](20260629_212154_output.log#L1137) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"30"` (第 2 次測試) |
| 6 | [Line 1138](20260629_212154_output.log#L1138) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"30"` (第 3 次測試) |
| 7 | [Line 1141](20260629_212154_output.log#L1141) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 8 | [Line 1151](20260629_212154_output.log#L1151) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 9 | [Line 1161](20260629_212154_output.log#L1161) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 10 | [Line 1173](20260629_212154_output.log#L1173) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 1183](20260629_212154_output.log#L1183) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 1193](20260629_212154_output.log#L1193) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 13 | [Line 1205](20260629_212154_output.log#L1205) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 14 | [Line 1206](20260629_212154_output.log#L1206) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 15 | [Line 1207](20260629_212154_output.log#L1207) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 16 | [Line 1210](20260629_212154_output.log#L1210) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 17 | [Line 1222](20260629_212154_output.log#L1222) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 18 | [Line 1234](20260629_212154_output.log#L1234) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 19 | [Line 1253](20260629_212154_output.log#L1253) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 20 | [Line 1261](20260629_212154_output.log#L1261) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 21 | [Line 1269](20260629_212154_output.log#L1269) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 22 | [Line 1279](20260629_212154_output.log#L1279) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 23 | [Line 1287](20260629_212154_output.log#L1287) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 24 | [Line 1295](20260629_212154_output.log#L1295) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 25 | [Line 1305](20260629_212154_output.log#L1305) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 26 | [Line 1313](20260629_212154_output.log#L1313) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 27 | [Line 1321](20260629_212154_output.log#L1321) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 28 | [Line 1331](20260629_212154_output.log#L1331) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 29 | [Line 1341](20260629_212154_output.log#L1341) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 30 | [Line 1351](20260629_212154_output.log#L1351) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 31 | [Line 1363](20260629_212154_output.log#L1363) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 32 | [Line 1374](20260629_212154_output.log#L1374) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 33 | [Line 1385](20260629_212154_output.log#L1385) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 34 | [Line 1398](20260629_212154_output.log#L1398) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 35 | [Line 1406](20260629_212154_output.log#L1406) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 36 | [Line 1414](20260629_212154_output.log#L1414) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>[Dify 測試失敗]: Failed to parse structured output: Failed to parse structured output: <think></b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 37 | [Line 1429](20260629_212154_output.log#L1429) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 38 | [Line 1430](20260629_212154_output.log#L1430) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 39 | [Line 1431](20260629_212154_output.log#L1431) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 40 | [Line 1434](20260629_212154_output.log#L1434) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 41 | [Line 1435](20260629_212154_output.log#L1435) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 42 | [Line 1436](20260629_212154_output.log#L1436) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Ollama` (deepseek-r1:14b)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1110](20260629_212154_output.log#L1110) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1115](20260629_212154_output.log#L1115) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1120](20260629_212154_output.log#L1120) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Dify` (gemma4:e2b)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 288](20260629_212154_output.log#L288) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"."</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"."` (第 1 次測試) |
| 2 | [Line 289](20260629_212154_output.log#L289) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"."</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"."` (第 2 次測試) |
| 3 | [Line 290](20260629_212154_output.log#L290) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"."</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"."` (第 3 次測試) |
| 4 | [Line 328](20260629_212154_output.log#L328) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>".json"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".json"` (第 1 次測試) |
| 5 | [Line 329](20260629_212154_output.log#L329) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>".json"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".json"` (第 2 次測試) |
| 6 | [Line 330](20260629_212154_output.log#L330) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>".json"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".json"` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Ollama` (gemma4:e2b)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Dify` (gemma4:e4b)
- **準確率 (Accuracy)**: **61.22%** (30/49 成功)
- **失敗次數 (Fail Count)**: **19**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 94](20260629_212154_output.log#L94) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 95](20260629_212154_output.log#L95) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 2 次測試) |
| 3 | [Line 96](20260629_212154_output.log#L96) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 3 次測試) |
| 4 | [Line 97](20260629_212154_output.log#L97) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 4 次測試) |
| 5 | [Line 115](20260629_212154_output.log#L115) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 6 | [Line 116](20260629_212154_output.log#L116) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 2 次測試) |
| 7 | [Line 117](20260629_212154_output.log#L117) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 3 次測試) |
| 8 | [Line 120](20260629_212154_output.log#L120) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 9 | [Line 121](20260629_212154_output.log#L121) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 2 次測試) |
| 10 | [Line 122](20260629_212154_output.log#L122) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 3 次測試) |
| 11 | [Line 135](20260629_212154_output.log#L135) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 1 次測試) |
| 12 | [Line 136](20260629_212154_output.log#L136) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 2 次測試) |
| 13 | [Line 137](20260629_212154_output.log#L137) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>".*"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".*"` (第 3 次測試) |
| 14 | [Line 155](20260629_212154_output.log#L155) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 15 | [Line 156](20260629_212154_output.log#L156) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 2 次測試) |
| 16 | [Line 157](20260629_212154_output.log#L157) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 3 次測試) |
| 17 | [Line 160](20260629_212154_output.log#L160) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 18 | [Line 161](20260629_212154_output.log#L161) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 2 次測試) |
| 19 | [Line 162](20260629_212154_output.log#L162) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"null"` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Ollama` (gemma4:e4b)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5:7b-64k` | 設定檔: `Dify` (qwen2.5:7b-64k)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 441](20260629_212154_output.log#L441) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>""</b></font>} | 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 442](20260629_212154_output.log#L442) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>""</b></font>} | 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 443](20260629_212154_output.log#L443) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>""</b></font>} | 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 466](20260629_212154_output.log#L466) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>""</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 5 | [Line 467](20260629_212154_output.log#L467) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>""</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 6 | [Line 468](20260629_212154_output.log#L468) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>""</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 7 | [Line 506](20260629_212154_output.log#L506) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 8 | [Line 507](20260629_212154_output.log#L507) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 9 | [Line 508](20260629_212154_output.log#L508) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b-64k` | 設定檔: `Ollama` (qwen2.5:7b-64k)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 357](20260629_212154_output.log#L357) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 358](20260629_212154_output.log#L358) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 359](20260629_212154_output.log#L359) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 382](20260629_212154_output.log#L382) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 383](20260629_212154_output.log#L383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 384](20260629_212154_output.log#L384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 422](20260629_212154_output.log#L422) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 423](20260629_212154_output.log#L423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 424](20260629_212154_output.log#L424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b-64k` | 設定檔: `Dify` (qwen3:14b-64k)
- **準確率 (Accuracy)**: **51.02%** (25/49 成功)
- **失敗次數 (Fail Count)**: **24**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 787](20260629_212154_output.log#L787) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 1 次測試) |
| 2 | [Line 788](20260629_212154_output.log#L788) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 2 次測試) |
| 3 | [Line 789](20260629_212154_output.log#L789) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 3 次測試) |
| 4 | [Line 792](20260629_212154_output.log#L792) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 1 次測試) |
| 5 | [Line 793](20260629_212154_output.log#L793) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 2 次測試) |
| 6 | [Line 794](20260629_212154_output.log#L794) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 3 次測試) |
| 7 | [Line 797](20260629_212154_output.log#L797) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":\u958b\u8457\u55ce\uff1f"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":\u958b\u8457\u55ce\uff1f"` (第 1 次測試) |
| 8 | [Line 798](20260629_212154_output.log#L798) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":\u958b\u8457\u55ce\uff1f"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":\u958b\u8457\u55ce\uff1f"` (第 2 次測試) |
| 9 | [Line 799](20260629_212154_output.log#L799) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":\u958b\u8457\u55ce\uff1f"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":\u958b\u8457\u55ce\uff1f"` (第 3 次測試) |
| 10 | [Line 802](20260629_212154_output.log#L802) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 1 次測試) |
| 11 | [Line 803](20260629_212154_output.log#L803) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 2 次測試) |
| 12 | [Line 804](20260629_212154_output.log#L804) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 3 次測試) |
| 13 | [Line 827](20260629_212154_output.log#L827) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 1 次測試) |
| 14 | [Line 828](20260629_212154_output.log#L828) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 2 次測試) |
| 15 | [Line 829](20260629_212154_output.log#L829) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 3 次測試) |
| 16 | [Line 832](20260629_212154_output.log#L832) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 1 次測試) |
| 17 | [Line 833](20260629_212154_output.log#L833) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 2 次測試) |
| 18 | [Line 834](20260629_212154_output.log#L834) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 3 次測試) |
| 19 | [Line 837](20260629_212154_output.log#L837) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 1 次測試) |
| 20 | [Line 838](20260629_212154_output.log#L838) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 2 次測試) |
| 21 | [Line 839](20260629_212154_output.log#L839) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 3 次測試) |
| 22 | [Line 842](20260629_212154_output.log#L842) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 1 次測試) |
| 23 | [Line 843](20260629_212154_output.log#L843) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 2 次測試) |
| 24 | [Line 844](20260629_212154_output.log#L844) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b-64k` | 設定檔: `Ollama` (qwen3:14b-64k)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 718](20260629_212154_output.log#L718) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 719](20260629_212154_output.log#L719) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 720](20260629_212154_output.log#L720) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 758](20260629_212154_output.log#L758) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 759](20260629_212154_output.log#L759) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 760](20260629_212154_output.log#L760) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` | 設定檔: `Dify` (qwen3:8b-64k)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 598](20260629_212154_output.log#L598) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":null"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 599](20260629_212154_output.log#L599) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":null"` (第 2 次測試) |
| 3 | [Line 600](20260629_212154_output.log#L600) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":null"` (第 3 次測試) |
| 4 | [Line 601](20260629_212154_output.log#L601) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":null"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":null"` (第 4 次測試) |
| 5 | [Line 619](20260629_212154_output.log#L619) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":lock"` (第 1 次測試) |
| 6 | [Line 620](20260629_212154_output.log#L620) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":lock"` (第 2 次測試) |
| 7 | [Line 621](20260629_212154_output.log#L621) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":lock"` (第 3 次測試) |
| 8 | [Line 624](20260629_212154_output.log#L624) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>":lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":lock"` (第 1 次測試) |
| 9 | [Line 625](20260629_212154_output.log#L625) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>":lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":lock"` (第 2 次測試) |
| 10 | [Line 626](20260629_212154_output.log#L626) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>":lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":lock"` (第 3 次測試) |
| 11 | [Line 629](20260629_212154_output.log#L629) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 1 次測試) |
| 12 | [Line 630](20260629_212154_output.log#L630) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 2 次測試) |
| 13 | [Line 631](20260629_212154_output.log#L631) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 3 次測試) |
| 14 | [Line 634](20260629_212154_output.log#L634) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 15 | [Line 635](20260629_212154_output.log#L635) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"null"` (第 2 次測試) |
| 16 | [Line 636](20260629_212154_output.log#L636) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"null"` (第 3 次測試) |
| 17 | [Line 639](20260629_212154_output.log#L639) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":on"` (第 1 次測試) |
| 18 | [Line 640](20260629_212154_output.log#L640) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":on"` (第 2 次測試) |
| 19 | [Line 641](20260629_212154_output.log#L641) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>":on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":on"` (第 3 次測試) |
| 20 | [Line 659](20260629_212154_output.log#L659) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 1 次測試) |
| 21 | [Line 660](20260629_212154_output.log#L660) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 2 次測試) |
| 22 | [Line 661](20260629_212154_output.log#L661) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 3 次測試) |
| 23 | [Line 664](20260629_212154_output.log#L664) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>":/no_think"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":/no_think"` (第 1 次測試) |
| 24 | [Line 665](20260629_212154_output.log#L665) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>":/no_think"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":/no_think"` (第 2 次測試) |
| 25 | [Line 666](20260629_212154_output.log#L666) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>":/no_think"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":/no_think"` (第 3 次測試) |
| 26 | [Line 669](20260629_212154_output.log#L669) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 1 次測試) |
| 27 | [Line 670](20260629_212154_output.log#L670) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 2 次測試) |
| 28 | [Line 671](20260629_212154_output.log#L671) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 3 次測試) |
| 29 | [Line 674](20260629_212154_output.log#L674) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 30 | [Line 675](20260629_212154_output.log#L675) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 31 | [Line 676](20260629_212154_output.log#L676) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` | 設定檔: `Ollama` (qwen3:8b-64k)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 550](20260629_212154_output.log#L550) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 551](20260629_212154_output.log#L551) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 552](20260629_212154_output.log#L552) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 590](20260629_212154_output.log#L590) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 591](20260629_212154_output.log#L591) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 592](20260629_212154_output.log#L592) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

