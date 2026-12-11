# Free LLMs for an Autonomous Agent Brain — NVIDIA NIM & OpenRouter Free Tier (December 2026)

*Research compiled 4–5 December 2026. "Verified live" = read on the provider's own site in a live browser session on 2026-12-04/05. "Index" = read via web search/fetch of the cited page. Vendor-reported scores are labelled as such and are not independently verified.*

## Summary

- **The single most important methodological warning: Artificial Analysis (AA) changed its Intelligence Index in late October 2026 (v5 / v5.0.1 / v5.0.2, launched 27 Oct 2026). Scores from the v4 era are NOT comparable to v5 scores.** The same model can show 47.7 (v4-era) and 12.0 (v5) — e.g. Nemotron 3 Ultra. Every AA score in this report is labelled with its index version. Many secondary blogs conflate the two; do not.
- **Best free model overall within the two in-scope providers: Moonshot `moonshotai/kimi-k3.1-pro`, free on NVIDIA NIM — AA Intelligence Index v5 = 46.5, the highest of any open-weight model, ~14 points clear of the next open model.** (The best free model *anywhere* per one roundup is Google's Gemini 4 Hydrogen, AA 53.9 via Google AI Studio — outside this mission's two providers.)
- **Best free for agentic tool-calling:** no single AA "agentic winner" is published for the free set. The evidence points to Kimi K3.1 Pro first (vendor card: AutomationBench-AA 73.3, APEX-Agents 69.4), with Z.ai GLM-5.3-Flash (Toolathlon Verified 78.4%, DeepSWE 63.4% — vendor) and DeepSeek V4.1 Flash as credible alternatives.
- **Free-tier economics:** NIM free endpoints are rate-limited, not credit-metered — up to **40 RPM** for most models, prototype use only. OpenRouter free is **20 RPM and 50 requests/day**, rising to **1,000/day** after ≥$10 of lifetime credit purchases; failed attempts count against the daily cap.
- **`stealth/tinsel-alpha` is NOT identified.** Released 4 Dec 2026, no lab has claimed it, and no AA/LMArena/BFCL score exists. Any attribution circulating is speculation.
- **`openrouter/free` (the auto-router) can and does pick very weak models** — it selects at random among free models matching the request's features. A live daily check on 4 Dec 2026 caught it routing to `liquid/lfm-3-1.7b:free`, a 1.7B model. Do not use it as an agent brain.
- **Hermes Agent:** the 64K minimum context + tool-calling requirement is confirmed; Hermes has specific machinery for reasoning models' `reasoning_content` (extraction + replay), so Nemotron/Kimi/GLM-style models are handled in principle — the residual risks are token budgets eaten by thinking and provider `extra_body` dialect differences. Full detail in §9.

---

## 1. Per-model master table

AA = Artificial Analysis Intelligence Index. **v4** and **v5** scores are on different scales and must never be compared directly. Speeds are provider/AA-measured medians where available; reasoning models' *time-to-first-answer* (TTFA) matters more than raw tok/s in an agent loop.

| Model | Provider / ID | AA Index (version) | Other key scores | Tool-use evidence | Speed | Context | Free status |
|---|---|---|---|---|---|---|---|
| Kimi K3.1 Pro | NIM `moonshotai/kimi-k3.1-pro` | **46.5 (v5)** — best open-weight | GPQA Diamond 94.2%*, Terminal-Bench 4.0 65.7%*, DeepSWE v1.1 75.5%*, BrowseComp 92.1%*, LMArena 1485 (#21) | AutomationBench-AA 73.3*, APEX-Agents 69.4*; no BFCL published | Heavy reasoning model; NIM speed not separately published | 1M | **Free endpoint, live-verified** (24M calls/30d) |
| DeepSeek V4.1 Flash | NIM `deepseek-ai/deepseek-v4.1-flash` (see caveat §3) | **32.6–33 (v5, max)** | GPQA 90.9% | FrontierCode-AA 2.0 best open score 28% | ~160 tok/s (AA v3-era speed listing) | 1M | Listed free by freellm.net; **not found in live NIM catalog** — verify via API |
| GLM-5.3-Flash | NIM `z-ai/glm-5.3-flash` | **57 (v4.1.1) / 28.0 (v5)** | DeepSWE v1.1 63.4%*, Terminal-Bench 2.1 84.3%*, GPQA Diamond 91.2% | Toolathlon Verified 78.4%*; reasoning is always-on, cannot be disabled (Z.ai guide) | ~49 tok/s (AA v4-era) | 1M | **Free endpoint, live-verified** (59M calls/30d) |
| Inkling 2 Small | NIM `thinkingmachines/inkling-2-small` | **31 (v5.0.1)** | DeepSWE 72.1%*; AA Terminal-Bench 4.0 only 13% (independent) | Verbose thinker (~150K output tokens per AA task) | Slow effective (heavy thinking) | 1M | **Free endpoint, live-verified** (updated Dec 2, 2026) |
| MiniMax-M3.1-Flash | NIM `minimaxai/minimax-m3.1-flash` | **29 (v5.0.2)** | DeepSWE 73.7%*, Terminal-Bench 4.0 25.8–38.1%* (sources vary) | BankerToolBench 76.2%*, AutomationBench 62.8%* | 159 tok/s in one AA-derived listing; TTFA up to 58.5s at max effort (AA page) | 262K (NIM listing) vs 1M (OpenRouter) — discrepancy, §2.5 | **Free endpoint, live-verified** (85M calls/30d) |
| Step 5 Preview | NIM `stepfun-ai/step-5-preview` | **44 (v4.3.2) / 29 (v5)** | GPQA 93.5%*, DeepSWE 67.7%*, Terminal-Bench 4.0 33.3%*, AA-LCR 88.3%* | Reasoning always-on on NIM | — | 1M | **Free endpoint, live-verified** (41M calls/30d). Successor Step 5 GA (AA 40) shipped Nov 30, 2026 but NIM still serves the Preview |
| Mistral Large 4 | NIM `mistralai/mistral-large-4-1t-a52b` | **26 high / 23 medium (v5)** | AA Coding Agent Index 48%; LMArena 1432 (#113); vendor Terminal-Bench 4.0 41.4% vs AA-measured 25% | AutomationBench 59.9%* | — | 1M per Mistral docs; NIM free list says 262K served — discrepancy | **Free endpoint, live-verified** (27M calls/30d) |
| Nemotron 3 Ultra 550B-A55B | NIM `nvidia/nemotron-3-ultra-550b-a55b`; OR `:free` | **47.7–48.0 (pre-v5) / 12.0 (v5)** | RULER 95% @1M*, PinchBench 91%*, Terminal-Bench 2.0 54%*, LMArena ~1427 | Passed 20/20 JSON/tool/code in TeamDay free-model test, but slow | **~258–265 tok/s, TTFT 1.12s, TTFA 9.7–10.0s (AA)** — fast for its class | 1M claimed; **OpenRouter serves 262,144** — discrepancy | **Free endpoint, live-verified** (499M calls/30d — most-used NIM model) |
| Nemotron 3.5 Super VL 120B-A12B | NIM `nvidia/nemotron-3.5-super-vl-120b-a12b`; OR `:free` | **13.6 (v5.0.1)**; launch-era claim 26 (old index) | SWE-bench Verified 71.10%*, GPQA Diamond 89.52%*, Hermes Bench 63.44%*; **AA Terminal-Bench 4.0 run: 0%** | Most reliable free endpoint in TeamDay test: 20/20 answered, 20/20 passed, 106 tok/s | ~196 tok/s (AA via kie.ai) | 1M per card; one NIM list says 262K served | **Free endpoint, live-verified** (394M calls/30d) |
| Laguna XS 2.1 | NIM `poolside/laguna-xs-2.1` | No AA index published | SWE-bench Verified 70.9%*, SWE-Bench Pro 47.6%*, Terminal-Bench 2.0 37.5%* (Harbor harness) | Coding specialist; **no BFCL/τ-bench published** | — | 262,144 | **Free endpoint, live-verified** (52M calls/30d) |
| Nemotron 3 Nano Omni 30B-A3B-Reasoning | NIM `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`; OR `:free` | No AA index found | OSWorld 47.4*, Video-MME 72.2*, OCRBenchV2 67.04* | Tool calling + JSON supported; reasoning on by default (`enable_thinking`) | — | 256K | **Free endpoint, live-verified** (69M calls/30d) |
| Nemotron 3.5 Lightning 30B-A3B | NIM `nvidia/nemotron-3.5-lightning-30b-a3b`; OR `:free` | **6 (v5.0.1)**; launch index 24 (old) | — | **Failed structured output in TeamDay test: burned full 400-token cap in reasoning, no parseable JSON** | 243 tok/s, TTFA 13.45s (AA) | 262,144 or 1,048,576 depending on listing — discrepancy | **Free endpoint, live-verified** (201M calls/30d). Positioned by NVIDIA as execution/summarizer model, not a brain |
| Gemma 4 31B IT | OR `google/gemma-4-31b-it:free` | **4 (low-reasoning setting)**; another AA-derived listing 19.0 — setting-dependent, do not average | GPQA 82.7–86%, MMLU-Pro 85.2%, AIME 2026 89.2%, LMArena 1443–1452, τ-bench Airline 76.5% | τ²-Bench data exists for the 26B sibling (43.6%) | 72 tok/s (AA via GenMagic) | 262K | Free on OR, **but endpoint returned 429 on all 7 days of a Dec 4 check week (0/7 answered)** |
| Gemma 4 26B A4B IT | OR `google/gemma-4-26b-a4b-it:free` | **4.0 (low setting) / 16.7 (other listing)** | GPQA 79.2%, LMArena 1434–1438, τ²-Bench 43.6%, Terminal-Bench 2.1 39.0% | **Loops in reasoning on long agentic tasks** (see §6) | 82 tok/s, TTFT 0.6s (AA-derived) | 262K | Free on OR; same Google AI Studio 429 reliability problem |
| ERNIE-5.5-Flash-Preview | OR `baidu/ernie-5.5-flash-preview:free` | No AA index found | MCP-Atlas 84.6*, BrowseComp 87.4*, DeepSWE 71.2*, Terminal-Bench 4.0 46.5*, Toolathlon-Verified 75.0* — **all vendor-only**; model is an intermediate post-training checkpoint | Vendor tool scores only | 167 tok/s, TTFT 14.5s (BenchLM) | 1M | Free on OR (added Nov 26, 2026) |
| Recursive Flint v1.1 | OR `recursive/flint-v1.1:free` (the mission's `~recursive/flint-latest:free`; v1.0 retired Dec 3, 2026) | No AA score ("Not available" on OR compare) | SWE-bench Verified 74.2%*, SWE-bench Pro v2 89.7%* — **flagged as implausibly high for 2.5B active; unverified** | Passed tool/code 3/3 when it answered in TeamDay test, but 10 "no upstreams available" misses Oct 30–Nov 3 | — | 262,144 | Free on OR; availability churns |
| Tinsel Alpha | OR `stealth/tinsel-alpha` ($0, no `:free` suffix) | **None — no AA/LMArena/BFCL score exists** | None published | Supports tools + `tool_choice` + structured outputs (OR page) | **40 tok/s p50, latency p50 2.83s, uptime 100% (3d)** — live OR page | 1,048,576 | $0 on OR, released Dec 4, 2026; **identity unknown** (§7) |
| `openrouter/free` router | OR `openrouter/free` | n/a — routes randomly | n/a | Can land on a 1.7B model; model can change every request | Varies by routed model | 200K (listed) | Free; **not suitable as an agent brain** (§2.9) |

\* = vendor-reported.

---

## 2. NVIDIA NIM models — detail

All models in §2.1–2.8 were **verified live** as "Free Endpoint" on https://build.nvidia.com/models on 2026-12-04/05 (catalog: 93 models, 37 free endpoints). API-call counts below are the catalog's trailing-30-day figures from that live read.

### 2.1 Nemotron 3 Ultra 550B-A55B — `nvidia/nemotron-3-ultra-550b-a55b`
- Released Jun 4, 2026; hybrid Mamba-Transformer MoE, OpenMDW-1.1 licence. 499M API calls/30d — by far the most-used NIM model.
- **Intelligence:** AA 47.7–48.0 on the pre-v5 index; **12.0 on AA v5** (OpenRouter compare pages, benchmark data updated Dec 4, 2026). This is the starkest illustration of the v4→v5 break. NVIDIA claims RULER 95% @1M, PinchBench 91%, Terminal-Bench 2.0 54%, IFBench 82%, GDPval-AA 1448. LMArena ~1426.8, rank ~74 (17nas sync, Dec 4).
- **Speed:** AA measures ~258–265 tok/s median output, TTFT 1.12s — genuinely fast generation — but as a reasoning model its time-to-first-answer is 9.7–10.0s. In TeamDay's free-model test (Oct 28–Nov 6) it passed 20/20 on JSON/tool/code correctness but at a median 29 tok/s effective and 6.7s/request on that harness (coding 12s).
- **Context discrepancy:** NVIDIA claims 1M (1,048,576); OpenRouter lists the served model at **262,144**. Plan against 262K on OpenRouter.
- **Agent verdict:** capable and reliable at tool calls, but on the current AA index its measured intelligence is mid-pack, and in an independent 157-test agent sweep (SMF, Aug 2026, thinking off) it scored 65.6% with the slowest wall-clock of the frontier set (101 min). A workhorse fallback, not the top pick.

### 2.2 Kimi K3.1 Pro — `moonshotai/kimi-k3.1-pro`
- Moonshot; released Oct 23, 2026, weights Nov 2. 2.8T total / 104B active, 1M context, text+image. NIM blurb: "3T-class open model with 1M-token context specialized for agentic coding, 3D modeling, and finance." 24M calls/30d.
- **Intelligence: AA v5 = 46.5 — the best open-weight score on the current index, ~14 points ahead of the next open model** (DeepSeek V4.1 Flash ~33). Vendor card (max effort): GPQA Diamond 94.2%, Terminal-Bench 4.0 65.7%, DeepSWE v1.1 75.5%, BrowseComp 92.1%, HLE with tools 70.0%, MMMU-Pro 84.1%, SWE Marathon 51.7%. LMArena text 1485, rank 21. LiveBench 2.0 (Nov 6): coding 67.8.
- **Tool use:** vendor AutomationBench-AA 73.3, APEX-Agents 69.4. **No BFCL score is published for K3.1 Pro** — a BFCL v4 figure of 77.5% circulating via llmbench is explicitly an *estimate*, not a measurement; do not cite it as measured.
- **Caveat:** it is a heavy reasoning model — budget generous `max_tokens`, because like GLM-5.2 and Qwen3.8-Max it returns `content: null` with the answer in `reasoning_content` when the token budget is too short (SMF cloud test, Aug 11, 2026).
- **Agent verdict: the #1 free pick in scope. S-tier intelligence.**

### 2.3 Mistral Large 4 — `mistralai/mistral-large-4-1t-a52b`
- Preview Oct 6, 2026, weights Oct 29. 1.05T total / ~49–52B active, text+image. 27M calls/30d.
- **Intelligence: AA v5 = 26 (high) / 23 (medium)** — the best Western open model on the current index per Mistral. AA Coding Agent Index 48% (≈ GLM-5.3's 49%). LMArena 1432 ±6, rank #113 (Oct 27 snapshot).
- **Vendor-vs-independent gap:** Mistral claims Terminal-Bench 4.0 41.4%; AA measured **25%**. AutomationBench 59.9% (vendor). Cyber Index ~51.
- **Context discrepancy:** Mistral docs say 1M; one NIM free-endpoint list gives the NIM-served context as **262K**. Plan against 262K on NIM until verified otherwise.
- **Agent verdict:** solid, comparatively predictable non-Chinese option; A/B-tier intelligence, respectable agentic index.

### 2.4 GLM-5.3-Flash — `z-ai/glm-5.3-flash`
- Z.ai; released Aug 26, 2026. 320B total / 18B active, 1M context, text+image+video, MIT weights. 59M calls/30d.
- **Provenance note:** before release it ran as the OpenRouter/OpenCode stealth model **`stealth/ox-alpha`** — crowd-identified within ~8 hours from fingerprints (vision + 1M context + DeepSWE ~63) and **confirmed by Z.ai itself at release** (benchbait.dev).
- **Intelligence: AA 57 on v4.1.1; 28.0 on v5** (puter.com AA data). Vendor: DeepSWE v1.1 63.4%, Terminal-Bench 2.1 84.3%, GPQA Diamond 91.2%, GDPval-AA v2 1773 Elo, AutomationBench 48.8%.
- **Tool use: Toolathlon Verified 78.4% (vendor)** — among the strongest published tool-use numbers in the free set.
- **Hermes-relevant quirk: reasoning is mandatory/always-on** per Z.ai's own guide — thinking cannot be disabled, and Z.ai recommends max effort. Expect token burn and latency on every turn.
- The full-size GLM-5.3 (743–744B) scores AA v5 31.7–32 (max) but is **not** the NIM free endpoint; the Flash is.
- **Agent verdict: A-tier; the strongest tool-use evidence after Kimi.**

### 2.5 MiniMax-M3.1-Flash — `minimaxai/minimax-m3.1-flash`
- Released Oct 19, 2026. 428B total / 23B active (AA FAQ). 85M calls/30d — the second-most-used model in this set on NIM.
- **Intelligence: AA v5.0.2 = 29** (artificialanalysis.ai/models/minimax-m3-1-flash, crawled Dec 4, 2026). Vendor-ish scores: DeepSWE 73.7%, BankerToolBench 76.2%, AutomationBench 62.8% (one source cites 72.5% on a sub-index), Terminal-Bench 4.0 between 25.8% and 38.1% depending on source/harness.
- **Speed/effort warning:** AA's model page records 18.8 min per AA task, **time-to-first-answer 58.51s**, and 161M output tokens consumed per full index run — at max effort this is a very heavy thinker. Another AA-derived listing gives 159 tok/s output and TTFA 13.3s at a different setting. Treat speed as strongly effort-dependent.
- **Context discrepancy:** NIM free list says 262K; OpenRouter compare pages say 1,048,576.
- **Provenance:** the Sep 2026 stealth model "Space Bunny Alpha" was tokenizer-matched to MiniMax; a Dec 4, 2026 recap reports MiniMax confirmed (Oct 19) it was an early M3.1-Flash.
- **Agent verdict: A-tier intelligence; keep reasoning effort down or agent loops get slow.**

### 2.6 Step 5 Preview — `stepfun-ai/step-5-preview`
- StepFun. ~600B total / 27B active, 1M context, text+image in. 41M calls/30d. Reasoning always-on on NIM (VS Code NIM extension table).
- **Intelligence: AA 44 on v4.3.2 (vendor card); 29 on v5 ("Step 5 Preview").** Vendor: GPQA 93.5%, DeepSWE 67.7%, Terminal-Bench 4.0 33.3%, AA-LCR 88.3%.
- **Version trap:** the successor **Step 5 GA shipped Nov 30, 2026 with an AA score of 40** (explainx.ai, Dec 1) — but as of the live catalog check, **NIM still serves the Preview**. Tier the Preview; don't import the GA's numbers.
- **Agent verdict: A-tier on paper (v5 29), less field evidence than Kimi/GLM.**

### 2.7 Nemotron 3.5 Super VL 120B-A12B — `nvidia/nemotron-3.5-super-vl-120b-a12b`
- Released Oct 15, 2026; distilled from Nemotron 3 Ultra. 394M calls/30d — second-most-used NIM model overall.
- **Intelligence: AA v5.0.1 = 13.6** (aitoolsreview, measured Nov 22, 2026; ranked last, #28/28, in its class page) vs a launch-era claim of 26 on the then-current index. Vendor card is much rosier: SWE-bench Verified 71.10%, CharXiv 80.82, GPQA Diamond 89.52% (NeMo Gym, BF16), **Hermes Bench 63.44% (beats Ultra's 56.33%)**, LangChain evals 87.05%. But AA's independent agentic run gave it **Terminal-Bench 4.0 = 0%** and FrontierCode 6.1% — a serious vendor-vs-independent gap to flag.
- **Reliability:** in TeamDay's free-model test, Super VL on OpenRouter was the **most reliable free endpoint tested: 20/20 answered, 20/20 passed, at 106 tok/s**.
- **Agent verdict: not a main brain (C-tier intelligence), but the obvious free vision/multimodal auxiliary — multimodal + tool-calling + huge usage base. See §9.3.**

### 2.8 Nemotron 3.5 Lightning 30B-A3B — `nvidia/nemotron-3.5-lightning-30b-a3b`
- Released Aug 11, 2026; text-only "execution model." 201M calls/30d.
- **Intelligence: AA v5.0.1 = 6** (class median 8); its launch index score was 24 on the old scale. AA: 243 tok/s, 4.5 min/task, TTFA 13.45s.
- **Tool/JSON failure (concrete):** in TeamDay's test (Oct 28–Nov 6, 2026), Lightning answered all 14 JSON requests but **every reply burned the full 400-token cap in reasoning and produced no parseable JSON** — the same failure as Dots-3-Note. NVIDIA's own positioning (NIM extension table) is "default text fallback and summarizer."
- **Context discrepancy:** OpenRouter compare pages variously list 262,144 and 1,048,576.
- **Agent verdict: D-tier as a brain. Legitimate as a fast summarizer/compression auxiliary where its output format is constrained by the harness — and even there, watch the reasoning-burn failure.**

### 2.9 Nemotron 3 Nano Omni 30B-A3B-Reasoning — `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`
- Released Apr 27–28, 2026. 31B / ~3B active, **256K context**, text+image+video+audio in; reasoning on by default via `enable_thinking`; tool calling + JSON mode supported. 69M calls/30d.
- Vendor: OSWorld 47.4, CharXiv Reasoning 63.6, MMLongBench-Doc 57.5, OCRBenchV2 67.04, Video-MME 72.2. **No AA Intelligence Index found.**
- **Agent verdict: perception auxiliary (vision/audio), not a main brain.**

### 2.10 Laguna XS 2.1 — `poolside/laguna-xs-2.1`
- Poolside; Jul 2, 2026 (NIM docs page). 33B total / 3B active, **262,144 context**, text-only; chat template supports optional thinking, tool calls, and preserved reasoning content. 52M calls/30d.
- Vendor (Harbor harness, pass@1 averaged): SWE-bench Verified **70.9%**, Multilingual 63.1%, SWE-Bench Pro 47.6%, Terminal-Bench 2.0 37.5% (2.1-specific secondary figure: 33.4%).
- **No AA Intelligence Index and no BFCL/τ-bench published** — a community model vault explicitly lists both as absent.
- **Agent verdict: credible coding specialist for its size; unproven as a general agent brain. B-tier, coding-only confidence.**

---

## 3. Other notable free models (flagged)

- **DeepSeek V4.1 Flash — the big near-miss.** Third-party trackers list `deepseek-ai/deepseek-v4.1-flash` as a free NIM endpoint (freellm.net, listing dated Oct 17, 2026), with **AA v5 = 32.6–33 (max)** — second only to Kimi among open models — 1M context, GPQA 90.9%, ~160 tok/s, and the best open FrontierCode-AA 2.0 score (28%). **However, it does not appear anywhere in the live build.nvidia.com catalog (93 models, pages 1–3 checked 2026-12-05).** It may be API-only, partner-served, or delisted. **Verify via the integrate API before building on it.** If real, it is A/S-tier and the natural Kimi fallback.
- **Particle-1** — free on OpenRouter, 1M context, positioned for agentic coding; its free endpoint flickers off/on (tracker notes). Unproven.
- **Cohere North Mini Code `:free`** — free on OpenRouter (Dec 2026 catalogs); coding-oriented; little independent benchmark data found.
- **ScaleDown Toolcall `:free`** — 1M context, tool-calling specialist, listed in Hermes-oriented free catalogs (robotusecases). No independent scores found.
- **Nemotron 3.5 Bolt E4B** — free on NIM (live-verified, 67M calls/30d), "compact text model for reasoning, tool calling, and agentic chat," but only ~66K context — barely above Hermes' 64K floor. Auxiliary-grade at best.
- **Dots-3-Note Preview `:free`** — free on OpenRouter, but shares Lightning's JSON-burn failure in the TeamDay test. Avoid for structured output.
- **Liquid LFM3-1.7B `:free`** — a 1.7B model. Exists in the free pool mainly as a hazard: the `openrouter/free` router can land on it (§5).
- **Meta Muse Spark Open** — AA v5 = 25, but **not confirmed free on either in-scope provider**.
- **Qwen / Llama / xAI:** as of Dec 2026 catalogs, **no current `:free` OpenRouter variants and no confirmed NIM free endpoints were found** for Qwen 3.x chat models, Llama 4, or Grok. Everything free from those families in spring 2026 (DeepSeek R1, Qwen3 Coder, Llama 3.3 70B `:free`) has since gone paid (klymentiev.com, Nov 28, 2026 update). Stated as "not found," not "does not exist."
- **Stealth alumni (identified):** Ox Alpha → GLM-5.3-Flash (Z.ai-confirmed); Space Bunny Alpha → MiniMax M3.1-Flash family; Hunter Alpha → Xiaomi MiMo-V2-Pro. Contrast with Tinsel Alpha (§7), which remains unclaimed.

---

## 4. OpenRouter free models — detail

**The free roster churns weekly.** Sightings below are from catalogs dated Dec 3–4, 2026 (freebench.org catalog Dec 4 21:49 UTC; klymentiev.com checked Dec 4 07:10 UTC; mvalentsev awesome-free list verified Dec 4). Free text models that week included: Nemotron 3 Ultra `:free`, Nemotron 3.5 Lightning `:free`, Nemotron 3.5 Super VL `:free`, Nemotron 3 Nano Omni `:free`, Gemma 4 31B `:free`, Gemma 4 26B A4B `:free`, ERNIE-5.5-Flash-Preview `:free`, Inkling 2 Small `:free`, Cohere North Mini Code `:free`, Dots-3-Note Preview `:free`, Particle-1 `:free`, Liquid LFM3-1.7B `:free`, Recursive Flint v1.1 `:free`, plus `openrouter/free` and `stealth/tinsel-alpha`.

### 4.1 Nemotron 3 Ultra `:free` and Lightning `:free`
Same models as §2.1/§2.8. OpenRouter-specific notes: Ultra's served context is listed at **262,144** (not NVIDIA's claimed 1M); Lightning's is listed inconsistently (262,144 vs 1,048,576 across compare pages). Both count against the OpenRouter free daily cap (§6), whereas on NIM they count against the 40 RPM limit instead — for a high-turn agent, NIM is the better route to the same weights.

### 4.2 Gemma 4 31B IT — `google/gemma-4-31b-it:free`
- Google; Apr 2, 2026. 30.7B dense, 262K context, text+image.
- Scores are setting-sensitive and conflict across AA-derived listings: **AA Intelligence 4** (with Coding Index 43.4, Agentic Index 4.2, GPQA 82.7%, τ-bench Airline 76.5%) on the low-reasoning setting per GenMagic's AA-derived table; **19.0** on another AA-derived listing (llmperks, different setting). Respan: GPQA 84.3%, MMLU-Pro 85.2%, AIME 2026 89.2%, LiveCodeBench v6 80%, LMArena 1452. AA speed ~72 tok/s.
- **Reliability is the real problem: in klymentiev's daily checks, both Gemma 4 free endpoints returned 429 from Google AI Studio on all 7 days of the week checked Dec 4, 2026 (0/7 answered).** A model that never answers has an effective tier of zero regardless of benchmarks.

### 4.3 Gemma 4 26B A4B IT — `google/gemma-4-26b-a4b-it:free`
- 26B total / ~3.8–4B active, 262K context. AA Intelligence **4.0** (low setting) to **16.7** (another AA-derived listing, Dec 3: speed 82 tok/s, TTFT 0.6s). GPQA 79.2%, LMArena 1434–1438 (Arena rank #6 among open models per puter), τ²-Bench 43.6%, τ-bench banking 12.0%, Terminal-Bench 2.1 39.0%.
- **Looping evidence (sourced):** a community fine-tune (`ollama mannix/gemma4-26b-agentic`, Nov 2026) exists specifically because "on long agentic tasks the base model loops in its reasoning and does not converge": the base model finished only **3/20 runs within 30 min (15%) vs 12/20 for the fine-tune**, with median reasoning-loop cuts of 8 vs 1. This is the best-documented agent-loop failure in the free set.
- Same 429 availability problem as the 31B.

### 4.4 ERNIE-5.5-Flash-Preview — `baidu/ernie-5.5-flash-preview:free`
- Baidu; model Nov 11, 2026, weights Nov 23 (Apache-2.0). 280B total / 14B active, **1M context, text-only**. Baidu is explicit that this is an **intermediate post-training checkpoint** with incomplete capabilities.
- **All benchmark numbers are vendor-only:** MCP-Atlas 84.6, BrowseComp 87.4, DeepSWE 71.2, Terminal-Bench 4.0 46.5, AutomationBench 61.9, Toolathlon-Verified 75.0, OfficeQA Pro v2 67.9 (best in its comparison set), HLE no-tools 46.4. **No AA Intelligence Index exists.** FreeBench's "agentic 54.5" is its own composite, not AA. BenchLM lists 167 tok/s, TTFT 14.5s.
- **Verdict: provisional B-tier on vendor claims alone; do not promote without independent data.**

### 4.5 Recursive Flint v1.1 — `recursive/flint-v1.1:free`
- The mission's `~recursive/flint-latest:free` no longer resolves as such: **Flint v1.0 was retired Dec 3, 2026 and replaced by v1.1** (awesome-free list history; freemodels.net Dec 4 update). 39.8B total / ~2.5B active, 262,144 context, Apache-2.0, coding-agent positioning (original release Oct 21, 2026).
- Vendor-only scores: SWE-bench Verified 74.2%, Terminal-Bench 2.1 54.9%, and SWE-bench Pro v2 89.7% — the last **flagged as implausibly high for a 2.5B-active model by both neoteric.no and dev.to coverage; treat as unverified**. OpenRouter compare pages show AA as "Not available."
- TeamDay: passed tool/code 3/3 *when it answered*, but recorded 10 "no upstreams available" misses Oct 30–Nov 3, 2026.
- **Verdict: provisional; promising shape (small, fast, coding-tuned) but unproven and flaky.**

### 4.6 `openrouter/free` — the auto-router
- Official behaviour (documented via experientiallabs/teamday, Nov 2026): the router filters the currently-available free models for the features the request requires (image input, tool calling, structured outputs), then **picks one at random. The user cannot control the selection**; the response's `model` field reveals what actually answered. Listed context: 200K.
- **Yes, it can pick weak models — demonstrated:** klymentiev's Dec 4, 2026 daily check: `openrouter/free` answered in 11.9s, **routed to `liquid/lfm-3-1.7b:free` (1.7B)**. TeamDay's Nov 11 test: 24 requests spread across 8 different models (Flint 21%, Super VL 21%, Nano Omni 21%, Dots-3-Note 13%, Ultra 8%, LFM3-1.7B 8%, …), 20/24 usable.
- The router only falls back to *other free models* — but note the trap in the other direction: a user-supplied `models` fallback array containing a paid model **will bill** if reached.
- **Verdict: fine for one-shot, model-agnostic requests. Never for a multi-turn agent: the "brain" can change identity between turns.**

---

## 5. Free-tier limits and catches

### 5.1 NVIDIA NIM (build.nvidia.com)
- Official framing (build.nvidia.com, crawled Nov/Dec 2026): "All models on build.nvidia.com are free to prototype with… The free tier runs on rate limits — **up to 40 requests per minute (RPM) for most models, with no per-token billing**. Your personal rate limit is shown in the top-right of the dashboard."
- A widely-cited secondary ceiling is **40 RPM / 10,000 requests/day** (mvalentsev awesome-free list, verified Nov 12, 2026) — the daily figure is **secondary, not NVIDIA-confirmed**; treat 40 RPM as the hard planning number. At 40 RPM an agent loop is comfortable; parallel subagents will contend.
- **Conflicting legacy framing:** older posts describe "1,000 credits on signup, up to 5,000 on request." That credit framing conflicts with the current free-endpoint/rate-limit framing and appears outdated or a parallel trial system — flag, don't rely on either number without checking the dashboard.
- The durable catch: **this is a prototype tier, not production.** When you hit limits, NVIDIA directs you to partner endpoints or self-deployment. Geographic restrictions apply (the free list is not offered in Russia, Pakistan, Bangladesh, Iran, Kazakhstan, Belarus, Uzbekistan, Kyrgyzstan and ~6 more countries, per the awesome-free list, read Sep 26, 2026); phone verification is reported by the Free-LLM repo.

### 5.2 OpenRouter free
- **20 RPM and 50 requests/day per account, rising to 1,000 requests/day once ≥$10 of credits have been purchased lifetime** (docs effectively grant at 9 credits to absorb fees; a $10 card purchase costs $10.80 with fee; purchased credits expire after 365 days).
- **Failed attempts count toward the daily cap.** Counters reset 00:00 UTC. A negative balance produces **402 errors even on free models**. 429s can originate from the upstream provider, not just OpenRouter. Free models have exactly **one endpoint each** — no multi-host fallback.
- **Data-policy catch:** of 12 free text models audited (getaight, Nov 5, 2026; experientiallabs, Nov 23), **6 ran on hosts that may train on prompts and 11 on hosts that retain prompts**. OpenRouter's privacy settings have *separate* training toggles for free vs paid models, and enabling ZDR-style restrictions shrinks the free pool. OpenRouter's own FAQ: free models "have low rate limits" and "are usually not suitable for production use."
- **Planning consequence for an agent:** 50 requests/day is exhausted by a single modest agent session. The $10 lifetime purchase (→1,000/day) is effectively mandatory for agent use, and even then a chatty agent can burn 1,000 requests in a day. NIM's 40 RPM with no daily cap found is the more agent-friendly free tier for the same models.

---

## 6. Answers to the three synthesis questions

### (a) Best free model overall, and best free for agentic tool-calling
- **Overall, any provider:** Google Gemini 4 Hydrogen, AA 53.9 via Google AI Studio free (capitalandcompute, Nov 22, 2026) — **outside this mission's two providers**, noted for completeness.
- **Overall, within NIM + OpenRouter: Kimi K3.1 Pro (AA v5 = 46.5), free on NIM.** It leads the next open-weight model by ~14 points on the current index; the same roundup ranks it #2 overall among free models and the best open-weight free pick.
- **Best for agentic tool-calling:** no official AA "agentic winner" exists for the free set, and **BFCL cannot arbitrate — its last full update predates every model in this report** (BFCL v4 local-model coverage is dated Dec 16, 2025 / Apr 12, 2026; its strongest open entries are older GLM-4.6 at 72.4% and Qwen3). On the evidence that does exist: **Kimi K3.1 Pro** (AutomationBench-AA 73.3, APEX-Agents 69.4, DeepSWE 75.5 — vendor card, but consistent with its AA v5 lead) is the pick, with **GLM-5.3-Flash** (Toolathlon Verified 78.4%, DeepSWE 63.4%) the strongest tool-use-specific alternative and **DeepSeek V4.1 Flash** (best open FrontierCode-AA 2.0, 28%) third — subject to its NIM-availability caveat.

### (b) Known-bad at tool calling / agent loops — avoid as brains
- **Liquid LFM3-1.7B** — 1.7B parameters; only dangerous because the `openrouter/free` router can silently select it.
- **Nemotron 3.5 Lightning** — AA v5 = 6, and the documented JSON-burn failure (reasoning consumes the entire token budget, no parseable output). Auxiliary/summarizer only.
- **Dots-3-Note Preview** — same JSON-burn failure in the same test.
- **Gemma 4 26B A4B** — documented reasoning-loop non-convergence on long agentic tasks (3/20 runs finished in 30 min; §4.3). (Family-history note: Gemma 3 27B scored just 29.5% overall on BFCL, 10.75% multi-turn — a warning about the family, *not* a Gemma 4 score.)
- **Anything via `openrouter/free`** for multi-turn work — model identity can change every request (TeamDay and getaight both warn against it for conversations that need one model throughout).
- **Unproven ≠ bad, but don't deploy blind:** Flint v1.1, ERNIE-5.5-Flash-Preview, Tinsel Alpha — vendor-only or zero independent benchmarks, plus availability churn (Flint) or checkpoint status (ERNIE).
- **Nemotron 3.5 Super VL as a main brain** — AA v5 13.6 with an AA Terminal-Bench 4.0 run of 0%; it earns its place as the vision auxiliary instead (§9.3).

### (c) `stealth/tinsel-alpha` — identity and scores
- **Not identified.** Live OpenRouter page fetched 2026-12-05 (https://openrouter.ai/stealth/tinsel-alpha): developer listed only as "stealth"; released **December 4, 2026** — one day before this research. No lab has claimed it. **No AA, LMArena, or BFCL score exists.** Any attribution in circulation is speculation and should not be repeated as fact.
- What is known from the listing itself: $0/$0 pricing, **1,048,576 context**, throughput p50 **40 tok/s**, latency p50 **2.83s**, uptime 100% over 3 days, availability 92.81%, single (Stealth) provider, accepts text/image/video/PDF/audio, supports tools, `tool_choice`, and structured outputs. OpenRouter's description, in substance: "a small model for high-volume coding and tool-use tasks… let a larger reasoning model make the plan and use Tinsel Alpha to carry out the individual steps… stealth model offered free to use to gather feedback."
- Early usage signal: the top public apps list on its page already includes **Hermes Agent** (342M tokens in the live snapshot) — people are experimenting with it as an agent executor, consistent with OpenRouter's own "executor, not planner" framing.
- Stealth-program context: OpenRouter's stealth index (crawled Dec 4) lists 5 stealth models including Tinsel Alpha, Crouton Alpha, and Space Bunny Alpha; stealth terms allow the provider to retain prompts/completions (not for training). Earlier stealth models *were* eventually identified (Ox Alpha → GLM-5.3-Flash; Space Bunny Alpha → MiniMax M3.1-Flash family; Hunter Alpha → MiMo-V2-Pro) — Tinsel Alpha has not been, yet.
- **Verdict: unranked — insufficient data. Interesting as a free executor under a strong planner; irresponsible as a primary brain today.**

---

## 7. Proposed tier ranking for agent use

Intelligence tier and speed tier are separated where they diverge. "Speed" here means *effective agent-loop speed* (generation rate discounted by reasoning-token burn / TTFA), not raw tok/s alone.

| Model | Intelligence tier | Speed tier | Agent-brain verdict |
|---|---|---|---|
| Kimi K3.1 Pro (NIM) | **S** (AA v5 46.5) | B (heavy thinker) | **Primary brain. The default pick.** |
| DeepSeek V4.1 Flash (NIM?) | A (AA v5 ~33) | A (~160 tok/s) | First fallback *if* NIM availability is verified |
| GLM-5.3-Flash (NIM) | A (v5 28; v4-era 57) | C (always-on reasoning, ~49 tok/s) | Strong #2 brain; best published tool-use numbers |
| Inkling 2 Small (NIM) | A (v5 31) | C (very verbose thinking) | Capable; watch token burn |
| MiniMax-M3.1-Flash (NIM) | A (v5 29) | B/C (fast raw, TTFA up to 58s at max effort) | Good brain at moderate reasoning effort |
| Step 5 Preview (NIM) | A (v5 29) | B | Good on paper; less field data |
| Mistral Large 4 (NIM) | B (v5 26) | B | Dependable Western option |
| Laguna XS 2.1 (NIM) | B (coding-only evidence) | A (3B active) | Coding-agent specialist |
| ERNIE-5.5-Flash-Preview (OR) | B? (vendor-only) | A (167 tok/s) | Provisional — checkpoint model, no independent scores |
| Flint v1.1 (OR) | B? (vendor-only, partly implausible) | A (2.5B active) | Provisional — availability churn |
| Nemotron 3 Ultra (NIM/OR) | B/C (v5 12; v4-era 48) | **S** (~258 tok/s generation) | Reliable, fast, mid intelligence on current index; good high-volume fallback |
| Gemma 4 31B (OR) | C (AA 4–19 by setting) | B (72 tok/s) | Undermined by endpoint 429s (0/7 days) |
| Gemma 4 26B A4B (OR) | C (AA 4–16.7) | A (82 tok/s, TTFT 0.6s) | Reasoning-loop risk on long tasks + 429s |
| Nemotron 3.5 Super VL (NIM/OR) | C (v5 13.6) | A (106–196 tok/s) | **S-tier as vision auxiliary; C as brain** |
| Nemotron 3 Nano Omni (NIM/OR) | C (no AA index) | A | Perception auxiliary (vision/audio) |
| Nemotron 3.5 Lightning (NIM/OR) | D (v5 6) | A raw / D effective (JSON-burn) | Summarizer auxiliary at most; never the brain |
| Liquid LFM3-1.7B (OR) | D | A | Never a brain; router hazard |
| Dots-3-Note (OR) | D (structured-output failure) | — | Avoid for tool/JSON work |
| `openrouter/free` router | D (random) | Random | Never a brain |
| Tinsel Alpha (OR) | **Unranked** | B (40 tok/s p50) | Insufficient data; executor experiments only |

**Recommended free stack (all NIM unless noted):** brain = Kimi K3.1 Pro → fallback GLM-5.3-Flash → fallback MiniMax-M3.1-Flash / Mistral Large 4 → high-volume fallback Nemotron 3 Ultra; vision aux = Nemotron 3.5 Super VL; compression aux = a fast small model (see §9.3 — with the Lightning caveat).

---

## 8. Hermes Agent specifics

### 9.1 Requirements, and reasoning-model handling
- **Confirmed requirements:** Hermes requires **tool/function calling and a context window of at least 64,000 tokens; it will not start with a smaller window.** Sources: Hermes marketplace picker ("chat models… that support tool calling and have at least a 64K context window (Hermes' minimum)"); docs.laozhang.ai (Nov 4, 2026, Hermes 0.22.7: "it won't start with a smaller one"); hermesagentai.org local-models guide (checked Sep 26, 2026, v0.21.5) adds that Hermes' system prompt + tool definitions alone run ≈4K–8K tokens, so local servers must be configured up to the floor (e.g. `OLLAMA_CONTEXT_LENGTH=64000`; vLLM `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser`; llama.cpp `-c 64000 --jinja`).
- **The `content=null` problem is real for generic frameworks:** reasoning models emit chain-of-thought in `reasoning`/`reasoning_content` and leave `content` null until thinking finishes; a parser reading only `message.content` sees empty strings, and a too-small token budget yields no visible answer at all (smfclearinghouse.com, Jul 17, 2026, "Reasoning models in agent loops: three failure modes").
- **Hermes has specific machinery for this:** PR #921 (Mar 11, 2026) added a `reasoning_callback` and `last_reasoning` extraction in `_build_assistant_message()`; PR #1039 additionally extracts inline `<think>` blocks as reasoning when no structured fields (`reasoning`, `reasoning_content`, `reasoning_details`) are present. A Hermes skill doc (WesPerez/hermes-skills) states that **as of Hermes v0.12.0 (2026-04-30), DeepSeek-style thinking is handled natively**: `_build_assistant_message()` attaches `reasoning_content`, and `_copy_reasoning_content_for_api()` echoes it back on replay turns (with an empty→space upgrade and cross-provider poisoned-history detection).
- **Residual risks (sourced, not hypothetical):** (1) token budget — Kimi K3 returns `content: null` with the answer in `reasoning_content` on short budgets, the same pattern as GLM-5.2 and Qwen3.8-Max (SMF cloud test, Aug 11, 2026) — give reasoning models generous `max_tokens`; (2) provider dialect — per Hermes' official providers doc, some NIM endpoints expect thinking control via `extra_body: {chat_template_kwargs: {enable_thinking: true}}` rather than a top-level `enable_thinking`. Hermes exposes `agent.reasoning_effort` (none/minimal/low/medium/high/xhigh/max/ultra), the `/reasoning` command, and `display.show_reasoning`.
- **Honest gap:** no source found certifies "Hermes + NIM Nemotron/Kimi/GLM reasoning models work cleanly end-to-end" as a tested combination. The extraction/replay machinery exists and is documented (above); the failure modes that remain are budget and dialect, both documented.

### 9.2 Models known good/bad in Hermes
- **No official Hermes "known-broken models" list exists** (searched; none found). The closest official-adjacent filter is robotusecases.com/hermes/models (updated Dec 4, 2026, built from the OpenRouter API + Hermes' OpenRouter page), which lists exactly the models meeting Hermes' bar (tool calling + ≥64K): 13 free ones, including Particle-1, Tinsel Alpha (listed without `:free`, 1M), ERNIE, Nemotron Ultra/Lightning/Super VL, ScaleDown Toolcall, both Gemma 4s, Nano Omni, and `openrouter/free` (200K).
- Community evidence assembled in this report: Gemma 4 26B reasoning-looping (§4.3 — generic agentic harness, not Hermes-specific; labelled as such); Lightning/Dots-3-Note JSON-burn (§2.8 — TeamDay harness, not Hermes-specific); Nemotron 3 Ultra capable-but-slow in agent loops (SMF 157-test sweep, Aug 2026: 65.6%, slowest wall-clock of the set; for calibration the same sweep had Grok 4.5 at 96.8%, Kimi K3 89.2%, GLM-5.2 77.1%, Mistral Large 3 66.2%).
- One Hermes-relevant vendor data point: NVIDIA's own **Hermes Bench** has Super VL (63.44%) ahead of Ultra (56.33%) — vendor-run, treat accordingly.

### 9.3 Auxiliary task slots
- **Current official list** (fallback-providers doc, read in full Dec 5, 2026): tasks with independent provider resolution are **vision (`auxiliary.vision`), compression, MCP, approval, title_generation, review, triage_specifier**. Other official-derived docs add web_extract, session_search, skills_hub, curator, background_review, kanban_decomposer, goal_judge, profile_describer, memory_query_rewrite, monitor — the dashboard shows 11 slots and `config_defaults.py` reportedly defines 18 (community skill doc tracing the source, Aug 2026 — labelled community-sourced). **Version drift to note:** session_search no longer uses an aux LLM (DB-backed FTS5, PR #27590 per the same skill doc), though older docs still list it as an aux slot.
- **Default for every aux slot is `provider: auto`, `model: ''` — i.e. use the main model.** (One exception in dashboard docs: the title_generation example defaults to `google/gemini-3-flash-preview` on OpenRouter.) The auto resolution chain (current official docs): main provider+model → `auxiliary.<task>.fallback_chain` → top-level `fallback_providers` → skip the task with a warning. Built-in discovery chains run only when no main provider is selected — text tasks: OpenRouter → Nous Portal → Custom → Codex OAuth → API-key providers (z.ai, Kimi, MiniMax, Xiaomi MiMo, HF, Anthropic); vision: main (if vision-capable) → OpenRouter → Nous → Codex → Anthropic → Custom.
- Exact official config shape (fallback-providers doc):
```yaml
auxiliary:
  vision:
    provider: "auto" # auto | openrouter | nous | codex | main | anthropic
    model: "" # e.g. "openai/gpt-4o"
    base_url: "" # direct endpoint (takes precedence over provider)
    api_key: "" # API key for base_url
  compression:
    provider: "auto"
    model: ""
    fallback_chain: # optional, task-specific
      - provider: openrouter
        model: inclusionai/ring-2.6-1t:free
  mcp:
    provider: "auto"
    model: ""
```
Each entry also accepts `timeout`, `extra_body`, `download_timeout` (vision default 30), and `reasoning_effort`.
- Aux failure behaviour: an explicit provider failing with 402 / daily-quota 429 / connection failure falls to the per-task `fallback_chain`, then the main model, then warn-and-re-raise; a transient 429 with `Retry-After` does **not** trigger fallback; a 401 on an explicit provider tries only the task's `fallback_chain`.
- **What suits each slot (official configuring-models guidance + this report's model data):**
  - *Vision:* override when the main model lacks vision. **For the free stack, Nemotron 3.5 Super VL (NIM or OpenRouter `:free`) is the obvious fit** — multimodal, tool-calling, 1M-class context, and the most reliable free endpoint in independent testing. Nano Omni is the lighter perception alternative (adds audio/video).
  - *Compression:* official guidance is "a fast chat model does the job at 1/50th the cost" of a reasoning main model — but the candidate must itself pass a context screen (runtime rejects compression candidates below 64K). If compression is entirely unavailable, Hermes degrades by dropping middle turns unsummarized rather than failing. Caution from §2.8: Lightning is NVIDIA-positioned as a summarizer but has a documented reasoning-burn/JSON failure — if used, constrain the format and budget.
  - *Title generation:* cheapest flash-class model available.
  - *Approval:* fast/cheap (haiku/flash class); only used in `approval_mode: smart`.
  - *Web extraction:* summarization-grade, no reasoning needed.
  - *Curator:* can run for minutes on reasoning models — a cheap model is worthwhile.

### 9.4 Credential pools and `fallback_providers`
Official sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/credential-pools and …/fallback-providers (both read in full, Dec 5, 2026).

- **Pools = multiple keys for the SAME provider. Pools are tried first; fallback providers (a different provider:model) engage only when the pool is exhausted.**
```yaml
credential_pool_strategies:
  openrouter: round_robin
  anthropic: least_used
```
Strategies: `fill_first` (**default** — first healthy key until exhausted, order = `priority`), `round_robin` (rotate every selection), `least_used`, `random`. Management: `hermes auth`, `hermes auth list`, `hermes auth add <provider> --api-key …` / `--type oauth`, `hermes auth priority`, `hermes auth reset`, `hermes auth refresh`. A key in `.env` auto-discovers as a 1-key pool.
- **Pool error behaviour:** plan/usage-limit 429 → rotate immediately; generic 429 → retry the same key once, a second 429 rotates; 402 → rotate immediately, 1h cooldown; 401 → try OAuth refresh, rotate if it fails (5-min cooldown); Codex model-entitlement 400 → bench that key for that model only. Cooldowns: provider-given reset time wins; allowance spent → 1h; plain throttle → 30s → 2min → 5min escalating. **Content-policy failures do NOT rotate.**
- **Prompt-cache caveat (official, in substance verbatim):** "Provider-side prompt caches (Anthropic, OpenAI, OpenRouter) are scoped to the account/API key… When the pool rotates to a different key mid-session, the new key has no cached prefix — the next request re-reads the full history at undiscounted input price." A community skill doc draws the operational conclusion: per-request strategies (round_robin / least_used / random) lose the cache *every turn*; **`fill_first` preserves it — prefer `fill_first` for a conversational agent.**
- **Does NVIDIA support pools?** The fallback doc's provider table lists NVIDIA NIM as provider value `nvidia` requiring `NVIDIA_API_KEY` (optional `NVIDIA_BASE_URL`), and `hermes auth add` is generic per-provider — nothing in either official page excludes `nvidia` from pools. But the docs describe pools as "mainly for API-key providers (OpenRouter, Anthropic)" and **no source explicitly demonstrates an NVIDIA pool**. Verdict: plausible and not excluded, but **unverified in docs** — test before relying on it.
- **Fallback providers:**
```yaml
fallback_providers:
  - provider: openrouter
    model: anthropic/claude-sonnet-4
```
Each entry needs `provider` + `model` (other fields ignored); custom endpoints add `base_url` + `key_env`. The legacy singular `fallback_model` is still honoured; `fallback_providers` wins. CLI: `hermes fallback` / `add|list|remove|clear|check [--live]`.
- **Fallback triggers:** 429 and 500/502/503 *after exhausting retries*; 401/403 and 404 *immediately*; invalid/malformed/empty responses *repeatedly*. On switch: a new client is built, model/provider are swapped in place, reasoning effort is re-resolved for the fallback model, the retry counter resets, the conversation is preserved, and the user sees a notice. Optional `fallback: {min_switch_reset_seconds: 120}` skips switching when the primary's declared reset is sooner.
- **Turn-scoped caveat:** fallback lasts for one turn — **each new user message restores the primary**, with at most one fallback activation per turn; it is reset-aware (won't retry a primary whose reset time hasn't elapsed). **Fallback also resets the prompt cache** (the new provider:model has no cached prefix, and returning to the primary next turn is another full re-read unless the TTL is still alive). Fallback works in CLI, gateway, desktop/TUI, subagents (`delegation.fallback_providers`), cron (unpinned jobs only), and aux tasks on `auto`.

### 9.5 Gateway as an always-on service (headless Linux)
From the official messaging docs (GitHub mirror) and tutorials:
```
hermes gateway                       # foreground
hermes gateway setup
hermes gateway install               # user service (systemd --user on Linux, launchd on macOS)
sudo hermes gateway install --system # Linux only: boot-time system service
hermes gateway start|stop|status [--system]
journalctl --user -u hermes-gateway -f   # user service logs
journalctl -u hermes-gateway -f          # system service logs
sudo loginctl enable-linger $USER        # user service survives logout / starts at boot
```
- **Docs' recommendation: user service on laptops/dev boxes; system service on VPS/headless hosts that must return at boot without relying on linger.** A headless-VM tip notes user+linger avoids root prompts, and one verified VPS guide (okhlopkov, Aug 11, 2026, install v0.20.0) prefers user+linger under a dedicated non-root account; the official team guide says a ~$5/mo VPS suffices because inference is remote.
- The installed unit uses `Restart=always` + `RestartForceExitStatus`, `KillMode=mixed`, `KillSignal=SIGTERM`. **Warning: do NOT add an `ExecStopPost=/bin/kill -9 $MAINPID` drop-in** — it fires on every stop including clean restarts, SIGKILLs the fresh instance, and loops.
- **Known dying/watchdog issues:** (1) **startup watchdog exit-75 loop** — gateway startup recovery ran synchronously on the event loop over a large SQLite store (one ops profile: 818 sessions, 45,485 messages, 918.3 MB); the watchdog killed startup and the supervisor restarted into the same pass; PR #155346 moved recovery to a worker thread (hermes-agent-lab, Nov 21, 2026). (2) PR #88753 (Aug 17, 2026): SessionDB constructed on the event-loop thread + v25 migration contention after an unclean shutdown raced a second gateway instance → every restart blocked, watchdog exit 75; the only pre-fix remedy was manual WAL surgery; the fix offloads SessionDB init and makes migration degrade gracefully. (3) Discord liveness watchdog zombie (PR #118919, Sep 22, 2026): a closed socket accrued 1 of 2 strikes then silence — the bot was deaf ~12 min until manual restart. (4) Windows-only: post-update gateway respawn died silently under Job-Object teardown, 12.5h downtime (PR #100594) — not a Linux concern.

### 9.6 CPU-only local footprint
- Hermes itself is light when inference is remote (guides run it on ~$5 VPS; one Docker deployment, adrian-altner.de Nov 13, 2026, v0.23.1, is capped at 3 GB RAM / 2 CPUs with `shm_size: 1g` for browser tools).
- **The heavy local pieces are opt-in extras:**
  - *Local STT:* `hermes pm install --extra stt-whisper` (faster-whisper / openai-whisper; ~150 MB for the base model, ~500 MB–1 GB+ RAM for small). One VPS report: local Whisper on 4 CPU cores ≈5s/clip with poor quality, and setting **`stt: {enabled: false}` saved ~500 MB RAM**; the alternative is Groq cloud Whisper. Voice config shape: `stt: {provider: local, local: {model: base}}`.
  - *Local TTS:* NeuTTS runs locally on CPU (`tts.provider: neutts`); Edge TTS is a free cloud option (`tts: {provider: edge|neutts}`).
  - *Local LLM serving is the real footprint killer:* measured under Hermes' 64K-context requirement, even a 4B local model took 12.9 GB vs 13.3 GB for a 20B (KV cache dominates) and nothing came in under 11 GB (yeswelab, Oct 30, 2026, v0.22.5). **On a small CPU-only VM, do not run Ollama locally — use remote NIM/OpenRouter.**
- **Memory:** built-in memory is just MEMORY.md/USER.md — no local embeddings daemon by default. External memory providers (Honcho, Mem0, Supermemory, Hindsight, OpenViking, Holographic, ByteRover, RetainDB) are plugins, only one active at a time, and most are cloud APIs; Hindsight's local mode runs an embedded PostgreSQL (heavy — avoid on a small VM). Disable with **`hermes memory off`** (official memory-providers doc: `hermes memory setup|status|off`; config `memory: {provider: …}`). Session search is FTS5 in SQLite — no embedding model needed.
- Browser automation (Chromium) is the other chunky local component; on a small box, leave browser tools unused and keep `shm` modest.

---

## Could not verify
- **BFCL scores for any 2026 model in this report** — BFCL's last full update predates all of them. No BFCL numbers are presented for these models anywhere above; the one circulating Kimi figure (77.5%) is an estimate and is flagged as such.
- **DeepSeek V4.1 Flash's NIM free availability** — listed by third-party trackers (freellm.net) but absent from the live build.nvidia.com catalog (93 models, pages 1–3, Dec 5, 2026). Needs an API-level check.
- **Served context windows** conflict across sources for Mistral Large 4 (1M docs vs 262K NIM list), MiniMax-M3.1-Flash (262K vs 1M), Nemotron 3 Ultra (1M claim vs 262,144 on OpenRouter), Super VL (1M card vs 262K list), and Lightning (262,144 vs 1,048,576). The report flags each in place; plan against the smaller number.
- **NVIDIA credential-pool support in Hermes** — not explicitly documented or demonstrated in any source found (§9.4).
- **An official Hermes known-broken/known-good model list** — none exists; §9.2 is assembled from community evidence, labelled by harness.
- **Tinsel Alpha's identity and quality** — unknowable as of Dec 5, 2026 (§6c).
- **NIM's 10,000 requests/day figure** — secondary-source only; NVIDIA's own public framing confirms 40 RPM, not a daily cap.
- Gemma 4's AA scores vary by reasoning setting across AA-derived listings (31B: 4 vs 19.0; 26B: 4.0 vs 16.7) — reported as ranges, not averaged.

## Sources
*Read dates are Dec 4–5, 2026 unless noted. "Live" = verified in a live browser session; others via web index/fetch.*

- NVIDIA NIM catalog (live): https://build.nvidia.com/models — 93 models, 37 Free Endpoints; per-model free status and 30-day call counts in §1–2.
- NIM free-endpoint list: https://github.com/mvalentsev/awesome-free-ai-coding/blob/19eb694da2766e43f8a0a06462759f41bcf2b76a/providers/nvidia-nim.md
- NIM keys/limits background: https://swapbiswas.com/blog/nvidia-api-key/
- OpenRouter free trackers: https://mvalentsev.github.io/awesome-free-ai-coding/providers/openrouter-free/ ; https://www.freebench.org/providers/openrouter ; https://klymentiev.com/blog/openrouter-free-tier (daily checks incl. Gemma 429s and the router→LFM3-1.7B sighting) ; https://robotusecases.com/hermes/models (Hermes-filtered free list)
- Tinsel Alpha (live): https://openrouter.ai/stealth/tinsel-alpha ; stealth index: https://openrouter.ai/stealth
- Ox Alpha → GLM-5.3-Flash reveal: https://www.benchbait.dev/story/glm-5-3-coding-claims
- Router/free-model tests: https://www.teamday.ai/blog/openrouter-free-router-2026 ; https://www.teamday.ai/blog/free-openrouter-models-benchmark-2026 ; https://www.experientiallabs.ai/blog/openrouter-free-models ; https://getaight.ai/blog/openrouter-free-credits/
- AA standings & free-model roundups: https://capitalandcompute.net/free-ai-models/ ; https://gpuwerk.com/blog/open-weight-model-leaderboard/ ; https://llm.co/graphics/best-open-source-llms ; https://artificialanalysis.ai/models/minimax-m3-1-flash
- Model cards/coverage: Kimi K3.1 Pro — https://huggingface.co/XURMATRONIX/Kimi-K3.1-Pro , https://deepinfra.com/blog/kimi-k3-1-pro-model-overview ; Mistral Large 4 — https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/README.md , https://www.terapep.com/blog/mistral-large-4-benchmarks-pricing-how-to-use-2026/ ; GLM-5.3-Flash — https://developer.puter.com/ai/z-ai/glm-5.3-flash/ , https://www.edenai.co/post/glm-5-3-flash-benchmark-vs-gemini-deepseek-gpt-5-6 ; Step 5 Preview — https://huggingface.co/SHSLab/Step-5-Preview-BF16 ; Nemotron 3.5 Super/Lightning — https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf , https://www.university-365.com/post/nemotron-3-5-lightning-nvidia-s-open-30b-execution-model-fast-per-task-and-behind-its-class-on-acc ; Nano Omni — https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Omni-report.pdf ; Laguna XS 2.1 — https://docs.api.nvidia.com/nim/reference/poolside-laguna-xs-2-1 ; Inkling 2 Small — https://venturebeat.com/technology/thinking-machines-launches-inkling-2-small-with-near-frontier-performance-on-enterprise-benchmarks ; ERNIE-5.5-Flash — https://benchgen.com/models/baidu/ernie-5-5-flash-preview ; Flint — https://www.neoteric.no/blog/flint-40b-a2-5b-apache-coding-moe ; Gemma 4 — https://genmagic.co/compare/google-gemma-4-26b-a4b-it-vs-google-gemma-4-31b-it , looping fine-tune https://ollama.com/mannix/gemma4-26b-agentic:Q5_K_S ; DeepSeek V4.1 Flash NIM listing — https://freellm.net/models/nvidia-nim/deepseek-ai-deepseek-v4-1-flash
- Hermes official docs: https://hermes-agent.nousresearch.com/docs/user-guide/features/credential-pools ; https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers ; https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers ; https://hermes-agent.nousresearch.com/marketplace/llmapi ; gateway docs mirror https://github.com/rb1974805-web/hermes-agent/blob/HEAD/website/docs/user-guide/messaging/index.md ; configuring models https://agent-hermes.ru/docs/en/user-guide/configuring-models/ ; routing guide https://fast.io/resources/hermes-agent-multi-model-llm-routing-guide/
- Hermes ecosystem/issues: reasoning failure modes https://www.smfclearinghouse.com/blog/2026-07-17-reasoning-models-in-agent-loops-three-failure-modes ; gateway watchdog https://hermes-agent-lab.com/blog/hermes-gateway-startup-recovery-off-loop/ , https://github.com/NousResearch/hermes-agent/pull/88753 ; VPS/CPU https://www.hermesagentai.org/vps , https://adrian-altner.de/en/n/hermes-agent-on-a-vps-behind-wireguard/ , https://okhlopkov.com/en/articles/hermes-agent-vps-telegram-setup/
