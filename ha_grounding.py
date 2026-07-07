#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ha_grounding — 用「真實 HA 設備」給 LLM 做 grounding，並把輸出轉成 HA 可執行的 service call。
===============================================================================================
本模組是 dify_test.py benchmark 的「真實 HA 領域邏輯」集中處，取代 ollama_ssh_test.py 裡
虛構設備的 SYSTEM_PROMPT / TEST_CASES / score_response（那套仍供 ollama_ssh_test.py 獨立跑）。

低參數量模型分工（不全丟給 LLM）：
  - python 讀真實 HA dump → 篩出可控 entity → 組精簡 catalog 注入 prompt（縮小選擇空間、降幻覺）
  - LLM 只做「NL → {domain, service, entity_id, data}」這一件模糊工作
  - python 驗證（entity 是否真存在、service 是否被該 domain 支援、data 是否被該 entity 能力支援）
    並轉成 dry-run 可執行 payload（POST /api/services/<domain>/<service>）

設計原則：HA dump / config 只是「參考」。catalog 動態從 dump 解析、不寫死 entity 常數；
換一份 dump 或 HA 改設備，grounding 與 executable 判定就跟著變（entity 不在 catalog 即不可執行）。
"""

import os
import re
import json

# HA REST base（dry-run：只組 URL/body，不真的送）
HA_BASE_URL = "http://homeassistant.local:8123"

# 預設 dump 路徑（相對 dify_test.py 的執行目錄）
DEFAULT_STATE_JSON = os.path.join(
    "ha_data", "ha_real_data", "home_assistant_state_by_template_v2.json"
)

# 合成 20-device dump：真實 HA 目前只有 1 light + 1 media_player 可控，不夠測「多 domain 最差情況」，
# 故另建一份假資料橫跨 ~15 個 domain（不改真實 dump）。用法：load_catalog(DEFAULT_SYNTHETIC_JSON)。
DEFAULT_SYNTHETIC_JSON = os.path.join(
    "ha_data", "ha_synthetic", "ha_synthetic_20devices.json"
)

# System prompt 模板 + user prompt 測試案例，外部化成 JSON，方便 User 自行編輯 wording / 加減案例。
DEFAULT_PROMPTS_JSON = os.path.join(os.path.dirname(__file__), "ha_grounding_prompts.json")
with open(DEFAULT_PROMPTS_JSON, encoding="utf-8") as _f:
    _PROMPTS = json.load(_f)
SYSTEM_PROMPT_TEMPLATE = _PROMPTS["system_prompt_template"]

# 可控 domain → 該 domain 的核心 service 集合。
# JSON dump 只帶 supported_features 位元遮罩（版本相關、易碎），故服務清單改用穩定的 domain 預設，
# entity 清單仍動態取自 dump。這是刻意的簡化（ponytail: domain 預設服務表，需要更細再從 HA /api/services 拉）。
DOMAIN_SERVICES = {
    "light": ["turn_on", "turn_off", "toggle"],
    "switch": ["turn_on", "turn_off", "toggle"],
    "fan": ["turn_on", "turn_off", "toggle", "set_percentage", "set_preset_mode", "oscillate",
            "set_direction", "increase_speed", "decrease_speed"],
    "lock": ["lock", "unlock", "open"],
    "cover": ["open_cover", "close_cover", "stop_cover", "toggle", "set_cover_position",
              "open_cover_tilt", "close_cover_tilt", "stop_cover_tilt", "toggle_cover_tilt",
              "set_cover_tilt_position"],
    "climate": ["set_temperature", "set_hvac_mode", "set_fan_mode", "set_humidity",
                "set_preset_mode", "set_swing_mode", "turn_on", "turn_off"],
    "media_player": [
        "turn_on", "turn_off", "toggle",
        "media_play", "media_pause", "media_stop", "volume_set", "volume_mute", "select_source",
    ],
}
CONTROLLABLE_DOMAINS = set(DOMAIN_SERVICES)

# 20-device 合成 fixture 用的新增 domain。不併進 DOMAIN_SERVICES/CONTROLLABLE_DOMAINS 全域表——
# 真實 dump 裡 number/select/button/update 這些 domain 本身就有一堆非指令用的雜項 entity（開機級別、
# 感應器保持時間、識別按鈕...），併進去會污染真實 catalog（真實可控 entity 數會從 2 暴增到十幾個）。
# 只在載入合成 fixture 時傳 domain_services=SYNTHETIC_DOMAIN_SERVICES 才會生效。
# 服務清單對照 ha_command_matter.md（HA/Matter 官方 15 個 entity platform 的完整 service 清單）。
SYNTHETIC_EXTRA_DOMAIN_SERVICES = {
    "vacuum": ["start", "pause", "stop", "return_to_base", "set_fan_speed", "locate"],
    "humidifier": ["turn_on", "turn_off", "set_humidity"],
    "alarm_control_panel": ["alarm_arm_home", "alarm_arm_away", "alarm_disarm"],
    "water_heater": ["set_temperature", "set_operation_mode"],
    "valve": ["open_valve", "close_valve", "stop_valve", "toggle", "set_valve_position"],
    "siren": ["turn_on", "turn_off"],
    "scene": ["turn_on"],
    "script": ["turn_on", "turn_off"],
    "select": ["select_option", "select_next", "select_previous", "select_first", "select_last"],
    "number": ["set_value"],
    "button": ["press"],
    "update": ["install", "skip", "clear_skipped"],
}
SYNTHETIC_DOMAIN_SERVICES = {**DOMAIN_SERVICES, **SYNTHETIC_EXTRA_DOMAIN_SERVICES}

# 每個 domain 對 Local LLM 最容易出錯的格式提示（單位、合法值、verb 陷阱），跟 light 的動態
# brightness/color 提示分開放 —— light 那份要看 catalog 才知道 supports_color，這份是靜態文字。
DOMAIN_HINTS = {
    "media_player": "volume_set expects data:{\"volume_level\": 0-1 float} (e.g. 0.2 = 20%), NOT 0-100; "
                    "select_source expects data:{\"source\": \"<exact string from source list>\"}",
    "cover": "set_cover_position expects data:{\"position\": 0-100}; "
             "set_cover_tilt_position expects data:{\"tilt_position\": 0-100}; "
             "open_cover_tilt/close_cover_tilt/stop_cover_tilt/toggle_cover_tilt take no data",
    "fan": "set_percentage expects data:{\"percentage\": 0-100}; "
           "set_preset_mode expects data:{\"preset_mode\": \"<device-specific text label>\"}; "
           "set_direction expects data:{\"direction\": \"forward\"|\"reverse\"}; "
           "increase_speed/decrease_speed take optional data:{\"percentage_step\": number}",
    "climate": "set_temperature expects data:{\"temperature\": number} in the unit configured in Home Assistant "
               "(usually Celsius unless stated otherwise); set_hvac_mode expects "
               "data:{\"hvac_mode\": one of off/heat/cool/heat_cool/auto/dry/fan_only}; "
               "set_fan_mode expects data:{\"fan_mode\": \"<device-specific text label>\"}; "
               "set_humidity expects data:{\"humidity\": 0-100}; "
               "set_preset_mode expects data:{\"preset_mode\": \"<device-specific text label>\"}; "
               "set_swing_mode expects data:{\"swing_mode\": \"<device-specific text label>\"}",
    "lock": "use service lock/unlock (locking a lock is service=lock, NOT turn_on); no data needed unless a code is set; "
            "open (unbolting) also takes no data",
    "vacuum": "set_fan_speed expects data:{\"fan_speed\": \"<device-specific value>\"}; do not invent a value that isn't listed; "
              "locate takes no data",
    "humidifier": "set_humidity expects data:{\"humidity\": 0-100}",
    "alarm_control_panel": "arming/disarming may require data:{\"code\": \"...\"} if the panel has a code configured",
    "water_heater": "set_temperature expects data:{\"temperature\": number}; set_operation_mode expects "
                    "data:{\"operation_mode\": one of eco/electric/gas/heat_pump/high_demand/off/performance}",
    "valve": "set_valve_position expects data:{\"position\": 0-100}; stop_valve/toggle take no data",
    "siren": "optional data:{\"duration\": seconds, \"volume_level\": 0-1}",
    "button": "press takes no data (one-shot action, e.g. identify/test)",
    "update": "install/skip/clear_skipped take no data",
}


def _domain_extra(meta):
    """組 device_block 每行後面的格式提示。light 用 catalog 動態算好的 brightness/color；
    select/number 讀 entity 自帶的 options/min/max/step；其餘 domain 走靜態 DOMAIN_HINTS 表。"""
    dom = meta["domain"]
    attrs = meta.get("attributes") or {}
    if dom == "light":
        return "; adjustable brightness (brightness_pct 0-100)" + (
            "; supports color" if meta["supports_color"] else "; color not supported (color temperature only)"
        )
    if dom == "select" and attrs.get("options"):
        return ('; select_option expects data:{"option": "<exact string>"}; must be exactly one of: '
                + ", ".join(attrs["options"])
                + "; select_next/select_previous/select_first/select_last take no data")
    if dom == "number" and attrs.get("min") is not None and attrs.get("max") is not None:
        step = attrs.get("step")
        return (f'; set_value expects data:{{"value": number}}; valid range {attrs["min"]}-{attrs["max"]}'
                + (f", step {step}" if step is not None else ""))
    hint = DOMAIN_HINTS.get(dom)
    return f"; {hint}" if hint else ""


def _parse_color_modes(attrs):
    """從 attributes.supported_color_modes 的字串 repr 抽出色彩模式集合。
    dump 內是 python repr，如 "[<ColorMode.COLOR_TEMP: 'color_temp'>]" → {"color_temp"}。"""
    raw = str(attrs.get("supported_color_modes", ""))
    return set(re.findall(r"'([a-z_]+)'", raw.lower()))


def load_catalog(json_path=DEFAULT_STATE_JSON, domain_services=None):
    """解析 HA dump → 可控 entity 的 catalog。

    domain_services: 覆寫可控 domain→service 表；預設 None 用全域 DOMAIN_SERVICES（真實 dump 的
    7 個核心 domain）。載入合成 20-device fixture 時傳 SYNTHETIC_DOMAIN_SERVICES。
    回：{entity_id: {domain, friendly_name, area, services, color_modes, supports_color, supports_brightness}}
    只收 domain_services 涵蓋的 entity（其餘 sensor/tracker/update... 不可控，略過）。
    """
    domain_services = domain_services if domain_services is not None else DOMAIN_SERVICES
    controllable = set(domain_services)
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    catalog = {}
    for dev in data.get("devices", []):
        area = ((dev.get("area") or {}).get("name")) or ""
        for e in dev.get("entities", []):
            dom = e.get("domain")
            if dom not in controllable:
                continue
            eid = e.get("entity_id")
            attrs = e.get("attributes", {}) or {}
            color_modes = _parse_color_modes(attrs) if dom == "light" else set()
            catalog[eid] = {
                "domain": dom,
                "friendly_name": attrs.get("friendly_name") or e.get("name") or eid,
                "area": area,
                "services": list(domain_services[dom]),
                "color_modes": sorted(color_modes),
                # 有 rgb/hs/xy 才算能設「顏色」；只有 color_temp → 不能設 RGB 顏色
                "supports_color": bool(color_modes & {"rgb", "hs", "xy", "rgbw", "rgbww"}),
                "supports_brightness": dom == "light",  # 本專案的燈皆可調亮度
                "attributes": attrs,  # passthrough：給 _domain_extra() 讀 select.options / number.min/max 等
            }
    return catalog


def build_system_prompt(catalog):
    """grounded 系統提示詞：要求輸出單一 service-call JSON，entity_id 必須取自真實清單。"""
    lines = []
    for eid, meta in catalog.items():
        area = f" ({meta['area']})" if meta["area"] else ""
        svc = ", ".join(meta["services"])
        extra = _domain_extra(meta)
        lines.append(f"- {eid} = {meta['friendly_name']}{area} | available service: {svc}{extra}")
    device_block = "\n".join(lines) if lines else "(No controllable devices)"

    # 模板文字本身含字面 {}（如 unknown 那句 JSON 範例），故用純 replace 而非 str.format 避開衝突。
    # 模板來源見 ha_grounding_prompts.json（system_prompt_template，目前為中文；英文版備份於 system_prompt_template_en_alt）。
    return SYSTEM_PROMPT_TEMPLATE.replace("{{DEVICE_LIST}}", device_block)


# selftest() 用的真實 entity 常數（案例內容本身已外部化，見下）。
_LIGHT = "light.led_bulb_t2_e27_cct"
_MP = "media_player.raspberry_pi_5"

# ---- 測試案例：情境 → (ZH, EN, MIX 中英混合)；gold 為真實可執行 service call 或 None(應拒絕) ----
# gold=None 代表「真實 HA 無此設備 / 不支援此操作」→ 模型應優雅拒絕(domain=unknown)。
# 案例內容外部化至 ha_grounding_prompts.json 的 test_cases（方便 User 直接編輯/加減，不用碰程式碼）。

# (類別, 中文, 英文, 中英混合, gold)
_CASES = [
    (c["category"], c["zh"], c["en"], c["mix"], c["gold"])
    for c in _PROMPTS["test_cases"]
]

# 展開成 ZH / EN / MIX 三批（比舊 16 題更多樣、含中英混合）
REAL_TEST_CASES = (
    [(f"{cat}_ZH", zh, gold) for (cat, zh, en, mix, gold) in _CASES]
    + [(f"{cat}_EN", en, gold) for (cat, zh, en, mix, gold) in _CASES]
    + [(f"{cat}_MIX", mix, gold) for (cat, zh, en, mix, gold) in _CASES]
)

# ---- 20-device 合成 fixture 專用案例：只能配 SYNTHETIC catalog 用（load_catalog(DEFAULT_SYNTHETIC_JSON,
# domain_services=SYNTHETIC_DOMAIN_SERVICES)）——entity_id 在真實 catalog 不存在，混用會全部判不可執行。----
_SYNTHETIC_CASES = [
    (c["category"], c["zh"], c["en"], c["mix"], c["gold"])
    for c in _PROMPTS["synthetic_test_cases"]
]
SYNTHETIC_TEST_CASES = (
    [(f"{cat}_ZH", zh, gold) for (cat, zh, en, mix, gold) in _SYNTHETIC_CASES]
    + [(f"{cat}_EN", en, gold) for (cat, zh, en, mix, gold) in _SYNTHETIC_CASES]
    + [(f"{cat}_MIX", mix, gold) for (cat, zh, en, mix, gold) in _SYNTHETIC_CASES]
)


def _norm_scalar(v):
    """正規化單一值：百分比/度數去符號、數字轉可比字串、小寫。"""
    if v is None:
        return None
    if isinstance(v, bool):
        return str(v).lower()
    if isinstance(v, (int, float)):
        f = float(v)
        return str(int(f)) if f.is_integer() else str(f)
    s = str(v).strip().lower()
    for token in ("%", "度", "°", "degrees", "degree"):
        s = s.replace(token, "")
    s = s.strip()
    return s if s else None


def _norm_data(data):
    """把 data dict 正規化成可比較的 {key: norm_scalar} —— 空/None 視為 {}。"""
    if not isinstance(data, dict):
        return {}
    return {str(k).strip().lower(): _norm_scalar(v) for k, v in data.items()}


def is_executable(parsed, catalog):
    """這條 service call 是否真的能被目前的 HA 執行：
    entity_id 存在於 catalog、service 屬於該 entity 的可用服務、且 data 未要求該 entity 不支援的能力。"""
    if not isinstance(parsed, dict):
        return False
    eid = parsed.get("entity_id")
    service = str(parsed.get("service", "")).strip().lower()
    if eid not in catalog:
        return False
    meta = catalog[eid]
    if service not in meta["services"]:
        return False
    data = _norm_data(parsed.get("data"))
    # 要求顏色但該燈不支援 → 不可執行
    if any(k in data for k in ("rgb_color", "color_name", "hs_color", "xy_color")):
        if not meta.get("supports_color"):
            return False
    # 要求亮度但不支援 → 不可執行
    if "brightness_pct" in data or "brightness" in data:
        if not meta.get("supports_brightness"):
            return False
    return True


def score_service_call(llm_response, gold, catalog):
    """全新計分（完全取代舊 intent/entity_id/value 比對）。以「真實 HA 可執行 command」為準。

    回 {valid_json, executable, correct, parsed}：
      valid_json : 能 json.loads 成 dict
      executable : is_executable(parsed, catalog) —— 這條真的能被 HA 執行
      correct    : gold=None → 模型須拒絕(domain=="unknown")；
                   否則須 executable 且 domain/service/entity_id/data 與 gold 正規化後全等
    """
    try:
        parsed = json.loads(llm_response)
    except (json.JSONDecodeError, TypeError):
        return {"valid_json": False, "executable": False, "correct": False, "parsed": None}
    if not isinstance(parsed, dict):
        return {"valid_json": False, "executable": False, "correct": False, "parsed": None}

    executable = is_executable(parsed, catalog)

    if gold is None:
        correct = str(parsed.get("domain", "")).strip().lower() == "unknown"
        return {"valid_json": True, "executable": executable, "correct": correct, "parsed": parsed}

    match = (
        str(parsed.get("domain", "")).strip().lower() == str(gold["domain"]).strip().lower()
        and str(parsed.get("service", "")).strip().lower() == str(gold["service"]).strip().lower()
        and str(parsed.get("entity_id", "")).strip().lower() == str(gold["entity_id"]).strip().lower()
        and _norm_data(parsed.get("data")) == _norm_data(gold.get("data"))
    )
    return {"valid_json": True, "executable": executable,
            "correct": bool(executable and match), "parsed": parsed}


def to_ha_payload(parsed, catalog=None):
    """把合法 parsed 轉 dry-run 可執行描述（只組、不送）。不可執行回 None。
      {"method":"POST","url":".../api/services/<domain>/<service>","body":{"entity_id":..., **data}}
    """
    if catalog is not None and not is_executable(parsed, catalog):
        return None
    if not isinstance(parsed, dict):
        return None
    domain = str(parsed.get("domain", "")).strip().lower()
    service = str(parsed.get("service", "")).strip().lower()
    eid = parsed.get("entity_id")
    if domain in ("", "unknown") or service in ("", "unknown") or not eid:
        return None
    body = {"entity_id": eid}
    data = parsed.get("data")
    if isinstance(data, dict):
        body.update(data)
    return {
        "method": "POST",
        "url": f"{HA_BASE_URL}/api/services/{domain}/{service}",
        "body": body,
    }


def selftest():
    """無框架純 assert 自我檢查：catalog / scorer 三態 / payload。"""
    cat = load_catalog()
    assert _LIGHT in cat, "真實燈未載入"
    assert "turn_on" in cat[_LIGHT]["services"], cat[_LIGHT]
    assert cat[_LIGHT]["supports_color"] is False, "此燈只 color_temp，不該 supports_color"
    assert _MP in cat, "真實媒體player未載入"

    # 正例：correct + executable
    good = json.dumps({"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {}})
    gold = {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {}}
    s = score_service_call(good, gold, cat)
    assert s["valid_json"] and s["executable"] and s["correct"], s

    # 亮度正例：data 正規化（30 vs "30%"）
    b = json.dumps({"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {"brightness_pct": "30%"}})
    bgold = {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {"brightness_pct": 30}}
    assert score_service_call(b, bgold, cat)["correct"], "亮度正規化比對失敗"

    # 拒絕例（gold=None）：模型回 unknown 才算對
    rej = json.dumps({"domain": "unknown", "service": "unknown", "entity_id": None, "data": {}})
    assert score_service_call(rej, None, cat)["correct"], "拒絕例應判對"
    # 拒絕例但模型硬給不存在的鎖 → 不 executable、不 correct
    bad = json.dumps({"domain": "lock", "service": "lock", "entity_id": "lock.front_door", "data": {}})
    sb = score_service_call(bad, None, cat)
    assert sb["executable"] is False and sb["correct"] is False, sb

    # 幻覺 entity（不在 catalog）→ executable False
    hall = json.dumps({"domain": "light", "service": "turn_on", "entity_id": "light.ghost", "data": {}})
    assert score_service_call(hall, gold, cat)["executable"] is False, "幻覺 entity 應不可執行"

    # 顏色要求 → 該燈不支援 → 不可執行
    color = {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {"color_name": "blue"}}
    assert is_executable(color, cat) is False, "此燈不支援顏色，應不可執行"

    # payload：正例組出 /api/services/light/turn_on 帶 entity_id；拒絕例回 None
    p = to_ha_payload(json.loads(good), cat)
    assert p and p["url"].endswith("/api/services/light/turn_on") and p["body"]["entity_id"] == _LIGHT, p
    assert to_ha_payload(json.loads(rej), cat) is None, "unknown 不該有 payload"

    # prompt 有列出真實 entity
    sp = build_system_prompt(cat)
    assert _LIGHT in sp and "domain" in sp, "系統提示詞缺真實 entity 或 schema"

    # 合成 20-device fixture（實際 22 個 entity）：domain 數量對、新 domain 的格式提示有進到 prompt 裡
    syn_cat = load_catalog(DEFAULT_SYNTHETIC_JSON, domain_services=SYNTHETIC_DOMAIN_SERVICES)
    assert len(syn_cat) == 22, f"合成 fixture 應有 22 個可控 entity，實際 {len(syn_cat)}"
    syn_domains = {meta["domain"] for meta in syn_cat.values()}
    for dom in ("vacuum", "humidifier", "alarm_control_panel", "water_heater",
                "valve", "siren", "scene", "script", "select", "number", "button", "update"):
        assert dom in syn_domains, f"合成 fixture 缺 domain: {dom}"
    syn_sp = build_system_prompt(syn_cat)
    assert "0-1 float" in syn_sp, "media_player 音量單位提示未出現在合成 prompt 裡"
    assert "lock/unlock" in syn_sp, "lock verb 提示未出現在合成 prompt 裡"
    assert "深色模式" in syn_sp, "select.options 提示未出現在合成 prompt 裡"
    assert "400-2000" in syn_sp, "number 範圍提示未出現在合成 prompt 裡"
    assert "one-shot action" in syn_sp, "button 提示未出現在合成 prompt 裡"
    assert "install/skip/clear_skipped" in syn_sp, "update 提示未出現在合成 prompt 裡"

    # 22 個裝置的 test case + gold answer：每個非 None 的 gold 都必須是「真的能被合成 catalog 執行」的
    # command（entity 存在、service 屬於該 domain）——這是寫錯 entity_id/service/data 欄位名最容易抓到的地方。
    assert len(_SYNTHETIC_CASES) == 34, f"合成 test case 應有 34 類，實際 {len(_SYNTHETIC_CASES)}"
    covered_entities = set()
    for cat, zh, en, mix, gold in _SYNTHETIC_CASES:
        if gold is None:
            continue
        assert is_executable(gold, syn_cat), f"{cat} 的 gold 對合成 catalog 不可執行: {gold}"
        covered_entities.add(gold["entity_id"])
    # 歧義案例（gold=None）額外覆蓋 light_1/light_2，所以全部案例應覆蓋滿 22 個 entity。
    covered_entities |= {"light.living_room_light_1", "light.living_room_light_2"}
    assert covered_entities == set(syn_cat), (
        f"合成 test case 沒覆蓋到全部 22 個 entity，缺: {set(syn_cat) - covered_entities}"
    )

    print("ha_grounding selftest OK ✅")


def print_full_prompts(json_path=DEFAULT_STATE_JSON, label="真實 HA", domain_services=None):
    """把完整 system prompt 印到 console —— 執行本檔或 benchmark 主程式時，方便直接看到送進 LLM 的內容。"""
    cat = load_catalog(json_path, domain_services=domain_services)
    sp = build_system_prompt(cat)
    print("=" * 60 + f"\n【{label}】System Prompt（{len(cat)} 個可控 entity，{len(sp)} 字元）\n" + "=" * 60)
    print(sp)


if __name__ == "__main__":
    selftest()
    print_full_prompts(DEFAULT_STATE_JSON, "真實 HA（2 device）")
    print_full_prompts(DEFAULT_SYNTHETIC_JSON, "合成 fixture（22 device）", domain_services=SYNTHETIC_DOMAIN_SERVICES)
