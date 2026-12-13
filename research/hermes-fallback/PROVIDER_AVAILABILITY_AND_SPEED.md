# Hermes Agent free-tier audit: NVIDIA NIM free + OpenRouter free
**Date: 2026-12-05. Scope (corrected by operator): ONLY the two existing key pools — 3 NVIDIA NIM free keys, 6 OpenRouter free keys. No other providers, nothing new to set up. Question 4 (other providers) dropped.**

Target: Hermes Agent v0.23.6 — needs OpenAI-compatible chat completions, reliable tool/function calling, ≥64K context.
Current chain audited: NIM `moonshotai/kimi-k3.1-pro` → NIM `z-ai/glm-5.3-flash` → NIM `minimaxai/minimax-m3.1-flash` → NIM `nvidia/nemotron-3-ultra-550b-a55b` → OpenRouter `nvidia/nemotron-3-ultra-550b-a55b:free`.

---

## Summary

1. **The slowness is not primarily your quota — it is a per-model global queue you share with every free user on Earth.** NVIDIA's hosted NIM sits behind a router that holds requests in a per-model priority queue while that model's free fleet is saturated. Your 503 string — "router policy class default queue **max_wait_ms limit reached**" — means your request waited longer than that model queue's wait budget and was shed. No key, and no number of keys, changes this: the queue is per-model and global.
2. **Your two worst models are in your two most important slots.** In an independent 30-day probe of the NIM free endpoint (Dracon AI Hub, 1,127 rounds, last round 2026-12-05 05:26 UTC), your primary Kimi K3.1 Pro answered only **65.6%** of probes with ~2-minute replies, and your first fallback GLM-5.3-Flash answered only **52.0%** with ~140-second replies. Your 3rd and 4th fallbacks (MiniMax-M3.1-Flash 92.2%, Nemotron 3 Ultra 96.3%) are the healthy ones — the chain is ordered almost exactly backwards by reliability.
3. **Multiple keys do not multiply throughput on either pool.** OpenRouter's docs state it outright: free limits are governed globally per account — 6 keys share one bucket of **20 RPM and 50 requests/day** (1,000/day only if the account has ≥$10 of *lifetime* credit purchases). On NIM, the ~40 RPM ceiling is a *personal account* ceiling per NVIDIA forum staff and multiple trackers — 3 keys on one account share it. Key rotation is useless; **model rotation** is the only lever, because NIM queues are per-model.
4. **OpenRouter free models are single-provider.** Every `:free` model page checked live on 2026-12-05 is served by exactly **one** upstream provider — there is no multi-provider failover inside a free model. OpenRouter's headline "uptime" also overstates reality: in an independent Oct 28–Nov 6, 2026 test, both Gemma 4 free models answered **0 of 20** requests (upstream 429s) while OpenRouter showed 100% uptime. Use the page's 3-day **Availability** figure, not Uptime.
5. **Recommended fix (details in §5):** demote Kimi to a last-resort deep-think leg, drop GLM-5.3-Flash from the early chain, and lead with the models that measurably answer fast on NIM: MiniMax-M3.1-Flash → Inkling 2 Small → Nemotron 3 Ultra (all NIM), then OpenRouter-free legs (Nemotron 3.5 Super VL, ERNIE-5.5-Flash-Preview) that ride different infrastructure, with Kimi K3.1 Pro last.

---

## 1. Why the current chain is slow: the two-layer diagnosis

There are **two independent throttling layers** on NIM free, and they produce different errors:

| Layer | Error | Scope | Do your keys matter? |
|---|---|---|---|
| Rate limit | HTTP 429 | Your account (~40 RPM, see §2) | No — shared across your keys |
| Capacity queue | HTTP 503 "…queue max_wait_ms limit reached" | **Per model, global** — all free users of that model share one fleet | No — only switching models helps |

**Queue mechanics.** NVIDIA's hosted inference stack (Dynamo router architecture) holds incoming requests in a per-model priority queue when all workers for that model are busy; queue policies and a queue threshold govern admission, and a request that waits past its class's `max_wait_ms` budget is rejected with exactly the error string you see (Dynamo router docs: https://docs.nvidia.com/dynamo/v1.1.0/components/router/configuration-and-tuning). Self-hosted NIM containers show the same design from the other side: they return 503 when the request queue is full (`NIM_SERVER_MAX_QUEUE_SIZE`, default 1024) and docs advise honoring `Retry-After` (https://docs.nvidia.com/nim/ingestion/image-ocr/latest/use-the-api.html). The hosted free endpoint is the same pattern at fleet scale: **the 503 is load-shedding from a saturated per-model queue, not your account being punished.**

**Why Kimi specifically.** The queue is only half of Kimi's problem; the model itself is slow and its serving is pathological on the free endpoint:
- NVIDIA Developer Forums (crawled 2026-12-01): users measure **60–120+s to first token** on short prompts even with `reasoning_effort: low` and streaming, while MiniMax-M3.1-Flash and Mistral Large 4 on the *same key* answer in seconds. Wire capture: the stream goes silent and is **closed at exactly 300.0s** after a single role frame (no `finish_reason`, no `[DONE]`). In a 12-tool call, arguments were **not streamed incrementally** — complete calls landed at 176.3s / 251.9s / 308.9s with 46–76s silences between them. https://forums.developer.nvidia.com/t/high-latency-and-frequent-timeouts-on-free-endpoint-moonshotai/kimi-k3.1-pro/390430
- Artificial Analysis (data retrieved 2026-11-25): Kimi K3.1 Pro via a commercial provider runs **35 tok/s with a 155.6s time-to-first-answer-token** — the model is a very heavy reasoner everywhere, not just on NIM. https://novita.ai/compare/kimi-k3-1-pro-vs-deepseek-v4-1-flash
- Dracon 30-day NIM probe: **65.6% success, ~119–132s median replies, 23 tok/s** — the worst reliability of any plausible brain candidate on NIM.

**Why GLM-5.3-Flash is slow.** Your ~70s probe matches the pattern: GLM-5.3-Flash's reasoning cannot be turned off and defaults to max effort; Artificial Analysis measured a **96.74s time-to-first-answer** and 42.3 minutes per index task on Z.ai's own API (https://artificialanalysis.ai/models/glm-5-3-flash). On NIM free, Dracon measured **52.0% success and ~140s replies** — it is simultaneously the least reliable and slowest healthy-catalog model you use. There is also a tool-format risk in the family: a production free-gateway's commit log (Sept–Oct 2026) records the full `z-ai/glm-5.3` via NIM returning tool calls as **inline text** (native `<tool_call>` tags) instead of structured `tool_calls`, with "30+ distinct variants in one production night" (https://git.pandem.fr/outage.sh/FreeLLMapi/commits/commit/9c19374af6f565496c2ef53e81a2091be685cacb/server). NVIDIA's self-host docs say the GLM-5.3-Flash container enables the `glm47` tool parser by default (https://docs.nvidia.com/nim/large-language-models/2.1.4/get-started/advanced/get-started-glm-5.3-flash), so treat the dialect problem as a *risk on the hosted free endpoint*, not a certainty — but combined with 52% availability, GLM-5.3-Flash has no business at fallback position #1.

**The compounding effect in your chain.** When Kimi's queue sheds a request (503) or a stream dies at 300s, Hermes falls to GLM — which is itself in a ~140s, coin-flip state. Two slow, saturated models in series means the *expected* time-to-first-successful-answer is minutes, and the models that actually work (MiniMax, Nemotron Ultra) sit at positions 3–4, reached only after the timeouts burn.

---

## 2. NVIDIA NIM free tier

### Limits and the multi-key question
- Official FAQ: free prototyping on all build.nvidia.com models, **"up to 40 requests per minute (RPM) for most models, with no per-token billing"**; your personal limit is shown in the dashboard top-right. NVIDIA publishes **no daily or token caps** (FAQ mirrored at https://agentdeals.dev/vendor/nvidia-nim, read 2026-11-25; https://byoklist.com/guides/nvidia-api-key, read 2026-11-24). One tracker (mvalentsev, probe-verified 2026-12-04) additionally claims a 10,000 requests/day account cap — **unconfirmed by any second source**; treat as unverified (https://mvalentsev.github.io/awesome-free-ai-coding/providers/nvidia-nim/).
- **Per-account, not per-key:** an NVIDIA forum reply states "The 40 RPM ceiling on **personal NVIDIA Developer accounts** is the published free-tier cap and is not adjustable on a per-account basis" (https://forums.developer.nvidia.com/t/request-for-nvidia-nim-api-rate-limit-increase-40-200-rpm/369798). FreeLLMAPI (checked 2026-12-04) likewise treats NIM as "one pool of 40 requests per minute for the whole account" across all models (https://freellmapi.co/nvidia-nim-rate-limit), and a game developer's forum post (crawled 2026-12-04) reports 40 RPM "shared across the account" with frequent 429s *and* "queue max_wait_ms limit reached" errors under moderate use (https://forums.developer.nvidia.com/t/request-for-nim-api-rate-limit-increase-40-200-rpm-for-game-development-agent-workflow/391090). **Verdict: your 3 keys share one ~40 RPM account ceiling. They add no throughput.**
- *Contested detail:* one community skill (tests dated June 2026) claims 429 lockout is tracked per-model (after a 429 on one model, the same key can immediately call another model; cooldown >12 min; no `Retry-After` header) — https://github.com/herzxxvi/hermes-skill-9router/blob/HEAD/skills/account-provisioning/references/nvidia-nim-provider.md. NVIDIA staff have also said (Sept 2025, forum) that limits "vary for each model" and are not published. Both readings agree on the operational conclusion: **rotating models helps; rotating keys on the same account does not.** And neither reading touches the 503 queue layer, which is per-model global capacity.
- Terms caveat: NVIDIA API Trial Terms allow testing/evaluation only, not production, and prompts/outputs may be recorded to improve NVIDIA products. Models also retire: after a model's end-of-life date, requests return **HTTP 410 Gone** (e.g. `meta/llama-3.3-70b-instruct` retired 2026-08-26; full `z-ai/glm-5.3` deprecated 2026-10-27/28). Any chain built on NIM free needs periodic re-validation of model IDs.

### Per-model reliability on the free endpoint (Dracon AI Hub probe)
Method: same streamed ~120-word prompt, 200-token cap, 240s timeout counts as failure, rounds every 30 min; 30-day window ending **2026-12-05 05:26 UTC**, 1,127 rounds. Sobering context: across all tracked models the average success rate was only **59.5%**, and **39 model IDs listed in `/v1/models` returned 404 on every probe** — the catalog listing is not evidence a model is callable. Source: https://dracon.uk/ai-hub/nim?range=30d

| NIM model ID | 30-day probe success | Median reply (probe) | Output speed | Note |
|---|---|---|---|---|
| `nvidia/nemotron-3.5-bolt-e4b` | 100% | 1.6s | 90.5 tok/s | Tiny model — aux only |
| `poolside/laguna-xs-2.1` | 99.6% | 1.7s | 110 tok/s | Coding specialist |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | 99.6% | 2.2s | 109 tok/s | Multimodal — vision aux |
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | 99.4% | 1.9s | 137 tok/s | Vision brain/aux |
| `thinkingmachines/inkling-2-small` | 98.3% | 3.3s | 66.8 tok/s | Brain candidate |
| `nvidia/nemotron-3-ultra-550b-a55b` | 96.3% | 5.6s | 50.0 tok/s | Brain candidate |
| `mistralai/mistral-large-4-1t-a52b` | 96.0% | 21.8s | 12.7 tok/s | Reliable but slow on NIM |
| `minimaxai/minimax-m3.1-flash` | 92.2% | 22.2s full / fast first token | 29.8 tok/s | Brain candidate |
| `stepfun-ai/step-5-preview` | 88.6% | 11.0s | 23.9 tok/s | Brain alternate |
| `nvidia/nemotron-3.5-lightning-30b-a3b` | 75.9% | 1.4s | 166 tok/s | Fastest; flaky — aux only |
| **`moonshotai/kimi-k3.1-pro` (current primary)** | **65.6%** | **~119–132s** | 23.0 tok/s | See §1 |
| **`z-ai/glm-5.3-flash` (current fallback #1)** | **52.0%** | **~139–143s** | 26.3 tok/s | See §1 |
| `meta/muse-glimmer-30b` | 40.3% | — | — | Avoid |
| `google/gemma-4-31b-it` | 32.5% | ~49–65s | — | Avoid on NIM |
| `meta/llama-3.2-90b-vision-instruct` | 20.9% | — | ~5 tok/s | Avoid |
| `openai/gpt-oss-20b` | 19.7% | ~143s | — | Avoid on NIM |
| `deepseek-ai/deepseek-v4.1-flash` | **10.5%** | ~211–216s | 1.8 tok/s | Effectively dead on NIM |

Currently callable chat IDs on NIM free (probe-verified 2026-12-04, mvalentsev tracker) include the table above plus `google/diffusiongemma-26b-a4b-it` and `meta/llama-3.2-11b-vision-instruct`. Listed-but-404 IDs include `moonshotai/kimi-k2.6` and `nvidia/nemotron-3-super-120b-a12b` — **do not put them in a chain**. Catalog churn is fast: Kimi K3 was added 2026-09-22 and dropped 2026-10-15; GLM-5.3 (full) dropped 2026-10-28; Llama 4 dropped 2026-07-27.

### NIM models meeting Hermes' bar (chat + tool calling + ≥64K context)
From the callable list: Kimi K3.1 Pro (1M), GLM-5.3-Flash (1M), MiniMax-M3.1-Flash (1M), Nemotron 3 Ultra (1M per NVIDIA/OpenRouter; AA measured a 262K configured window — see §4 note), Nemotron 3.5 Super VL (1M), Inkling 2 Small (1M), Step 5 Preview (1M), Mistral Large 4 (1M), ERNIE is not on NIM. Laguna XS 2.1 has 262K context. All support tool calling per their model cards; the differentiators are measured reliability and speed above, not spec sheets.

---

## 3. OpenRouter free tier

### Limits and the multi-key question (definitive)
- `:free` models: **20 requests/minute, always**. Daily: **50 requests/day** if the account's *lifetime* credit purchases are under $10; **1,000/day** once ≥$10 has been purchased all-time. The tier follows lifetime purchases, not current balance, and survives spending the balance. Limits are **per account across all free models combined** (the `openrouter/free` router draws from the same allowance), the day is UTC, and **failed attempts count** toward the daily quota.
- **Your 6 keys add nothing if they are on one account.** OpenRouter's limits page, verbatim via TeamDay's test notes (2026-11-15): *"Making additional accounts or API keys will not affect your rate limits, as we govern capacity globally."* (https://www.teamday.ai/blog/openrouter-free-model-limits-2026; corroborated by https://resettoken.com/openrouter/, https://klymentiev.com/blog/openrouter-free-tier rechecked 2026-11-28, https://www.datastudios.org/post/openrouter-api-key-free-limits-free-routes-paid-access-and-byok updated 2026-11-16, and the OmniRoute quota issue https://github.com/cheaper-inference/OmniRoute/issues/6842). Check your own standing with `GET https://openrouter.ai/api/v1/key` → `free_model_daily_requests` shows used/limit/remaining. **Practical consequence: unless the account has ≥$10 lifetime purchases, your entire OpenRouter-free pool is 50 requests/day — an emergency reserve, not a workhorse. A single multi-step Hermes task can burn 10–30 requests.**
- A 429 from OpenRouter free is often **not your quota**: it is the upstream provider's shared free pool for that model being full. TeamDay logged 127 upstream 429s in 19 days while staying under their own limits. Negative account balance can also block free models (402-class errors).

### Routing and telemetry — and the single-provider trap
- For **paid** models, OpenRouter load-balances across upstream providers (price-weighted by default), filters endpoints with recent outages, and for tool-calling requests its Auto Exacto layer reorders providers by measured tool-call success rate. You can steer with `provider.order/only/ignore`, `allow_fallbacks`, `sort: throughput|latency`, `:nitro`/`:floor` suffixes, and should send `require_parameters: true` so tool/reasoning parameters aren't silently dropped by a provider that doesn't support them (https://openrouter.ai/blog/insights/model-routing/; https://dev.agent.space/blog/openrouter-provider-routing, verified 2026-08-27).
- **None of that failover exists for `:free` models.** Every free model page checked live on 2026-12-05 says the free variant is **served by 1 provider** (table below). The multi-provider tables on the same pages (Together, CoreWeave, SambaNova…) belong to the *paid* variant of the model. If the one free upstream is saturated, there is no second endpoint — the request 429s. An independent check (2026-11-03) states it flatly: "Every free model is served by a single provider. If that one provider is busy, there is no second endpoint to fall back to." (https://www.ayautomate.com/blog/openrouter-free-models)
- **Telemetry OpenRouter publishes per free model page:** per-provider latency, throughput (tok/s), provider uptime, plus model-level **Uptime (3d)** and **Availability (3d)**. Trust Availability: in TeamDay's 10-day test (Oct 28–Nov 6, 2026), Gemma 4 free endpoints showed 100% uptime while answering 0/20 requests — uptime measures the endpoint being up, not free capacity existing (https://www.teamday.ai/blog/free-openrouter-models-benchmark-2026). The same test's headline: **Nemotron 3.5 Super VL free was the best free model tested — 20/20 answered, 20/20 passed (JSON 7/7, tool calls 7/7, code 6/6), median 106 tok/s**; Nemotron 3 Ultra free also went 20/20 and 20/20 at a slower 29 tok/s median; across all models, 44/44 answered tool-call requests produced correct calls — **on OpenRouter free, failures are availability failures, not tool-calling failures.**
- `openrouter/free` (the auto-router) went 24/24 HTTP 200 in a 2026-11-11 test vs 6/26 failures calling individual free models directly (https://www.teamday.ai/blog/openrouter-free-router-2026) — but it picks models at random from the free pool (including weak ones), and it draws from the same daily allowance. Useful as a desperation leg, not a brain.

### Free roster and per-model page stats (checked live 2026-12-05)
Free chat roster per the models API probe of 2026-12-04 (https://mvalentsev.github.io/awesome-free-ai-coding/providers/openrouter-free/): the Nemotron family below, Gemma 4 31B/26B, ERNIE-5.5-Flash-Preview, Inkling 2 Small, Cohere North Mini Code, Dots-3-Note Preview, Particle-1, Flint v1.1, LFM-3-1.7B, and the `openrouter/free` router. The roster rotates fast (Qwen, DeepSeek, GLM, Kimi free variants were all dropped on 2026-07-19; Laguna free dropped 2026-11-01).

| OpenRouter free ID | Sole upstream | Page latency | Speed | Uptime 3d | **Availability 3d** | Notes |
|---|---|---|---|---|---|---|
| `nvidia/nemotron-3.5-super-vl:free` | NVIDIA | 1.11s | 103 tok/s | 100% | **99.90%** | Tools + JSON-schema; vision/video in; 1M ctx |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | NVIDIA | 1.43s | 45 tok/s | 99.99% | **98.76%** | Tools yes; no `response_format`; Hermes Agent itself is a top consumer (2.09T tokens) |
| `baidu/ernie-5.5-flash-preview:free` | Baidu Qianfan | 1.78s | 93 tok/s | 99.22% | **99.64%** | Tools + structured outputs; 1M ctx; only non-NVIDIA/Google infra in the free pool |
| `nvidia/nemotron-3.5-lightning:free` | NVIDIA | 0.49s | 114 tok/s | 99.56% | **99.57%** | No `response_format`; weak brain (see §4) |
| `google/gemma-4-31b-it:free` | Google AI Studio | 1.29s | 31 tok/s | 100% | 99.48% | Page stats look fine; independent test: **0/20 answered** (upstream 429 pool) |
| `google/gemma-4-26b-a4b-it:free` | Google AI Studio | 1.01s | 43 tok/s | — | 99.66% | Same shared-pool caveat |
| `thinkingmachines/inkling-2-small:free` | Thinking Machines | — | — | — | — | 1M ctx, multimodal, tools; free endpoint restricted to agentic harnesses, usage logged |
| `cohere/north-mini-code:free` | Cohere | — | — | — | — | 256K, coding specialist; 20/20 answered, 18/20 passed in TeamDay test |
| `particle-ai/particle-1:free` | Particle AI | 3.86s | 37 tok/s | 59.12% | **58.68%** | Avoid — genuinely down half the time |

URLs: https://openrouter.ai/nvidia/nemotron-3.5-super-vl:free · https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free · https://openrouter.ai/baidu/ernie-5.5-flash-preview:free · https://openrouter.ai/nvidia/nemotron-3.5-lightning:free · https://openrouter.ai/google/gemma-4-31b-it:free · https://openrouter.ai/particle-ai/particle-1:free

**Answer to "which free models have multiple healthy upstream providers": none.** Every checked `:free` variant has exactly one upstream. Diversity on OpenRouter free comes from using *different models with different sole upstreams* (NVIDIA vs Baidu vs Google vs Cohere), not from routing within a model.

---

## 4. Model-by-model comparison

**Artificial Analysis Intelligence Index — version warning.** AA shipped **v5** on 2026-10-27; v5 scores are dramatically lower than v4-era scores for the same models (Kimi 55→46, GLM-5.3 45→32, Nemotron 3 Ultra ~48→12) because v5 is dominated by harder held-out evals (https://capitalandcompute.net/blog/artificial-analysis-index-v5-which-models-dropped/). Every score below is **v5.0.1/v5.0.2** unless explicitly labelled otherwise. Anyone quoting you a Nemotron "48" or a Gemma "39" is quoting v4 — ignore it.

Speeds: "AA" = Artificial Analysis measured on commercial/first-party APIs (reasoning-inclusive time-to-first-answer-token, TTFA); "NIM probe" = Dracon 30-day free-endpoint probe (§2); "OR page" = OpenRouter's published per-provider figures for the free route. These measure different things — NIM probe numbers are the ones that predict your experience.

| Model (free route) | AA Index (**v5**) | Context | AA speed (commercial APIs) | NIM probe / OR free reality | Tool-calling evidence | Known failure modes |
|---|---|---|---|---|---|---|
| **Kimi K3.1 Pro** (NIM) | **46–47** — top open-weight | 1M (text+image+video) | 35 tok/s, **TTFA 155.6s** | 65.6% success, ~2-min replies, 23 tok/s | Terminal-Bench 4.0 65.7% (vendor, model card) | **Queue saturation 503s; streams silently killed at exactly 300.0s; tool args arrive in bursts after 46–76s silences** (NVIDIA forum wire captures) |
| **Inkling 2 Small** (NIM + OR free) | **31** | 1M (text+image) | — (too new for AA speed panel) | NIM: 98.3%, 3.3s replies, 66.8 tok/s | RL-trained on long-horizon tasks across agent harnesses; OR free endpoint restricted to agentic harnesses | Newness: released 2026-11-09, thin field history; OR free logs usage |
| **ERNIE-5.5-Flash-Preview** (OR free) | **31** | 1M | 233–262 tok/s, TTFT ~3.7s, TTFA ~11–13s | OR: 93 tok/s, 99.64% availability | Vendor-reported MCP-Atlas 84.6, Terminal-Bench 4.0 46.5 (vendor, not AA) | Preview model; single Baidu upstream; thin independent tool-use testing |
| **MiniMax-M3.1-Flash** (NIM) | **29** | 1M (text+image+video) | ~120–123 tok/s output, but **TTFA 51–60s** at default max reasoning (AA via BenchLeader, data as of 2026-12-04) | NIM: 92.2%, fast first token (~1.35s-class), 29.8 tok/s; **your own probe: ~1.9s** | Vendor agent scores: DeepSWE 73.7, OSWorld 61.7, Terminal-Bench 38.1; real OpenCode repo task completed 12/12 tests (2026-11-12) | **Reasoning cannot be turned off** (5 effort levels, default max) — set effort low/medium in Hermes or TTFA balloons; AA task time 19 min |
| **Step 5 Preview** (NIM) | **28.5–29** (v5.0.1) | 1M | GA Step 5 (API-only, **not** the NIM model): 107 tok/s, TTFA ~30s, AA 40 | NIM: 88.6%, 11.0s replies, 23.9 tok/s | Agent-focused release | Preview ≠ GA: the strong Step 5 GA numbers do **not** apply to the free NIM Preview build |
| **GLM-5.3-Flash** (NIM) | **28** | 1M (text+image) | TTFA **96.7s**, 42.3 min/task (Z.ai API) | NIM: **52.0%**, ~140s replies | NIM docs: `glm47` parser, `tool_choice="required"` fixes; but sibling GLM-5.3 via NIM produced inline-text tool-call dialects in production; self-host trajectory test: 65–68% right-tool, 40–44% full chains | Reasoning always on at max default; extreme provider variance (AA: TTFA 13–93s across 22 providers); slowest + least reliable NIM brain |
| **Mistral Large 4** (NIM) | **26** (high) | 1M (AA measured ~524K on preview) | ~90 tok/s median, TTFT ~2.4s, TTFA 24.3s | NIM: 96.0% but 12.7 tok/s, 21.8s replies | Established function-calling model | Verbose (200M output tokens per AA index run); slow on NIM free specifically |
| **Nemotron 3.5 Super VL** (NIM + OR free) | **14** | 1M (text+image+doc+video) | Median provider ~423–451 tok/s, TTFA 9.4s | NIM: 99.4%, 137 tok/s · OR free: 103 tok/s, 99.90% avail; **TeamDay best-in-test 20/20, all task types passed** | Tools + JSON-schema response format; flawless in TeamDay free test | Modest raw intelligence (AA v5 14) — a reliability pick, not a brilliance pick |
| **Nemotron 3 Ultra 550B** (NIM + OR free) | **12** (was ~48 on **v4** — do not compare) | 1M per NVIDIA/OR; **AA measured 262K configured window** — unresolved discrepancy | TTFA **3.56s**, 4.8 min/task (among the fastest per-task on v5) | NIM: 96.3%, 5.6s, 50 tok/s · OR free: 45 tok/s, 98.76% avail; TeamDay 20/20 passed | τ²-Bench Telecom 83.3%; TeamDay: every formatting/tool/coding task passed | **Structured-output retry storms in some harnesses: CodeRabbit measured 36.5 retries/review vs 0.3 baseline**; in OR router test it twice returned empty messages on tool requests; no `response_format` on OR free route |
| **DeepSeek V4.1 Flash** (NIM only) | **32** (max) | 1M | TTFA 41.6s max / 0.92s non-reasoning (DeepSeek API) | NIM: **10.5% success, ~216s replies, 1.8 tok/s** | Strong on its own API | On NIM free it is effectively **not served** — a catalog listing, not a usable model |
| **Gemma 4 31B** (NIM + OR free) | **4.0–4.4** (v4-era "39" is stale) | 262K (vision, native function calling) | ~35 tok/s, TTFT ~1.0s | NIM: 32.5% · OR free: **0/20 answered** in TeamDay test (upstream 429s) despite 99.48% "availability" | Native function calling per Google | Weak on v5; free routes unreliable on both platforms |
| **Laguna XS 2.1** (NIM) | No AA Index score found | 262K, text-only | — | NIM: **99.6%, 1.7s replies, 110 tok/s** | Vendor: SWE-bench Verified 70.9%, Terminal-Bench 2.0 37.5% (Poolside's own harness); native interleaved reasoning between tool calls | Coding specialist, small (33B/3B active) — not a general brain; vendor-only benchmarks |
| **Nemotron 3.5 Lightning** (NIM + OR free) | **6** | 1M | — | NIM: 75.9%, 166 tok/s · OR free: 114 tok/s, 0.49s latency | Tools yes; **no `response_format`** on OR free | TeamDay: answered 20/20 but passed only 12/20 — reasoning burned the whole token budget on JSON tasks with no parseable output. Aux only, never a brain |
| **Nemotron 3 Nano Omni 30B** (NIM + OR free) | Not scored (small) | 256K, multimodal | — | NIM: 99.6%, 109 tok/s | Correct tool calls in OR router test | Vision/fast aux, not a brain |
| **Qwen (any)** | Qwen3.8-27B: 20 (v5, xhigh) | — | — | **No free route exists**: OR free Qwen dropped 2026-10-06; no Qwen chat model on NIM free | — | Unreachable with your keys — exclude |
| **Llama (any current)** | — | — | — | Only Llama 3.2 Vision lingers on NIM (90B: 20.9% success); Llama 4 dropped 2026-07-27; 3.3-70B returns 410 | — | Dead routes — exclude |

Model pages/AA sources: Kimi https://artificialanalysis.ai/models/ (v5.0.1/v5.0.2 listings via https://gpuwerk.com/blog/open-weight-model-leaderboard/, read 2026-11-07) · GLM-5.3-Flash https://artificialanalysis.ai/models/glm-5-3-flash · MiniMax https://artificialanalysis.ai/models/minimax-m3-1-flash + https://www.benchleader.com/compare/minimax-m3-1-flash-vs-minimax-m4 · Nemotron Ultra https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b · Super VL https://artificialanalysis.ai/models/nemotron-3-5-super-vl · DeepSeek https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 · ERNIE https://artificialanalysis.ai/models/ernie-5-5-flash · Laguna https://ollama.com/library/laguna-xs-2.1 · Nemotron Ultra retry data via https://howweuseai.org/danger-index/systems/nvidia-nemotron-3-ultra.html

---

## 5. Synthesis: recommended chain (NIM free + OpenRouter free only)

**Design rules applied:** (a) NIM carries the load — it has no daily request cap, only the ~40 RPM account ceiling; (b) OpenRouter free is a scarce reserve (50/day unless your account has ≥$10 lifetime purchases — check `/api/v1/key` before relying on it), so OR legs sit late in the chain where they're reached rarely but are on *different infrastructure*; (c) adjacent legs never share a model family or a queue; (d) every leg is a model that measurably answers on its free route.

### Main chain
| # | Route + model | Why here |
|---|---|---|
| 1 | **NIM `minimaxai/minimax-m3.1-flash`** | Best joint capability×speed that you have *personally verified* (~1.9s in your probe; Dracon 92.2%, fast first token). AA v5 29, 1M context, multimodal, agent-tuned. **Set reasoning effort low/medium** — its AA TTFA of ~60s is an artifact of default max effort; reasoning cannot be disabled. |
| 2 | **NIM `thinkingmachines/inkling-2-small`** | Highest AA v5 score (31) among models that are actually reliable on NIM: 98.3% probe success, 3.3s replies, 66.8 tok/s, 1M context, multimodal, RL-trained inside agent harnesses. Different lab, different queue from MiniMax — a MiniMax queue outage doesn't touch it. New (2026-11-09), so watch it; the probe data is strong. |
| 3 | **NIM `nvidia/nemotron-3-ultra-550b-a55b`** | The dependability anchor: 96.3% on NIM, flawless tool/formatting/coding results in TeamDay's independent test, fast AA time-to-first-answer (3.56s). AA v5 intelligence is only 12, so it sits below the two stronger models — but when both are queued out, Ultra is the leg most likely to answer *correctly*. Keep prompts' structured-output demands simple (its retry-storm failure mode) and note the 262K-vs-1M context discrepancy before feeding it very long contexts. |
| 4 | **OpenRouter `nvidia/nemotron-3.5-super-vl:free`** | First non-NIM leg: different platform, best availability of any free model tested anywhere in this research (99.90% 3-day availability; TeamDay 20/20 with every task type passed; 103 tok/s). Same model family as nothing above it except a distant cousin of #3, and it brings full vision. Costs OR daily budget only when legs 1–3 have all failed — which is exactly what the reserve is for. |
| 5 | **OpenRouter `baidu/ernie-5.5-flash-preview:free`** | The most uncorrelated leg available to you: Baidu Qianfan infrastructure, AA v5 31 (ties Inkling), 233+ tok/s on AA's panel, 99.64% availability, tools + structured outputs, 1M context. If NVIDIA's entire free fleet is having a bad day, this is the leg that still works. |
| 6 | **NIM `moonshotai/kimi-k3.1-pro`** | Demoted, not deleted. It remains the capability ceiling by a wide margin (AA v5 46–47) for the rare hard problem worth a 2-minute wait — but only as a last resort, with Hermes' timeout for this leg set generously (its streams can legitimately run minutes, and die at 300s). Never let it gate the chain again. |

*Alternate for slot 2/3 if Inkling misbehaves in your harness:* NIM `stepfun-ai/step-5-preview` (AA v5 ~29, 88.6% probe success) or, for coding-heavy workloads, NIM `poolside/laguna-xs-2.1` (99.6% success, 110 tok/s, vendor SWE-bench Verified 70.9%; 262K context, text-only).

### Changes from your current chain
- **GLM-5.3-Flash: removed entirely** (was fallback #1). 52% probe success, ~140s replies, always-on max reasoning, family history of tool-call dialect breakage on NIM. It was adding minutes of latency in front of your working models.
- **Kimi K3.1 Pro: #1 → #6.** Capability kept, queue risk quarantined.
- **MiniMax-M3.1-Flash: #3 → #1; Nemotron 3 Ultra stays mid-chain but is now reached in seconds, not after two timeouts.** Your OpenRouter Nemotron Ultra leg is replaced by Super VL (faster, more available, vision-capable, and *not* the same model as NIM leg #3 — your old chain's last two legs were the same model on two routes to the same NVIDIA host, i.e. correlated).

### Auxiliary slots
- **Vision:** NIM `nvidia/nemotron-3.5-super-vl-120b-a12b` (99.4% probe success, 137 tok/s, 1M context, image/doc/video). Backup: NIM `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` (99.6%, 109 tok/s).
- **Context compression / title generation / approval / other fast aux:** NIM `poolside/laguna-xs-2.1` (99.6%, 110 tok/s) or NIM `nvidia/nemotron-3.5-bolt-e4b` (100% probe success, 90.5 tok/s) — both answer essentially always, which matters more for aux than brilliance. `nvidia/nemotron-3.5-lightning-30b-a3b` is the fastest raw option (166 tok/s NIM; 114 tok/s and 0.49s latency via OR free) but at 75.9% 30-day NIM success and with a demonstrated habit of burning token budgets without producing parseable JSON, use it only where a failed aux call is cheap and retried.

### Avoid as agent brains (with reasons)
- **GLM-5.3-Flash** — §1: slowest + least reliable NIM brain, tool-format risk.
- **DeepSeek V4.1 Flash on NIM** — 10.5% probe success; the listing is decorative. (Its AA v5 32 is real but unreachable with your keys.)
- **Gemma 4 (either size) on either free route** — AA v5 only ~4; 32.5% on NIM; 0/20 answered on OR free in independent testing.
- **Nemotron 3.5 Lightning as a brain** — AA v5 6; fails structured-output tasks by reasoning past the token cap.
- **Particle-1 (OR free)** — 58.68% availability; down half the time.
- **gpt-oss-20b, Muse Glimmer, Llama 3.2 90B Vision on NIM** — 19.7% / 40.3% / 20.9% probe success.
- **Anything listed in `/v1/models` but 404ing** (e.g. Kimi K2.6, Nemotron 3 Super 120B) and any model past its NVIDIA end-of-life date (410 Gone).
- **`openrouter/free` as a primary** — random model selection includes weak models; keep as manual desperation option only.

### Operational notes for the two pools
- **NIM:** budget the whole deployment as one ~40 RPM account, not 3×40. Spread load across *models* (parallel aux calls on Laguna/Bolt don't touch the brain models' queues). Expect free-endpoint quality to vary by hour; the Dracon-style pattern (large models queue worst at peak) argues for keeping the heavyweight Kimi leg last.
- **OpenRouter:** check `free_model_daily_requests` on your key today. If `limit` reads 50, treat OR legs as emergency-only (positions 4–5 are calibrated for that). Failed requests count against the daily quota, so don't let Hermes retry-storm an OR leg. Send `require_parameters: true` on OR requests so tool parameters are never silently dropped. Note OR free Nemotron Ultra lacks `response_format` — another reason Super VL is the OR leg and Ultra is not.
- **Hermes fit:** both providers are native Hermes providers (`nvidia` with `NVIDIA_API_KEY`, base `https://integrate.api.nvidia.com/v1`; `openrouter` with `OPENROUTER_API_KEY`) — https://hermes-agent.nousresearch.com/docs/integrations/providers. Hermes' ~11 auxiliary slots are independently configurable per provider/model/timeout, so the aux assignments above need no chain changes.

---

## Could not verify / open questions
1. **Whether your OpenRouter account is on the 50/day or 1,000/day tier** — depends on its lifetime credit purchases, which only your key can reveal (`GET /api/v1/key`). The chain above is calibrated to work at 50/day; at 1,000/day, legs 4–5 could safely move earlier.
2. **NIM daily cap:** one tracker claims 10,000 requests/day per account; NVIDIA's FAQ and other trackers mention no daily cap. Unresolved — flagged, not relied on.
3. **NIM 40 RPM granularity:** majority evidence says per-account across models; one June-2026 community test claims per-model 429 tracking. The 503 queue layer is per-model regardless, so the recommendation is the same under both readings.
4. **Nemotron 3 Ultra context:** 1M (NVIDIA + OpenRouter listings) vs 262K configured window measured by Artificial Analysis. Unresolved; the report flags it where it matters (leg #3).
5. **Dracon probe column semantics:** success % and throughput are as published by the probe; reply-time figures are the probe's median full-reply times for its ~120-word prompt — not comparable to AA's reasoning-inclusive TTFA figures, and the report never mixes the two in one number.
6. **Inkling 2 Small longevity:** released 2026-11-09; its free listings on both platforms are less than a month old and free rosters rotate in weeks. Re-validate all model IDs monthly.
7. Whether your 3 NIM keys / 6 OR keys sit on single accounts or several: the mission describes key counts, not account counts. All multi-key conclusions assume one account per pool (the usual case); OpenRouter states its global governance applies even across accounts, and NVIDIA's ceiling is described per personal account.

## Sources (selected, with dates)
- NVIDIA NIM FAQ (40 RPM, no per-token billing): https://build.nvidia.com/skills (FAQ text via search index) · mirrors https://agentdeals.dev/vendor/nvidia-nim (2026-11-25), https://byoklist.com/guides/nvidia-api-key (2026-11-24)
- NIM limits/multi-key: https://forums.developer.nvidia.com/t/request-for-nvidia-nim-api-rate-limit-increase-40-200-rpm/369798 · https://freellmapi.co/nvidia-nim-rate-limit (checked 2026-12-04) · https://forums.developer.nvidia.com/t/request-for-nim-api-rate-limit-increase-40-200-rpm-for-game-development-agent-workflow/391090 · https://github.com/herzxxvi/hermes-skill-9router/blob/HEAD/skills/account-provisioning/references/nvidia-nim-provider.md (contesting per-model claim, Jun 2026 tests)
- Queue mechanics: https://docs.nvidia.com/dynamo/v1.1.0/components/router/configuration-and-tuning · https://docs.nvidia.com/nim/ingestion/image-ocr/latest/use-the-api.html
- Kimi failure modes: https://forums.developer.nvidia.com/t/high-latency-and-frequent-timeouts-on-free-endpoint-moonshotai/kimi-k3.1-pro/390430 · https://novita.ai/compare/kimi-k3-1-pro-vs-deepseek-v4-1-flash (AA data retrieved 2026-11-25)
- NIM probe (30d to 2026-12-05 05:26 UTC): https://dracon.uk/ai-hub/nim?range=30d · NIM callable roster: https://mvalentsev.github.io/awesome-free-ai-coding/providers/nvidia-nim/ (probed 2026-12-04)
- GLM tool-format incident: https://git.pandem.fr/outage.sh/FreeLLMapi/commits/commit/9c19374af6f565496c2ef53e81a2091be685cacb/server · GLM NIM docs: https://docs.nvidia.com/nim/large-language-models/2.1.4/get-started/advanced/get-started-glm-5.3-flash
- OpenRouter limits/multi-key: https://www.teamday.ai/blog/openrouter-free-model-limits-2026 (tested 2026-11-15) · https://resettoken.com/openrouter/ · https://klymentiev.com/blog/openrouter-free-tier (2026-11-28) · https://www.datastudios.org/post/openrouter-api-key-free-limits-free-routes-paid-access-and-byok (2026-11-16) · https://github.com/cheaper-inference/OmniRoute/issues/6842
- OpenRouter free reliability tests: https://www.teamday.ai/blog/free-openrouter-models-benchmark-2026 (Oct 28–Nov 6, 2026) · https://www.teamday.ai/blog/openrouter-free-router-2026 (2026-11-11) · https://www.ayautomate.com/blog/openrouter-free-models (2026-11-03)
- OpenRouter routing: https://openrouter.ai/blog/insights/model-routing/ · https://dev.agent.space/blog/openrouter-provider-routing
- OpenRouter free model pages (live 2026-12-05): https://openrouter.ai/nvidia/nemotron-3.5-super-vl:free · https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free · https://openrouter.ai/nvidia/nemotron-3.5-lightning:free · https://openrouter.ai/baidu/ernie-5.5-flash-preview:free · https://openrouter.ai/google/gemma-4-31b-it:free · https://openrouter.ai/particle-ai/particle-1:free · roster https://mvalentsev.github.io/awesome-free-ai-coding/providers/openrouter-free/ (2026-12-04)
- Artificial Analysis (all v5.0.1/v5.0.2 unless noted): https://artificialanalysis.ai/models/glm-5-3-flash · https://artificialanalysis.ai/models/minimax-m3-1-flash · https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b · https://artificialanalysis.ai/models/nemotron-3-5-super-vl · https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 · https://artificialanalysis.ai/models/ernie-5-5-flash · v5 methodology/shifts https://capitalandcompute.net/blog/artificial-analysis-index-v5-which-models-dropped/ · leaderboard snapshot https://gpuwerk.com/blog/open-weight-model-leaderboard/ (2026-11-07) · MiniMax AA figures via https://www.benchleader.com/compare/minimax-m3-1-flash-vs-minimax-m4 (data as of 2026-12-04)
- Hermes providers/aux: https://hermes-agent.nousresearch.com/docs/integrations/providers

---

## ERRATA (2026-12-05, operator correction + per-key verification)

The report above assumed the operator's keys sat on one account per provider and flagged that assumption as unverified. The operator corrected it: **each key is a separate account**, on both providers. Verified per key on 2026-12-05:

- NVIDIA: 3 keys = 3 separate accounts, each with its own ~40 RPM ceiling. Key rotation genuinely adds rate-limit headroom. The report's per-model global queue finding is unaffected (fleet capacity, not an account limit).
- OpenRouter: 6 keys = 6 separate accounts. Key 1's account is on the 1,000 free requests/day tier (is_free_tier=false, $15.10 lifetime usage). Keys 2–6 are separate free-tier accounts at ~$0 lifetime usage = 50 free requests/day each. Total ≈ 1,250 free requests/day across separate buckets.

Conclusions that change: "multiple keys do not multiply throughput" is wrong for this setup with respect to per-account rate limits and daily quotas. Conclusions that stand: the NIM per-model queue, the model success-rate ordering, the OpenRouter single-upstream finding, and the recommended chain.
