# Pi5 Hermes AI Home — 速度最佳化分析

產生時間：2026-06-25 00:21:11　|　鏈路：Pi5 (Hermes CLI) → Mac Ollama

> 註：本報告只「記錄現狀並分析」，未做 A/B 加速實驗；下列槓桿的省時為依擷取資料估算，標★者建議後續實測確認。

## 1. 各模型：端到端時間與每呼叫 token

| 模型 | 暖機平均(s) | 冷啟動(s) | 準確率 | 輸入tokens | 輸出tokens | 快取讀取 | turns | tool calls | API呼叫 |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:e2b | 12.51 | 26.17 | 92% | 2853 | 261 | 0 | 2 | 0 | 1 |
| gemma4:e4b | 32.70 | 44.12 | 94% | 2978 | 47 | 0 | 2 | 0 | 1 |
| qwen3:4b-64k | 37.81 | 36.48 | 98% | 2496 | 502 | 0 | 2 | 0 | 1 |
| qwen2.5:7b-64k | 3.53 | 32.79 | 85% | 2496 | 43 | 0 | 2 | 0 | 1 |
| qwen3:8b-64k | 33.29 | 51.32 | 94% | 2549 | 269 | 0 | 2 | 0 | 1 |
| glm4:9b | 4.48 | 22.93 | 90% | 1332 | 86 | 0 | 2 | 0 | 1 |
| deepseek-r1:14b | 48.04 | 84.66 | 92% | 1299 | 225 | 0 | 2 | 0 | 1 |
| qwen3:14b-64k | 42.36 | 96.26 | 98% | 2391 | 168 | 0 | 2 | 0 | 1 |

## 2. 固定 Prompt 預算（每次呼叫都要 prefill）

```
Prompt-size breakdown (platform=cli, model=gemma4:e4b)

  System prompt total :   17,703 B  (17.3 KB, 17,419 chars)

  Major blocks:
    skills index       :    7,752 B  (7.6 KB)
    memory             :        0 B  (0.0 KB)
    user profile       :        0 B  (0.0 KB)

  Prompt tiers:
    stable (identity/guidance/skills)   :   17,638 B  (17.2 KB)
    context (AGENTS.md/cwd files)       :        0 B  (0.0 KB)
    volatile (memory/profile/timestamp) :       63 B  (0.1 KB)

  Tool schemas         :   49,259 B  (48.1 KB, 28 tools)
```

## 3. Mac Ollama 端：prefill / decode 與調校現況

- 來自 Pi5 的 `/v1/chat/completions` 請求數：**373**（print_timing 段：403）
- **Prefill**：平均 46 tokens（最大 2793），平均 23 tok/s；其中 **239** 次 prompt eval≤1（前綴快取命中）
- **Decode**：平均 196 tokens（最大 1920），平均 22633 ms、11.7 tok/s
- `n_ctx_slot`（KV 視窗）：**65536**　|　GIN 平均總時間：21.91s

調校與環境：
- ollama 版本: ollama version is 0.30.6
- **Ollama 調校旗標 (launchctl getenv)**:
    - OLLAMA_FLASH_ATTENTION = (未設定)
    - OLLAMA_KV_CACHE_TYPE = (未設定)
    - OLLAMA_KEEP_ALIVE = (未設定)
    - OLLAMA_NUM_PARALLEL = (未設定)
    - OLLAMA_CONTEXT_LENGTH = (未設定)
    - OLLAMA_MAX_LOADED_MODELS = (未設定)
- 硬體: 25769803776

## 4. 瓶頸判讀（依本次實測）

1. **暖機後主成本是 decode（生成）**：實測 prefill 平均 46 tok（估 ~2.0s）vs decode 平均 196 tok（~22.6s）。輸出 JSON 只需 ~30 tok，但 agent 實際生成 196 tok（含說明文字）。
2. **前綴快取有效**：239/373 次 prompt eval≤1 token（KV 重用），所以暖機後 prefill 便宜；但**冷啟動/換 prompt 要重算整段固定 prompt（實測 input ~2853 tok，約 66KB 文字）**。
3. **每次 `hermes -z` 都是冷進程**：agent.log 顯示每呼叫都重掃所有外掛（~0.9s+）才開始 LLM。
4. **可能多輪**：見上表 turns / API呼叫；turns>1 代表一次指令觸發多次 LLM 來回，時間加倍。

## 5. 最佳化槓桿（依預期效益排序）

1. ★**降低 decode/限制輸出**：要求「只輸出 JSON、勿任何解釋」或用更小 `max_tokens`／停止序列；暖機後 decode 是主成本，直接砍生成量最有感。
2. ★**精簡工具 schema**：28 tools≈48KB 是固定 prompt 大頭，冷啟動/換 prompt 時要全量 prefill。用 `-t` 限縮 toolsets（如只留必要）可大幅降冷啟動成本。
3. ★**讓 Hermes 常駐 + 模型 keep-alive**：常駐（gateway/daemon）省掉每次 CLI 外掛重掃；搭配 `OLLAMA_KEEP_ALIVE` 讓模型不卸載、維持前綴快取，避免每次回到冷啟動。
4. **縮短系統提示與 skills index**（~24KB）：精簡 SOUL.md / 關閉用不到的 skills 索引。
5. **Mac 端 Ollama 調校**：本次 `OLLAMA_FLASH_ATTENTION / KV_CACHE_TYPE / KEEP_ALIVE` 多為未設定（見上）；建議設 `FLASH_ATTENTION=1`、`KV_CACHE_TYPE=q8_0`、`KEEP_ALIVE=30m`，並評估下調 `context_length`(現 64K) 降 KV。
6. **雙層架構**：簡單意圖直連 Ollama（~1.3s），只有複雜任務才走 Hermes。
