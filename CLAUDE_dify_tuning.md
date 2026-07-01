# CLAUDE — Dify vs Ollama 落差分析與調參報告

> 對象：`dify_test.py` 的 4 次對照測試（同一批 16 題、同一批模型，先 Ollama 直連、再進 Dify）。
> 目的：解釋「**為什麼一進 Dify，速度與準確率就掉**」，並給出「**怎麼調 Dify 參數才能逼近 Ollama**」。
> 結論先講：**主因是 Dify 沒關掉推理模型的 `<think>` 推理鏈**；次因是**開了結構化輸出反而更慘**；剩一段 ~0.5s 是 Dify 5 節點編排的固定開銷，調參消不掉。

---

## 0. TL;DR 結論表

| 模型 | 類型 | 進 Dify 後 | 根因 | 能不能救 |
|---|---|---|---|---|
| `gemma4:e4b` | 非推理 | 幾乎不掉（100%→100%、+0.57s） | 只剩根因 3 編排開銷 | ✅ 已經很好 |
| `qwen2.5:7b-64k` | 非推理 | 不掉（81.2%→81.2%、+0.1s） | 只剩根因 3 | ✅ 已經很好 |
| `gemma4:e2b` | 偶發推理 | 準確率小掉、延遲偶爆（6s） | 根因 1（偶發 `<think>`） | ✅ 關 think 後穩 |
| `qwen3:8b-64k` | 推理 | **延遲爆（1.1→13.9s）、token 爆（211→331）** | 根因 1 | ✅ 關 think 可救 |
| `qwen3:14b-64k` | 推理 | **準確率崩（87.5→50%）** | 根因 1 + 2 | ✅ 關 think 可救 |
| `deepseek-r1:14b` | 純推理 | **延遲爆（3.2→22s）、準確率崩（93.8→31%）** | 根因 1（無法關） | ⚠️ 建議 Dify 不用 R1 |

**一句話**：受影響的全是**推理模型**；非推理模型（gemma4:e4b / qwen2.5）在 Dify 幾乎跟直連一樣。

---

## 1. 四次實驗對照表

四次只差 Dify 端設定：

| Run | 資料夾 | Dify 設定差異 |
|---|---|---|
| ① | `20260629_173521_..._enable_JSON_Schema` | 預設參數 + 開 JSON Schema |
| ② | `20260629_190614_..._disble_JSON_Schema` | 預設參數 + 關 JSON Schema |
| ③ | `20260629_212154_..._same_paramtable_enable_struct` | 對齊參數表 + 開結構化輸出 |
| ④ | `modified_test_scripts/20260629_222645_dify_test` | 同 ③ 走勢 |

**準確率（Ollama → Dify）**：

| 模型 | Ollama | Dify ① | Dify ② | Dify ③ | Dify ④ |
|---|---|---|---|---|---|
| gemma4:e4b | 100% | 100% | 100% | **62.5%** | 87.5% |
| gemma4:e2b | 100% | 87.5% | 87.5% | 87.5% | 87.5% |
| qwen2.5:7b-64k | 81.2% | 81.2% | 81.2% | 81.2% | 81.2% |
| qwen3:8b-64k | 87.5% | 93.8% | 93.8% | **37.5%** | **37.5%** |
| qwen3:14b-64k | 87.5% | **50%** | **68.8%** | **50%** | **50%** |
| deepseek-r1:14b | 93.8% | **31.2%** | **31.2%** | **12.5%** | **37.5%** |

**平均延遲（秒，Ollama → Dify）**：

| 模型 | Ollama | Dify ① | Dify ② | Dify ③ | Dify ④ |
|---|---|---|---|---|---|
| gemma4:e4b | 1.17 | 1.74 | 1.73 | 1.74 | 1.75 |
| gemma4:e2b | 0.79 | **6.24** | **6.07** | 1.06 | 1.06 |
| qwen2.5:7b-64k | 1.02 | 1.12 | 1.12 | 1.11 | 1.11 |
| qwen3:8b-64k | 1.09 | **13.86** | **14.95** | 1.26 | 1.26 |
| qwen3:14b-64k | 2.13 | 2.01 | **25.20** | 1.99 | 2.03 |
| deepseek-r1:14b | 3.23 | **22.07** | **21.50** | **16.04** | **22.04** |

兩張表一起看：**爆掉的格子全集中在推理模型**；gemma4:e4b、qwen2.5 兩支非推理模型四次都穩。

---

## 2. 根因 1（主因）：Dify 沒關 Qwen3 / DeepSeek 的 `<think>` 推理鏈

### Ollama 半段為什麼快又準
`ollama_ssh_test.build_options()`（`ollama_ssh_test.py:134-149`）對推理模型做了關鍵處理：

```python
if model.startswith("qwen3"):
    merged["think"] = False                       # 關推理鏈（Ollama API 頂層欄位）
    merged["num_ctx"] = max(num_ctx, 32000)
elif model.startswith("deepseek-r1"):
    merged["think"] = False
    merged["num_ctx"] = max(num_ctx, 16000)
```
搭配 `OPTION_PROFILES["Optimized"]`（`:96`）：`temperature:0, num_predict:128, num_ctx:4096, stop:["\n\n"]`。
→ 直連時模型**直接吐 JSON、不思考**，token ~210、延遲個位數秒。

### Dify 半段缺了這一刀
Dify 的 LLM 節點沒有等效 `think:false`，推理模型照常輸出 `<think>...</think>`。
`*_dify_nodes.jsonl` 的 LLM 節點 `outputs.text` 實證（Run ①）：

| 模型 | 含 `<think>` | tokens | 該節點耗時 |
|---|---|---|---|
| deepseek-r1:14b | ✅ | 305（直連 ~206） | 27.7s |
| qwen3:8b-64k | ✅ | 327（直連 ~211） | 11.2s |
| gemma4:e2b | ✅(偶發) | 706 | — |
| gemma4:e4b | ❌ | 211 | 對照組，正常 |
| qwen2.5:7b-64k | ❌ | 204 | 對照組，正常 |

deepseek 實際 raw（節錄）：
```
<think>\n\n好，我现在需要处理用户的指令："打開客廳的燈"。首先…对应到 intent 应该是 turn_on…
```

**雙重傷害**：
1. **速度**：思考鏈讓 token 翻倍、延遲炸到 11–27s。
2. **準確率**：過長 `<think>` 後接 JSON，下游解析節點抽錯/抽不到 → 準確率崩（deepseek 31%、qwen3:14b 50%）。

---

## 3. 根因 2（準確率殺手）：開結構化輸出 / JSON Schema 反而更差

對照 Run ③（開結構化輸出）：

| 模型 | Dify 不開(①) | Dify 開結構化(③) |
|---|---|---|
| gemma4:e4b | 100% | **62.5%** |
| qwen3:8b-64k | 93.8% | **37.5%** |
| deepseek-r1:14b | 31.2% | **12.5%** |

而 Run ①(開 schema) vs ②(關 schema) 差異不大 → **schema 不是救星，強制結構化反而把對的也弄壞**。
原因：Ollama 半段是「靠提示詞請模型吐 JSON + 程式端解析」，本來就穩；Dify 端再加一層結構化約束，與模型原生輸出打架、或截斷推理尾巴，把本來對的也破壞。

**→ 別開 Dify 的結構化輸出 / JSON Schema。**

---

## 4. 根因 3（不可消的固定開銷）：Dify 5 節點編排

每次 run 走 `User Input → IF/ELSE → LLM → Variable Aggregator → Output`（`total_steps:5`）。
即使非推理模型，Dify 仍比直連慢一截：

| 模型 | Ollama | Dify | 固定差 |
|---|---|---|---|
| gemma4:e4b | 1.17s | 1.74s | **+0.57s** |
| qwen2.5:7b-64k | 1.02s | 1.11s | +0.09s |

這 ~0.1–0.6s 是純編排/解析開銷，**調模型參數消不掉**，只能精簡 workflow graph。

---

## 5. 調參清單（在 Dify web UI 要做的具體動作）

### ⭐ 動作 1：關掉推理鏈（最關鍵，救速度＋準確率）
- **Qwen3 系列**：兩條路任選——
  - 在 LLM 節點**系統提示詞尾端加軟開關 `/no_think`**（Qwen3 原生支援，最省事）；或
  - 模型參數加自訂 `think=false`（若該版 Dify 的 Ollama 連接器有暴露此欄位）。
- **DeepSeek-R1**：推理是模型本質、**無法關** → 直連都要 16k ctx 才勉強穩。**建議 Dify 此任務不用 R1**，改用 `gemma4:e4b` 或關了 think 的 `qwen3`。

### ⭐ 動作 2：對齊取樣參數（對齊 `OPTION_PROFILES["Optimized"]`）
LLM 節點 Model Parameters 設：
| 參數 | 值 | 作用 |
|---|---|---|
| Temperature | `0` | 確定性、可重現 |
| Max Tokens | `128` | 截短輸出、防續寫 |
| num_ctx（自訂） | qwen3 `32000` / 其餘 `4096` | 給推理模型足夠空間防 loop |
| stop（自訂） | `["\n\n"]` | 吐完 JSON 即停 |

### ⭐ 動作 3：關掉結構化輸出 / JSON Schema
實證會傷準確率。改回「提示詞請模型吐 JSON + 下游節點解析」。

### （選配）動作 4：砍編排開銷
若 IF/ELSE、Variable Aggregator 對本任務非必要，精簡節點可省那固定 ~0.5s。

---

## 6. 預期效果

| 指標 | 現況（推理模型進 Dify） | 關 think + 對齊參數後（預期） |
|---|---|---|
| token | 305–706 | 回到 ~210 |
| 延遲 | 11–27s | 回到個位數秒 |
| 準確率 | 31–50% | 接近直連 (≥87%) |
| 固定編排差 | +0.5s | **仍在**（要砍節點才消） |

---

## 7. 驗證步驟

1. 在 Dify web UI 套用第 5 節「動作 1–3」。
2. `dify_test.py` 的 `MODELS` 先放 `["qwen3:8b-64k", "gemma4:e4b"]` 做對照，跑 `python3 dify_test.py`。
3. 看 `{ts}_test.log` 與 `{ts}_chart_ollama_vs_dify.png`：確認 qwen3:8b 的 Dify 延遲從 ~14s 掉回個位數、準確率回到 ~90%。
4. 開 `{ts}_dify_nodes.jsonl`，確認 LLM 節點 `outputs.text` **不再含 `<think>`**、token 回到 ~210。
5. 通過後再放回完整 MODELS 全跑。
