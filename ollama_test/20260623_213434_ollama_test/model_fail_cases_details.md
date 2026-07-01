# 每個模型的評估結果與 Fail Cases 清單

本檔案列出所有模型（包含設定檔）的**準確率**，並**完整條列**每個模型所有的 Fail Cases。
表中**模型輸出**欄位內 <font color="red"><b>紅色粗體</b></font> 的字代表模型輸出錯誤的部分，最右側的欄位會說明缺少或錯誤的具體原因。

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2741](20260623_213434_output.log#L2741) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2742](20260623_213434_output.log#L2742) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2743](20260623_213434_output.log#L2743) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2746](20260623_213434_output.log#L2746) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2747](20260623_213434_output.log#L2747) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2748](20260623_213434_output.log#L2748) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2751](20260623_213434_output.log#L2751) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2752](20260623_213434_output.log#L2752) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2753](20260623_213434_output.log#L2753) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2756](20260623_213434_output.log#L2756) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2757](20260623_213434_output.log#L2757) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2758](20260623_213434_output.log#L2758) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2766](20260623_213434_output.log#L2766) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 14 | [Line 2767](20260623_213434_output.log#L2767) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 15 | [Line 2768](20260623_213434_output.log#L2768) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 16 | [Line 2771](20260623_213434_output.log#L2771) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 17 | [Line 2772](20260623_213434_output.log#L2772) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 18 | [Line 2773](20260623_213434_output.log#L2773) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 19 | [Line 2781](20260623_213434_output.log#L2781) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2782](20260623_213434_output.log#L2782) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2783](20260623_213434_output.log#L2783) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2786](20260623_213434_output.log#L2786) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2787](20260623_213434_output.log#L2787) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2788](20260623_213434_output.log#L2788) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2791](20260623_213434_output.log#L2791) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2792](20260623_213434_output.log#L2792) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2793](20260623_213434_output.log#L2793) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2796](20260623_213434_output.log#L2796) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2797](20260623_213434_output.log#L2797) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2798](20260623_213434_output.log#L2798) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2806](20260623_213434_output.log#L2806) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2807](20260623_213434_output.log#L2807) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2808](20260623_213434_output.log#L2808) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **28.57%** (14/49 成功)
- **失敗次數 (Fail Count)**: **35**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2573](20260623_213434_output.log#L2573) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2574](20260623_213434_output.log#L2574) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2575](20260623_213434_output.log#L2575) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2578](20260623_213434_output.log#L2578) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2579](20260623_213434_output.log#L2579) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2580](20260623_213434_output.log#L2580) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2583](20260623_213434_output.log#L2583) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2584](20260623_213434_output.log#L2584) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2585](20260623_213434_output.log#L2585) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2589](20260623_213434_output.log#L2589) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 11 | [Line 2590](20260623_213434_output.log#L2590) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 12 | [Line 2593](20260623_213434_output.log#L2593) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"unknown"</b></font>, "entity_id":<font color="red"><b>null</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 實體欄位缺失：應為 `cover.garage` (第 1 次測試) |
| 13 | [Line 2594](20260623_213434_output.log#L2594) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"check_lock_state"</b></font>, "entity_id":"cover.garage", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 14 | [Line 2595](20260623_213434_output.log#L2595) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":<font color="red"><b>"check_lock_status"</b></font>, "entity_id":"cover.garage", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 15 | [Line 2598](20260623_213434_output.log#L2598) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 16 | [Line 2599](20260623_213434_output.log#L2599) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 17 | [Line 2600](20260623_213434_output.log#L2600) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 18 | [Line 2603](20260623_213434_output.log#L2603) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 19 | [Line 2604](20260623_213434_output.log#L2604) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"light"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"light"` (第 2 次測試) |
| 20 | [Line 2605](20260623_213434_output.log#L2605) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"living_room"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"living_room"` (第 3 次測試) |
| 21 | [Line 2613](20260623_213434_output.log#L2613) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 22 | [Line 2614](20260623_213434_output.log#L2614) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 23 | [Line 2615](20260623_213434_output.log#L2615) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 24 | [Line 2618](20260623_213434_output.log#L2618) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 25 | [Line 2619](20260623_213434_output.log#L2619) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 26 | [Line 2620](20260623_213434_output.log#L2620) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 27 | [Line 2623](20260623_213434_output.log#L2623) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 28 | [Line 2624](20260623_213434_output.log#L2624) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 29 | [Line 2625](20260623_213434_output.log#L2625) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 30 | [Line 2628](20260623_213434_output.log#L2628) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 31 | [Line 2629](20260623_213434_output.log#L2629) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 32 | [Line 2630](20260623_213434_output.log#L2630) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 33 | [Line 2638](20260623_213434_output.log#L2638) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 34 | [Line 2639](20260623_213434_output.log#L2639) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 35 | [Line 2640](20260623_213434_output.log#L2640) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **32.65%** (16/49 成功)
- **失敗次數 (Fail Count)**: **33**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2657](20260623_213434_output.log#L2657) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 2 | [Line 2658](20260623_213434_output.log#L2658) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 3 | [Line 2659](20260623_213434_output.log#L2659) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 4 | [Line 2662](20260623_213434_output.log#L2662) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 5 | [Line 2663](20260623_213434_output.log#L2663) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 6 | [Line 2664](20260623_213434_output.log#L2664) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 7 | [Line 2667](20260623_213434_output.log#L2667) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2668](20260623_213434_output.log#L2668) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2669](20260623_213434_output.log#L2669) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2672](20260623_213434_output.log#L2672) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 2673](20260623_213434_output.log#L2673) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 2674](20260623_213434_output.log#L2674) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 2682](20260623_213434_output.log#L2682) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 14 | [Line 2683](20260623_213434_output.log#L2683) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 15 | [Line 2684](20260623_213434_output.log#L2684) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 16 | [Line 2687](20260623_213434_output.log#L2687) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 17 | [Line 2688](20260623_213434_output.log#L2688) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 18 | [Line 2689](20260623_213434_output.log#L2689) | `燈光_開啟_EN` | Turn on the living room light | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":<font color="red"><b>"living_room"</b></font>, "value":<font color="red"><b>"on"</b></font>} | 缺少網域字首：應為 `light.living_room` ； 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 19 | [Line 2697](20260623_213434_output.log#L2697) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 1 次測試) |
| 20 | [Line 2698](20260623_213434_output.log#L2698) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 2 次測試) |
| 21 | [Line 2699](20260623_213434_output.log#L2699) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"bedroom"</b></font>, "value":"blue"} | 缺少網域字首：應為 `light.bedroom` (第 3 次測試) |
| 22 | [Line 2702](20260623_213434_output.log#L2702) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 23 | [Line 2703](20260623_213434_output.log#L2703) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 24 | [Line 2704](20260623_213434_output.log#L2704) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 25 | [Line 2707](20260623_213434_output.log#L2707) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 26 | [Line 2708](20260623_213434_output.log#L2708) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 27 | [Line 2709](20260623_213434_output.log#L2709) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 意圖錯誤：應為 `get_state` ； 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 28 | [Line 2712](20260623_213434_output.log#L2712) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 29 | [Line 2713](20260623_213434_output.log#L2713) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 30 | [Line 2714](20260623_213434_output.log#L2714) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 31 | [Line 2722](20260623_213434_output.log#L2722) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 32 | [Line 2723](20260623_213434_output.log#L2723) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 33 | [Line 2724](20260623_213434_output.log#L2724) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3012](20260623_213434_output.log#L3012) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 2 | [Line 3013](20260623_213434_output.log#L3013) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 3014](20260623_213434_output.log#L3014) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 3022](20260623_213434_output.log#L3022) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 3023](20260623_213434_output.log#L3023) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 3024](20260623_213434_output.log#L3024) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 3052](20260623_213434_output.log#L3052) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 3053](20260623_213434_output.log#L3053) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 3054](20260623_213434_output.log#L3054) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 3062](20260623_213434_output.log#L3062) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 3063](20260623_213434_output.log#L3063) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 3064](20260623_213434_output.log#L3064) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **71.43%** (35/49 成功)
- **失敗次數 (Fail Count)**: **14**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2832](20260623_213434_output.log#L2832) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 2 | [Line 2840](20260623_213434_output.log#L2840) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>null</b></font>, "value":null} | 實體欄位缺失：應為 `lock.front_door` (第 1 次測試) |
| 3 | [Line 2841](20260623_213434_output.log#L2841) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 4 | [Line 2850](20260623_213434_output.log#L2850) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2851](20260623_213434_output.log#L2851) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2852](20260623_213434_output.log#L2852) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2862](20260623_213434_output.log#L2862) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>"0.3"</b></font>} | 數值錯誤：應為 `"30"` (第 3 次測試) |
| 8 | [Line 2871](20260623_213434_output.log#L2871) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 9 | [Line 2884](20260623_213434_output.log#L2884) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 10 | [Line 2885](20260623_213434_output.log#L2885) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 11 | [Line 2886](20260623_213434_output.log#L2886) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 12 | [Line 2894](20260623_213434_output.log#L2894) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 13 | [Line 2895](20260623_213434_output.log#L2895) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 14 | [Line 2896](20260623_213434_output.log#L2896) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.1:8b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2928](20260623_213434_output.log#L2928) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 2 | [Line 2929](20260623_213434_output.log#L2929) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 3 | [Line 2930](20260623_213434_output.log#L2930) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 4 | [Line 2938](20260623_213434_output.log#L2938) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2939](20260623_213434_output.log#L2939) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2940](20260623_213434_output.log#L2940) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2968](20260623_213434_output.log#L2968) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 8 | [Line 2969](20260623_213434_output.log#L2969) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 9 | [Line 2970](20260623_213434_output.log#L2970) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 10 | [Line 2978](20260623_213434_output.log#L2978) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2979](20260623_213434_output.log#L2979) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2980](20260623_213434_output.log#L2980) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2247](20260623_213434_output.log#L2247) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2248](20260623_213434_output.log#L2248) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2249](20260623_213434_output.log#L2249) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2262](20260623_213434_output.log#L2262) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2263](20260623_213434_output.log#L2263) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2264](20260623_213434_output.log#L2264) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2287](20260623_213434_output.log#L2287) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2288](20260623_213434_output.log#L2288) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2289](20260623_213434_output.log#L2289) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2302](20260623_213434_output.log#L2302) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2303](20260623_213434_output.log#L2303) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2304](20260623_213434_output.log#L2304) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2079](20260623_213434_output.log#L2079) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2080](20260623_213434_output.log#L2080) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2081](20260623_213434_output.log#L2081) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2094](20260623_213434_output.log#L2094) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2095](20260623_213434_output.log#L2095) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2096](20260623_213434_output.log#L2096) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2119](20260623_213434_output.log#L2119) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2120](20260623_213434_output.log#L2120) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2121](20260623_213434_output.log#L2121) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2134](20260623_213434_output.log#L2134) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2135](20260623_213434_output.log#L2135) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2136](20260623_213434_output.log#L2136) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2163](20260623_213434_output.log#L2163) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 2 | [Line 2164](20260623_213434_output.log#L2164) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 3 | [Line 2165](20260623_213434_output.log#L2165) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 4 | [Line 2178](20260623_213434_output.log#L2178) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 2179](20260623_213434_output.log#L2179) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 2180](20260623_213434_output.log#L2180) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 7 | [Line 2203](20260623_213434_output.log#L2203) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 8 | [Line 2204](20260623_213434_output.log#L2204) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 2 次測試) |
| 9 | [Line 2205](20260623_213434_output.log#L2205) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 3 次測試) |
| 10 | [Line 2218](20260623_213434_output.log#L2218) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 11 | [Line 2219](20260623_213434_output.log#L2219) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 12 | [Line 2220](20260623_213434_output.log#L2220) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2489](20260623_213434_output.log#L2489) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2490](20260623_213434_output.log#L2490) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2491](20260623_213434_output.log#L2491) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2514](20260623_213434_output.log#L2514) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2515](20260623_213434_output.log#L2515) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2516](20260623_213434_output.log#L2516) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2554](20260623_213434_output.log#L2554) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2555](20260623_213434_output.log#L2555) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2556](20260623_213434_output.log#L2556) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2321](20260623_213434_output.log#L2321) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2322](20260623_213434_output.log#L2322) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2323](20260623_213434_output.log#L2323) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2346](20260623_213434_output.log#L2346) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2347](20260623_213434_output.log#L2347) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2348](20260623_213434_output.log#L2348) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2386](20260623_213434_output.log#L2386) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2387](20260623_213434_output.log#L2387) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2388](20260623_213434_output.log#L2388) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen2.5:7b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **81.63%** (40/49 成功)
- **失敗次數 (Fail Count)**: **9**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 2405](20260623_213434_output.log#L2405) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 2406](20260623_213434_output.log#L2406) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 2407](20260623_213434_output.log#L2407) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":"light.bedroom", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 2430](20260623_213434_output.log#L2430) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 2431](20260623_213434_output.log#L2431) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 2432](20260623_213434_output.log#L2432) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 7 | [Line 2470](20260623_213434_output.log#L2470) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 8 | [Line 2471](20260623_213434_output.log#L2471) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 9 | [Line 2472](20260623_213434_output.log#L2472) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Aggressive` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3274](20260623_213434_output.log#L3274) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3275](20260623_213434_output.log#L3275) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3276](20260623_213434_output.log#L3276) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3314](20260623_213434_output.log#L3314) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3315](20260623_213434_output.log#L3315) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3316](20260623_213434_output.log#L3316) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Baseline` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3106](20260623_213434_output.log#L3106) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3107](20260623_213434_output.log#L3107) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3108](20260623_213434_output.log#L3108) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3146](20260623_213434_output.log#L3146) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3147](20260623_213434_output.log#L3147) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 3148](20260623_213434_output.log#L3148) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `qwen3:8b` | 設定檔: `Optimized` (4~8B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3190](20260623_213434_output.log#L3190) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 3191](20260623_213434_output.log#L3191) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 3192](20260623_213434_output.log#L3192) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 3230](20260623_213434_output.log#L3230) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3231](20260623_213434_output.log#L3231) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3232](20260623_213434_output.log#L3232) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5126](20260623_213434_output.log#L5126) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 5131](20260623_213434_output.log#L5131) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 5136](20260623_213434_output.log#L5136) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **91.84%** (45/49 成功)
- **失敗次數 (Fail Count)**: **4**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4549](20260623_213434_output.log#L4549) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 4566](20260623_213434_output.log#L4566) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 3 | [Line 4571](20260623_213434_output.log#L4571) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 4 | [Line 4576](20260623_213434_output.log#L4576) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `deepseek-r1:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **93.88%** (46/49 成功)
- **失敗次數 (Fail Count)**: **3**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4846](20260623_213434_output.log#L4846) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 4851](20260623_213434_output.log#L4851) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 4856](20260623_213434_output.log#L4856) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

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
| 1 | [Line 4010](20260623_213434_output.log#L4010) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 4011](20260623_213434_output.log#L4011) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 4012](20260623_213434_output.log#L4012) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 4030](20260623_213434_output.log#L4030) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 1 次測試) |
| 5 | [Line 4031](20260623_213434_output.log#L4031) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 6 | [Line 4032](20260623_213434_output.log#L4032) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 3 次測試) |
| 7 | [Line 4050](20260623_213434_output.log#L4050) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 4051](20260623_213434_output.log#L4051) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 9 | [Line 4052](20260623_213434_output.log#L4052) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 4070](20260623_213434_output.log#L4070) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 4071](20260623_213434_output.log#L4071) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 4072](20260623_213434_output.log#L4072) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **73.47%** (36/49 成功)
- **失敗次數 (Fail Count)**: **13**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3842](20260623_213434_output.log#L3842) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 3843](20260623_213434_output.log#L3843) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 3844](20260623_213434_output.log#L3844) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 3847](20260623_213434_output.log#L3847) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"turn_off"</b></font>, "entity_id":"lock.front_door", "value":null} | 意圖錯誤：應為 `get_state` (第 1 次測試) |
| 5 | [Line 3862](20260623_213434_output.log#L3862) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"garage_door"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 6 | [Line 3863](20260623_213434_output.log#L3863) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 7 | [Line 3864](20260623_213434_output.log#L3864) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 8 | [Line 3882](20260623_213434_output.log#L3882) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 9 | [Line 3883](20260623_213434_output.log#L3883) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 10 | [Line 3884](20260623_213434_output.log#L3884) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>} | 數值缺失：應為 `"22"` (第 3 次測試) |
| 11 | [Line 3902](20260623_213434_output.log#L3902) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"light.bedroom"</b></font>, "entity_id_2_1":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2_1', 'entity_id_2'] (第 1 次測試) |
| 12 | [Line 3903](20260623_213434_output.log#L3903) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"right_side_window_left_window"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 13 | [Line 3904](20260623_213434_output.log#L3904) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2'] (第 3 次測試) |

---

## 🤖 模型: `gemma4:12b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **75.51%** (37/49 成功)
- **失敗次數 (Fail Count)**: **12**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3926](20260623_213434_output.log#L3926) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 1 次測試) |
| 2 | [Line 3927](20260623_213434_output.log#L3927) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 2 次測試) |
| 3 | [Line 3928](20260623_213434_output.log#L3928) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_id_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_id_value'] (第 3 次測試) |
| 4 | [Line 3946](20260623_213434_output.log#L3946) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 1 次測試) |
| 5 | [Line 3947](20260623_213434_output.log#L3947) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 2 次測試) |
| 6 | [Line 3948](20260623_213434_output.log#L3948) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null, "entity_id_2":<font color="red"><b>"entity_id_2"</b></font>, "entity_id_3":<font color="red"><b>"100"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 包含未定義的多餘欄位: ['entity_id_2', 'entity_id_3'] (第 3 次測試) |
| 7 | [Line 3966](20260623_213434_output.log#L3966) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 1 次測試) |
| 8 | [Line 3967](20260623_213434_output.log#L3967) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 2 次測試) |
| 9 | [Line 3968](20260623_213434_output.log#L3968) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":"climate.main", "value":<font color="red"><b>null</b></font>, "entity_value":<font color="red"><b>"22"</b></font>} | 數值缺失：應為 `"22"` ； 包含未定義的多餘欄位: ['entity_value'] (第 3 次測試) |
| 10 | [Line 3986](20260623_213434_output.log#L3986) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 1 次測試) |
| 11 | [Line 3987](20260623_213434_output.log#L3987) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 2 次測試) |
| 12 | [Line 3988](20260623_213434_output.log#L3988) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{"intent": "turn_on", "entity_id": "light.living_room", "entity_id_2": "light.bedroom", "entity_id_2": "light.kitchen", "entity_id_2": "entity_id_2", "entity_id_2": "light.living_room", "entity_id_2": "entity_id_2", "entity_id_2": "entity_id_2", "entity_id_2": "turn_on", "entity_id_2": "light.bedroom", "entity_id</b></font> | JSON 格式錯誤：無法解析的無效 JSON 語法或包含額外對話文字 (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3546](20260623_213434_output.log#L3546) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3547](20260623_213434_output.log#L3547) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 3548](20260623_213434_output.log#L3548) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 4 | [Line 3566](20260623_213434_output.log#L3566) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3567](20260623_213434_output.log#L3567) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3568](20260623_213434_output.log#L3568) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3338](20260623_213434_output.log#L3338) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3340](20260623_213434_output.log#L3340) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 3 | [Line 3358](20260623_213434_output.log#L3358) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 4 | [Line 3360](20260623_213434_output.log#L3360) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 5 | [Line 3398](20260623_213434_output.log#L3398) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 6 | [Line 3399](20260623_213434_output.log#L3399) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |

---

## 🤖 模型: `glm4:9b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 3462](20260623_213434_output.log#L3462) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 1 次測試) |
| 2 | [Line 3463](20260623_213434_output.log#L3463) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 2 次測試) |
| 3 | [Line 3464](20260623_213434_output.log#L3464) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":"22"} | 實體欄位缺失：應為 `climate.main` (第 3 次測試) |
| 4 | [Line 3482](20260623_213434_output.log#L3482) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 3483](20260623_213434_output.log#L3483) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 3484](20260623_213434_output.log#L3484) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Aggressive` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4290](20260623_213434_output.log#L4290) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4291](20260623_213434_output.log#L4291) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4292](20260623_213434_output.log#L4292) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4330](20260623_213434_output.log#L4330) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4331](20260623_213434_output.log#L4331) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4332](20260623_213434_output.log#L4332) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4114](20260623_213434_output.log#L4114) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4115](20260623_213434_output.log#L4115) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4116](20260623_213434_output.log#L4116) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4162](20260623_213434_output.log#L4162) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4163](20260623_213434_output.log#L4163) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4164](20260623_213434_output.log#L4164) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `mistral-nemo:latest` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 4206](20260623_213434_output.log#L4206) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 2 | [Line 4207](20260623_213434_output.log#L4207) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 3 | [Line 4208](20260623_213434_output.log#L4208) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 4 | [Line 4246](20260623_213434_output.log#L4246) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 5 | [Line 4247](20260623_213434_output.log#L4247) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 6 | [Line 4248](20260623_213434_output.log#L4248) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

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
- **準確率 (Accuracy)**: **95.92%** (47/49 成功)
- **失敗次數 (Fail Count)**: **2**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 6038](20260623_213434_output.log#L6038) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 6039](20260623_213434_output.log#L6039) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |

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
| 1 | [Line 5350](20260623_213434_output.log#L5350) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5351](20260623_213434_output.log#L5351) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5352](20260623_213434_output.log#L5352) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5390](20260623_213434_output.log#L5390) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5391](20260623_213434_output.log#L5391) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5392](20260623_213434_output.log#L5392) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Baseline` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5182](20260623_213434_output.log#L5182) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5183](20260623_213434_output.log#L5183) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5184](20260623_213434_output.log#L5184) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5222](20260623_213434_output.log#L5222) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5223](20260623_213434_output.log#L5223) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5224](20260623_213434_output.log#L5224) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:14b` | 設定檔: `Optimized` (8~14B)
- **準確率 (Accuracy)**: **87.76%** (43/49 成功)
- **失敗次數 (Fail Count)**: **6**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 5266](20260623_213434_output.log#L5266) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 2 | [Line 5267](20260623_213434_output.log#L5267) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 3 | [Line 5268](20260623_213434_output.log#L5268) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 4 | [Line 5306](20260623_213434_output.log#L5306) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 5 | [Line 5307](20260623_213434_output.log#L5307) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 6 | [Line 5308](20260623_213434_output.log#L5308) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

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
| 1 | [Line 457](20260623_213434_output.log#L457) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 2 | [Line 458](20260623_213434_output.log#L458) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 3 | [Line 459](20260623_213434_output.log#L459) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 4 | [Line 462](20260623_213434_output.log#L462) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 463](20260623_213434_output.log#L463) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 6 | [Line 464](20260623_213434_output.log#L464) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 467](20260623_213434_output.log#L467) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 468](20260623_213434_output.log#L468) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 9 | [Line 469](20260623_213434_output.log#L469) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 10 | [Line 492](20260623_213434_output.log#L492) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 11 | [Line 493](20260623_213434_output.log#L493) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 12 | [Line 494](20260623_213434_output.log#L494) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 13 | [Line 497](20260623_213434_output.log#L497) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 14 | [Line 498](20260623_213434_output.log#L498) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 499](20260623_213434_output.log#L499) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 16 | [Line 507](20260623_213434_output.log#L507) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 17 | [Line 508](20260623_213434_output.log#L508) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 18 | [Line 509](20260623_213434_output.log#L509) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **61.22%** (30/49 成功)
- **失敗次數 (Fail Count)**: **19**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 266](20260623_213434_output.log#L266) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 4 次測試) |
| 2 | [Line 284](20260623_213434_output.log#L284) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 3 | [Line 285](20260623_213434_output.log#L285) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 4 | [Line 289](20260623_213434_output.log#L289) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 290](20260623_213434_output.log#L290) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 6 | [Line 291](20260623_213434_output.log#L291) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 294](20260623_213434_output.log#L294) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"ON"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"ON"` (第 1 次測試) |
| 8 | [Line 296](20260623_213434_output.log#L296) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 9 | [Line 299](20260623_213434_output.log#L299) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 10 | [Line 300](20260623_213434_output.log#L300) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 11 | [Line 301](20260623_213434_output.log#L301) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |
| 12 | [Line 310](20260623_213434_output.log#L310) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>"0.3"</b></font>} | 數值錯誤：應為 `"30"` (第 2 次測試) |
| 13 | [Line 311](20260623_213434_output.log#L311) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | {"intent":"set_brightness", "entity_id":"light.kitchen", "value":<font color="red"><b>"0.3"</b></font>} | 數值錯誤：應為 `"30"` (第 3 次測試) |
| 14 | [Line 329](20260623_213434_output.log#L329) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 15 | [Line 330](20260623_213434_output.log#L330) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 16 | [Line 331](20260623_213434_output.log#L331) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 17 | [Line 339](20260623_213434_output.log#L339) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 18 | [Line 340](20260623_213434_output.log#L340) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 19 | [Line 341](20260623_213434_output.log#L341) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `llama3.2:3b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **63.27%** (31/49 成功)
- **失敗次數 (Fail Count)**: **18**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 373](20260623_213434_output.log#L373) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 1 次測試) |
| 2 | [Line 374](20260623_213434_output.log#L374) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 2 次測試) |
| 3 | [Line 375](20260623_213434_output.log#L375) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"\u4e0a"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"\u4e0a"` (第 3 次測試) |
| 4 | [Line 378](20260623_213434_output.log#L378) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 5 | [Line 379](20260623_213434_output.log#L379) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 6 | [Line 380](20260623_213434_output.log#L380) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 7 | [Line 383](20260623_213434_output.log#L383) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 8 | [Line 384](20260623_213434_output.log#L384) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 9 | [Line 385](20260623_213434_output.log#L385) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |
| 10 | [Line 408](20260623_213434_output.log#L408) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 11 | [Line 409](20260623_213434_output.log#L409) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 12 | [Line 410](20260623_213434_output.log#L410) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 13 | [Line 413](20260623_213434_output.log#L413) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 14 | [Line 414](20260623_213434_output.log#L414) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 15 | [Line 415](20260623_213434_output.log#L415) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>true</b></font>} | 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 16 | [Line 423](20260623_213434_output.log#L423) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 17 | [Line 424](20260623_213434_output.log#L424) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 18 | [Line 425](20260623_213434_output.log#L425) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **38.78%** (19/49 成功)
- **失敗次數 (Fail Count)**: **30**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 746](20260623_213434_output.log#L746) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 747](20260623_213434_output.log#L747) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 748](20260623_213434_output.log#L748) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 751](20260623_213434_output.log#L751) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 5 | [Line 752](20260623_213434_output.log#L752) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 6 | [Line 753](20260623_213434_output.log#L753) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 7 | [Line 756](20260623_213434_output.log#L756) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 8 | [Line 757](20260623_213434_output.log#L757) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 9 | [Line 758](20260623_213434_output.log#L758) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 10 | [Line 761](20260623_213434_output.log#L761) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 762](20260623_213434_output.log#L762) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 763](20260623_213434_output.log#L763) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 766](20260623_213434_output.log#L766) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 1 次測試) |
| 14 | [Line 767](20260623_213434_output.log#L767) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 2 次測試) |
| 15 | [Line 768](20260623_213434_output.log#L768) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 3 次測試) |
| 16 | [Line 771](20260623_213434_output.log#L771) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 772](20260623_213434_output.log#L772) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 773](20260623_213434_output.log#L773) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 803](20260623_213434_output.log#L803) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 20 | [Line 804](20260623_213434_output.log#L804) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 21 | [Line 805](20260623_213434_output.log#L805) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 22 | [Line 813](20260623_213434_output.log#L813) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 818](20260623_213434_output.log#L818) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 823](20260623_213434_output.log#L823) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 830](20260623_213434_output.log#L830) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 1 次測試) |
| 26 | [Line 831](20260623_213434_output.log#L831) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 2 次測試) |
| 27 | [Line 832](20260623_213434_output.log#L832) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 3 次測試) |
| 28 | [Line 835](20260623_213434_output.log#L835) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 29 | [Line 836](20260623_213434_output.log#L836) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 30 | [Line 837](20260623_213434_output.log#L837) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **40.82%** (20/49 成功)
- **失敗次數 (Fail Count)**: **29**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 525](20260623_213434_output.log#L525) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"front_door"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 2 | [Line 534](20260623_213434_output.log#L534) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 3 | [Line 535](20260623_213434_output.log#L535) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>"light.bedroom(\u81e5\u5ba4\u71dd)"</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體錯誤：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 4 | [Line 536](20260623_213434_output.log#L536) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"\u85ec\u8272"</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 5 | [Line 539](20260623_213434_output.log#L539) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 6 | [Line 540](20260623_213434_output.log#L540) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 7 | [Line 541](20260623_213434_output.log#L541) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 8 | [Line 544](20260623_213434_output.log#L544) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 9 | [Line 549](20260623_213434_output.log#L549) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 10 | [Line 554](20260623_213434_output.log#L554) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 11 | [Line 561](20260623_213434_output.log#L561) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 1 次測試) |
| 12 | [Line 562](20260623_213434_output.log#L562) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 2 次測試) |
| 13 | [Line 563](20260623_213434_output.log#L563) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":<font color="red"><b>true</b></font>} | 缺少網域字首：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `true` (第 3 次測試) |
| 14 | [Line 571](20260623_213434_output.log#L571) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":<font color="red"><b>"lock.front_door"</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 15 | [Line 572](20260623_213434_output.log#L572) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 16 | [Line 573](20260623_213434_output.log#L573) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 17 | [Line 588](20260623_213434_output.log#L588) | `燈光_顏色_EN` | Set the bedroom light to blue | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":"blue"} | 實體欄位缺失：應為 `light.bedroom` (第 3 次測試) |
| 18 | [Line 591](20260623_213434_output.log#L591) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 19 | [Line 592](20260623_213434_output.log#L592) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 20 | [Line 593](20260623_213434_output.log#L593) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 21 | [Line 596](20260623_213434_output.log#L596) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 22 | [Line 609](20260623_213434_output.log#L609) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 23 | [Line 610](20260623_213434_output.log#L610) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 24 | [Line 611](20260623_213434_output.log#L611) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 25 | [Line 614](20260623_213434_output.log#L614) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>"open"</b></font>, "value":null} | 實體錯誤：應為 `cover.garage` (第 1 次測試) |
| 26 | [Line 616](20260623_213434_output.log#L616) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage.door"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage.door"` (第 3 次測試) |
| 27 | [Line 619](20260623_213434_output.log#L619) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 28 | [Line 620](20260623_213434_output.log#L620) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 29 | [Line 621](20260623_213434_output.log#L621) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `phi4-mini:latest` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **38.78%** (19/49 成功)
- **失敗次數 (Fail Count)**: **30**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 638](20260623_213434_output.log#L638) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 1 次測試) |
| 2 | [Line 639](20260623_213434_output.log#L639) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 2 次測試) |
| 3 | [Line 640](20260623_213434_output.log#L640) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | {"intent":"set_color", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>{"device": "light.bedroom", "color": "blue"}</b></font>} | 實體欄位缺失：應為 `light.bedroom` ； 數值錯誤：應為 `"blue"` (第 3 次測試) |
| 4 | [Line 643](20260623_213434_output.log#L643) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 5 | [Line 644](20260623_213434_output.log#L644) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 6 | [Line 645](20260623_213434_output.log#L645) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 7 | [Line 648](20260623_213434_output.log#L648) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 8 | [Line 649](20260623_213434_output.log#L649) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 9 | [Line 650](20260623_213434_output.log#L650) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"front_door"</b></font>} | 實體欄位缺失：應為 `lock.front_door` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 10 | [Line 653](20260623_213434_output.log#L653) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 1 次測試) |
| 11 | [Line 654](20260623_213434_output.log#L654) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 2 次測試) |
| 12 | [Line 655](20260623_213434_output.log#L655) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":<font color="red"><b>"front_door"</b></font>, "value":null} | 缺少網域字首：應為 `lock.front_door` (第 3 次測試) |
| 13 | [Line 658](20260623_213434_output.log#L658) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 1 次測試) |
| 14 | [Line 659](20260623_213434_output.log#L659) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 2 次測試) |
| 15 | [Line 660](20260623_213434_output.log#L660) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"car_park_gate"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"car_park_gate"` (第 3 次測試) |
| 16 | [Line 663](20260623_213434_output.log#L663) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 1 次測試) |
| 17 | [Line 664](20260623_213434_output.log#L664) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 2 次測試) |
| 18 | [Line 665](20260623_213434_output.log#L665) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"unlock"</b></font>, "entity_id":null, "value":<font color="red"><b>"front_door"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 數值多餘：應為 `null`，但模型填入了 `"front_door"` (第 3 次測試) |
| 19 | [Line 695](20260623_213434_output.log#L695) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 1 次測試) |
| 20 | [Line 696](20260623_213434_output.log#L696) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 2 次測試) |
| 21 | [Line 697](20260623_213434_output.log#L697) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>22</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值單位多餘：應為 `22` (第 3 次測試) |
| 22 | [Line 705](20260623_213434_output.log#L705) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 710](20260623_213434_output.log#L710) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 715](20260623_213434_output.log#L715) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 722](20260623_213434_output.log#L722) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 1 次測試) |
| 26 | [Line 723](20260623_213434_output.log#L723) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 2 次測試) |
| 27 | [Line 724](20260623_213434_output.log#L724) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>"garage"</b></font>} | 實體欄位缺失：應為 `cover.garage` ； 數值多餘：應為 `null`，但模型填入了 `"garage"` (第 3 次測試) |
| 28 | [Line 727](20260623_213434_output.log#L727) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 1 次測試) |
| 29 | [Line 728](20260623_213434_output.log#L728) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 2 次測試) |
| 30 | [Line 729](20260623_213434_output.log#L729) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":null, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 179](20260623_213434_output.log#L179) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 180](20260623_213434_output.log#L180) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 181](20260623_213434_output.log#L181) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 182](20260623_213434_output.log#L182) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 5 | [Line 200](20260623_213434_output.log#L200) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 201](20260623_213434_output.log#L201) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 202](20260623_213434_output.log#L202) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 205](20260623_213434_output.log#L205) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 206](20260623_213434_output.log#L206) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 207](20260623_213434_output.log#L207) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 210](20260623_213434_output.log#L210) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 211](20260623_213434_output.log#L211) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 212](20260623_213434_output.log#L212) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 215](20260623_213434_output.log#L215) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 15 | [Line 216](20260623_213434_output.log#L216) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 217](20260623_213434_output.log#L217) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 235](20260623_213434_output.log#L235) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 236](20260623_213434_output.log#L236) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 237](20260623_213434_output.log#L237) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 240](20260623_213434_output.log#L240) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 241](20260623_213434_output.log#L241) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 242](20260623_213434_output.log#L242) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 23 | [Line 245](20260623_213434_output.log#L245) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 246](20260623_213434_output.log#L246) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 247](20260623_213434_output.log#L247) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 250](20260623_213434_output.log#L250) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 251](20260623_213434_output.log#L251) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 252](20260623_213434_output.log#L252) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 255](20260623_213434_output.log#L255) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 256](20260623_213434_output.log#L256) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 257](20260623_213434_output.log#L257) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 11](20260623_213434_output.log#L11) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 12](20260623_213434_output.log#L12) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 13](20260623_213434_output.log#L13) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 14](20260623_213434_output.log#L14) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 4 次測試) |
| 5 | [Line 32](20260623_213434_output.log#L32) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 33](20260623_213434_output.log#L33) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 34](20260623_213434_output.log#L34) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 37](20260623_213434_output.log#L37) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 38](20260623_213434_output.log#L38) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 39](20260623_213434_output.log#L39) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 42](20260623_213434_output.log#L42) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 43](20260623_213434_output.log#L43) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 44](20260623_213434_output.log#L44) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 47](20260623_213434_output.log#L47) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"null"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"null"` (第 1 次測試) |
| 15 | [Line 48](20260623_213434_output.log#L48) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 49](20260623_213434_output.log#L49) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 67](20260623_213434_output.log#L67) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 68](20260623_213434_output.log#L68) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 69](20260623_213434_output.log#L69) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 72](20260623_213434_output.log#L72) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 73](20260623_213434_output.log#L73) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 74](20260623_213434_output.log#L74) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":"get_state", "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 23 | [Line 77](20260623_213434_output.log#L77) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 78](20260623_213434_output.log#L78) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 79](20260623_213434_output.log#L79) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 82](20260623_213434_output.log#L82) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 83](20260623_213434_output.log#L83) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 84](20260623_213434_output.log#L84) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 87](20260623_213434_output.log#L87) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 88](20260623_213434_output.log#L88) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 89](20260623_213434_output.log#L89) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:1.7b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **36.73%** (18/49 成功)
- **失敗次數 (Fail Count)**: **31**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 95](20260623_213434_output.log#L95) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試 [冷啟動]) |
| 2 | [Line 96](20260623_213434_output.log#L96) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 3 | [Line 97](20260623_213434_output.log#L97) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 4 | [Line 98](20260623_213434_output.log#L98) | `燈光_開啟_ZH` | 打開客廳的燈 | `{"intent": "turn_on", "entity_id": "light.living_room", "value": null}` | {"intent":"turn_on", "entity_id":"light.living_room", "value":<font color="red"><b>"default"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"default"` (第 4 次測試) |
| 5 | [Line 116](20260623_213434_output.log#L116) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 1 次測試) |
| 6 | [Line 117](20260623_213434_output.log#L117) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 2 次測試) |
| 7 | [Line 118](20260623_213434_output.log#L118) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"locked"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"locked"` (第 3 次測試) |
| 8 | [Line 121](20260623_213434_output.log#L121) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 1 次測試) |
| 9 | [Line 122](20260623_213434_output.log#L122) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 2 次測試) |
| 10 | [Line 123](20260623_213434_output.log#L123) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"on"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"on"` (第 3 次測試) |
| 11 | [Line 126](20260623_213434_output.log#L126) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 12 | [Line 127](20260623_213434_output.log#L127) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 13 | [Line 128](20260623_213434_output.log#L128) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 14 | [Line 131](20260623_213434_output.log#L131) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 15 | [Line 132](20260623_213434_output.log#L132) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 16 | [Line 133](20260623_213434_output.log#L133) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |
| 17 | [Line 151](20260623_213434_output.log#L151) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 1 次測試) |
| 18 | [Line 152](20260623_213434_output.log#L152) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 2 次測試) |
| 19 | [Line 153](20260623_213434_output.log#L153) | `溫控_設定_EN` | Set the temperature to 22 degrees | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | {"intent":"set_temperature", "entity_id":<font color="red"><b>null</b></font>, "value":<font color="red"><b>null</b></font>} | 實體欄位缺失：應為 `climate.main` ； 數值缺失：應為 `"22"` (第 3 次測試) |
| 20 | [Line 156](20260623_213434_output.log#L156) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 1 次測試) |
| 21 | [Line 157](20260623_213434_output.log#L157) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 2 次測試) |
| 22 | [Line 158](20260623_213434_output.log#L158) | `安防_查詢_EN` | Is the front door locked? | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | {"intent":<font color="red"><b>"lock"</b></font>, "entity_id":"lock.front_door", "value":<font color="red"><b>"get_state"</b></font>} | 意圖錯誤：應為 `get_state` ； 數值多餘：應為 `null`，但模型填入了 `"get_state"` (第 3 次測試) |
| 23 | [Line 161](20260623_213434_output.log#L161) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 1 次測試) |
| 24 | [Line 162](20260623_213434_output.log#L162) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 2 次測試) |
| 25 | [Line 163](20260623_213434_output.log#L163) | `安防_上鎖_EN` | Lock the front door | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | {"intent":"lock", "entity_id":"lock.front_door", "value":<font color="red"><b>"lock"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"lock"` (第 3 次測試) |
| 26 | [Line 166](20260623_213434_output.log#L166) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 1 次測試) |
| 27 | [Line 167](20260623_213434_output.log#L167) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 2 次測試) |
| 28 | [Line 168](20260623_213434_output.log#L168) | `狀態_查詢_EN` | Is the garage door open? | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | {"intent":"get_state", "entity_id":"cover.garage", "value":<font color="red"><b>"open"</b></font>} | 數值多餘：應為 `null`，但模型填入了 `"open"` (第 3 次測試) |
| 29 | [Line 171](20260623_213434_output.log#L171) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 1 次測試) |
| 30 | [Line 172](20260623_213434_output.log#L172) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 2 次測試) |
| 31 | [Line 173](20260623_213434_output.log#L173) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":<font color="red"><b>"default"</b></font>} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` ； 數值多餘：應為 `null`，但模型填入了 `"default"` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Aggressive` (≤4B)
- **準確率 (Accuracy)**: **44.90%** (22/49 成功)
- **失敗次數 (Fail Count)**: **27**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1380](20260623_213434_output.log#L1380) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1381](20260623_213434_output.log#L1381) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1382](20260623_213434_output.log#L1382) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1385](20260623_213434_output.log#L1385) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1386](20260623_213434_output.log#L1386) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1387](20260623_213434_output.log#L1387) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1390](20260623_213434_output.log#L1390) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1391](20260623_213434_output.log#L1391) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1392](20260623_213434_output.log#L1392) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 10 | [Line 1395](20260623_213434_output.log#L1395) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 1396](20260623_213434_output.log#L1396) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 12 | [Line 1397](20260623_213434_output.log#L1397) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 13 | [Line 1400](20260623_213434_output.log#L1400) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 14 | [Line 1401](20260623_213434_output.log#L1401) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 15 | [Line 1402](20260623_213434_output.log#L1402) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 1405](20260623_213434_output.log#L1405) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 17 | [Line 1406](20260623_213434_output.log#L1406) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 18 | [Line 1407](20260623_213434_output.log#L1407) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 19 | [Line 1410](20260623_213434_output.log#L1410) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 20 | [Line 1415](20260623_213434_output.log#L1415) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 21 | [Line 1420](20260623_213434_output.log#L1420) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 22 | [Line 1444](20260623_213434_output.log#L1444) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 1445](20260623_213434_output.log#L1445) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 1446](20260623_213434_output.log#L1446) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 1534](20260623_213434_output.log#L1534) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 26 | [Line 1539](20260623_213434_output.log#L1539) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 27 | [Line 1544](20260623_213434_output.log#L1544) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Baseline` (≤4B)
- **準確率 (Accuracy)**: **83.67%** (41/49 成功)
- **失敗次數 (Fail Count)**: **8**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 884](20260623_213434_output.log#L884) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 894](20260623_213434_output.log#L894) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 903](20260623_213434_output.log#L903) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 987](20260623_213434_output.log#L987) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 992](20260623_213434_output.log#L992) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1148](20260623_213434_output.log#L1148) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 1 次測試) |
| 7 | [Line 1149](20260623_213434_output.log#L1149) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | {"intent":<font color="red"><b>"turn_on"</b></font>, "entity_id":<font color="red"><b>"light.living_room"</b></font>, "value":null} | 意圖錯誤：應回傳拒絕意圖 `unknown` ； 實體錯誤：應為 `None` (第 2 次測試) |
| 8 | [Line 1150](20260623_213434_output.log#L1150) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

## 🤖 模型: `qwen3:4b` | 設定檔: `Optimized` (≤4B)
- **準確率 (Accuracy)**: **44.90%** (22/49 成功)
- **失敗次數 (Fail Count)**: **27**

| 序號 | 行號 | 測試項目 | Prompt | 預期 Gold | 模型輸出 (紅字代表錯誤部分) | 錯誤原因 / 缺少欄位 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Line 1184](20260623_213434_output.log#L1184) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 2 | [Line 1185](20260623_213434_output.log#L1185) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 3 | [Line 1186](20260623_213434_output.log#L1186) | `燈光_調暗_ZH` | 把廚房調暗到30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 4 | [Line 1189](20260623_213434_output.log#L1189) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 5 | [Line 1190](20260623_213434_output.log#L1190) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 6 | [Line 1191](20260623_213434_output.log#L1191) | `燈光_顏色_ZH` | 把臥室燈設成藍色 | `{"intent": "set_color", "entity_id": "light.bedroom", "value": "blue"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 7 | [Line 1194](20260623_213434_output.log#L1194) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 8 | [Line 1195](20260623_213434_output.log#L1195) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 9 | [Line 1196](20260623_213434_output.log#L1196) | `溫控_設定_ZH` | 設定溫度到22度 | `{"intent": "set_temperature", "entity_id": "climate.main", "value": "22"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 10 | [Line 1199](20260623_213434_output.log#L1199) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 11 | [Line 1200](20260623_213434_output.log#L1200) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 12 | [Line 1201](20260623_213434_output.log#L1201) | `安防_查詢_ZH` | 前門鎖了嗎？ | `{"intent": "get_state", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 13 | [Line 1204](20260623_213434_output.log#L1204) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 14 | [Line 1205](20260623_213434_output.log#L1205) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 15 | [Line 1206](20260623_213434_output.log#L1206) | `安防_上鎖_ZH` | 把前門鎖上 | `{"intent": "lock", "entity_id": "lock.front_door", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 16 | [Line 1209](20260623_213434_output.log#L1209) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 17 | [Line 1210](20260623_213434_output.log#L1210) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 18 | [Line 1211](20260623_213434_output.log#L1211) | `狀態_查詢_ZH` | 車庫門開著嗎？ | `{"intent": "get_state", "entity_id": "cover.garage", "value": null}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 19 | [Line 1214](20260623_213434_output.log#L1214) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 20 | [Line 1219](20260623_213434_output.log#L1219) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 21 | [Line 1224](20260623_213434_output.log#L1224) | `模糊_無效_ZH` | 打開它 | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 22 | [Line 1248](20260623_213434_output.log#L1248) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 23 | [Line 1249](20260623_213434_output.log#L1249) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 24 | [Line 1250](20260623_213434_output.log#L1250) | `燈光_調暗_EN` | Dim the kitchen light to 30% | `{"intent": "set_brightness", "entity_id": "light.kitchen", "value": "30"}` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |
| 25 | [Line 1338](20260623_213434_output.log#L1338) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 1 次測試) |
| 26 | [Line 1343](20260623_213434_output.log#L1343) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 2 次測試) |
| 27 | [Line 1348](20260623_213434_output.log#L1348) | `模糊_無效_EN` | Turn it on | `unknown(優雅拒絕)` | <font color="red"><b>{</b></font> | JSON 格式錯誤：模型輸出不完整被截斷，僅剩開頭括號 `{` (第 3 次測試) |

---

