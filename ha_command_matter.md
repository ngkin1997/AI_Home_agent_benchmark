# Home Assistant × Matter 裝置控制 — 完整 Command 清單

> 資料來源:`home-assistant/core` 原始碼 `homeassistant/components/matter/` 目錄。
> 該目錄實際包含以下 15 個 entity platform 檔案,這代表 Matter 裝置在 HA 中「理論上能被抽象化」的全部型態:
> `binary_sensor.py`、`button.py`、`climate.py`、`cover.py`、`event.py`、`fan.py`、`light.py`、`lock.py`、`number.py`、`select.py`、`sensor.py`、`switch.py`、`update.py`、`vacuum.py`、`valve.py`
>
> 换句話說:Matter 裝置一旦 commissioning 完成,會依照其支援的 Matter Device Type / Cluster,被對應到下面某一個(或多個)HA domain。你要打的 API 永遠是 `POST /api/services/<domain>/<service>`,而不是「Matter 專屬」的 API。

---

## 0. 通用呼叫方式

```
POST http://<HA_IP>:8123/api/services/<domain>/<service>
Headers:
  Authorization: Bearer <Long-Lived Access Token>
  Content-Type: application/json
Body:
  { "entity_id": "light.living_room", ... 其他參數 }
```

查詢目前所有 entity 與其 domain 前綴:
```bash
curl -X GET -H "Authorization: Bearer TOKEN" http://HA_IP:8123/api/states
```

查詢單一 entity 支援哪些 feature(判斷該裝置實際支援哪些參數):
```bash
curl -X GET -H "Authorization: Bearer TOKEN" http://HA_IP:8123/api/states/light.living_room
```

> 重要:同一個 domain 底下,不同 Matter 裝置支援的參數不同(取決於該裝置回報的 Matter cluster / feature bitmap)。呼叫前建議先用上面的方式確認 `attributes.supported_features`、`supported_color_modes` 等欄位。

---

## 1. `light` — 燈具

| Service | 說明 | 常見參數 |
|---|---|---|
| `light.turn_on` | 開燈 | `brightness` (0-255)、`brightness_pct` (0-100)、`rgb_color`、`xy_color`、`hs_color`、`color_temp_kelvin`、`color_name`、`effect`、`flash`、`transition` |
| `light.turn_off` | 關燈 | `transition`、`flash` |
| `light.toggle` | 切換開/關 | 同 turn_on 的可選參數(僅在轉為 on 時套用) |

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"entity_id":"light.living_room","rgb_color":[255,180,50],"brightness_pct":70,"transition":2}' \
  http://HA_IP:8123/api/services/light/turn_on
```

---

## 2. `switch` — 開關 / 插座

| Service | 說明 |
|---|---|
| `switch.turn_on` | 開啟 |
| `switch.turn_off` | 關閉 |
| `switch.toggle` | 切換 |

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"entity_id":"switch.smart_plug_1"}' \
  http://HA_IP:8123/api/services/switch/turn_on
```

---

## 3. `lock` — 門鎖

| Service | 說明 | 常見參數 |
|---|---|---|
| `lock.lock` | 上鎖 | `code`(PIN,若裝置需要) |
| `lock.unlock` | 解鎖 | `code` |
| `lock.open` | 開門閂 / Unbolting(需裝置支援 Matter 的 OPEN feature) | — |

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"entity_id":"lock.front_door","code":"1234"}' \
  http://HA_IP:8123/api/services/lock/unlock
```

---

## 4. `cover` — 窗簾 / 車庫門 / 百葉窗

| Service | 說明 |
|---|---|
| `cover.open_cover` | 全開 |
| `cover.close_cover` | 全關 |
| `cover.stop_cover` | 停止 |
| `cover.toggle` | 切換 |
| `cover.set_cover_position` | 設定開合位置(`position`: 0-100) |
| `cover.open_cover_tilt` | 葉片開 |
| `cover.close_cover_tilt` | 葉片關 |
| `cover.stop_cover_tilt` | 葉片停止 |
| `cover.toggle_cover_tilt` | 葉片切換 |
| `cover.set_cover_tilt_position` | 設定葉片角度(`tilt_position`: 0-100) |

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"entity_id":"cover.living_room_curtain","position":50}' \
  http://HA_IP:8123/api/services/cover/set_cover_position
```

---

## 5. `climate` — 溫控器 / 空調 / 地暖

| Service | 說明 | 常見參數 |
|---|---|---|
| `climate.set_temperature` | 設定目標溫度 | `temperature` 或 `target_temp_high` / `target_temp_low`(雙設定點) |
| `climate.set_hvac_mode` | 設定運轉模式 | `hvac_mode`: off / heat / cool / heat_cool / auto |
| `climate.set_fan_mode` | 設定風速模式 | `fan_mode` |
| `climate.set_humidity` | 設定目標濕度 | `humidity` |
| `climate.set_preset_mode` | 設定情境模式 | `preset_mode`: eco / boost / away… |
| `climate.set_swing_mode` | 設定擺風模式 | `swing_mode` |
| `climate.turn_on` / `climate.turn_off` | 開/關 | — |

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"entity_id":"climate.thermostat","temperature":24}' \
  http://HA_IP:8123/api/services/climate/set_temperature
```

---

## 6. `fan` — 風扇 / 循環扇

| Service | 說明 | 常見參數 |
|---|---|---|
| `fan.turn_on` | 開啟 | `percentage`、`preset_mode` |
| `fan.turn_off` | 關閉 | — |
| `fan.toggle` | 切換 | — |
| `fan.set_percentage` | 設定風速百分比 | `percentage` (0-100) |
| `fan.set_preset_mode` | 設定預設模式 | `preset_mode`: auto / sleep / smart… |
| `fan.oscillate` | 擺頭開關 | `oscillating` (true/false) |
| `fan.set_direction` | 正/反轉 | `direction`: forward / reverse |
| `fan.increase_speed` | 提升風速 | `percentage_step` |
| `fan.decrease_speed` | 降低風速 | `percentage_step` |

---

## 7. `valve` — 水閥 / 氣閥(Matter 1.3 新增裝置型態)

| Service | 說明 |
|---|---|
| `valve.open_valve` | 開啟 |
| `valve.close_valve` | 關閉 |
| `valve.stop_valve` | 停止 |
| `valve.toggle` | 切換 |
| `valve.set_valve_position` | 設定開度(`position`: 0-100) |

---

## 8. `vacuum` — 掃地 / 拖地機器人(Matter Robot Vacuum 裝置型態)

| Service | 說明 |
|---|---|
| `vacuum.start` | 開始清掃 |
| `vacuum.pause` | 暫停 |
| `vacuum.stop` | 停止 |
| `vacuum.return_to_base` | 回充 |
| `vacuum.locate` | 定位提示音 |
| `vacuum.set_fan_speed` | 設定吸力(`fan_speed`) |

> 註:Matter 對機器人吸塵器的支援仍屬較新的裝置型態(部分控制器如 Apple Home 對 Bridge 模式下的掃地機支援有限,需 Server Mode)。

---

## 9. `number` — 數值型參數控制

| Service | 說明 |
|---|---|
| `number.set_value` | 設定任意數值型參數(`value`) |

常見對應:LED 指示燈亮度偏移、警報持續時間、延遲秒數、溫度校正偏移值等,依裝置實際暴露的 Matter cluster attribute 而定(例如 Inovelli 廠商自訂 cluster 的 LED bar 設定)。

---

## 10. `select` — 下拉選單型控制

| Service | 說明 |
|---|---|
| `select.select_option` | 選擇指定選項(`option`) |
| `select.select_next` | 切換到下一個選項 |
| `select.select_previous` | 切換到上一個選項 |
| `select.select_first` | 切換到第一個選項 |
| `select.select_last` | 切換到最後一個選項 |

常見對應:感測器靈敏度、安裝方向、抽風機模式、清潔模式等。

---

## 11. `button` — 無狀態觸發按鈕

| Service | 說明 |
|---|---|
| `button.press` | 觸發一次性動作 |

常見對應:Identify(裝置閃爍辨識)、Test Alarm、Factory Reset 觸發、Filter Reset 等一次性指令。

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"entity_id":"button.smoke_detector_test"}' \
  http://HA_IP:8123/api/services/button/press
```

---

## 12. `update` — 韌體 OTA 更新

| Service | 說明 |
|---|---|
| `update.install` | 安裝可用的新韌體版本 |
| `update.skip` | 略過此版本 |
| `update.clear_skipped` | 清除略過紀錄 |

---

## 13. `binary_sensor` — 二元狀態感測器(唯讀,無 service)

無法下 command,只能讀取狀態:
```bash
curl -X GET -H "Authorization: Bearer TOKEN" http://HA_IP:8123/api/states/binary_sensor.front_door_contact
```
常見對應:門窗開關、動作偵測、漏水偵測、煙霧偵測、佔用偵測(occupancy)等。

---

## 14. `sensor` — 量測型感測器(唯讀,無 service)

同樣無 service,只能讀取數值狀態。
常見對應:溫度、濕度、照度、電量(battery)、功率/電量統計、空氣品質等。

---

## 15. `event` — 事件型實體(唯讀,無 service)

沒有「狀態」概念,只會產生事件,無法主動下 command,只能訂閱狀態變化或讀取 `attributes.event_type` / `attributes.event_types`。
常見對應:Generic Switch(情境開關)的單擊 / 雙擊 / 長按事件。

```bash
# 讀取最近一次事件屬性(無法主動觸發)
curl -X GET -H "Authorization: Bearer TOKEN" http://HA_IP:8123/api/states/event.scene_switch_button_1
```

---

## 附錄 A:跨裝置通用 Command(非 Matter 專屬,但常用於整合多種 domain)

| Service | 說明 |
|---|---|
| `homeassistant.turn_on` | 對任何支援開/關的 entity、area、device 通用開啟 |
| `homeassistant.turn_off` | 通用關閉 |
| `homeassistant.toggle` | 通用切換 |
| `homeassistant.update_entity` | 強制立即刷新指定 entity 狀態 |

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
  -d '{"area_id":"living_room"}' \
  http://HA_IP:8123/api/services/homeassistant/turn_off
```

---

## 附錄 B:Matter Integration 本身的功能(非裝置控制,配對相關)

這些對應到 Settings → Devices & Services → Matter 選單裡的操作,與日常「開燈關燈」控制無關:
- 開啟 Commissioning Window(產生配對碼,讓其他 Matter controller 如 Apple Home / Google Home 加入該裝置)
- 移除節點(Remove node)/ 重新配對(Re-commission)
- 匯出診斷資訊(Diagnostics,含裝置屬性、cluster 資料、網路資訊)

---

## 附錄 C:實作建議(給 Agent / Hermas pipeline 使用)

1. 先呼叫 `GET /api/states` 取得所有 entity_id,依 `.` 前的 domain 字串分類(light / switch / lock / cover / climate / fan / valve / vacuum / number / select / button / update / binary_sensor / sensor / event)。
2. 對每個 entity 呼叫 `GET /api/states/<entity_id>`,檢查 `attributes.supported_features`、`supported_color_modes` 等欄位,判斷該裝置實際支援哪些參數,避免呼叫裝置不支援的 service 而失敗。
3. 依 domain 對應到上面清單中的合法 service,组成呼叫請求;`binary_sensor` / `sensor` / `event` 三種 domain 只能讀取,禁止嘗試呼叫任何 service。
4. 建議將此對照表(domain → 合法 service 清單 → 常見參數)直接轉成一份 JSON 給 LLM 當作 tool-calling 的 function schema,比逐一硬編碼判斷式更穩定、更好維護。