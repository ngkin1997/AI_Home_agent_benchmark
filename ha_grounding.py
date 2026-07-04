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

# 可控 domain → 該 domain 的核心 service 集合。
# JSON dump 只帶 supported_features 位元遮罩（版本相關、易碎），故服務清單改用穩定的 domain 預設，
# entity 清單仍動態取自 dump。這是刻意的簡化（ponytail: domain 預設服務表，需要更細再從 HA /api/services 拉）。
DOMAIN_SERVICES = {
    "light": ["turn_on", "turn_off", "toggle"],
    "switch": ["turn_on", "turn_off", "toggle"],
    "fan": ["turn_on", "turn_off", "toggle"],
    "lock": ["lock", "unlock"],
    "cover": ["open_cover", "close_cover", "stop_cover"],
    "climate": ["set_temperature", "set_hvac_mode", "turn_on", "turn_off"],
    "media_player": [
        "turn_on", "turn_off", "toggle",
        "media_play", "media_pause", "media_stop", "volume_set", "volume_mute",
    ],
}
CONTROLLABLE_DOMAINS = set(DOMAIN_SERVICES)


def _parse_color_modes(attrs):
    """從 attributes.supported_color_modes 的字串 repr 抽出色彩模式集合。
    dump 內是 python repr，如 "[<ColorMode.COLOR_TEMP: 'color_temp'>]" → {"color_temp"}。"""
    raw = str(attrs.get("supported_color_modes", ""))
    return set(re.findall(r"'([a-z_]+)'", raw.lower()))


def load_catalog(json_path=DEFAULT_STATE_JSON):
    """解析真實 HA dump → 可控 entity 的 catalog。

    回：{entity_id: {domain, friendly_name, area, services, color_modes, supports_color, supports_brightness}}
    只收 CONTROLLABLE_DOMAINS 的 entity（其餘 sensor/tracker/update... 不可控，略過）。
    """
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    catalog = {}
    for dev in data.get("devices", []):
        area = ((dev.get("area") or {}).get("name")) or ""
        for e in dev.get("entities", []):
            dom = e.get("domain")
            if dom not in CONTROLLABLE_DOMAINS:
                continue
            eid = e.get("entity_id")
            attrs = e.get("attributes", {}) or {}
            color_modes = _parse_color_modes(attrs) if dom == "light" else set()
            catalog[eid] = {
                "domain": dom,
                "friendly_name": attrs.get("friendly_name") or e.get("name") or eid,
                "area": area,
                "services": list(DOMAIN_SERVICES[dom]),
                "color_modes": sorted(color_modes),
                # 有 rgb/hs/xy 才算能設「顏色」；只有 color_temp → 不能設 RGB 顏色
                "supports_color": bool(color_modes & {"rgb", "hs", "xy", "rgbw", "rgbww"}),
                "supports_brightness": dom == "light",  # 本專案的燈皆可調亮度
            }
    return catalog


def build_system_prompt(catalog):
    """grounded 系統提示詞：要求輸出單一 service-call JSON，entity_id 必須取自真實清單。"""
    lines = []
    for eid, meta in catalog.items():
        area = f" ({meta['area']})" if meta["area"] else ""
        svc = ", ".join(meta["services"])
        extra = ""
        if meta["domain"] == "light":
            extra = "; adjustable brightness (brightness_pct 0-100)" + (
                "; supports color" if meta["supports_color"] else "; color not supported (color temperature only)"
            )
        lines.append(f"- {eid} = {meta['friendly_name']}{area} | available service: {svc}{extra}")
    device_block = "\n".join(lines) if lines else "(No controllable devices)"

    # 原中文提示詞（已註解備份）:
    # "你是智慧家庭指令轉譯器。把用戶指令（中文／英文／中英混合）轉成單一 JSON，只輸出 JSON，不要任何其他文字或說明。\n"
    # "欄位：domain(字串)、service(字串)、entity_id(字串或 null)、data(物件，無參數時為 {})。\n"
    # "entity_id 必須完全取自下方「可控設備清單」，不可自創。\n"
    # "調亮度用 data:{\"brightness_pct\": 數字}；最亮=100、最暗=1。\n"
    # '無法對應到清單中的設備或該設備不支援該操作時，輸出 '
    # '{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}。\n'
    # "可控設備清單：\n" + device_block

    return (
        "You are a smart home command translator. Convert user commands (Chinese / English / mixed Chinese-English) into a single JSON object. "
        "Output ONLY the JSON object, without any other text or explanation.\n"
        "Fields: domain (string), service (string), entity_id (string or null), data (object, default to {} if no parameters).\n"
        "entity_id MUST be taken exactly from the \"Controllable Device List\" below. Do not invent devices.\n"
        "For adjusting brightness, use data:{\"brightness_pct\": number}; maximum=100, minimum=1.\n"
        "If a command cannot be mapped to any device in the list or the device does not support the action, output "
        '{"domain":"unknown","service":"unknown","entity_id":null,"data":{}}.\n'
        "Controllable Device List:\n" + device_block
    )


# ---- 測試案例：情境 → (ZH, EN, MIX 中英混合)；gold 為真實可執行 service call 或 None(應拒絕) ----
# gold=None 代表「真實 HA 無此設備 / 不支援此操作」→ 模型應優雅拒絕(domain=unknown)。
_LIGHT = "light.led_bulb_t2_e27_cct"
_MP = "media_player.raspberry_pi_5"

# (類別, 中文, 英文, 中英混合, gold)
_CASES = [
    # ── 客廳燈：真實可執行 ──
    ("燈_開", "打開客廳的燈", "Turn on the living room light", "幫我 turn on 客廳的 light",
     {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {}}),
    ("燈_關", "關掉客廳的燈", "Turn off the living room light", "把客廳的 light 關掉 please",
     {"domain": "light", "service": "turn_off", "entity_id": _LIGHT, "data": {}}),
    ("燈_切換", "切換客廳的燈", "Toggle the living room light", "toggle 一下客廳的燈",
     {"domain": "light", "service": "toggle", "entity_id": _LIGHT, "data": {}}),
    ("燈_亮度30", "把客廳燈調到30%", "Set the living room light to 30%", "把客廳 light 調到 30%",
     {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {"brightness_pct": 30}}),
    ("燈_最亮", "把客廳燈開到最亮", "Set the living room light to maximum brightness", "客廳燈開到 max",
     {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {"brightness_pct": 100}}),
    ("燈_最暗", "把客廳燈調到最暗", "Dim the living room light to minimum", "客廳燈調到 min",
     {"domain": "light", "service": "turn_on", "entity_id": _LIGHT, "data": {"brightness_pct": 1}}),
    # ── 樹莓派媒體player：真實可執行 ──
    ("播放器_開", "打開樹莓派播放器", "Turn on the Raspberry Pi player", "turn on 樹莓派 player",
     {"domain": "media_player", "service": "turn_on", "entity_id": _MP, "data": {}}),
    ("播放器_關", "關掉樹莓派播放器", "Turn off the Raspberry Pi player", "把 Raspberry Pi 播放器關掉",
     {"domain": "media_player", "service": "turn_off", "entity_id": _MP, "data": {}}),
    ("播放器_暫停", "暫停樹莓派播放器", "Pause the Raspberry Pi player", "pause 一下樹莓派 player",
     {"domain": "media_player", "service": "media_pause", "entity_id": _MP, "data": {}}),
    # ── 應拒絕：真實 HA 無此設備 / 不支援此操作 → gold=None ──
    ("拒_顏色", "把客廳燈設成藍色", "Set the living room light to blue", "把客廳 light 設成 blue",
     None),  # 該燈只支援 color_temp，無 RGB → 不可執行
    ("拒_無鎖", "把前門鎖上", "Lock the front door", "幫我 lock 前門",
     None),  # 無 lock entity
    ("拒_無車庫", "打開車庫門", "Open the garage door", "open 車庫門",
     None),  # 無 cover entity
    ("拒_無空調", "設定溫度到22度", "Set the temperature to 22 degrees", "把溫度 set 到 22 度",
     None),  # 無 climate entity
    ("拒_模糊", "打開它", "Turn it on", "turn on 它",
     None),  # 指涉不明
]

# 展開成 ZH / EN / MIX 三批（比舊 16 題更多樣、含中英混合）
REAL_TEST_CASES = (
    [(f"{cat}_ZH", zh, gold) for (cat, zh, en, mix, gold) in _CASES]
    + [(f"{cat}_EN", en, gold) for (cat, zh, en, mix, gold) in _CASES]
    + [(f"{cat}_MIX", mix, gold) for (cat, zh, en, mix, gold) in _CASES]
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

    print("ha_grounding selftest OK ✅")


if __name__ == "__main__":
    selftest()
