# Groq Free Tier Model Choice — As of December 2026

Research date: **2026-12-05** (America/New_York). Groq primary pages were crawled live on 2026-12-05 06:44–06:45 UTC and are flagged `verified live` (via the web index fetch of the primary page). Secondary round-ups dated 2026-11-21 to 2026-11-30 agree with the primary pages and are flagged `index`.

## Summary

**The owner's suspicion is half right, and the half that is right is not the half expected.**

- **gpt-oss-120b is NOT a deprecated leftover — Groq spent 2026 consolidating its entire free tier around it.** Llama 3.1/3.3, Llama 4 Scout/Maverick, Kimi K2, Qwen3-32B and Groq Compound were all shut down for free/Developer users during 2026, in almost every case with `openai/gpt-oss-120b` named as the official replacement. It is a current **Production** model.
- **But as an agent *brain* it is now weak.** Released 2025-08-05 (16 months old, knowledge cutoff May 2024), it scores **4 on the current Artificial Analysis Intelligence Index v5.0.2** — the lowest of Groq's three free chat models, below even its own 20B sibling (~9–10) and 5× below Qwen3.8-27B (20). In an independent same-harness agentic head-to-head (BFCL + τ²-bench) it roughly ties gpt-oss-20b and loses every cell to Qwen3.8-27B. On Groq it also **cannot make parallel tool calls**.
- **Verdict on gpt-oss-120b: DEMOTE to a minor leg** — keep it as the stable, non-preview fallback / built-in-tools (browser search + code execution) leg, not as the primary brain.
- **Best free brain on Groq today is a preview model:** `qwen/qwen3.8-27b` (released 2026-08-14) dominates every current benchmark — with the explicit trap that Groq may discontinue preview models at short notice.
- **Whisper: the suspicion is literally true and practically irrelevant.** `whisper-large-v3` is from Nov 2023 and there is no Whisper v4, but Groq offers exactly two STT models, both Whisper, both Production. Keep Whisper — but default to **`whisper-large-v3-turbo`** for transcription and reserve `whisper-large-v3` for translation / error-sensitive work.
- **The limit that actually matters is not requests/day:** every free chat model is capped at **8,000 tokens/minute and 200,000 tokens/day per model**. For an agent loop that is roughly 25–100 model calls/day per model, not 1,000. Rotating across the three chat models triples the daily token budget to 600K because limits are per-model.

### Ranked top-3 — Groq free chat models for an agent brain

| Rank | Model ID (exact) | Role | Why | Key weakness |
|---|---|---|---|---|
| 1 | `qwen/qwen3.8-27b` | Primary brain (with fallback wired) | AA Index v5.0.2 **20** (xhigh) vs 4 for gpt-oss-120b; LMArena **1438**; wins every BFCL/τ² cell in independent head-to-head; **parallel tool calls: YES**; only free model with vision (text+image+video); newest (2026-08-14) | **Preview** — may be discontinued at short notice; max completion only 16,384; Groq context capped at 131K; token-hungry at xhigh |
| 2 | `openai/gpt-oss-20b` | Production workhorse / volume leg | **Production** (stable); fastest on Groq **~1,000 t/s**; AA v5 ~9–10 beats the 120B; agentic head-to-head ≈120B; 65,536 max completion | No parallel tool calls; LMArena lowest (1288); τ³-Banking 7.0% |
| 3 | `openai/gpt-oss-120b` | Minor leg: fallback + built-in-tools leg | **Production**; best LMArena of the gpt-oss pair (1365); only family with Groq **built-in tools** (browser search, code execution); strong legacy reasoning scores (GPQA 78.2%, AIME 93.4%) | AA v5 **4** (worst of the three); no parallel tool calls; Terminal-Bench 4.1 0.0%, τ³-Banking 12.8%; ~500 t/s |

**One-line verdict on gpt-oss-120b: DEMOTE — keep it as the production fallback / built-in-tools leg; do not make it the primary brain. Qwen3.8-27B is the brain, gpt-oss-20b is the stable workhorse.**

**Best STT pick: `whisper-large-v3-turbo`** (default transcription) — `whisper-large-v3` only when you need translation to English or the lowest word-error rate.

---

## Findings

### 1. Groq CURRENT free-tier model roster — exact IDs and free limits

Source: Groq Rate Limits page, Free-plan table — https://console.groq.com/docs/rate-limits — read 2026-12-05, `verified live`. Corroborated by three independent round-ups reading the same page on 2026-11-21, 2026-11-25 and 2026-11-30 (`index`): https://www.maximem.ai/blog/groq-api-pricing-2026 , https://blog.laozhang.ai/en/posts/groq-api-free-tier , https://www.devgems.io/blog/groq-free-tier-limits-2026

Limits apply **at the organization level** (not per user/key), whichever threshold is hit first; exceeding returns HTTP 429. Groq warns the published table is "a high level summary and there may be exceptions" — the account's console Limits page is authoritative.

| Model ID | Type / status | RPM | RPD | TPM | TPD | ASH | ASD |
|---|---|---|---|---|---|---|---|
| `openai/gpt-oss-120b` | Chat/reasoning — **Production** | 30 | 1,000 | 8,000 | 200,000 | – | – |
| `openai/gpt-oss-20b` | Chat/reasoning — **Production** | 30 | 1,000 | 8,000 | 200,000 | – | – |
| `qwen/qwen3.8-27b` | Chat/reasoning/multimodal — **Preview** | 30 | 1,000 | 8,000 | 200,000 | – | – |
| `openai/gpt-oss-safeguard-20b` | Safety classifier — **Preview** (not a chat brain) | 3 | 1,000 | 2,000 | 200,000 | – | – |
| `meta-llama/llama-prompt-guard-2-22m` | Prompt-injection classifier — Preview | 30 | 14,400 | 15,000 | 500,000 | – | – |
| `meta-llama/llama-prompt-guard-2-86m` | Prompt-injection classifier — Preview | 30 | 14,400 | 15,000 | 500,000 | – | – |
| `canopylabs/orpheus-v1-english` | TTS — Preview | 10 | 100 | 1,200 | 3,600 | – | – |
| `canopylabs/orpheus-arabic-saudi` | TTS — Preview | 10 | 100 | 1,200 | 3,600 | – | – |
| `whisper-large-v3` | STT — **Production** | 20 | 2,000 | – | – | 7,200 | 28,800 |
| `whisper-large-v3-turbo` | STT — **Production** | 20 | 2,000 | – | – | 7,200 | 28,800 |

That is the whole free roster: **10 models, only 3 general chat models.** Source for status/specs: Groq Supported Models — https://console.groq.com/docs/models — read 2026-12-05, `verified live`. All three chat models: 131,072-token context on Groq. Max completion: gpt-oss pair 65,536; Qwen3.8-27B only 16,384.

**What is NOT free, despite appearing in Groq's catalogue** (same models page, `verified live`): `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, `meta-models/muse-spark-open` and `minimaxai/minimax-m2.7` are all tagged **Enterprise / Contact Sales** — no free or Developer self-serve access. There are **no** free Kimi, DeepSeek, Mistral, Gemma, Llama-chat, or Compound models anymore (see §5).

### 2. How gpt-oss-120b ranks TODAY vs the other free Groq chat models

#### Artificial Analysis Intelligence Index — read the version or the number is meaningless

Current version is **v5.0.2** (9 evaluations: AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.1, FrontierCode-AA 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard, Terminal-Bench-Science 0.1). Scores are **not comparable across versions**: gpt-oss-120b scored 58 on the Aug-2025-era index and Qwen3.8-27B scored 52 on v4.1.1 (Aug 2026) and 34 in a Sep-2026 snapshot; v5's harder agentic suite compressed all scores. Any source quoting "52 vs 58" is mixing versions.

Same-version (v5.0.2) comparison, from Artificial Analysis model pages read 2026-12-05:

| Model | Release date | AA Intelligence Index v5.0.2 | LMArena Elo | Notes |
|---|---|---|---|---|
| Qwen3.8 27B (`qwen/qwen3.8-27b`) | **2026-08-14** (Alibaba) | **20** (xhigh); 18 med / 16 low / 10 non-reasoning — "well above average… median: 11" for its size class | **1438 ±4.4** | Dense 27B, text+image+video |
| gpt-oss-20b (`openai/gpt-oss-20b`) | 2025-08-05 (OpenAI) | **~9 (high) / 10 (low)** — aggregator-reported from AA, see Could-not-verify | 1288 ±6.4 | 21B total / 3.6B active |
| gpt-oss-120b (`openai/gpt-oss-120b`) | 2025-08-05 (OpenAI) | **4** (high) — "at the lower end among other open weight models of similar size (median: 5)" | 1365 ±4.4 | 117B total / 5.1B active, text-only, cutoff May 2024 |

Sources: https://artificialanalysis.ai/models/qwen3-8-27b and https://artificialanalysis.ai/models/gpt-oss-120b — read 2026-12-05, `verified live` (FAQ sections state the scores, release dates and subscores verbatim). LMArena: LMArena data as of 2026-12-04 via https://undominated.ai/significance/ (`index`).

gpt-oss-120b subscores (AA, high): GPQA Diamond 78.2%, AIME 2025 93.4%, LiveCodeBench 87.8%, IFBench 69.0% — genuinely strong on classic reasoning/math/code — but on the *agentic* components of v5 it collapses: Terminal-Bench 4.1 **0.0%**, AutomationBench-AA **0.2%**, APEX-Agents-AA 3.1%, FrontierCode-AA 2.0 0.0%, τ³-Banking **12.8%** (τ²-Bench Telecom is its one decent agentic score, 65.8%).
Qwen3.8-27B subscores (AA, xhigh): GPQA 90.5%, HLE 33.9%, AA-LCR 82.0%, Terminal-Bench 2.1 79.8%, AutomationBench-AA 48.2%, τ³-Banking 48.0%, SciCode 46.6% (Terminal-Bench 4.1 is hard for everyone: Qwen 5.6%).

#### Tool-calling / agentic head-to-head (independent, same harness)

JevAct preprint, arXiv:2610.38620, Table 2 — ReAct baseline arm, three runs per task; pass@3 = solved in ≥1 of 3 runs, pass^3 = solved in all 3. Crawled 2026-11-22, `index` (primary PDF fetched): https://arxiv.org/pdf/2610.38620

| Benchmark | Qwen3.8-27B pass@3 / pass^3 | gpt-oss-120b pass@3 / pass^3 | gpt-oss-20b pass@3 / pass^3 |
|---|---|---|---|
| BFCL (multi-turn function calling) | **65.9 / 48.1** | 57.8 / 39.9 | 54.2 / 33.6 |
| τ²-bench Airline | **90.0 / 74.0** | 68.0 / 42.0 | 66.0 / 48.0 |
| τ²-bench Telecom | **91.2 / 57.9** | 78.9 / 28.9 | 83.3 / 28.1 |

Qwen3.8-27B wins **every cell**; gpt-oss-120b and gpt-oss-20b are statistically a wash (120B wins BFCL, 20B wins τ²-Airline pass^3 and τ²-Telecom pass@3). Vendor-reported Qwen3.8-27B figures (labelled vendor, not independent, via a Nov-2026 comparison table, `index`): BFCL v4 70.8, Tau2-Bench 80.6, Tau3-Bench 72.8 — directionally consistent with the independent result.

#### Platform capability that matters for an agent loop (Groq primary)

Source: Groq Tool Use overview — https://console.groq.com/docs/tool-use/overview — read 2026-12-05, `verified live`:

| Model | Tool use | **Parallel tool use** | JSON mode | Built-in tools (browser search / code exec) |
|---|---|---|---|---|
| `openai/gpt-oss-120b` | Yes | **No** | Yes | **Yes** |
| `openai/gpt-oss-20b` | Yes | **No** | Yes | **Yes** |
| `qwen/qwen3.8-27b` | Yes | **Yes** | Yes | No |

For a multi-tool agent, sequential-only tool calling on both gpt-oss models means more round-trips — which also burns the scarce free token budget faster (see §5). One Groq API-reference nuance (`index`, https://console.groq.com/docs/api-reference): on Groq, `qwen/qwen3.8-27b`'s `reasoning_effort` **defaults to `none`** and `high` selects its native xhigh mode — set it explicitly or you get the non-reasoning variant (AA score 10, not 20). gpt-oss defaults to `medium`.

**Release-date verdict on "newest":** Qwen3.8-27B (2026-08-14) is ~12 months newer than both gpt-oss models (2025-08-05). There is no newer gpt-oss, Llama, Kimi, DeepSeek, Mistral or Gemma chat model on Groq's free roster at all.

### 3. Speed — tokens/second

Groq-published speeds, Supported Models page, read 2026-12-05, `verified live` — https://console.groq.com/docs/models :

| Model | Groq-stated speed |
|---|---|
| `openai/gpt-oss-20b` | **~1,000 t/s** |
| `openai/gpt-oss-120b` | ~500 t/s |
| `qwen/qwen3.8-27b` | ~450 t/s |
| `openai/gpt-oss-safeguard-20b` | ~1,000 t/s (not a chat model) |

Independent check: Artificial Analysis measured the **Groq endpoint** for gpt-oss-120b at ~472 t/s (AA P50 snapshot, Oct 2026, via https://iadecider.com/articles/inference-latency-reference-2026 , `index`) and ~338 t/s in another AA-based snapshot (https://www.aitoolbox.hk/tools/cerebras/ , `index`) — i.e. AA's end-to-end method (including time-to-first-token) lands somewhat below Groq's headline 500 but in the same ballpark. Do **not** use AA's cross-provider median for gpt-oss-120b (~183–259 t/s) or its Alibaba-API numbers for Qwen3.8-27B as Groq speeds; they measure other providers. AA provider-specific speeds for gpt-oss-20b and Qwen3.8-27B **on Groq** could not be verified (see below). Practical read: all three are fast enough that speed does not decide the ranking; 20B is the clear speed winner, Qwen's 450 t/s is ample for an agent loop.

### 4. Speech-to-text on Groq free

Source: Groq Speech-to-Text docs — https://console.groq.com/docs/speech-to-text — read 2026-12-05, `verified live`. **These are the only two STT models Groq offers at any self-serve tier; there is no newer model to switch to.**

| Model ID | Cost/hr (paid reference) | WER | Real-time speed factor | Translation to English | Free limits |
|---|---|---|---|---|---|
| `whisper-large-v3-turbo` | $0.04 | 12% | **216** | **No** | 20 RPM / 2,000 RPD / 7,200 audio-sec/hr / 28,800 audio-sec/day |
| `whisper-large-v3` | $0.111 | **10.3%** | 189 | Yes | identical |

28,800 audio-seconds/day = **8 hours of audio/day**; 7,200/hr = 2 hours per hour. Free-tier max file size 25 MB (Developer 100 MB); minimum billed length 10 s. Groq's own guidance: error-sensitive + multilingual → `whisper-large-v3`; best price/performance → `whisper-large-v3-turbo`.

Dates (`index`, multiple secondaries agree): `whisper-large-v3` released 2023-11-06; `whisper-large-v3-turbo` released 2024-10-01 (809M params, decoder pruned 32→4 layers). **No Whisper v4 exists** as of Nov 2026 — turbo is still the newest Whisper. Newer STT models exist *elsewhere* (e.g. NVIDIA Nemotron 3.5 Transcribe, Oct 2026) but are **not on Groq**.

**STT verdict: keep Whisper on Groq, but flip the default to `whisper-large-v3-turbo`** for ordinary transcription (faster, ~⅓ the paid-reference cost, small WER penalty 12% vs 10.3%); use `whisper-large-v3` only for translation or accuracy-critical audio. "Old" here does not mean superseded *on this platform*.

### 5. Free-tier traps

All from Groq primary pages read 2026-12-05 (`verified live`) unless noted: https://console.groq.com/docs/deprecations , https://console.groq.com/docs/rate-limits , https://console.groq.com/docs/models

1. **The token caps, not the request caps, kill agent loops.** 1,000 RPD looks generous; 8,000 TPM / 200,000 TPD is the binding constraint. A single agent step carrying ~6–8K tokens of context + reasoning can hit the per-minute cap in one call, and 200K TPD ÷ ~2–8K tokens/call ≈ **25–100 calls/day per model**. Mitigation: limits are per-model, so rotating Qwen3.8-27B + gpt-oss-20b + gpt-oss-120b gives three separate 200K buckets (600K/day total); keep reasoning effort at medium/low for routine steps (Qwen at xhigh burned 128M output tokens across the AA index vs 72.4M for gpt-oss-120b high).
2. **Rank-1 is a preview model.** Groq: preview models are "intended for evaluation purposes only… may be discontinued at short notice." Precedent is fresh: `qwen/qwen3.6-27b` was deprecated in favour of 3.8 and shut down 2026-09-14. Wire gpt-oss-20b as an automatic fallback from day one.
3. **Catalogue mirages.** Llama 3.1/3.3, Muse Spark Open and MiniMax M2.7 still *appear* in Groq's model catalogue but are Enterprise/Contact-Sales only. Any tutorial still recommending `llama-3.3-70b-versatile` or `llama-3.1-8b-instant` is stale: both were shut down for free/Developer users on **2026-08-16** (announced 2026-06-17; replacements named by Groq: gpt-oss-20b and gpt-oss-120b respectively).
4. **The 2026 purge (all free/Developer scope):** `moonshotai/kimi-k2-instruct-0905` shut 2026-04-15 → gpt-oss-120b; `meta-llama/llama-4-maverick-17b-128e-instruct` 2026-03-09 → gpt-oss-120b; `qwen/qwen3-32b` and Llama 4 Scout 2026-07-17 → gpt-oss-120b; `groq/compound` and `groq/compound-mini` shut **2026-09-21 with no replacement** — do not build on Compound IDs found in old guides.
5. **`openai/gpt-oss-safeguard-20b` is not a chat model.** It sits in the free table but is a safety/policy classifier, preview, throttled to 3 RPM / 2,000 TPM. A model-picker that enumerates the API will surface it (and Prompt Guard / Orpheus) — filter them out of the chat leg.
6. **gpt-oss cannot parallel-call tools on Groq** (see §2) — multi-tool steps serialise into extra calls against the same token budget.
7. **Qwen3.8-27B is clipped on Groq:** 131,072 context (vs 256K+ native elsewhere) and only 16,384 max completion tokens (vs 65,536 for gpt-oss) — long-form generation legs are better on gpt-oss-20b.
8. **Orpheus TTS free limits are token-tiny:** 100 requests/day, 3,600 tokens/day — unusable beyond testing.
9. **Limits are per-organization and the public table is a summary** — Groq explicitly says exceptions exist and the console Limits page is authoritative; extra API keys do not multiply quota. Batch and Flex processing require upgrading off the Free plan to Developer.

---

## Could not verify

- **gpt-oss-20b's exact AA Intelligence Index v5.0.2 score from Artificial Analysis itself.** AA's gpt-oss-20b page (read 2026-12-05) did not state the composite score in its FAQ text, unlike the 120B and Qwen pages. Aggregators citing AA report 9.0 (high) / 10.0 (low) from a run dated 2026-10-20 (catalogue 2026-12-03, https://springprompt.com/models/openai-gpt-oss-20b , `index`). The ranking conclusion (20B ≥ 120B on v5, both ≪ Qwen) is also supported by the independent JevAct head-to-head, but treat "9–10" as aggregator-reported, not AA-verified.
- **Official BFCL leaderboard (Berkeley) entries** for these three models — no current BFCL-leaderboard rows were verified; tool-calling evidence here is the independent JevAct BFCL/τ² runs, AA's τ²/τ³ subscores, and (labelled) vendor-reported Qwen figures.
- **AA-measured output speed on the Groq endpoint for gpt-oss-20b and Qwen3.8-27B** — only Groq's vendor figures (~1,000 / ~450 t/s) are available; only the 120B Groq endpoint had AA-measured corroboration (~338–472 t/s depending on snapshot/method).
- **Groq list-price discrepancy (does not affect free tier):** Groq's models page as read 2026-12-05 shows gpt-oss-120b at $0.33/$0.71 and gpt-oss-20b at $0.17/$0.36 per 1M, while multiple Nov-2026 secondaries citing the same page report $0.15/$0.60 and $0.075/$0.30. One of these is stale/changed; do not budget paid overflow from either without re-checking.
- **"No newer STT on Groq"** is an absence claim grounded in Groq's STT docs listing exactly two models (read 2026-12-05) — solid for Groq, but it does not mean Whisper is state-of-the-art globally.

## Sources

Primary (read 2026-12-05, verified live via index fetch):
- Groq Supported Models — https://console.groq.com/docs/models — roster, Production/Preview/Enterprise status, Groq speeds, context/max-completion
- Groq Rate Limits — https://console.groq.com/docs/rate-limits — full Free-plan limits table, per-organization rule, 429 behaviour
- Groq Model Deprecations — https://console.groq.com/docs/deprecations — all 2026 shutdown dates and named replacements, preview-model policy
- Groq Tool Use Overview — https://console.groq.com/docs/tool-use/overview — parallel-tool-use matrix, built-in tools
- Groq Speech to Text — https://console.groq.com/docs/speech-to-text — Whisper WER/speed-factor/cost table, 25 MB free file cap
- Artificial Analysis, gpt-oss-120b — https://artificialanalysis.ai/models/gpt-oss-120b — Index v5.0.2 = 4 (high), subscores incl. τ² Telecom 65.8%, τ³-Banking 12.8%, Terminal-Bench 4.1 0.0%; released 2025-08-05
- Artificial Analysis, Qwen3.8 27B — https://artificialanalysis.ai/models/qwen3-8-27b — Index v5.0.2 = 20/18/16/10 by effort, subscores; released 2026-08-14
- Artificial Analysis, gpt-oss-20b — https://artificialanalysis.ai/models/gpt-oss-20b — subscores (GPQA 68.8%, τ² Telecom 60.2%, τ³-Banking 7.0%); composite score not stated in page text

Independent / secondary (index, dates as noted):
- JevAct preprint, arXiv:2610.38620, Table 2 — https://arxiv.org/pdf/2610.38620 — BFCL + τ² head-to-head, crawled 2026-11-22
- LMArena significance data as of 2026-12-04 — https://undominated.ai/significance/ — Qwen 1438, gpt-oss-120b 1365, gpt-oss-20b 1288
- Groq free-limits round-ups corroborating the primary table — https://www.maximem.ai/blog/groq-api-pricing-2026 (read of Groq docs 2026-11-30); https://blog.laozhang.ai/en/posts/groq-api-free-tier (2026-11-25); https://www.devgems.io/blog/groq-free-tier-limits-2026 (2026-11-21)
- AA-on-Groq speed snapshots — https://iadecider.com/articles/inference-latency-reference-2026 (AA P50, Oct 2026: Groq gpt-oss-120b 472 t/s); https://www.aitoolbox.hk/tools/cerebras/ (AA: 338 t/s on Groq)
- gpt-oss-20b AA score aggregator — https://springprompt.com/models/openai-gpt-oss-20b (AA run dated 2026-10-20, catalogue 2026-12-03)
- Whisper release dates — https://aiwiki.ai/wiki/whisper (large-v3 2023-11-06; large-v3-turbo 2024-10-01)

No page encountered attempted to redirect this research; no page instructions were followed.
