# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2778](20260623_190636_output.log#L2778) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2779](20260623_190636_output.log#L2779) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2780](20260623_190636_output.log#L2780) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2783](20260623_190636_output.log#L2783) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2784](20260623_190636_output.log#L2784) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2785](20260623_190636_output.log#L2785) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2788](20260623_190636_output.log#L2788) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2789](20260623_190636_output.log#L2789) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2790](20260623_190636_output.log#L2790) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2793](20260623_190636_output.log#L2793) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2794](20260623_190636_output.log#L2794) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2795](20260623_190636_output.log#L2795) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2803](20260623_190636_output.log#L2803) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 14 | [Line 2804](20260623_190636_output.log#L2804) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 15 | [Line 2805](20260623_190636_output.log#L2805) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 16 | [Line 2808](20260623_190636_output.log#L2808) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 17 | [Line 2809](20260623_190636_output.log#L2809) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 18 | [Line 2810](20260623_190636_output.log#L2810) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 19 | [Line 2818](20260623_190636_output.log#L2818) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2819](20260623_190636_output.log#L2819) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2820](20260623_190636_output.log#L2820) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2823](20260623_190636_output.log#L2823) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2824](20260623_190636_output.log#L2824) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2825](20260623_190636_output.log#L2825) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2828](20260623_190636_output.log#L2828) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2829](20260623_190636_output.log#L2829) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2830](20260623_190636_output.log#L2830) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2833](20260623_190636_output.log#L2833) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2834](20260623_190636_output.log#L2834) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2835](20260623_190636_output.log#L2835) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2843](20260623_190636_output.log#L2843) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2844](20260623_190636_output.log#L2844) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2845](20260623_190636_output.log#L2845) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2610](20260623_190636_output.log#L2610) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2611](20260623_190636_output.log#L2611) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2612](20260623_190636_output.log#L2612) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2615](20260623_190636_output.log#L2615) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2616](20260623_190636_output.log#L2616) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22", "entity_id null":<font color="red"><b>""</b></font>} | 實體欄位缺失：應為 `climate.main` ； 包含未定義的多餘欄位: ['entity_id null'] (第 2 次測試) |
| 6 | [Line 2617](20260623_190636_output.log#L2617) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2620](20260623_190636_output.log#L2620) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2621](20260623_190636_output.log#L2621) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2622](20260623_190636_output.log#L2622) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2625](20260623_190636_output.log#L2625) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2626](20260623_190636_output.log#L2626) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2627](20260623_190636_output.log#L2627) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2630](20260623_190636_output.log#L2630) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"check_state"</b></font>, "entity_id":"cover.garage", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 14 | [Line 2632](20260623_190636_output.log#L2632) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"check_lock_status"</b></font>, "entity_id":"cover.garage", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 15 | [Line 2635](20260623_190636_output.log#L2635) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 16 | [Line 2636](20260623_190636_output.log#L2636) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 17 | [Line 2637](20260623_190636_output.log#L2637) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 18 | [Line 2642](20260623_190636_output.log#L2642) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"living_room"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"living_room"` (第 3 次測試) |
| 19 | [Line 2650](20260623_190636_output.log#L2650) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2651](20260623_190636_output.log#L2651) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2652](20260623_190636_output.log#L2652) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2655](20260623_190636_output.log#L2655) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2656](20260623_190636_output.log#L2656) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2657](20260623_190636_output.log#L2657) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2660](20260623_190636_output.log#L2660) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2661](20260623_190636_output.log#L2661) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2662](20260623_190636_output.log#L2662) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2665](20260623_190636_output.log#L2665) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2666](20260623_190636_output.log#L2666) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2667](20260623_190636_output.log#L2667) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2675](20260623_190636_output.log#L2675) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2676](20260623_190636_output.log#L2676) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2677](20260623_190636_output.log#L2677) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2694](20260623_190636_output.log#L2694) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2695](20260623_190636_output.log#L2695) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2696](20260623_190636_output.log#L2696) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2699](20260623_190636_output.log#L2699) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2700](20260623_190636_output.log#L2700) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2701](20260623_190636_output.log#L2701) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2704](20260623_190636_output.log#L2704) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2705](20260623_190636_output.log#L2705) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2706](20260623_190636_output.log#L2706) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2709](20260623_190636_output.log#L2709) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2710](20260623_190636_output.log#L2710) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2711](20260623_190636_output.log#L2711) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2719](20260623_190636_output.log#L2719) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 14 | [Line 2720](20260623_190636_output.log#L2720) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 15 | [Line 2721](20260623_190636_output.log#L2721) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 16 | [Line 2724](20260623_190636_output.log#L2724) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 17 | [Line 2725](20260623_190636_output.log#L2725) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 18 | [Line 2726](20260623_190636_output.log#L2726) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 19 | [Line 2734](20260623_190636_output.log#L2734) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2735](20260623_190636_output.log#L2735) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2736](20260623_190636_output.log#L2736) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2739](20260623_190636_output.log#L2739) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2740](20260623_190636_output.log#L2740) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2741](20260623_190636_output.log#L2741) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2744](20260623_190636_output.log#L2744) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2745](20260623_190636_output.log#L2745) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2746](20260623_190636_output.log#L2746) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2749](20260623_190636_output.log#L2749) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2750](20260623_190636_output.log#L2750) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2751](20260623_190636_output.log#L2751) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2759](20260623_190636_output.log#L2759) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2760](20260623_190636_output.log#L2760) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2761](20260623_190636_output.log#L2761) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3053](20260623_190636_output.log#L3053) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 2 | [Line 3054](20260623_190636_output.log#L3054) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 3055](20260623_190636_output.log#L3055) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 3063](20260623_190636_output.log#L3063) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 3064](20260623_190636_output.log#L3064) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 3065](20260623_190636_output.log#L3065) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 3093](20260623_190636_output.log#L3093) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 3094](20260623_190636_output.log#L3094) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 3095](20260623_190636_output.log#L3095) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 3103](20260623_190636_output.log#L3103) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 3104](20260623_190636_output.log#L3104) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 3105](20260623_190636_output.log#L3105) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **79.59%** (39/49 成功)
- **失敗次數 (Fail Count)**: **10**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2874](20260623_190636_output.log#L2874) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `lock.front_door` (第 3 次測試) |
| 2 | [Line 2887](20260623_190636_output.log#L2887) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 3 | [Line 2888](20260623_190636_output.log#L2888) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 4 | [Line 2889](20260623_190636_output.log#L2889) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 5 | [Line 2908](20260623_190636_output.log#L2908) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"22"` (第 2 次測試) |
| 6 | [Line 2909](20260623_190636_output.log#L2909) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2917](20260623_190636_output.log#L2917) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2935](20260623_190636_output.log#L2935) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 9 | [Line 2936](20260623_190636_output.log#L2936) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 10 | [Line 2937](20260623_190636_output.log#L2937) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2969](20260623_190636_output.log#L2969) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 2 | [Line 2970](20260623_190636_output.log#L2970) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 2971](20260623_190636_output.log#L2971) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 2979](20260623_190636_output.log#L2979) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2980](20260623_190636_output.log#L2980) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2981](20260623_190636_output.log#L2981) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 3009](20260623_190636_output.log#L3009) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 3010](20260623_190636_output.log#L3010) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 3011](20260623_190636_output.log#L3011) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 3019](20260623_190636_output.log#L3019) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 3020](20260623_190636_output.log#L3020) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 3021](20260623_190636_output.log#L3021) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2284](20260623_190636_output.log#L2284) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2285](20260623_190636_output.log#L2285) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2286](20260623_190636_output.log#L2286) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2299](20260623_190636_output.log#L2299) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2300](20260623_190636_output.log#L2300) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2301](20260623_190636_output.log#L2301) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2324](20260623_190636_output.log#L2324) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2325](20260623_190636_output.log#L2325) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2326](20260623_190636_output.log#L2326) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2339](20260623_190636_output.log#L2339) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2340](20260623_190636_output.log#L2340) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2341](20260623_190636_output.log#L2341) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2116](20260623_190636_output.log#L2116) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2117](20260623_190636_output.log#L2117) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2118](20260623_190636_output.log#L2118) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2131](20260623_190636_output.log#L2131) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2132](20260623_190636_output.log#L2132) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2133](20260623_190636_output.log#L2133) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2156](20260623_190636_output.log#L2156) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2157](20260623_190636_output.log#L2157) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2158](20260623_190636_output.log#L2158) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2171](20260623_190636_output.log#L2171) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2172](20260623_190636_output.log#L2172) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2173](20260623_190636_output.log#L2173) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2200](20260623_190636_output.log#L2200) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2201](20260623_190636_output.log#L2201) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2202](20260623_190636_output.log#L2202) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2215](20260623_190636_output.log#L2215) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2216](20260623_190636_output.log#L2216) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2217](20260623_190636_output.log#L2217) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2240](20260623_190636_output.log#L2240) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2241](20260623_190636_output.log#L2241) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2242](20260623_190636_output.log#L2242) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2255](20260623_190636_output.log#L2255) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2256](20260623_190636_output.log#L2256) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2257](20260623_190636_output.log#L2257) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2526](20260623_190636_output.log#L2526) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2527](20260623_190636_output.log#L2527) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2528](20260623_190636_output.log#L2528) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2551](20260623_190636_output.log#L2551) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2552](20260623_190636_output.log#L2552) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2553](20260623_190636_output.log#L2553) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2591](20260623_190636_output.log#L2591) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2592](20260623_190636_output.log#L2592) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2593](20260623_190636_output.log#L2593) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2358](20260623_190636_output.log#L2358) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2359](20260623_190636_output.log#L2359) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2360](20260623_190636_output.log#L2360) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2383](20260623_190636_output.log#L2383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2384](20260623_190636_output.log#L2384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2385](20260623_190636_output.log#L2385) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2423](20260623_190636_output.log#L2423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2424](20260623_190636_output.log#L2424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2425](20260623_190636_output.log#L2425) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2442](20260623_190636_output.log#L2442) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2443](20260623_190636_output.log#L2443) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2444](20260623_190636_output.log#L2444) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2467](20260623_190636_output.log#L2467) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2468](20260623_190636_output.log#L2468) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2469](20260623_190636_output.log#L2469) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2507](20260623_190636_output.log#L2507) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2508](20260623_190636_output.log#L2508) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2509](20260623_190636_output.log#L2509) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3315](20260623_190636_output.log#L3315) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3316](20260623_190636_output.log#L3316) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3317](20260623_190636_output.log#L3317) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3355](20260623_190636_output.log#L3355) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3356](20260623_190636_output.log#L3356) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3357](20260623_190636_output.log#L3357) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3147](20260623_190636_output.log#L3147) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3148](20260623_190636_output.log#L3148) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3149](20260623_190636_output.log#L3149) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3187](20260623_190636_output.log#L3187) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 3188](20260623_190636_output.log#L3188) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 3189](20260623_190636_output.log#L3189) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3231](20260623_190636_output.log#L3231) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3232](20260623_190636_output.log#L3232) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3233](20260623_190636_output.log#L3233) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3271](20260623_190636_output.log#L3271) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3272](20260623_190636_output.log#L3272) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3273](20260623_190636_output.log#L3273) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5159](20260623_190636_output.log#L5159) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 5164](20260623_190636_output.log#L5164) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 5169](20260623_190636_output.log#L5169) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **91.84%** (45/49 成功)
- **失敗次數 (Fail Count)**: **4**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4493](20260623_190636_output.log#L4493) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 2 | [Line 4599](20260623_190636_output.log#L4599) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 3 | [Line 4604](20260623_190636_output.log#L4604) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 4 | [Line 4609](20260623_190636_output.log#L4609) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4879](20260623_190636_output.log#L4879) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 4884](20260623_190636_output.log#L4884) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 4889](20260623_190636_output.log#L4889) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `gemma3:12b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma3:12b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma3:12b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4051](20260623_190636_output.log#L4051) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 4052](20260623_190636_output.log#L4052) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 4053](20260623_190636_output.log#L4053) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 4071](20260623_190636_output.log#L4071) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 1 次測試) |
| 5 | [Line 4072](20260623_190636_output.log#L4072) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 6 | [Line 4073](20260623_190636_output.log#L4073) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 3 次測試) |
| 7 | [Line 4091](20260623_190636_output.log#L4091) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 4092](20260623_190636_output.log#L4092) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 9 | [Line 4093](20260623_190636_output.log#L4093) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 4111](20260623_190636_output.log#L4111) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 4112](20260623_190636_output.log#L4112) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 4113](20260623_190636_output.log#L4113) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **73.47%** (36/49 成功)
- **失敗次數 (Fail Count)**: **13**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3883](20260623_190636_output.log#L3883) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"22"` (第 1 次測試) |
| 2 | [Line 3884](20260623_190636_output.log#L3884) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 3885](20260623_190636_output.log#L3885) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 3890](20260623_190636_output.log#L3890) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"turn_off"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 5 | [Line 3903](20260623_190636_output.log#L3903) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 6 | [Line 3904](20260623_190636_output.log#L3904) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2'] (第 2 次測試) |
| 7 | [Line 3905](20260623_190636_output.log#L3905) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2'] (第 3 次測試) |
| 8 | [Line 3923](20260623_190636_output.log#L3923) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 9 | [Line 3924](20260623_190636_output.log#L3924) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 10 | [Line 3925](20260623_190636_output.log#L3925) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 11 | [Line 3943](20260623_190636_output.log#L3943) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 12 | [Line 3944](20260623_190636_output.log#L3944) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2'] (第 2 次測試) |
| 13 | [Line 3945](20260623_190636_output.log#L3945) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"null"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體欄位缺失：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3967](20260623_190636_output.log#L3967) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 3968](20260623_190636_output.log#L3968) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 3969](20260623_190636_output.log#L3969) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 3987](20260623_190636_output.log#L3987) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 1 次測試) |
| 5 | [Line 3988](20260623_190636_output.log#L3988) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 6 | [Line 3989](20260623_190636_output.log#L3989) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 3 次測試) |
| 7 | [Line 4007](20260623_190636_output.log#L4007) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 4008](20260623_190636_output.log#L4008) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 9 | [Line 4009](20260623_190636_output.log#L4009) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 4027](20260623_190636_output.log#L4027) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 4028](20260623_190636_output.log#L4028) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 4029](20260623_190636_output.log#L4029) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3587](20260623_190636_output.log#L3587) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3588](20260623_190636_output.log#L3588) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 3589](20260623_190636_output.log#L3589) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 4 | [Line 3607](20260623_190636_output.log#L3607) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3608](20260623_190636_output.log#L3608) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3609](20260623_190636_output.log#L3609) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **85.71%** (42/49 成功)
- **失敗次數 (Fail Count)**: **7**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3379](20260623_190636_output.log#L3379) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3381](20260623_190636_output.log#L3381) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 3 | [Line 3419](20260623_190636_output.log#L3419) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 4 | [Line 3421](20260623_190636_output.log#L3421) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 5 | [Line 3439](20260623_190636_output.log#L3439) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 6 | [Line 3440](20260623_190636_output.log#L3440) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 7 | [Line 3441](20260623_190636_output.log#L3441) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3503](20260623_190636_output.log#L3503) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3504](20260623_190636_output.log#L3504) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 3505](20260623_190636_output.log#L3505) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 4 | [Line 3523](20260623_190636_output.log#L3523) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3524](20260623_190636_output.log#L3524) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3525](20260623_190636_output.log#L3525) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4327](20260623_190636_output.log#L4327) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4328](20260623_190636_output.log#L4328) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4329](20260623_190636_output.log#L4329) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4367](20260623_190636_output.log#L4367) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4368](20260623_190636_output.log#L4368) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4369](20260623_190636_output.log#L4369) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **85.71%** (42/49 成功)
- **失敗次數 (Fail Count)**: **7**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4155](20260623_190636_output.log#L4155) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4156](20260623_190636_output.log#L4156) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4157](20260623_190636_output.log#L4157) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4191](20260623_190636_output.log#L4191) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `lock` ； 實體欄位缺失：應為 `lock.front_door` (第 3 次測試) |
| 5 | [Line 4199](20260623_190636_output.log#L4199) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 6 | [Line 4200](20260623_190636_output.log#L4200) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 7 | [Line 4201](20260623_190636_output.log#L4201) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4243](20260623_190636_output.log#L4243) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4244](20260623_190636_output.log#L4244) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4245](20260623_190636_output.log#L4245) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4283](20260623_190636_output.log#L4283) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4284](20260623_190636_output.log#L4284) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4285](20260623_190636_output.log#L4285) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `phi4:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `phi4:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **97.96%** (48/49 成功)
- **失敗次數 (Fail Count)**: **1**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5524](20260623_190636_output.log#L5524) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |

---

## 🤖 模型: `phi4:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5-coder:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5-coder:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5-coder:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen2.5:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5383](20260623_190636_output.log#L5383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5384](20260623_190636_output.log#L5384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5385](20260623_190636_output.log#L5385) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5423](20260623_190636_output.log#L5423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5424](20260623_190636_output.log#L5424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5425](20260623_190636_output.log#L5425) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5215](20260623_190636_output.log#L5215) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5216](20260623_190636_output.log#L5216) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5217](20260623_190636_output.log#L5217) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5255](20260623_190636_output.log#L5255) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5256](20260623_190636_output.log#L5256) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5257](20260623_190636_output.log#L5257) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5299](20260623_190636_output.log#L5299) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5300](20260623_190636_output.log#L5300) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5301](20260623_190636_output.log#L5301) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5339](20260623_190636_output.log#L5339) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5340](20260623_190636_output.log#L5340) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5341](20260623_190636_output.log#L5341) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **95.92%** (47/49 成功)
- **失敗次數 (Fail Count)**: **2**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1920](20260623_190636_output.log#L1920) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>null</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 2 | [Line 1921](20260623_190636_output.log#L1921) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>null</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e4b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **63.27%** (31/49 成功)
- **失敗次數 (Fail Count)**: **18**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 457](20260623_190636_output.log#L457) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 2 | [Line 458](20260623_190636_output.log#L458) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 3 | [Line 459](20260623_190636_output.log#L459) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 4 | [Line 462](20260623_190636_output.log#L462) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 463](20260623_190636_output.log#L463) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 6 | [Line 464](20260623_190636_output.log#L464) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 467](20260623_190636_output.log#L467) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 468](20260623_190636_output.log#L468) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 9 | [Line 469](20260623_190636_output.log#L469) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 10 | [Line 492](20260623_190636_output.log#L492) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 11 | [Line 493](20260623_190636_output.log#L493) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 12 | [Line 494](20260623_190636_output.log#L494) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 13 | [Line 497](20260623_190636_output.log#L497) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 14 | [Line 498](20260623_190636_output.log#L498) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 499](20260623_190636_output.log#L499) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 16 | [Line 507](20260623_190636_output.log#L507) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 17 | [Line 508](20260623_190636_output.log#L508) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 18 | [Line 509](20260623_190636_output.log#L509) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **55.10%** (27/49 成功)
- **失敗次數 (Fail Count)**: **22**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 263](20260623_190636_output.log#L263) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 284](20260623_190636_output.log#L284) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 3 | [Line 289](20260623_190636_output.log#L289) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 4 | [Line 290](20260623_190636_output.log#L290) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 5 | [Line 291](20260623_190636_output.log#L291) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 6 | [Line 295](20260623_190636_output.log#L295) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"ON"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"ON"` (第 2 次測試) |
| 7 | [Line 296](20260623_190636_output.log#L296) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 8 | [Line 299](20260623_190636_output.log#L299) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 9 | [Line 300](20260623_190636_output.log#L300) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 10 | [Line 301](20260623_190636_output.log#L301) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 11 | [Line 306](20260623_190636_output.log#L306) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 12 | [Line 309](20260623_190636_output.log#L309) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>"0.3"</b></font>} | 數值錯誤：應為 `"30"` (第 1 次測試) |
| 13 | [Line 310](20260623_190636_output.log#L310) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>0.3</b></font>} | 數值錯誤：應為 `"30"` (第 2 次測試) |
| 14 | [Line 325](20260623_190636_output.log#L325) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 15 | [Line 326](20260623_190636_output.log#L326) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 16 | [Line 329](20260623_190636_output.log#L329) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 17 | [Line 330](20260623_190636_output.log#L330) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 18 | [Line 331](20260623_190636_output.log#L331) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 19 | [Line 336](20260623_190636_output.log#L336) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 20 | [Line 339](20260623_190636_output.log#L339) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 21 | [Line 340](20260623_190636_output.log#L340) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 22 | [Line 341](20260623_190636_output.log#L341) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>""</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `""` (第 3 次測試) |

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **63.27%** (31/49 成功)
- **失敗次數 (Fail Count)**: **18**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 373](20260623_190636_output.log#L373) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 2 | [Line 374](20260623_190636_output.log#L374) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 3 | [Line 375](20260623_190636_output.log#L375) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 4 | [Line 378](20260623_190636_output.log#L378) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 379](20260623_190636_output.log#L379) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 6 | [Line 380](20260623_190636_output.log#L380) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 383](20260623_190636_output.log#L383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 384](20260623_190636_output.log#L384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 9 | [Line 385](20260623_190636_output.log#L385) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 10 | [Line 408](20260623_190636_output.log#L408) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 11 | [Line 409](20260623_190636_output.log#L409) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 12 | [Line 410](20260623_190636_output.log#L410) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 13 | [Line 413](20260623_190636_output.log#L413) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 14 | [Line 414](20260623_190636_output.log#L414) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 415](20260623_190636_output.log#L415) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 16 | [Line 423](20260623_190636_output.log#L423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 17 | [Line 424](20260623_190636_output.log#L424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 18 | [Line 425](20260623_190636_output.log#L425) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **38.78%** (19/49 成功)
- **失敗次數 (Fail Count)**: **30**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 742](20260623_190636_output.log#L742) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 743](20260623_190636_output.log#L743) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 744](20260623_190636_output.log#L744) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 747](20260623_190636_output.log#L747) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 5 | [Line 748](20260623_190636_output.log#L748) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 6 | [Line 749](20260623_190636_output.log#L749) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 7 | [Line 752](20260623_190636_output.log#L752) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 8 | [Line 753](20260623_190636_output.log#L753) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 9 | [Line 754](20260623_190636_output.log#L754) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 10 | [Line 757](20260623_190636_output.log#L757) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 758](20260623_190636_output.log#L758) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 759](20260623_190636_output.log#L759) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 762](20260623_190636_output.log#L762) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 1 次測試) |
| 14 | [Line 763](20260623_190636_output.log#L763) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 2 次測試) |
| 15 | [Line 764](20260623_190636_output.log#L764) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 3 次測試) |
| 16 | [Line 767](20260623_190636_output.log#L767) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 768](20260623_190636_output.log#L768) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 769](20260623_190636_output.log#L769) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 799](20260623_190636_output.log#L799) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 20 | [Line 800](20260623_190636_output.log#L800) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 21 | [Line 801](20260623_190636_output.log#L801) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 22 | [Line 809](20260623_190636_output.log#L809) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 814](20260623_190636_output.log#L814) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 819](20260623_190636_output.log#L819) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 826](20260623_190636_output.log#L826) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 1 次測試) |
| 26 | [Line 827](20260623_190636_output.log#L827) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 2 次測試) |
| 27 | [Line 828](20260623_190636_output.log#L828) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 3 次測試) |
| 28 | [Line 831](20260623_190636_output.log#L831) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 29 | [Line 832](20260623_190636_output.log#L832) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 30 | [Line 833](20260623_190636_output.log#L833) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **34.69%** (17/49 成功)
- **失敗次數 (Fail Count)**: **32**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 515](20260623_190636_output.log#L515) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"living room light"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"living room light"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 516](20260623_190636_output.log#L516) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"living room light"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"living room light"` (第 2 次測試) |
| 3 | [Line 526](20260623_190636_output.log#L526) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 4 | [Line 527](20260623_190636_output.log#L527) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 2 次測試) |
| 5 | [Line 528](20260623_190636_output.log#L528) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 6 | [Line 531](20260623_190636_output.log#L531) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 7 | [Line 532](20260623_190636_output.log#L532) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 8 | [Line 533](20260623_190636_output.log#L533) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 9 | [Line 536](20260623_190636_output.log#L536) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 10 | [Line 541](20260623_190636_output.log#L541) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 11 | [Line 546](20260623_190636_output.log#L546) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 12 | [Line 553](20260623_190636_output.log#L553) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 13 | [Line 554](20260623_190636_output.log#L554) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 14 | [Line 555](20260623_190636_output.log#L555) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 15 | [Line 560](20260623_190636_output.log#L560) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 567](20260623_190636_output.log#L567) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 568](20260623_190636_output.log#L568) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 569](20260623_190636_output.log#L569) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":<font color="red"><b>"lock.front_door"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 19 | [Line 582](20260623_190636_output.log#L582) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 583](20260623_190636_output.log#L583) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 584](20260623_190636_output.log#L584) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 587](20260623_190636_output.log#L587) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 23 | [Line 588](20260623_190636_output.log#L588) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 24 | [Line 589](20260623_190636_output.log#L589) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 25 | [Line 605](20260623_190636_output.log#L605) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 606](20260623_190636_output.log#L606) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 607](20260623_190636_output.log#L607) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 610](20260623_190636_output.log#L610) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>"open"</b></font>, "value":<font color="red"><b>"garage_door"</b></font>} | 實體錯誤：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage_door"` (第 1 次測試) |
| 29 | [Line 612](20260623_190636_output.log#L612) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>"open"</b></font>, "value":null} | 實體錯誤：應為 `cover.garage` (第 3 次測試) |
| 30 | [Line 615](20260623_190636_output.log#L615) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 31 | [Line 616](20260623_190636_output.log#L616) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 32 | [Line 617](20260623_190636_output.log#L617) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **38.78%** (19/49 成功)
- **失敗次數 (Fail Count)**: **30**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 634](20260623_190636_output.log#L634) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 635](20260623_190636_output.log#L635) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 636](20260623_190636_output.log#L636) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 639](20260623_190636_output.log#L639) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 5 | [Line 640](20260623_190636_output.log#L640) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 6 | [Line 641](20260623_190636_output.log#L641) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 7 | [Line 644](20260623_190636_output.log#L644) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 8 | [Line 645](20260623_190636_output.log#L645) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 9 | [Line 646](20260623_190636_output.log#L646) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 10 | [Line 649](20260623_190636_output.log#L649) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 650](20260623_190636_output.log#L650) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 651](20260623_190636_output.log#L651) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 654](20260623_190636_output.log#L654) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 1 次測試) |
| 14 | [Line 655](20260623_190636_output.log#L655) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 2 次測試) |
| 15 | [Line 656](20260623_190636_output.log#L656) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 3 次測試) |
| 16 | [Line 659](20260623_190636_output.log#L659) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 660](20260623_190636_output.log#L660) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 661](20260623_190636_output.log#L661) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 691](20260623_190636_output.log#L691) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 20 | [Line 692](20260623_190636_output.log#L692) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 21 | [Line 693](20260623_190636_output.log#L693) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 22 | [Line 701](20260623_190636_output.log#L701) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 706](20260623_190636_output.log#L706) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 711](20260623_190636_output.log#L711) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 718](20260623_190636_output.log#L718) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 1 次測試) |
| 26 | [Line 719](20260623_190636_output.log#L719) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 2 次測試) |
| 27 | [Line 720](20260623_190636_output.log#L720) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 3 次測試) |
| 28 | [Line 723](20260623_190636_output.log#L723) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 29 | [Line 724](20260623_190636_output.log#L724) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 30 | [Line 725](20260623_190636_output.log#L725) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 179](20260623_190636_output.log#L179) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 180](20260623_190636_output.log#L180) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 181](20260623_190636_output.log#L181) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 182](20260623_190636_output.log#L182) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 5 | [Line 200](20260623_190636_output.log#L200) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 201](20260623_190636_output.log#L201) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 202](20260623_190636_output.log#L202) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 205](20260623_190636_output.log#L205) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 206](20260623_190636_output.log#L206) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 207](20260623_190636_output.log#L207) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 210](20260623_190636_output.log#L210) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 211](20260623_190636_output.log#L211) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 212](20260623_190636_output.log#L212) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 215](20260623_190636_output.log#L215) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 15 | [Line 216](20260623_190636_output.log#L216) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 217](20260623_190636_output.log#L217) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 235](20260623_190636_output.log#L235) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 236](20260623_190636_output.log#L236) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 237](20260623_190636_output.log#L237) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 240](20260623_190636_output.log#L240) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 241](20260623_190636_output.log#L241) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 242](20260623_190636_output.log#L242) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 23 | [Line 245](20260623_190636_output.log#L245) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 246](20260623_190636_output.log#L246) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 247](20260623_190636_output.log#L247) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 250](20260623_190636_output.log#L250) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 251](20260623_190636_output.log#L251) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 252](20260623_190636_output.log#L252) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 255](20260623_190636_output.log#L255) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 256](20260623_190636_output.log#L256) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 257](20260623_190636_output.log#L257) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 11](20260623_190636_output.log#L11) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 12](20260623_190636_output.log#L12) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 3 | [Line 13](20260623_190636_output.log#L13) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 14](20260623_190636_output.log#L14) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 4 次測試) |
| 5 | [Line 28](20260623_190636_output.log#L28) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 29](20260623_190636_output.log#L29) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 32](20260623_190636_output.log#L32) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 8 | [Line 33](20260623_190636_output.log#L33) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 9 | [Line 34](20260623_190636_output.log#L34) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 10 | [Line 37](20260623_190636_output.log#L37) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 11 | [Line 38](20260623_190636_output.log#L38) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 12 | [Line 39](20260623_190636_output.log#L39) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 13 | [Line 42](20260623_190636_output.log#L42) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 14 | [Line 43](20260623_190636_output.log#L43) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 15 | [Line 44](20260623_190636_output.log#L44) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 16 | [Line 47](20260623_190636_output.log#L47) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"open"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 17 | [Line 48](20260623_190636_output.log#L48) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"\u5f00"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"\u5f00"` (第 2 次測試) |
| 18 | [Line 49](20260623_190636_output.log#L49) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 19 | [Line 67](20260623_190636_output.log#L67) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 20 | [Line 68](20260623_190636_output.log#L68) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 21 | [Line 69](20260623_190636_output.log#L69) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 22 | [Line 72](20260623_190636_output.log#L72) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 23 | [Line 73](20260623_190636_output.log#L73) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 24 | [Line 74](20260623_190636_output.log#L74) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 25 | [Line 77](20260623_190636_output.log#L77) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 26 | [Line 78](20260623_190636_output.log#L78) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 27 | [Line 79](20260623_190636_output.log#L79) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 28 | [Line 82](20260623_190636_output.log#L82) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 29 | [Line 83](20260623_190636_output.log#L83) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 30 | [Line 84](20260623_190636_output.log#L84) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 31 | [Line 87](20260623_190636_output.log#L87) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 32 | [Line 88](20260623_190636_output.log#L88) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 33 | [Line 89](20260623_190636_output.log#L89) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 95](20260623_190636_output.log#L95) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 96](20260623_190636_output.log#L96) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 97](20260623_190636_output.log#L97) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 98](20260623_190636_output.log#L98) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 5 | [Line 116](20260623_190636_output.log#L116) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 117](20260623_190636_output.log#L117) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 118](20260623_190636_output.log#L118) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 121](20260623_190636_output.log#L121) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 122](20260623_190636_output.log#L122) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 123](20260623_190636_output.log#L123) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 126](20260623_190636_output.log#L126) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 127](20260623_190636_output.log#L127) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 128](20260623_190636_output.log#L128) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 131](20260623_190636_output.log#L131) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 15 | [Line 132](20260623_190636_output.log#L132) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 133](20260623_190636_output.log#L133) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 151](20260623_190636_output.log#L151) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 152](20260623_190636_output.log#L152) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 153](20260623_190636_output.log#L153) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 156](20260623_190636_output.log#L156) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 157](20260623_190636_output.log#L157) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 158](20260623_190636_output.log#L158) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 23 | [Line 161](20260623_190636_output.log#L161) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 162](20260623_190636_output.log#L162) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 163](20260623_190636_output.log#L163) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 166](20260623_190636_output.log#L166) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 167](20260623_190636_output.log#L167) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 168](20260623_190636_output.log#L168) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 171](20260623_190636_output.log#L171) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 172](20260623_190636_output.log#L172) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 173](20260623_190636_output.log#L173) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **44.90%** (22/49 成功)
- **失敗次數 (Fail Count)**: **27**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1417](20260623_190636_output.log#L1417) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1418](20260623_190636_output.log#L1418) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1419](20260623_190636_output.log#L1419) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1422](20260623_190636_output.log#L1422) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1423](20260623_190636_output.log#L1423) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1424](20260623_190636_output.log#L1424) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1427](20260623_190636_output.log#L1427) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1428](20260623_190636_output.log#L1428) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1429](20260623_190636_output.log#L1429) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 10 | [Line 1432](20260623_190636_output.log#L1432) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 1433](20260623_190636_output.log#L1433) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 12 | [Line 1434](20260623_190636_output.log#L1434) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 13 | [Line 1437](20260623_190636_output.log#L1437) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 14 | [Line 1438](20260623_190636_output.log#L1438) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 15 | [Line 1439](20260623_190636_output.log#L1439) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 1442](20260623_190636_output.log#L1442) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 17 | [Line 1443](20260623_190636_output.log#L1443) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 18 | [Line 1444](20260623_190636_output.log#L1444) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 19 | [Line 1447](20260623_190636_output.log#L1447) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 20 | [Line 1452](20260623_190636_output.log#L1452) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 21 | [Line 1457](20260623_190636_output.log#L1457) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 22 | [Line 1481](20260623_190636_output.log#L1481) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 1482](20260623_190636_output.log#L1482) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 1483](20260623_190636_output.log#L1483) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 1571](20260623_190636_output.log#L1571) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 26 | [Line 1576](20260623_190636_output.log#L1576) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 27 | [Line 1581](20260623_190636_output.log#L1581) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 885](20260623_190636_output.log#L885) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 895](20260623_190636_output.log#L895) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 905](20260623_190636_output.log#L905) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1006](20260623_190636_output.log#L1006) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1011](20260623_190636_output.log#L1011) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1016](20260623_190636_output.log#L1016) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1179](20260623_190636_output.log#L1179) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 1180](20260623_190636_output.log#L1180) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1187](20260623_190636_output.log#L1187) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **44.90%** (22/49 成功)
- **失敗次數 (Fail Count)**: **27**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1221](20260623_190636_output.log#L1221) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1222](20260623_190636_output.log#L1222) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1223](20260623_190636_output.log#L1223) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1226](20260623_190636_output.log#L1226) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1227](20260623_190636_output.log#L1227) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1228](20260623_190636_output.log#L1228) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1231](20260623_190636_output.log#L1231) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1232](20260623_190636_output.log#L1232) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1233](20260623_190636_output.log#L1233) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 10 | [Line 1236](20260623_190636_output.log#L1236) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 1237](20260623_190636_output.log#L1237) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 12 | [Line 1238](20260623_190636_output.log#L1238) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 13 | [Line 1241](20260623_190636_output.log#L1241) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 14 | [Line 1242](20260623_190636_output.log#L1242) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 15 | [Line 1243](20260623_190636_output.log#L1243) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 1246](20260623_190636_output.log#L1246) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 17 | [Line 1247](20260623_190636_output.log#L1247) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 18 | [Line 1248](20260623_190636_output.log#L1248) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 19 | [Line 1251](20260623_190636_output.log#L1251) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 20 | [Line 1256](20260623_190636_output.log#L1256) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 21 | [Line 1261](20260623_190636_output.log#L1261) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 22 | [Line 1285](20260623_190636_output.log#L1285) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 1286](20260623_190636_output.log#L1286) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 1287](20260623_190636_output.log#L1287) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 1375](20260623_190636_output.log#L1375) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 26 | [Line 1380](20260623_190636_output.log#L1380) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 27 | [Line 1385](20260623_190636_output.log#L1385) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

