# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `qwen2.5:7b-64k` (4~8B)
- **準確率 (Accuracy)**: **85.71%** (42/49 成功)
- **失敗次數 (Fail Count)**: **7**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 319](20260624_210455_output.log#L319) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>请提供更多详细信息，您想要打开哪个文件？请提供文件路径。</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 2 | [Line 320](20260624_210455_output.log#L320) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>请提供更多关于您希望打开的文件或链接的信息。例如，您可以告诉我文件路径或其在线位置。当前环境中的相关文件可以提供它们的相对路径，例如 `./example.txt` 或 `/Users/luxshare/mydocument.docx`。</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 3 | [Line 324](20260624_210455_output.log#L324) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>请提供您希望打开的文件路径。</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |
| 4 | [Line 349](20260624_210455_output.log#L349) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 5 | [Line 362](20260624_210455_output.log#L362) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 6 | [Line 363](20260624_210455_output.log#L363) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 7 | [Line 364](20260624_210455_output.log#L364) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b-64k` (4~8B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 450](20260624_210455_output.log#L450) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>[測試失敗(已重試3次)]: SSH/Hermes 執行失敗:</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 2 | [Line 451](20260624_210455_output.log#L451) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 452](20260624_210455_output.log#L452) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` (8~14B)
- **準確率 (Accuracy)**: **91.84%** (45/49 成功)
- **失敗次數 (Fail Count)**: **4**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 701](20260624_210455_output.log#L701) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 2 | [Line 743](20260624_210455_output.log#L743) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 799](20260624_210455_output.log#L799) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 926](20260624_210455_output.log#L926) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |

---

## 🤖 模型: `glm4:9b` (8~14B)
- **準確率 (Accuracy)**: **89.80%** (44/49 成功)
- **失敗次數 (Fail Count)**: **5**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 539](20260624_210455_output.log#L539) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 552](20260624_210455_output.log#L552) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 3 | [Line 558](20260624_210455_output.log#L558) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 591](20260624_210455_output.log#L591) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 5 | [Line 647](20260624_210455_output.log#L647) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>```json</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |

---

## 🤖 模型: `qwen3:14b-64k` (8~14B)
- **準確率 (Accuracy)**: **97.96%** (48/49 成功)
- **失敗次數 (Fail Count)**: **1**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 957](20260624_210455_output.log#L957) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>"\u85cd\u8272"</b></font>} | 數值錯誤：應為 `"blue"` (第 2 次測試) |

---

## 🤖 模型: `gemma4:e2b` (≤4B)
- **準確率 (Accuracy)**: **91.84%** (45/49 成功)
- **失敗次數 (Fail Count)**: **4**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 51](20260624_210455_output.log#L51) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 2 次測試) |
| 2 | [Line 94](20260624_210455_output.log#L94) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":null} | 實體欄位缺失：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 107](20260624_210455_output.log#L107) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 4 | [Line 108](20260624_210455_output.log#L108) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>Please specify what you would like to turn on (e.g., which light, climate control, etc.).</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |

---

## 🤖 模型: `gemma4:e4b` (≤4B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 146](20260624_210455_output.log#L146) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 1 次測試) |
| 2 | [Line 147](20260624_210455_output.log#L147) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 2 次測試) |
| 3 | [Line 148](20260624_210455_output.log#L148) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b-64k` (≤4B)
- **準確率 (Accuracy)**: **97.96%** (48/49 成功)
- **失敗次數 (Fail Count)**: **1**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 277](20260624_210455_output.log#L277) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

