# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Dify` (deepseek-r1:14b)
- **準確率 (Accuracy)**: **30.61%** (15/49 成功)
- **失敗次數 (Fail Count)**: **34**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1130](20260629_173521_output.log#L1130) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試 [冷啟動]) |
| 2 | [Line 1131](20260629_173521_output.log#L1131) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 3 | [Line 1132](20260629_173521_output.log#L1132) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 4 | [Line 1133](20260629_173521_output.log#L1133) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 4 次測試) |
| 5 | [Line 1136](20260629_173521_output.log#L1136) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"30%"</b></font>} | 實體欄位缺失：應為 `light.kitchen` ； 數值單位多餘：應為 `30` (第 1 次測試) |
| 6 | [Line 1137](20260629_173521_output.log#L1137) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"30%"</b></font>} | 實體欄位缺失：應為 `light.kitchen` ； 數值單位多餘：應為 `30` (第 2 次測試) |
| 7 | [Line 1138](20260629_173521_output.log#L1138) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"30%"</b></font>} | 實體欄位缺失：應為 `light.kitchen` ； 數值單位多餘：應為 `30` (第 3 次測試) |
| 8 | [Line 1141](20260629_173521_output.log#L1141) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 1 次測試) |
| 9 | [Line 1142](20260629_173521_output.log#L1142) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 2 次測試) |
| 10 | [Line 1143](20260629_173521_output.log#L1143) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 3 次測試) |
| 11 | [Line 1151](20260629_173521_output.log#L1151) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 12 | [Line 1152](20260629_173521_output.log#L1152) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 13 | [Line 1153](20260629_173521_output.log#L1153) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 14 | [Line 1156](20260629_173521_output.log#L1156) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 15 | [Line 1157](20260629_173521_output.log#L1157) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 16 | [Line 1158](20260629_173521_output.log#L1158) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 17 | [Line 1166](20260629_173521_output.log#L1166) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 18 | [Line 1167](20260629_173521_output.log#L1167) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 19 | [Line 1168](20260629_173521_output.log#L1168) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 20 | [Line 1186](20260629_173521_output.log#L1186) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"22 degrees"</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值錯誤：應為 `"22"` (第 1 次測試) |
| 21 | [Line 1187](20260629_173521_output.log#L1187) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"22 degrees"</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值錯誤：應為 `"22"` (第 2 次測試) |
| 22 | [Line 1188](20260629_173521_output.log#L1188) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"22 degrees"</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值錯誤：應為 `"22"` (第 3 次測試) |
| 23 | [Line 1191](20260629_173521_output.log#L1191) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 24 | [Line 1192](20260629_173521_output.log#L1192) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 25 | [Line 1193](20260629_173521_output.log#L1193) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 26 | [Line 1196](20260629_173521_output.log#L1196) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 27 | [Line 1197](20260629_173521_output.log#L1197) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 28 | [Line 1198](20260629_173521_output.log#L1198) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 29 | [Line 1201](20260629_173521_output.log#L1201) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 30 | [Line 1202](20260629_173521_output.log#L1202) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 31 | [Line 1203](20260629_173521_output.log#L1203) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 32 | [Line 1206](20260629_173521_output.log#L1206) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 33 | [Line 1207](20260629_173521_output.log#L1207) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 34 | [Line 1208](20260629_173521_output.log#L1208) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Ollama` (deepseek-r1:14b)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1110](20260629_173521_output.log#L1110) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1115](20260629_173521_output.log#L1115) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1120](20260629_173521_output.log#L1120) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Dify` (gemma4:e2b)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 288](20260629_173521_output.log#L288) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"."</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"."` (第 1 次測試) |
| 2 | [Line 289](20260629_173521_output.log#L289) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"."</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"."` (第 2 次測試) |
| 3 | [Line 290](20260629_173521_output.log#L290) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"."</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"."` (第 3 次測試) |
| 4 | [Line 328](20260629_173521_output.log#L328) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>".json"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".json"` (第 1 次測試) |
| 5 | [Line 329](20260629_173521_output.log#L329) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>".json"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".json"` (第 2 次測試) |
| 6 | [Line 330](20260629_173521_output.log#L330) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>".json"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `".json"` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Ollama` (gemma4:e2b)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Dify` (gemma4:e4b)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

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
| 1 | [Line 441](20260629_173521_output.log#L441) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>""</b></font>} | 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 442](20260629_173521_output.log#L442) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>""</b></font>} | 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 443](20260629_173521_output.log#L443) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>""</b></font>} | 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 466](20260629_173521_output.log#L466) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>""</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 5 | [Line 467](20260629_173521_output.log#L467) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>""</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 6 | [Line 468](20260629_173521_output.log#L468) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>""</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |
| 7 | [Line 506](20260629_173521_output.log#L506) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 1 次測試) |
| 8 | [Line 507](20260629_173521_output.log#L507) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 2 次測試) |
| 9 | [Line 508](20260629_173521_output.log#L508) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b-64k` | 設定檔: `Ollama` (qwen2.5:7b-64k)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 357](20260629_173521_output.log#L357) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 358](20260629_173521_output.log#L358) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 359](20260629_173521_output.log#L359) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 382](20260629_173521_output.log#L382) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 383](20260629_173521_output.log#L383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 384](20260629_173521_output.log#L384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 422](20260629_173521_output.log#L422) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 423](20260629_173521_output.log#L423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 424](20260629_173521_output.log#L424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b-64k` | 設定檔: `Dify` (qwen3:14b-64k)
- **準確率 (Accuracy)**: **51.02%** (25/49 成功)
- **失敗次數 (Fail Count)**: **24**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 787](20260629_173521_output.log#L787) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 1 次測試) |
| 2 | [Line 788](20260629_173521_output.log#L788) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 2 次測試) |
| 3 | [Line 789](20260629_173521_output.log#L789) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 3 次測試) |
| 4 | [Line 792](20260629_173521_output.log#L792) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 1 次測試) |
| 5 | [Line 793](20260629_173521_output.log#L793) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 2 次測試) |
| 6 | [Line 794](20260629_173521_output.log#L794) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 3 次測試) |
| 7 | [Line 797](20260629_173521_output.log#L797) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":\u958b\u8457\u55ce\uff1f"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":\u958b\u8457\u55ce\uff1f"` (第 1 次測試) |
| 8 | [Line 798](20260629_173521_output.log#L798) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":\u958b\u8457\u55ce\uff1f"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":\u958b\u8457\u55ce\uff1f"` (第 2 次測試) |
| 9 | [Line 799](20260629_173521_output.log#L799) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":\u958b\u8457\u55ce\uff1f"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":\u958b\u8457\u55ce\uff1f"` (第 3 次測試) |
| 10 | [Line 802](20260629_173521_output.log#L802) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 1 次測試) |
| 11 | [Line 803](20260629_173521_output.log#L803) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 2 次測試) |
| 12 | [Line 804](20260629_173521_output.log#L804) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 3 次測試) |
| 13 | [Line 827](20260629_173521_output.log#L827) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 1 次測試) |
| 14 | [Line 828](20260629_173521_output.log#L828) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 2 次測試) |
| 15 | [Line 829](20260629_173521_output.log#L829) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>":locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":locked"` (第 3 次測試) |
| 16 | [Line 832](20260629_173521_output.log#L832) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 1 次測試) |
| 17 | [Line 833](20260629_173521_output.log#L833) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 2 次測試) |
| 18 | [Line 834](20260629_173521_output.log#L834) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"}]"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"}]"` (第 3 次測試) |
| 19 | [Line 837](20260629_173521_output.log#L837) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 1 次測試) |
| 20 | [Line 838](20260629_173521_output.log#L838) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 2 次測試) |
| 21 | [Line 839](20260629_173521_output.log#L839) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>":open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `":open"` (第 3 次測試) |
| 22 | [Line 842](20260629_173521_output.log#L842) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 1 次測試) |
| 23 | [Line 843](20260629_173521_output.log#L843) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 2 次測試) |
| 24 | [Line 844](20260629_173521_output.log#L844) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>":null"</b></font>, "value":<font color="red"><b>":null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `":null"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b-64k` | 設定檔: `Ollama` (qwen3:14b-64k)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 718](20260629_173521_output.log#L718) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 719](20260629_173521_output.log#L719) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 720](20260629_173521_output.log#L720) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 758](20260629_173521_output.log#L758) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 759](20260629_173521_output.log#L759) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 760](20260629_173521_output.log#L760) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` | 設定檔: `Dify` (qwen3:8b-64k)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 634](20260629_173521_output.log#L634) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 635](20260629_173521_output.log#L635) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 636](20260629_173521_output.log#L636) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` | 設定檔: `Ollama` (qwen3:8b-64k)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 550](20260629_173521_output.log#L550) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 551](20260629_173521_output.log#L551) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 552](20260629_173521_output.log#L552) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 590](20260629_173521_output.log#L590) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 591](20260629_173521_output.log#L591) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 592](20260629_173521_output.log#L592) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

