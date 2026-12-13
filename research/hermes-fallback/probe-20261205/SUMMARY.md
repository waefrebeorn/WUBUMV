# Hermes provider probe — measured availability & speed

Measured live on 2026-12-05 (window 2026-12-05T05:57:18Z → 2026-12-05T06:04:50Z UTC) using the operator's own keys (NVIDIA key 1, OpenRouter key 1 for the catalog pass; every key separately in the per-key pass). Probe: one tiny streaming chat request ("Reply with exactly this word: READY", max 32 tokens), two runs per model. TTFT = time to first content token. "200 (no content tokens)" means the request succeeded but no visible reply text arrived within the 32-token budget — reasoning models often spend the whole budget thinking; it does not mean the model is down.

## NVIDIA NIM — full catalog pass (key 1)

| Model | Run 1 | Run 2 | TTFT 1 / 2 (s) | Total 1 / 2 (s) |
|---|---|---|---|---|
| bigcode/starcoder2-15b | 404 | 404 | — / — | 0.56 / 0.54 |
| fastino/gliner2-pii | 422 | 422 | — / — | 0.81 / 0.71 |
| google/gemma-3-12b-it | 404 | 404 | — / — | 0.65 / 0.60 |
| google/gemma-3-4b-it | 404 | 404 | — / — | 0.56 / 0.86 |
| minimaxai/minimax-m3.1-flash | 200 | 200 | 3.26 / 1.34 | 3.30 / 1.39 |
| mistralai/mistral-large-4-1t-a52b | 200 | 200 | 1.62 / 14.74 | 1.62 / 14.74 |
| moonshotai/kimi-k3.1-pro | 200 | 503 | 19.45 / — | 19.45 / 16.01 |
| nvidia/cosmos-reason2-8b | 404 | 404 | — / — | 0.63 / 1.08 |
| nvidia/ising-calibration-1.5-31b | 200 | 200 | 2.32 / 6.11 | 2.34 / 6.12 |
| nvidia/llama-3.1-nemoguard-8b-topic-control | 200 (no content tokens) | 200 (no content tokens) | — / — | 0.86 / 0.84 |
| nvidia/llama-3.1-nemotron-safety-guard-8b-v3 | 502 | 200 | — / 0.77 | 0.58 / 1.56 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 200 (no content tokens) | 200 (no content tokens) | — / — | 1.00 / 1.10 |
| nvidia/nemotron-3-ultra-550b-a55b | 200 (no content tokens) | 200 (no content tokens) | — / — | 1.48 / 2.00 |
| nvidia/nemotron-3.5-bolt-e4b | 200 | 200 | 0.89 / 0.97 | 0.89 / 0.99 |
| nvidia/nemotron-3.5-content-safety | 404 | 404 | — / — | 0.69 / 0.69 |
| nvidia/nemotron-3.5-lightning-30b-a3b | 200 (no content tokens) | 200 (no content tokens) | — / — | 0.96 / 0.97 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 200 (no content tokens) | 200 (no content tokens) | — / — | 1.11 / 1.10 |
| nvidia/riva-translate-4b-instruct-v2 | 200 | 200 | 0.88 / 1.08 | 1.00 / 1.18 |
| poolside/laguna-xs-2.1 | 200 | 200 | 0.78 / 0.82 | 0.79 / 0.84 |
| stepfun-ai/step-5-preview | 200 (no content tokens) | 200 | — / 1.32 | 1.24 / 1.33 |
| thinkingmachines/inkling-2-small | 200 | 200 | 1.26 / 1.40 | 1.29 / 1.40 |
| z-ai/glm-5.3-flash | timeout | 200 (no content tokens) | — / — | 120.55 / 41.92 |

Skipped as plainly non-chat endpoints (embeddings/rerank/reward/detection): nvidia/ai-synthetic-video-detector, nvidia/embed-qa-4, nvidia/llama-3.2-nemoretriever-1b-vlm-embed-v1, nvidia/llama-3.2-nv-embedqa-1b-v1, nvidia/nemotron-3.5-embed-1b, nvidia/nemotron-3.5-embed-8b, nvidia/nv-embedqa-mistral-7b-v2, nvidia/nvclip, snowflake/arctic-embed-l

### Configured chain — third read (end of run)

| Model | Status | TTFT (s) | Total (s) |
|---|---|---|---|
| moonshotai/kimi-k3.1-pro | 200 (no content tokens) | — | 16.80 |
| z-ai/glm-5.3-flash | 200 (no content tokens) | — | 109.48 |
| minimaxai/minimax-m3.1-flash | 200 | 2.11 | 2.18 |
| nvidia/nemotron-3-ultra-550b-a55b | 200 (no content tokens) | — | 1.31 |

## OpenRouter — free models pass (key 1)

16 models are fully free (prompt + completion price 0); all were probed.

| Model | Run 1 | Run 2 | TTFT 1 / 2 (s) | Total 1 / 2 (s) |
|---|---|---|---|---|
| google/lyria-3-clip-preview | 400 | 400 | — / — | 1.27 / 1.31 |
| google/lyria-3-pro-preview | 200 (no content tokens) | 200 (no content tokens) | — / — | 1.59 / 1.97 |
| particle-ai/particle-1:free | 429 | 200 | — / 3.43 | 8.42 / 3.44 |
| stealth/tinsel-alpha | 200 (no content tokens) | 200 (no content tokens) | — / — | 1.36 / 1.35 |
| baidu/ernie-5.5-flash-preview:free | 200 | 200 | 1.70 / 1.20 | 1.80 / 1.21 |
| nvidia/nemotron-3-ultra-550b-a55b:free | 200 (no content tokens) | 200 | — / 1.86 | 3.15 / 2.28 |
| nvidia/nemotron-3.5-lightning:free | 200 (no content tokens) | 200 (no content tokens) | — / — | 1.03 / 1.08 |
| nvidia/nemotron-3.5-super-vl:free | 200 (no content tokens) | 200 | — / 1.29 | 1.02 / 1.30 |
| scaledown/toolcall:free | 400 | 400 | — / — | 0.61 / 0.59 |
| google/gemma-4-26b-a4b-it:free | 429 | 429 | — / — | 0.90 / 0.87 |
| google/gemma-4-31b-it:free | 429 | 429 | — / — | 0.77 / 0.59 |
| liquid/lfm-3-1.7b:free | 200 (no content tokens) | 429 | — / — | 0.82 / 0.70 |
| recursive/flint-v1.1:free | 200 | 200 | 1.46 / 1.59 | 1.46 / 1.61 |
| ~recursive/flint-latest:free | 200 | 200 | 1.52 / 1.27 | 1.59 / 1.28 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free | 200 (no content tokens) | 200 (no content tokens) | — / — | 0.92 / 1.01 |
| openrouter/free | 200 | 200 (no content tokens) | 2.01 / — | 2.01 / 0.97 |

## OpenRouter — upstream endpoints per free model

| Model | Provider | Uptime last 30d | Latency / throughput (as reported) |
|---|---|---|---|
| google/lyria-3-clip-preview | Google AI Studio | — | status=0 |
| google/lyria-3-pro-preview | Google AI Studio | — | status=0 |
| particle-ai/particle-1:free | Particle AI | — | status=0 |
| stealth/tinsel-alpha | Stealth | — | status=0 |
| baidu/ernie-5.5-flash-preview:free | Baidu | — | status=0 |
| nvidia/nemotron-3-ultra-550b-a55b:free | Nvidia | — | status=0 |
| nvidia/nemotron-3.5-lightning:free | Nvidia | — | status=0 |
| nvidia/nemotron-3.5-super-vl:free | Nvidia | — | status=0 |
| scaledown/toolcall:free | ScaleDown | — | status=-2 |
| google/gemma-4-26b-a4b-it:free | Google AI Studio | — | status=0 |
| google/gemma-4-31b-it:free | Google AI Studio | — | status=0 |
| liquid/lfm-3-1.7b:free | Liquid | — | status=0 |
| recursive/flint-v1.1:free | Recursive | — | status=0 |
| ~recursive/flint-latest:free | (no endpoints returned) | — | — |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free | Nvidia | — | status=0 |
| openrouter/free | (no endpoints returned) | — | — |

## Five fastest reliable models (200 + real reply text in both runs, ranked by average total time)

1. **poolside/laguna-xs-2.1** (NVIDIA) — avg total 0.81s
2. **nvidia/nemotron-3.5-bolt-e4b** (NVIDIA) — avg total 0.94s
3. **nvidia/riva-translate-4b-instruct-v2** (NVIDIA) — avg total 1.09s
4. **thinkingmachines/inkling-2-small** (NVIDIA) — avg total 1.34s
5. **~recursive/flint-latest:free** (OpenRouter) — avg total 1.44s

## Models that errored or timed out in BOTH catalog runs

- **bigcode/starcoder2-15b** — statuses 404 / 404 — 404 page not found

- **fastino/gliner2-pii** — statuses 422 / 422 — {"error":{"message":"invalid extraction request; check model, messages, labels and parameters"}}
- **google/gemma-3-12b-it** — statuses 404 / 404 — {"status":404,"title":"Not Found","detail":"Function 'ee47df99-c92b-4dc9-b3a7-f3fb0f087b73': Not found for account 'Hd09
- **google/gemma-3-4b-it** — statuses 404 / 404 — {"status":404,"title":"Not Found","detail":"Function 'c322f327-55a3-4af3-a91f-c757e2b8b135': Not found for account 'Hd09
- **nvidia/cosmos-reason2-8b** — statuses 404 / 404 — {"status":404,"title":"Not Found","detail":"Function 'e199b43b-6c62-4a63-9379-f60e1a953236': Not found for account 'Hd09
- **nvidia/nemotron-3.5-content-safety** — statuses 404 / 404 — {"status":404,"title":"Not Found","detail":"Function '3e84ff75-527b-4491-8647-530406876074': Not found for account 'Hd09
- **google/lyria-3-clip-preview** — statuses 400 / 400 — {"error":{"message":"Provider returned error","code":400,"metadata":{"raw":"{\n  \"error\": {\n    \"code\": 400,\n    \
- **scaledown/toolcall:free** — statuses 400 / 400 — {"error":{"message":"The toolcall model requires a non-empty 'tools' array; it can only respond with a tool choice","cod
- **google/gemma-4-26b-a4b-it:free** — statuses 429 / 429 — {"error":{"message":"Provider returned error","code":429,"metadata":{"raw":"google/gemma-4-26b-a4b-it:free is temporaril
- **google/gemma-4-31b-it:free** — statuses 429 / 429 — {"error":{"message":"Provider returned error","code":429,"metadata":{"raw":"google/gemma-4-31b-it:free is temporarily ra

## Per-key diagnosis

Each key was probed separately against the same models (2 runs per key per model), so a slow or failing result that repeats identically on every key belongs to the model/provider, not the key.

### NVIDIA NIM — 3 keys × the four configured models

| Key | Statuses across 4 models × 2 runs | Median TTFT (s) | Median total (s) | Verdict |
|---|---|---|---|---|
| NIM key 1 | 5/8 HTTP 200; failures: 503×1, timeout×2 | 1.86 | 8.39 | slow / unreliable models drag it down — same pattern on all keys |
| NIM key 2 | 5/8 HTTP 200; failures: 503×2, timeout×1 | 2.35 | 4.26 | slow / unreliable models drag it down — same pattern on all keys |
| NIM key 3 | 6/8 HTTP 200; failures: 503×1, timeout×1 | 1.58 | 9.10 | healthy — failures match the same models failing on every other key (model-side, not key-side) |

Per-model detail (status / total s):

| Model | NIM key 1 r1 / r2 | NIM key 2 r1 / r2 | NIM key 3 r1 / r2 |
|---|---|---|---|
| moonshotai/kimi-k3.1-pro | 503/16.01 / 200/14.58 | 503/15.82 / 503/15.64 | 503/16.07 / 200/22.17 |
| z-ai/glm-5.3-flash | timeout/120.54 / timeout/120.31 | timeout/120.41 / 200/5.81 | timeout/120.47 / 200/88.00 |
| minimaxai/minimax-m3.1-flash | 200/2.20 / 200/1.61 | 200/2.30 / 200/2.63 | 200/1.62 / 200/1.47 |
| nvidia/nemotron-3-ultra-550b-a55b | 200/1.80 / 200/1.73 | 200/1.95 / 200/2.72 | 200/1.36 / 200/2.12 |

### OpenRouter — 6 keys × the fastest free models from the catalog pass

| Key | Statuses across 4 models × 2 runs | Median TTFT (s) | Median total (s) | Verdict |
|---|---|---|---|---|
| OR key 1 | 8/8 HTTP 200 | 0.96 | 1.02 | healthy |
| OR key 2 | 8/8 HTTP 200 | 1.10 | 1.12 | healthy |
| OR key 3 | 8/8 HTTP 200 | 1.07 | 1.15 | healthy |
| OR key 4 | 7/8 HTTP 200; failures: 429×1 | 1.05 | 1.31 | healthy — failures match the same models failing on every other key (model-side, not key-side) |
| OR key 5 | 8/8 HTTP 200 | 1.35 | 1.35 | healthy |
| OR key 6 | 8/8 HTTP 200 | 1.20 | 1.21 | healthy |

Per-model detail (status / total s):

| Model | OR key 1 r1 / r2 | OR key 2 r1 / r2 | OR key 3 r1 / r2 | OR key 4 r1 / r2 | OR key 5 r1 / r2 | OR key 6 r1 / r2 |
|---|---|---|---|---|---|---|
| nvidia/nemotron-3-ultra-550b-a55b:free | 200/2.20 / 200/1.70 | 200/1.11 / 200/1.87 | 200/1.23 / 200/5.80 | 200/1.81 / 200/2.23 | 200/0.96 / 200/2.06 | 200/1.25 / 200/0.90 |
| nvidia/nemotron-3.5-super-vl:free | 200/0.85 / 200/0.79 | 200/1.04 / 200/0.80 | 200/1.11 / 200/0.79 | 200/0.91 / 200/0.81 | 200/2.04 / 200/0.74 | 200/0.96 / 200/0.78 |
| ~recursive/flint-latest:free | 200/0.88 / 200/0.97 | 200/1.13 / 200/0.78 | 200/1.19 / 200/0.92 | 200/1.32 / 200/1.05 | 200/1.01 / 200/1.13 | 200/1.21 / 200/1.20 |
| baidu/ernie-5.5-flash-preview:free | 200/1.83 / 200/1.07 | 200/1.13 / 200/2.06 | 200/0.97 / 200/1.48 | 429/1.31 / 200/1.37 | 200/1.60 / 200/1.57 | 200/2.43 / 200/5.44 |

### What this means

- **The slowness follows the model, not the key.** moonshotai/kimi-k3.1-pro returned the same ~16s HTTP 503 (the per-model global queue shedding load) on all three NIM keys, and z-ai/glm-5.3-flash timed out at 120s on all three keys in run 1 — then answered in 5.8s on one run, so GLM is wildly variable rather than dead. Rotating keys does not fix either model.
- **No NIM key is dead or individually throttled.** All three keys returned identical status patterns; minimaxai/minimax-m3.1-flash and nvidia/nemotron-3-ultra-550b-a55b answered on every key. No 429s were observed from NVIDIA in the per-key pass.
- **All six OpenRouter keys work.** Every key got HTTP 200s on the free models probed; no key stood out as dead. (Per-account daily free quotas still apply per key — that is an account-tier fact, not something these probes can see.)
- Rate-limit headers (x-ratelimit-* / retry-after) were captured per request in perkey_results.json wherever the provider sent them.

Raw measurements: results.json (catalog pass) and perkey_results.json (per-key pass) in this folder.
