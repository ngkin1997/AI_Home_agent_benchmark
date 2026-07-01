# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2739](20260623_233954_output.log#L2739) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2740](20260623_233954_output.log#L2740) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2741](20260623_233954_output.log#L2741) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2744](20260623_233954_output.log#L2744) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2745](20260623_233954_output.log#L2745) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2746](20260623_233954_output.log#L2746) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2749](20260623_233954_output.log#L2749) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2750](20260623_233954_output.log#L2750) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2751](20260623_233954_output.log#L2751) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2754](20260623_233954_output.log#L2754) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2755](20260623_233954_output.log#L2755) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2756](20260623_233954_output.log#L2756) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2764](20260623_233954_output.log#L2764) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 14 | [Line 2765](20260623_233954_output.log#L2765) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 15 | [Line 2766](20260623_233954_output.log#L2766) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 16 | [Line 2769](20260623_233954_output.log#L2769) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 17 | [Line 2770](20260623_233954_output.log#L2770) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 18 | [Line 2771](20260623_233954_output.log#L2771) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 19 | [Line 2779](20260623_233954_output.log#L2779) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2780](20260623_233954_output.log#L2780) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2781](20260623_233954_output.log#L2781) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2784](20260623_233954_output.log#L2784) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2785](20260623_233954_output.log#L2785) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2786](20260623_233954_output.log#L2786) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2789](20260623_233954_output.log#L2789) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2790](20260623_233954_output.log#L2790) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2791](20260623_233954_output.log#L2791) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2794](20260623_233954_output.log#L2794) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2795](20260623_233954_output.log#L2795) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2796](20260623_233954_output.log#L2796) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2804](20260623_233954_output.log#L2804) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2805](20260623_233954_output.log#L2805) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2806](20260623_233954_output.log#L2806) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **30.61%** (15/49 成功)
- **失敗次數 (Fail Count)**: **34**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2571](20260623_233954_output.log#L2571) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2572](20260623_233954_output.log#L2572) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2573](20260623_233954_output.log#L2573) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2576](20260623_233954_output.log#L2576) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2577](20260623_233954_output.log#L2577) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2578](20260623_233954_output.log#L2578) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2581](20260623_233954_output.log#L2581) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2582](20260623_233954_output.log#L2582) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2583](20260623_233954_output.log#L2583) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2586](20260623_233954_output.log#L2586) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2587](20260623_233954_output.log#L2587) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2588](20260623_233954_output.log#L2588) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2591](20260623_233954_output.log#L2591) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 1 次測試) |
| 14 | [Line 2596](20260623_233954_output.log#L2596) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 15 | [Line 2597](20260623_233954_output.log#L2597) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 16 | [Line 2598](20260623_233954_output.log#L2598) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 17 | [Line 2601](20260623_233954_output.log#L2601) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"living_room"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"living_room"` (第 1 次測試) |
| 18 | [Line 2602](20260623_233954_output.log#L2602) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":null} | 缺少網域字首：應為 `light.living_room` (第 2 次測試) |
| 19 | [Line 2603](20260623_233954_output.log#L2603) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"living_room"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"living_room"` (第 3 次測試) |
| 20 | [Line 2611](20260623_233954_output.log#L2611) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 21 | [Line 2612](20260623_233954_output.log#L2612) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 22 | [Line 2613](20260623_233954_output.log#L2613) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 23 | [Line 2616](20260623_233954_output.log#L2616) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 24 | [Line 2617](20260623_233954_output.log#L2617) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 25 | [Line 2618](20260623_233954_output.log#L2618) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 26 | [Line 2621](20260623_233954_output.log#L2621) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 27 | [Line 2622](20260623_233954_output.log#L2622) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 28 | [Line 2623](20260623_233954_output.log#L2623) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 29 | [Line 2626](20260623_233954_output.log#L2626) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 30 | [Line 2627](20260623_233954_output.log#L2627) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 31 | [Line 2628](20260623_233954_output.log#L2628) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 32 | [Line 2636](20260623_233954_output.log#L2636) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 33 | [Line 2637](20260623_233954_output.log#L2637) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 34 | [Line 2638](20260623_233954_output.log#L2638) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2655](20260623_233954_output.log#L2655) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2656](20260623_233954_output.log#L2656) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2657](20260623_233954_output.log#L2657) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2660](20260623_233954_output.log#L2660) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2661](20260623_233954_output.log#L2661) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2662](20260623_233954_output.log#L2662) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2665](20260623_233954_output.log#L2665) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2666](20260623_233954_output.log#L2666) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2667](20260623_233954_output.log#L2667) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2670](20260623_233954_output.log#L2670) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2671](20260623_233954_output.log#L2671) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2672](20260623_233954_output.log#L2672) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2680](20260623_233954_output.log#L2680) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 14 | [Line 2681](20260623_233954_output.log#L2681) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 15 | [Line 2682](20260623_233954_output.log#L2682) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 16 | [Line 2685](20260623_233954_output.log#L2685) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 17 | [Line 2686](20260623_233954_output.log#L2686) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 18 | [Line 2687](20260623_233954_output.log#L2687) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 19 | [Line 2695](20260623_233954_output.log#L2695) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2696](20260623_233954_output.log#L2696) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2697](20260623_233954_output.log#L2697) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2700](20260623_233954_output.log#L2700) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2701](20260623_233954_output.log#L2701) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2702](20260623_233954_output.log#L2702) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2705](20260623_233954_output.log#L2705) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2706](20260623_233954_output.log#L2706) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2707](20260623_233954_output.log#L2707) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2710](20260623_233954_output.log#L2710) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2711](20260623_233954_output.log#L2711) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2712](20260623_233954_output.log#L2712) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2720](20260623_233954_output.log#L2720) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2721](20260623_233954_output.log#L2721) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2722](20260623_233954_output.log#L2722) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3022](20260623_233954_output.log#L3022) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 2 | [Line 3023](20260623_233954_output.log#L3023) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 3024](20260623_233954_output.log#L3024) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 3032](20260623_233954_output.log#L3032) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 3033](20260623_233954_output.log#L3033) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 3034](20260623_233954_output.log#L3034) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 3062](20260623_233954_output.log#L3062) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 3063](20260623_233954_output.log#L3063) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 3064](20260623_233954_output.log#L3064) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 3072](20260623_233954_output.log#L3072) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 3073](20260623_233954_output.log#L3073) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 3074](20260623_233954_output.log#L3074) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **77.55%** (38/49 成功)
- **失敗次數 (Fail Count)**: **11**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2840](20260623_233954_output.log#L2840) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 2 | [Line 2848](20260623_233954_output.log#L2848) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 3 | [Line 2849](20260623_233954_output.log#L2849) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 4 | [Line 2850](20260623_233954_output.log#L2850) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 5 | [Line 2881](20260623_233954_output.log#L2881) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2882](20260623_233954_output.log#L2882) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2890](20260623_233954_output.log#L2890) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2891](20260623_233954_output.log#L2891) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2904](20260623_233954_output.log#L2904) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 10 | [Line 2905](20260623_233954_output.log#L2905) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 11 | [Line 2906](20260623_233954_output.log#L2906) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2938](20260623_233954_output.log#L2938) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 2 | [Line 2939](20260623_233954_output.log#L2939) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 2940](20260623_233954_output.log#L2940) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 2948](20260623_233954_output.log#L2948) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2949](20260623_233954_output.log#L2949) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2950](20260623_233954_output.log#L2950) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2978](20260623_233954_output.log#L2978) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2979](20260623_233954_output.log#L2979) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2980](20260623_233954_output.log#L2980) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2988](20260623_233954_output.log#L2988) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2989](20260623_233954_output.log#L2989) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2990](20260623_233954_output.log#L2990) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2245](20260623_233954_output.log#L2245) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2246](20260623_233954_output.log#L2246) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2247](20260623_233954_output.log#L2247) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2260](20260623_233954_output.log#L2260) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2261](20260623_233954_output.log#L2261) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2262](20260623_233954_output.log#L2262) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2285](20260623_233954_output.log#L2285) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2286](20260623_233954_output.log#L2286) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2287](20260623_233954_output.log#L2287) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2300](20260623_233954_output.log#L2300) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2301](20260623_233954_output.log#L2301) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2302](20260623_233954_output.log#L2302) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2077](20260623_233954_output.log#L2077) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2078](20260623_233954_output.log#L2078) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2079](20260623_233954_output.log#L2079) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2092](20260623_233954_output.log#L2092) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2093](20260623_233954_output.log#L2093) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2094](20260623_233954_output.log#L2094) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2117](20260623_233954_output.log#L2117) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2118](20260623_233954_output.log#L2118) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2119](20260623_233954_output.log#L2119) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2132](20260623_233954_output.log#L2132) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2133](20260623_233954_output.log#L2133) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2134](20260623_233954_output.log#L2134) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2161](20260623_233954_output.log#L2161) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2162](20260623_233954_output.log#L2162) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2163](20260623_233954_output.log#L2163) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2176](20260623_233954_output.log#L2176) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2177](20260623_233954_output.log#L2177) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2178](20260623_233954_output.log#L2178) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2201](20260623_233954_output.log#L2201) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2202](20260623_233954_output.log#L2202) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2203](20260623_233954_output.log#L2203) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2216](20260623_233954_output.log#L2216) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2217](20260623_233954_output.log#L2217) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2218](20260623_233954_output.log#L2218) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2487](20260623_233954_output.log#L2487) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2488](20260623_233954_output.log#L2488) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2489](20260623_233954_output.log#L2489) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2512](20260623_233954_output.log#L2512) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2513](20260623_233954_output.log#L2513) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2514](20260623_233954_output.log#L2514) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2552](20260623_233954_output.log#L2552) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2553](20260623_233954_output.log#L2553) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2554](20260623_233954_output.log#L2554) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **83.67%** (41/49 成功)
- **失敗次數 (Fail Count)**: **8**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2319](20260623_233954_output.log#L2319) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2320](20260623_233954_output.log#L2320) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2321](20260623_233954_output.log#L2321) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2345](20260623_233954_output.log#L2345) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 5 | [Line 2346](20260623_233954_output.log#L2346) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 6 | [Line 2384](20260623_233954_output.log#L2384) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 7 | [Line 2385](20260623_233954_output.log#L2385) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 8 | [Line 2386](20260623_233954_output.log#L2386) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2403](20260623_233954_output.log#L2403) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2404](20260623_233954_output.log#L2404) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2405](20260623_233954_output.log#L2405) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2428](20260623_233954_output.log#L2428) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2429](20260623_233954_output.log#L2429) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2430](20260623_233954_output.log#L2430) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2468](20260623_233954_output.log#L2468) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2469](20260623_233954_output.log#L2469) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2470](20260623_233954_output.log#L2470) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3284](20260623_233954_output.log#L3284) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3285](20260623_233954_output.log#L3285) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3286](20260623_233954_output.log#L3286) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3324](20260623_233954_output.log#L3324) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3325](20260623_233954_output.log#L3325) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3326](20260623_233954_output.log#L3326) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3116](20260623_233954_output.log#L3116) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3117](20260623_233954_output.log#L3117) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3118](20260623_233954_output.log#L3118) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3156](20260623_233954_output.log#L3156) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3157](20260623_233954_output.log#L3157) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3158](20260623_233954_output.log#L3158) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3200](20260623_233954_output.log#L3200) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3201](20260623_233954_output.log#L3201) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3202](20260623_233954_output.log#L3202) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3240](20260623_233954_output.log#L3240) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3241](20260623_233954_output.log#L3241) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3242](20260623_233954_output.log#L3242) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5156](20260623_233954_output.log#L5156) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 5161](20260623_233954_output.log#L5161) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 5166](20260623_233954_output.log#L5166) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4596](20260623_233954_output.log#L4596) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 4601](20260623_233954_output.log#L4601) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 4606](20260623_233954_output.log#L4606) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4876](20260623_233954_output.log#L4876) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 4881](20260623_233954_output.log#L4881) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 4886](20260623_233954_output.log#L4886) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `gemma3:12b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma3:12b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **97.96%** (48/49 成功)
- **失敗次數 (Fail Count)**: **1**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3625](20260623_233954_output.log#L3625) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |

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
| 1 | [Line 4024](20260623_233954_output.log#L4024) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 4025](20260623_233954_output.log#L4025) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 4026](20260623_233954_output.log#L4026) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 4044](20260623_233954_output.log#L4044) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 1 次測試) |
| 5 | [Line 4045](20260623_233954_output.log#L4045) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 6 | [Line 4046](20260623_233954_output.log#L4046) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 3 次測試) |
| 7 | [Line 4064](20260623_233954_output.log#L4064) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 4065](20260623_233954_output.log#L4065) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 9 | [Line 4066](20260623_233954_output.log#L4066) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 4084](20260623_233954_output.log#L4084) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 4085](20260623_233954_output.log#L4085) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 4086](20260623_233954_output.log#L4086) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3856](20260623_233954_output.log#L3856) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_2":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_2'] (第 1 次測試) |
| 2 | [Line 3857](20260623_233954_output.log#L3857) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"22"` (第 2 次測試) |
| 3 | [Line 3858](20260623_233954_output.log#L3858) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 3876](20260623_233954_output.log#L3876) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "entity_id_2", "entity_id_3": "{": "turn_on", "entity_id": null, "value": null}</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 5 | [Line 3877](20260623_233954_output.log#L3877) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"request_delivery"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 3878](20260623_233954_output.log#L3878) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2'] (第 3 次測試) |
| 7 | [Line 3896](20260623_233954_output.log#L3896) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 3897](20260623_233954_output.log#L3897) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_2":<font color="red"><b>"22"</b></font>, "entity_id_3":<font color="red"><b>"value_1"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 9 | [Line 3898](20260623_233954_output.log#L3898) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 3916](20260623_233954_output.log#L3916) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"library_door"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 3917](20260623_233954_output.log#L3917) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"right_item"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 3918](20260623_233954_output.log#L3918) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "layer_10000000000000000000000000000000</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3940](20260623_233954_output.log#L3940) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 3941](20260623_233954_output.log#L3941) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 3942](20260623_233954_output.log#L3942) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 3960](20260623_233954_output.log#L3960) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 1 次測試) |
| 5 | [Line 3961](20260623_233954_output.log#L3961) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 6 | [Line 3962](20260623_233954_output.log#L3962) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 3 次測試) |
| 7 | [Line 3980](20260623_233954_output.log#L3980) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 3981](20260623_233954_output.log#L3981) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 9 | [Line 3982](20260623_233954_output.log#L3982) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 4000](20260623_233954_output.log#L4000) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 4001](20260623_233954_output.log#L4001) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 4002](20260623_233954_output.log#L4002) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3560](20260623_233954_output.log#L3560) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3561](20260623_233954_output.log#L3561) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 3562](20260623_233954_output.log#L3562) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 4 | [Line 3580](20260623_233954_output.log#L3580) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3581](20260623_233954_output.log#L3581) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3582](20260623_233954_output.log#L3582) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **85.71%** (42/49 成功)
- **失敗次數 (Fail Count)**: **7**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3348](20260623_233954_output.log#L3348) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3370](20260623_233954_output.log#L3370) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 3 | [Line 3392](20260623_233954_output.log#L3392) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 4 | [Line 3393](20260623_233954_output.log#L3393) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 5 | [Line 3412](20260623_233954_output.log#L3412) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 6 | [Line 3413](20260623_233954_output.log#L3413) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 7 | [Line 3414](20260623_233954_output.log#L3414) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3476](20260623_233954_output.log#L3476) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3477](20260623_233954_output.log#L3477) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 3478](20260623_233954_output.log#L3478) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 4 | [Line 3496](20260623_233954_output.log#L3496) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3497](20260623_233954_output.log#L3497) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3498](20260623_233954_output.log#L3498) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4304](20260623_233954_output.log#L4304) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4305](20260623_233954_output.log#L4305) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4306](20260623_233954_output.log#L4306) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4344](20260623_233954_output.log#L4344) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4345](20260623_233954_output.log#L4345) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4346](20260623_233954_output.log#L4346) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **85.71%** (42/49 成功)
- **失敗次數 (Fail Count)**: **7**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4128](20260623_233954_output.log#L4128) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4129](20260623_233954_output.log#L4129) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4130](20260623_233954_output.log#L4130) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4168](20260623_233954_output.log#L4168) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `lock` ； 實體欄位缺失：應為 `lock.front_door` (第 3 次測試) |
| 5 | [Line 4176](20260623_233954_output.log#L4176) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 6 | [Line 4177](20260623_233954_output.log#L4177) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 7 | [Line 4178](20260623_233954_output.log#L4178) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4220](20260623_233954_output.log#L4220) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4221](20260623_233954_output.log#L4221) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4222](20260623_233954_output.log#L4222) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4260](20260623_233954_output.log#L4260) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4261](20260623_233954_output.log#L4261) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4262](20260623_233954_output.log#L4262) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `phi4:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `phi4:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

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
| 1 | [Line 5380](20260623_233954_output.log#L5380) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5381](20260623_233954_output.log#L5381) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5382](20260623_233954_output.log#L5382) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5420](20260623_233954_output.log#L5420) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5421](20260623_233954_output.log#L5421) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5422](20260623_233954_output.log#L5422) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5212](20260623_233954_output.log#L5212) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5213](20260623_233954_output.log#L5213) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5214](20260623_233954_output.log#L5214) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5252](20260623_233954_output.log#L5252) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5253](20260623_233954_output.log#L5253) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5254](20260623_233954_output.log#L5254) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5296](20260623_233954_output.log#L5296) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5297](20260623_233954_output.log#L5297) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5298](20260623_233954_output.log#L5298) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5336](20260623_233954_output.log#L5336) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5337](20260623_233954_output.log#L5337) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5338](20260623_233954_output.log#L5338) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

---

## 🤖 模型: `gemma4:e2b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **97.96%** (48/49 成功)
- **失敗次數 (Fail Count)**: **1**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1628](20260623_233954_output.log#L1628) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |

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
- **準確率 (Accuracy)**: **100.00%** (49/49 成功)
- **失敗次數 (Fail Count)**: **0**

🎉 **無任何 Fail Cases，100% 成功！**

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
| 1 | [Line 457](20260623_233954_output.log#L457) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 2 | [Line 458](20260623_233954_output.log#L458) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 3 | [Line 459](20260623_233954_output.log#L459) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 4 | [Line 462](20260623_233954_output.log#L462) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 463](20260623_233954_output.log#L463) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 6 | [Line 464](20260623_233954_output.log#L464) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 467](20260623_233954_output.log#L467) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 468](20260623_233954_output.log#L468) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 9 | [Line 469](20260623_233954_output.log#L469) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 10 | [Line 492](20260623_233954_output.log#L492) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 11 | [Line 493](20260623_233954_output.log#L493) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 12 | [Line 494](20260623_233954_output.log#L494) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 13 | [Line 497](20260623_233954_output.log#L497) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 14 | [Line 498](20260623_233954_output.log#L498) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 499](20260623_233954_output.log#L499) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 16 | [Line 507](20260623_233954_output.log#L507) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 17 | [Line 508](20260623_233954_output.log#L508) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 18 | [Line 509](20260623_233954_output.log#L509) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **61.22%** (30/49 成功)
- **失敗次數 (Fail Count)**: **19**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 286](20260623_233954_output.log#L286) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 2 | [Line 289](20260623_233954_output.log#L289) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 3 | [Line 290](20260623_233954_output.log#L290) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 4 | [Line 291](20260623_233954_output.log#L291) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 5 | [Line 294](20260623_233954_output.log#L294) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 6 | [Line 295](20260623_233954_output.log#L295) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 7 | [Line 296](20260623_233954_output.log#L296) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"true"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"true"` (第 3 次測試) |
| 8 | [Line 299](20260623_233954_output.log#L299) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 9 | [Line 300](20260623_233954_output.log#L300) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 10 | [Line 301](20260623_233954_output.log#L301) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 11 | [Line 311](20260623_233954_output.log#L311) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>"0.3"</b></font>} | 數值錯誤：應為 `"30"` (第 3 次測試) |
| 12 | [Line 325](20260623_233954_output.log#L325) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 13 | [Line 329](20260623_233954_output.log#L329) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 14 | [Line 330](20260623_233954_output.log#L330) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 331](20260623_233954_output.log#L331) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 16 | [Line 336](20260623_233954_output.log#L336) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"Unknown"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"Unknown"` (第 3 次測試) |
| 17 | [Line 339](20260623_233954_output.log#L339) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 18 | [Line 340](20260623_233954_output.log#L340) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 19 | [Line 341](20260623_233954_output.log#L341) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **63.27%** (31/49 成功)
- **失敗次數 (Fail Count)**: **18**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 373](20260623_233954_output.log#L373) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 2 | [Line 374](20260623_233954_output.log#L374) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 3 | [Line 375](20260623_233954_output.log#L375) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 4 | [Line 378](20260623_233954_output.log#L378) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 379](20260623_233954_output.log#L379) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 6 | [Line 380](20260623_233954_output.log#L380) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 383](20260623_233954_output.log#L383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 384](20260623_233954_output.log#L384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 9 | [Line 385](20260623_233954_output.log#L385) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 10 | [Line 408](20260623_233954_output.log#L408) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 11 | [Line 409](20260623_233954_output.log#L409) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 12 | [Line 410](20260623_233954_output.log#L410) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 13 | [Line 413](20260623_233954_output.log#L413) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 14 | [Line 414](20260623_233954_output.log#L414) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 415](20260623_233954_output.log#L415) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 16 | [Line 423](20260623_233954_output.log#L423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 17 | [Line 424](20260623_233954_output.log#L424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 18 | [Line 425](20260623_233954_output.log#L425) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **38.78%** (19/49 成功)
- **失敗次數 (Fail Count)**: **30**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 738](20260623_233954_output.log#L738) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 739](20260623_233954_output.log#L739) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 740](20260623_233954_output.log#L740) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 743](20260623_233954_output.log#L743) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 5 | [Line 744](20260623_233954_output.log#L744) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 6 | [Line 745](20260623_233954_output.log#L745) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 7 | [Line 748](20260623_233954_output.log#L748) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 8 | [Line 749](20260623_233954_output.log#L749) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 9 | [Line 750](20260623_233954_output.log#L750) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 10 | [Line 753](20260623_233954_output.log#L753) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 754](20260623_233954_output.log#L754) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 755](20260623_233954_output.log#L755) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 758](20260623_233954_output.log#L758) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 1 次測試) |
| 14 | [Line 759](20260623_233954_output.log#L759) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 2 次測試) |
| 15 | [Line 760](20260623_233954_output.log#L760) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 3 次測試) |
| 16 | [Line 763](20260623_233954_output.log#L763) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 764](20260623_233954_output.log#L764) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 765](20260623_233954_output.log#L765) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 795](20260623_233954_output.log#L795) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 20 | [Line 796](20260623_233954_output.log#L796) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 21 | [Line 797](20260623_233954_output.log#L797) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 22 | [Line 805](20260623_233954_output.log#L805) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 810](20260623_233954_output.log#L810) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 815](20260623_233954_output.log#L815) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 822](20260623_233954_output.log#L822) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 1 次測試) |
| 26 | [Line 823](20260623_233954_output.log#L823) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 2 次測試) |
| 27 | [Line 824](20260623_233954_output.log#L824) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 3 次測試) |
| 28 | [Line 827](20260623_233954_output.log#L827) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 29 | [Line 828](20260623_233954_output.log#L828) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 30 | [Line 829](20260623_233954_output.log#L829) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 516](20260623_233954_output.log#L516) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"living room light"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"living room light"` (第 2 次測試) |
| 2 | [Line 517](20260623_233954_output.log#L517) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"living room light"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"living room light"` (第 3 次測試) |
| 3 | [Line 518](20260623_233954_output.log#L518) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"front_door"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 4 次測試) |
| 4 | [Line 526](20260623_233954_output.log#L526) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 5 | [Line 527](20260623_233954_output.log#L527) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 2 次測試) |
| 6 | [Line 528](20260623_233954_output.log#L528) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 7 | [Line 531](20260623_233954_output.log#L531) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 8 | [Line 532](20260623_233954_output.log#L532) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 9 | [Line 533](20260623_233954_output.log#L533) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 10 | [Line 536](20260623_233954_output.log#L536) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 542](20260623_233954_output.log#L542) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 12 | [Line 549](20260623_233954_output.log#L549) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 13 | [Line 550](20260623_233954_output.log#L550) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>"up"</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"up"` (第 2 次測試) |
| 14 | [Line 551](20260623_233954_output.log#L551) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 15 | [Line 556](20260623_233954_output.log#L556) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 563](20260623_233954_output.log#L563) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 564](20260623_233954_output.log#L564) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":<font color="red"><b>"lock.front_door"</b></font>, "value":<font color="red"><b>"it"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"it"` (第 2 次測試) |
| 18 | [Line 565](20260623_233954_output.log#L565) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 574](20260623_233954_output.log#L574) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>30</b></font>} | 實體欄位缺失：應為 `light.kitchen` ； 數值單位多餘：應為 `30` (第 2 次測試) |
| 20 | [Line 578](20260623_233954_output.log#L578) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 1 次測試) |
| 21 | [Line 580](20260623_233954_output.log#L580) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 583](20260623_233954_output.log#L583) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 23 | [Line 584](20260623_233954_output.log#L584) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 24 | [Line 585](20260623_233954_output.log#L585) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 25 | [Line 597](20260623_233954_output.log#L597) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 26 | [Line 598](20260623_233954_output.log#L598) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 599](20260623_233954_output.log#L599) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 602](20260623_233954_output.log#L602) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 29 | [Line 611](20260623_233954_output.log#L611) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 30 | [Line 612](20260623_233954_output.log#L612) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 31 | [Line 613](20260623_233954_output.log#L613) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **38.78%** (19/49 成功)
- **失敗次數 (Fail Count)**: **30**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 630](20260623_233954_output.log#L630) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 631](20260623_233954_output.log#L631) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 632](20260623_233954_output.log#L632) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 635](20260623_233954_output.log#L635) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 5 | [Line 636](20260623_233954_output.log#L636) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 6 | [Line 637](20260623_233954_output.log#L637) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 7 | [Line 640](20260623_233954_output.log#L640) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 8 | [Line 641](20260623_233954_output.log#L641) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 9 | [Line 642](20260623_233954_output.log#L642) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 10 | [Line 645](20260623_233954_output.log#L645) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 646](20260623_233954_output.log#L646) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 647](20260623_233954_output.log#L647) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 650](20260623_233954_output.log#L650) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 1 次測試) |
| 14 | [Line 651](20260623_233954_output.log#L651) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 2 次測試) |
| 15 | [Line 652](20260623_233954_output.log#L652) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 3 次測試) |
| 16 | [Line 655](20260623_233954_output.log#L655) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 656](20260623_233954_output.log#L656) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 657](20260623_233954_output.log#L657) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 687](20260623_233954_output.log#L687) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 20 | [Line 688](20260623_233954_output.log#L688) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 21 | [Line 689](20260623_233954_output.log#L689) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 22 | [Line 697](20260623_233954_output.log#L697) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 702](20260623_233954_output.log#L702) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 707](20260623_233954_output.log#L707) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 714](20260623_233954_output.log#L714) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 1 次測試) |
| 26 | [Line 715](20260623_233954_output.log#L715) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 2 次測試) |
| 27 | [Line 716](20260623_233954_output.log#L716) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 3 次測試) |
| 28 | [Line 719](20260623_233954_output.log#L719) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 29 | [Line 720](20260623_233954_output.log#L720) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 30 | [Line 721](20260623_233954_output.log#L721) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 179](20260623_233954_output.log#L179) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 180](20260623_233954_output.log#L180) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 181](20260623_233954_output.log#L181) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 182](20260623_233954_output.log#L182) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 5 | [Line 200](20260623_233954_output.log#L200) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 201](20260623_233954_output.log#L201) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 202](20260623_233954_output.log#L202) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 205](20260623_233954_output.log#L205) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 206](20260623_233954_output.log#L206) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 207](20260623_233954_output.log#L207) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 210](20260623_233954_output.log#L210) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 211](20260623_233954_output.log#L211) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 212](20260623_233954_output.log#L212) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 215](20260623_233954_output.log#L215) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 15 | [Line 216](20260623_233954_output.log#L216) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 217](20260623_233954_output.log#L217) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 235](20260623_233954_output.log#L235) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 236](20260623_233954_output.log#L236) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 237](20260623_233954_output.log#L237) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 240](20260623_233954_output.log#L240) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 241](20260623_233954_output.log#L241) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 242](20260623_233954_output.log#L242) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 23 | [Line 245](20260623_233954_output.log#L245) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 246](20260623_233954_output.log#L246) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 247](20260623_233954_output.log#L247) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 250](20260623_233954_output.log#L250) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 251](20260623_233954_output.log#L251) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 252](20260623_233954_output.log#L252) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 255](20260623_233954_output.log#L255) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 256](20260623_233954_output.log#L256) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 257](20260623_233954_output.log#L257) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **34.69%** (17/49 成功)
- **失敗次數 (Fail Count)**: **32**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 12](20260623_233954_output.log#L12) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 2 | [Line 13](20260623_233954_output.log#L13) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 3 | [Line 14](20260623_233954_output.log#L14) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 4 | [Line 27](20260623_233954_output.log#L27) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 29](20260623_233954_output.log#L29) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 6 | [Line 32](20260623_233954_output.log#L32) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 7 | [Line 33](20260623_233954_output.log#L33) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 8 | [Line 34](20260623_233954_output.log#L34) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 9 | [Line 37](20260623_233954_output.log#L37) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 10 | [Line 38](20260623_233954_output.log#L38) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 11 | [Line 39](20260623_233954_output.log#L39) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 12 | [Line 42](20260623_233954_output.log#L42) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 13 | [Line 43](20260623_233954_output.log#L43) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 14 | [Line 44](20260623_233954_output.log#L44) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 15 | [Line 47](20260623_233954_output.log#L47) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"open"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 16 | [Line 48](20260623_233954_output.log#L48) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 17 | [Line 49](20260623_233954_output.log#L49) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"open"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 18 | [Line 67](20260623_233954_output.log#L67) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 19 | [Line 68](20260623_233954_output.log#L68) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 20 | [Line 69](20260623_233954_output.log#L69) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 21 | [Line 72](20260623_233954_output.log#L72) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 22 | [Line 73](20260623_233954_output.log#L73) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 23 | [Line 74](20260623_233954_output.log#L74) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 24 | [Line 77](20260623_233954_output.log#L77) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 25 | [Line 78](20260623_233954_output.log#L78) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 26 | [Line 79](20260623_233954_output.log#L79) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 27 | [Line 82](20260623_233954_output.log#L82) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 28 | [Line 83](20260623_233954_output.log#L83) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 29 | [Line 84](20260623_233954_output.log#L84) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 30 | [Line 87](20260623_233954_output.log#L87) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 31 | [Line 88](20260623_233954_output.log#L88) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 32 | [Line 89](20260623_233954_output.log#L89) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 95](20260623_233954_output.log#L95) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 96](20260623_233954_output.log#L96) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 97](20260623_233954_output.log#L97) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 98](20260623_233954_output.log#L98) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 5 | [Line 116](20260623_233954_output.log#L116) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 117](20260623_233954_output.log#L117) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 118](20260623_233954_output.log#L118) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 121](20260623_233954_output.log#L121) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 122](20260623_233954_output.log#L122) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 123](20260623_233954_output.log#L123) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 126](20260623_233954_output.log#L126) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 127](20260623_233954_output.log#L127) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 128](20260623_233954_output.log#L128) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 131](20260623_233954_output.log#L131) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 15 | [Line 132](20260623_233954_output.log#L132) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 133](20260623_233954_output.log#L133) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 151](20260623_233954_output.log#L151) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 152](20260623_233954_output.log#L152) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 153](20260623_233954_output.log#L153) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 156](20260623_233954_output.log#L156) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 157](20260623_233954_output.log#L157) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 158](20260623_233954_output.log#L158) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 23 | [Line 161](20260623_233954_output.log#L161) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 162](20260623_233954_output.log#L162) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 163](20260623_233954_output.log#L163) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 166](20260623_233954_output.log#L166) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 167](20260623_233954_output.log#L167) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 168](20260623_233954_output.log#L168) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 171](20260623_233954_output.log#L171) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 172](20260623_233954_output.log#L172) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 173](20260623_233954_output.log#L173) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **44.90%** (22/49 成功)
- **失敗次數 (Fail Count)**: **27**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1378](20260623_233954_output.log#L1378) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1379](20260623_233954_output.log#L1379) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1380](20260623_233954_output.log#L1380) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1383](20260623_233954_output.log#L1383) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1384](20260623_233954_output.log#L1384) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1385](20260623_233954_output.log#L1385) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1388](20260623_233954_output.log#L1388) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1389](20260623_233954_output.log#L1389) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1390](20260623_233954_output.log#L1390) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 10 | [Line 1393](20260623_233954_output.log#L1393) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 1394](20260623_233954_output.log#L1394) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 12 | [Line 1395](20260623_233954_output.log#L1395) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 13 | [Line 1398](20260623_233954_output.log#L1398) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 14 | [Line 1399](20260623_233954_output.log#L1399) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 15 | [Line 1400](20260623_233954_output.log#L1400) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 1403](20260623_233954_output.log#L1403) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 17 | [Line 1404](20260623_233954_output.log#L1404) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 18 | [Line 1405](20260623_233954_output.log#L1405) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 19 | [Line 1408](20260623_233954_output.log#L1408) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 20 | [Line 1413](20260623_233954_output.log#L1413) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 21 | [Line 1418](20260623_233954_output.log#L1418) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 22 | [Line 1442](20260623_233954_output.log#L1442) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 1443](20260623_233954_output.log#L1443) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 1444](20260623_233954_output.log#L1444) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 1532](20260623_233954_output.log#L1532) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 26 | [Line 1537](20260623_233954_output.log#L1537) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 27 | [Line 1542](20260623_233954_output.log#L1542) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 876](20260623_233954_output.log#L876) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 881](20260623_233954_output.log#L881) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 886](20260623_233954_output.log#L886) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 965](20260623_233954_output.log#L965) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 970](20260623_233954_output.log#L970) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 977](20260623_233954_output.log#L977) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1138](20260623_233954_output.log#L1138) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1143](20260623_233954_output.log#L1143) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1150](20260623_233954_output.log#L1150) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **44.90%** (22/49 成功)
- **失敗次數 (Fail Count)**: **27**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1182](20260623_233954_output.log#L1182) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1183](20260623_233954_output.log#L1183) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1184](20260623_233954_output.log#L1184) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1187](20260623_233954_output.log#L1187) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1188](20260623_233954_output.log#L1188) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1189](20260623_233954_output.log#L1189) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1192](20260623_233954_output.log#L1192) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1193](20260623_233954_output.log#L1193) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1194](20260623_233954_output.log#L1194) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 10 | [Line 1197](20260623_233954_output.log#L1197) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 1198](20260623_233954_output.log#L1198) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 12 | [Line 1199](20260623_233954_output.log#L1199) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 13 | [Line 1202](20260623_233954_output.log#L1202) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 14 | [Line 1203](20260623_233954_output.log#L1203) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 15 | [Line 1204](20260623_233954_output.log#L1204) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 1207](20260623_233954_output.log#L1207) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 17 | [Line 1208](20260623_233954_output.log#L1208) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 18 | [Line 1209](20260623_233954_output.log#L1209) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 19 | [Line 1212](20260623_233954_output.log#L1212) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 20 | [Line 1217](20260623_233954_output.log#L1217) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 21 | [Line 1222](20260623_233954_output.log#L1222) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 22 | [Line 1246](20260623_233954_output.log#L1246) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 1247](20260623_233954_output.log#L1247) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 1248](20260623_233954_output.log#L1248) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 1336](20260623_233954_output.log#L1336) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 26 | [Line 1341](20260623_233954_output.log#L1341) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 27 | [Line 1346](20260623_233954_output.log#L1346) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

