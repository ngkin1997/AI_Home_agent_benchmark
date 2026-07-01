# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `qwen2.5:7b-64k` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 311](20260625_150228_output.log#L311) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>請 SHIPPING 的具體內容或文件路徑？</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 2 | [Line 313](20260625_150228_output.log#L313) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>請告訴我 WANT 打開什麼？提供具體檔案路徑或名稱。例如，您可以說“打開家人的照片”並給出相應的檔案名稱。如果您有特定的檔案在念頭，请明确告诉我其位置和名稱。</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 3 | [Line 314](20260625_150228_output.log#L314) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>請提供更多詳細信息，您要打開哪個文件或設備？例如，是哪一个房间的燈還是特定的文檔？</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 4 | [Line 356](20260625_150228_output.log#L356) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 357](20260625_150228_output.log#L357) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 358](20260625_150228_output.log#L358) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` (4~8B)
- **準確率 (Accuracy)**: **95.92%** (47/49 成功)
- **失敗次數 (Fail Count)**: **2**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 375](20260625_150228_output.log#L375) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>"\u84dd\u8272"</b></font>} | 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 446](20260625_150228_output.log#L446) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` (8~14B)
- **準確率 (Accuracy)**: **85.71%** (42/49 成功)
- **失敗次數 (Fail Count)**: **7**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 653](20260625_150228_output.log#L653) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 2 | [Line 721](20260625_150228_output.log#L721) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 3 | [Line 769](20260625_150228_output.log#L769) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 797](20260625_150228_output.log#L797) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 5 | [Line 881](20260625_150228_output.log#L881) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `lock` (第 3 次測試) |
| 6 | [Line 901](20260625_150228_output.log#L901) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 7 | [Line 905](20260625_150228_output.log#L905) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 516](20260625_150228_output.log#L516) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 526](20260625_150228_output.log#L526) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 3 | [Line 574](20260625_150228_output.log#L574) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 593](20260625_150228_output.log#L593) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 596](20260625_150228_output.log#L596) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 601](20260625_150228_output.log#L601) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b-64k` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e2b` (≤4B)
- **準確率 (Accuracy)**: **89.80%** (44/49 成功)
- **失敗次數 (Fail Count)**: **5**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 51](20260625_150228_output.log#L51) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>请问您想打开什么？请告诉我具体是哪一个设备。</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 2 | [Line 52](20260625_150228_output.log#L52) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>请问您想打开什么？请提供更多信息。</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 3 | [Line 53](20260625_150228_output.log#L53) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>請您指明您想打開什麼？ (Please specify what you want to open?)</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 4 | [Line 81](20260625_150228_output.log#L81) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"Tool 'get_state' does not exist. Available tools: patch, read_file, search_files, write_file"</b></font>} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"Tool 'get_state' does not exist. Available tools: patch, read_file, search_files, write_file"` (第 2 次測試) |
| 5 | [Line 101](20260625_150228_output.log#L101) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>Please specify what you would like me to turn on (e.g., "Turn on the living room light").</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `gemma4:e4b` (≤4B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 138](20260625_150228_output.log#L138) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 1 次測試) |
| 2 | [Line 139](20260625_150228_output.log#L139) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 2 次測試) |
| 3 | [Line 140](20260625_150228_output.log#L140) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b-64k` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

