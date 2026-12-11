# Hermes Agent v0.23.6 — Best-Setup Research for a CPU-Only, Always-On Telegram Research Bot on Free Tiers

**Deployment under research:** single CPU-only Linux VM (no GPU); Hermes Agent **v0.23.6** (released 2026‑12‑01, commit `a6d60eda2aa6`; config schema `_config_version: 56`) running as an always-on Telegram gateway bot doing research-and-writing work (long documents, web research, file + terminal tools, file-based work queues processed item by item). All inference is remote API: **NVIDIA NIM free tier, 3 separate accounts/keys**; **OpenRouter free tier, 6 separate accounts/keys** (one account at the 1,000 free requests/day tier — ≥$10 lifetime credit purchases; five at the 50/day tier). Current chain: primary `minimaxai/minimax-m3.1-flash` (NIM) → `thinkingmachines/inkling-2-small` (NIM) → `nvidia/nemotron-3-ultra-550b-a55b` (NIM) → `nvidia/nemotron-3.5-super-vl:free` (OpenRouter) → `baidu/ernie-5.5-flash-preview:free` (OpenRouter) → `moonshotai/kimi-k3.1-pro` (NIM, last resort). Pools currently use the default `fill_first`. The box has **no systemd user bus**; processes run as **root**; the gateway is kept alive by an external 1-minute systemd timer. Goals: maximum speed and reliability on free tiers, clean unattended operation, readiness to take over file-based research work queues from another agent (shared files on disk are the handoff medium).

**Method / confidence:** Findings below come from the official Hermes documentation (hermes-agent.nousresearch.com/docs), the NousResearch/hermes-agent GitHub repo (issues, PRs, release notes), and named community write-ups, all read 2026‑12‑05 via the web index. Items marked **[documented]** are stated in official docs; **[issue]** are GitHub issues/PRs; **[community]** are third-party write-ups; **[recommendation]** is analysis for this deployment, not a documented fact. Where sources disagree, the disagreement is reported rather than resolved silently. Version-specific claims are labelled v0.23.6 / schema 56 where the source supports it; several doc pages describe "current" behaviour without a version stamp, and those are flagged as such.

---

## Summary

1. **The chain's biggest structural risk is provider clustering, not ordering.** Open issue **#159870** (2026‑11‑25): a 429 on one model marks the *whole credential* exhausted, and the fallback walk then pool-skips *all* remaining legs on that provider — including legs on different models. Three of this chain's six legs are NIM, including the primary and the last resort. Interleaving providers (NIM → OpenRouter → NIM → OpenRouter → NIM) is the single highest-value change. **[issue]**
2. **Pools:** with separate accounts, quotas are per-account. For OpenRouter, keep `fill_first` with the 1,000/day account at priority 0 (rotation destroys prompt cache, which is scoped per account/key **[documented]**). For NIM there is no published daily quota — only ~40 RPM per account — so `round_robin` triples burst headroom at little cost. Total OpenRouter budget across the six accounts is **1,250 free requests/day** (1,000 + 5×50), at 20 RPM per account. **[documented + secondary sources]**
3. **Failover speed is controlled by `agent.api_max_retries` (default 3), per-model `stale_timeout_seconds`, and `fallback.min_switch_reset_seconds` (default 0 = off).** Reasoning-model legs (Nemotron Ultra, Kimi) need explicit `stale_timeout_seconds: 900` — issue **#52217** shows them dying of BrokenPipe under fast-chat stale timeouts on NIM.
4. **state.db is the box's long-term failure mode.** Issue **#156701**: a startup scan that is O(messages × digests) over a 5.4 GB state.db blocked the event loop >2 min, the loop-liveness watchdog exited the gateway with code **75**, the supervisor restarted it, and the same scan looped forever. Prevention is hygiene: explicit `sessions.auto_prune`, retention, VACUUM, and keeping native-input caches from accumulating.
5. **The 1-minute external timer is a liability in its current blind form.** Hermes' own supervision contract is: exit **75** = "restart me", exit **78** (EX_CONFIG, e.g. bad/colliding Telegram token) = "park me" (`RestartPreventExitStatus=78` in the generated unit). A timer that relaunches unconditionally defeats the 78-park and can create a second Telegram poller (token conflict). The documented fix on this box is `hermes gateway install --system --run-as-user root`; if the timer must stay, it must become state-aware (see §B).
6. **Cron is a scheduler, not a queue** (at-most-once dispatch, jobs in `~/.hermes/cron/jobs.json`). It can *drive* a file queue — one item per run — but the queue's state must live in files (or kanban.db), not in cron. The kanban dispatcher is on by default and `review_dispatch` spawns extra model-consuming agent processes per card; disable both until/unless the queue is migrated onto kanban.
7. **Do not run the gateway with `--yolo` or `--idle-exit`.** Posture: `approvals.mode: smart`, `cron_mode`/`unattended_mode: deny`, `destructive_slash_confirm: true`, `protected_instruction_files: true`. `--idle-exit` belongs to client-spawned *unmanaged* gateways, which stop after ~10 min with no clients; background workers don't count as activity.
8. **v0.23.6 specifics that bite this deployment:** ByteRover and RetainDB memory providers were **removed** in v0.23.6 (don't pick them); Feishu/QQ/DingTalk/Weixin moved to plugins (irrelevant here); cron gained `deliver: inbox`; `/usage` and the status line now show prompt-cache live/cold state — useful for verifying the pool/cache trade-offs below.

---

## Findings

### Q1. Fallback chain configuration — ordering, per-model timeouts, retry/backoff (v0.23.6)

**Mechanics [documented].** Hermes has three resilience layers, tried in this order: (1) **credential pool** rotation within the current provider+model, (2) the **primary fallback chain**, (3) **auxiliary-task fallback** (Q7). The chain is the top-level `fallback_providers:` list in `config.yaml`; each entry needs both `provider` and `model` (an entry missing either is silently ignored). Manage it with `hermes fallback list|add|remove|clear|check [--live]` (`--live` sends one minimal real request per entry — use it after every edit). The legacy singular `fallback_model` is still honoured; the plural list wins when both exist.

**When a switch happens [documented].** After the retry budget is spent: **429 and 500/502/503 switch after retries**; **401/403 and 404 switch immediately**; repeated malformed/empty responses also switch. The switch is **turn-scoped**: at most one switch per turn, and the primary is restored at the start of the next turn — unless the primary is in a reset-aware cooldown, in which case the fallback stays until the known reset passes. A rate-limited primary with no stated reset gets an internal exponential backoff of **60 s → 4 h**. On a switch, **reasoning effort is re-resolved for the fallback model** (Q4), and **the prompt cache resets** — a new provider/model/account means one full-price re-read of the whole context (Q20). `fallback.min_switch_reset_seconds` (default `0`, off): if the primary's declared reset is sooner than this, Hermes waits for the reset instead of switching — set it (recommendation: `90`) so brief NIM throttles don't cost you a cache-cold switch.

**Ordering principles [recommendation, grounded in #159870].**
- **Interleave providers.** Because a 429 currently poisons the whole credential for fallback purposes (#159870, open), consecutive same-provider legs can all be skipped in one walk. Current chain NIM→NIM→NIM→OR→OR→NIM is the worst shape for that bug. Recommended order: primary `minimaxai/minimax-m3.1-flash` (NIM) → `nvidia/nemotron-3.5-super-vl:free` (OR) → `thinkingmachines/inkling-2-small` (NIM) → `baidu/ernie-5.5-flash-preview:free` (OR) → `nvidia/nemotron-3-ultra-550b-a55b` (NIM) → `moonshotai/kimi-k3.1-pro` (NIM, last resort — adjacent to another NIM leg is acceptable at the tail because by then survival matters more than the skip bug, and the two NIM legs are different models/roles; if you want strict alternation, drop one).
- **Fast-and-good first, deep-and-slow last.** Early legs should be models you'd happily finish the turn on; the last resort (Kimi) is for "complete the item at any speed", which matches its role.
- **Keep the VL model mid-chain, not first fallback**: it is vision-capable (useful if a turn involves images) but is an OpenRouter `:free` model sharing the scarce daily quota.

**Timeouts and retries [documented keys].**
- `agent.api_max_retries` — default **3**. On free tiers each retry of a hung/throttled call is paid in latency; set **`1`** so failover happens after one retry (a value of `1` = one extra attempt before fallback; `0` does not guarantee zero retries).
- Provider timeouts: `providers.<id>.request_timeout_seconds` (whole request), per-model override `providers.<id>.models.<model>.timeout_seconds`.
- **Stale (no-progress) timeouts matter more than total timeouts on NIM:** `providers.<id>.stale_timeout_seconds` and per-model `providers.<id>.models.<model>.stale_timeout_seconds` win over the legacy env defaults (`HERMES_API_TIMEOUT` 1800 s; `HERMES_API_CALL_STALE_TIMEOUT` — the current config page says default **90 s** in one place and **300 s** in another; flagged in Could-not-verify). Issue **#52217**: reasoning models including `nvidia/nemotron-3-ultra-550b-a55b` inherited fast-chat stale timeouts and died with BrokenPipe after 3 retries because NIM kills idle connections at ~120 s while the model is still "thinking". Hermes added per-reasoning-model stale floors (600 s class); the issue's guidance is to set **`stale_timeout_seconds: 900`** explicitly for reasoning legs. **[recommendation]** values: flash/VL legs `timeout_seconds: 300`, `stale_timeout_seconds: 240`; Nemotron Ultra and Kimi legs `timeout_seconds: 1200`, `stale_timeout_seconds: 900`.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers · https://hermes-agent.nousresearch.com/docs/user-guide/configuration · https://github.com/NousResearch/hermes-agent/issues/52217 · https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/159870

### Q2. Credential pool strategies — semantics, and the right choice for separate accounts

**Semantics [documented].** Strategies are set per provider in `config.yaml` under `credential_pool_strategies: {<provider>: <strategy>}` (pool *state* — counters, benches, cooldowns — lives in `~/.hermes/auth.json` under `credential_pool`; the strategy itself is config, not auth). Four strategies:

| Strategy | Semantics |
|---|---|
| `fill_first` (default) | Always pick the first healthy credential by `priority`; move on only when it is exhausted/benched. Maximises prompt-cache locality. |
| `round_robin` | Cycle through healthy credentials on each selection. Spreads load evenly. |
| `least_used` | Pick the credential with the lowest `request_count` (a cumulative selection counter in auth.json, **not** a provider-side daily counter). |
| `random` | Uniform random healthy credential. |

Keys enter the pool via `hermes auth add <provider> --api-key … [--priority N]`, or automatically from **numbered env siblings**: `NVIDIA_API_KEY`, `NVIDIA_API_KEY_2`, `NVIDIA_API_KEY_3` (discovery stops at the first missing number — no gaps), likewise `OPENROUTER_API_KEY_2…_6`. Every successful selection increments that credential's `request_count`. The provider IDs for this deployment are `nvidia` and `openrouter`.

**Which is right here [recommendation, from documented quota facts].**
- **OpenRouter — `fill_first`, with the 1,000/day account at priority 0.** OpenRouter's free limits are **per account** (shared across all keys and all `:free` models of that account): **20 RPM** always; **50 requests/day** if lifetime credit purchases < $10, **1,000/day** at ≥ $10. Your six accounts therefore hold 1,250 requests/day in total, but they are *not fungible*: five of them are tiny. Daily quotas are use-it-or-lose-it and non-bankable, so "saving" the big account gains nothing; what `fill_first` buys is **cache locality** — Hermes documents that **any key rotation resets the prompt cache** because caches are scoped to account/key+model (Q20), and on long research contexts a cold cache is the dominant latency cost. With `fill_first`, the big account serves everything until it benches, then the pool walks the 50/day accounts as overflow. Switch to `least_used` only if you observe the big account hitting its 20 RPM cap in bursts (note `least_used` equalises *cumulative* counts, so it will initially favour the five small accounts until counts converge — acceptable, but it pays a cold cache on nearly every switch).
- **NVIDIA NIM — `round_robin`.** NVIDIA's published free tier (build.nvidia.com help) is **up to 40 RPM for most models, no per-token billing, and no published daily cap**. (One aggregator page claimed a 10,000/day figure in an embedded payload; it does not appear in NVIDIA's own FAQ text — treated as **unverified**, see Could-not-verify.) With no daily quota to protect, the scarce resource is per-account RPM; `round_robin` across three accounts gives ~120 RPM of burst headroom for parallel subagents, and NIM-side prompt caching is not something Hermes documents guarantees for, so the cache cost of rotation is less certain and likely smaller than on OpenRouter. If you later find NIM cache behaviour is actually strong and your workload is a single sequential session, flip NIM to `fill_first` too — it's a one-line change.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/credential-pools · https://dev.to/lightningdev123/openrouters-free-model-apis-in-2026-working-with-request-limits-instead-of-token-caps-413f · https://freellmcredits.com/offers/nvidia-nim-free-endpoints

### Q3. Pool rotation triggers — which errors rotate, which fall back, tunable thresholds

**Documented error table [documented, credential-pools page].**

| Error | Pool behaviour | Cooldown / notes |
|---|---|---|
| **429 transient throttle** | Retry the **same key once**; a **second consecutive 429 rotates** | Throttle bench escalates **30 s → 2 min → 5 min**, resetting after 15 min clean; a single-key pool caps the bench at 60 s |
| **429 plan/usage-limit** (daily quota spent) | **Rotate immediately** | Provider-given reset time wins; otherwise **1 h** for allowance-spent |
| **402** (billing/quota) | **Rotate immediately** | **1 h** cooldown |
| **401** (auth) | **OAuth refresh first**; rotate only if refresh fails | **5 min** cooldown; a benched-for-401 credential does **not** trigger session switch-back |
| **400 model-entitlement** (Codex-class) | Bench that key **for that model only** | Per-(key, model) |
| **503 / 500 / 502** | **Not a pool event** — no rotation documented | Retried per `agent.api_max_retries`, then **model fallback** (Q1) |
| **Timeouts / stale stream** | **Not a pool event** | Retry, then model fallback; governed by stale timeouts (Q1) |
| **All keys exhausted** | Pool gives up | Control passes to `fallback_providers` (Q1) |

Each new turn, the session checks whether a benched credential has returned and switches back to it (except 401 benches). Anthropic 429s are per-model; not relevant to this NIM/OpenRouter deployment.

**Tunables.** There is no config knob for the 429 retry-once rule or the cooldown ladder — they are built-in policy. The knobs you *do* control are: `credential_pool_strategies`, per-key `priority`, `agent.api_max_retries` (Q1), `fallback.min_switch_reset_seconds` (Q1), and per-model timeouts. **Auxiliary tasks have their own trigger set** (Q7): capacity errors (402, quota-429, connection failure) walk the aux fallback ladder, but a **transient 429 with a Retry-After does not** — the aux call waits instead; a 401 on an explicitly-configured aux provider walks only that task's `fallback_chain`.

**Deployment note [recommendation].** Because 503s and timeouts do *not* rotate keys, a single degraded NIM account can slow every turn until the model-level fallback fires — another reason to keep `api_max_retries: 1` and stale timeouts tight on the fast legs. And per #159870, when a 429 *does* exhaust a credential, same-provider fallback legs may be skipped in v0.23.6 — the interleave in Q1 is the workaround until upstream fixes it.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/credential-pools · https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers

### Q4. Reasoning effort — global, per-model, per-auxiliary

**Knobs [documented].** Ladder: `none, minimal, low, medium, high, xhigh, max, ultra`. The value is parsed strictly as a bare string — a typo silently falls through to defaults, so copy values exactly.
- Global: `agent.reasoning_effort`.
- Per-model: `agent.reasoning_overrides: {"<model>": <level>}` — matching is forgiving (exact, provider-prefix-stripped, and dot/dash variants all match), so `"minimax-m3.1-flash"` style keys work.
- Per-auxiliary-task: `auxiliary.<task>.reasoning_effort`.
- Delegation: `delegation.reasoning_effort` (empty = inherit parent).
- Resolution order: per-model override → global → provider default. The setting is shared across CLI, gateway, cron, **and is re-resolved when a fallback switch changes the model** — so overrides, not the global, are what protect you mid-chain.

**Recommended values [recommendation].**
- Global: `medium` (sane default for mixed work).
- Primary `minimax-m3.1-flash`: `low` — it's the speed leg; queue items are procedural research steps, not proofs.
- Inkling / Nemotron-VL fallbacks: `low`/`medium`.
- `nemotron-3-ultra-550b-a55b`: `high`. `kimi-k3.1-pro` (last resort): `xhigh` — if the chain has fallen this far, the item is hard or the providers are degraded; depth is worth more than speed, and its stale timeout is already set to 900 s (Q1).
- Auxiliary slots: `none` or `low` for title_generation/approval/triage; `low` for compression (summarisation quality matters but latency compounds); `medium` only for background_review if you find its memory writes sloppy.
- **Caveat [community]:** verify the provider actually honours the effort parameter for these models — some OpenAI-compatible mirrors silently drop it; `hermes fallback check --live` plus a timing comparison is the cheap test.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/configuration · https://www.dennysentinel.com/blog/2026-10-20-hermes-agent-deep-cuts-reasoning-effort/ · https://github.com/NousResearch/hermes-agent/pull/110346

### Q5. Context compression — thresholds for 1M-class and ~256K-class models

**Defaults and semantics [documented, developer guide + configuration reference].**

| Key | Default | Meaning |
|---|---|---|
| `compression.enabled` | `true` | |
| `compression.threshold` | `0.50` | Fraction of window that triggers compression. **Floored at 0.75 for windows < 512K** per the developer guide — on a ~256K model you cannot effectively set a trigger below 75% via the ratio alone. |
| `compression.threshold_tokens` | `null` | Absolute token cap; when both are set, the **lower** wins. Docs' own example: `256000` to compact a 1M-window model at 256K. |
| `compression.model_thresholds` | `{}` | Per-model overrides; **substring match, longest key wins**, optional `"<provider>:<substring>"` prefix. |
| `compression.target_ratio` | `0.20` | Sizes the summary target / verbatim tail **only in legacy tail mode**. |
| `compression.tail_mode` | `lean` | Lean tail = 2.5% of window clamped to **10K–25K tokens**, plus an identifier-preserving session log, anchor index, verbatim user messages, and a `session_search` pointer. This is why `target_ratio` matters less than it used to. |
| `compression.protect_last_n` | `20` | Recent messages never compressed. |
| `compression.protect_first_n` | `3` | The configuration reference lists it as a settable key (default 3); the developer guide describes the head protection as effectively fixed — setting it is harmless either way (flagged in Could-not-verify). |
| `compression.min_tail_user_messages` | `1` | Raise to keep the last N user turns verbatim. |
| `compression.in_place` | `true` | |
| `compression.prepare_ahead` | `false` | |
| `compression.idle_compact_after_seconds` | `0` (off) | Compact idle sessions. |
| Gateway hygiene layer | fixed **85%** | A separate gateway-side compaction that fires at 85% regardless of the above. |

Failure behaviour [documented]: compression failures back off on an escalating cooldown (60 s → 300 s → 900 s); hygiene/in-agent ceilings are `hygiene_timeout_seconds: 30` (inactivity), `hygiene_total_ceiling_seconds: 600`, `hygiene_hard_message_limit: 5000`, `context_timeout_seconds: 120`, `context_total_ceiling_seconds: 600`.

**Recommended values for research work [recommendation].** Exact context windows for the chain's specific models were **not** verified from primary model pages during this research (see Could-not-verify), so the config below is deliberately window-agnostic — it uses the absolute cap, which is the docs-endorsed pattern:
- `threshold: 0.50` globally.
- `threshold_tokens: 262144` — every model in the chain compacts by ~256K of context at the latest, which (a) keeps request latency and free-tier failure blast-radius bounded on long documents, (b) makes the compression model's job feasible (Q6), and (c) neutralises the <512K 0.75-floor quirk for the smaller-window legs.
- `model_thresholds: {"minimax-m3.1-flash": 0.5}` only if you confirm the primary's window from the provider page and want it to use more of it; otherwise leave `model_thresholds` empty and let the absolute cap rule.
- `protect_last_n: 30` (research turns are long; the lean tail clamp still bounds the cost), `protect_first_n: 3`, `min_tail_user_messages: 3` — the last three user messages carry the current queue item's instructions; keeping them verbatim prevents the classic "agent forgot which item it was on" failure.
- `idle_compact_after_seconds: 1800` — a queue bot idles between items; compacting during idle is free reliability.

Sources: https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching · https://hermes-agent.nousresearch.com/docs/user-guide/configuration

### Q6. Compression model choice; concurrency and no-progress timeouts under degradation

**The hard constraint [documented]:** the summariser's context window must be **≥ the main model's trigger point** — if it isn't, the middle turns are dropped *without a summary* (silent context loss). With the Q5 cap (`threshold_tokens: 262144`), any chain model with a ≥256K-class window qualifies, which is what makes a free summariser viable here.

**Choice [recommendation].** Use the **primary itself** — `auxiliary.compression` on provider `nvidia`, model `minimaxai/minimax-m3.1-flash`. Rationale: summarisation quality tracks instruction-following and long-context fidelity more than raw reasoning; a fast flash-class model with a large window is the right class, it is already your most reliable leg, and keeping compression on NIM keeps it off the scarce OpenRouter daily budget. Give it a `fallback_chain`: → `nvidia/nemotron-3.5-super-vl:free` on OpenRouter (large window, decent summariser) → `baidu/ernie-5.5-flash-preview:free` on OpenRouter. Do **not** use Nemotron Ultra or Kimi for compression: slow reasoning models are exactly what stalls under provider degradation.

**Degradation knobs [documented].**
- `auxiliary.compression.timeout` — default **120 s**. Raise to **300 s** for free-tier queues.
- `auxiliary.compression.no_progress_timeout` — default **60 s**, and this is the trap: **raising `timeout` alone does not widen it**; a slow-but-alive summariser gets killed at 60 s of no streamed progress. Raise to **150 s** alongside. (`no_progress_timeout` exists per-task for all streamed auxiliary tasks.)
- `auxiliary.compression.max_concurrency` — a real-world containerised config (ricardodevries.com) runs `2` with `timeout: 600`. For this box set **`1`**: compression is rare, serialising it avoids burst-429ing the pool mid-incident, and CPU is not the constraint — provider goodwill is.
- `auxiliary.session_search.max_concurrency` — default **3**; leave it (session_search is FTS5-backed in current versions, Q7).

Sources: https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching · https://hermes-agent.nousresearch.com/docs/user-guide/configuration · https://ricardodevries.com/blog/hermes-agent-my-containerized-take

### Q7. Auxiliary slots — complete list (v0.23.6) and a free model for each

**The list.** The official fallback documentation names these independently-resolved slots: **vision, compression, mcp, approval, title_generation, review** (`auxiliary.review` — a full subagent), **triage_specifier**. A community skill that audited `config_defaults.py` counts **18 configurable slots**, with the dashboard surfacing 11: vision, title_generation, compression, approval, web_extract, curator, triage_specifier, kanban_decomposer, profile_describer, goal_judge, skills_hub, mcp, background_review — plus **dormant/inert** ones: memory_query_rewrite (only active with an external Honcho-type memory provider), moa_reference and moa_aggregator (only with a Mixture-of-Agents preset enabled), monitor (cron-script path only), and **tts_audio_tags (inert — nothing reads it in current code)**. One further source lists a `dual_judge` block. Two version-drift warnings:
- **`session_search` is no longer an LLM slot** — it is now DB-backed (SQLite FTS5 over state.db) with no auxiliary model call, even though older config references still show `auxiliary.session_search` timeout/concurrency keys (the concurrency key still exists; there is no model to assign).
- **`web_extract`** in current versions applies a **deterministic character budget** to extracted markdown rather than LLM summarisation (Q22), so its legacy 360 s aux timeout is largely vestigial.

Every live slot accepts `provider / model / base_url / api_key / timeout / extra_body` (vision also `download_timeout`), plus `reasoning_effort` (Q4). `provider: auto` = use the main model. Default timeouts: vision 120 s, web_extract 360 s, approval 30 s, compression 120 s.

**Recommended assignments [recommendation]** — principle: aux calls are numerous and small; put them on NIM (no daily quota), keep them off OpenRouter's 1,250/day budget, and use the cheapest adequate model. `I` = `thinkingmachines/inkling-2-small` (NIM), `F` = `minimaxai/minimax-m3.1-flash` (NIM), `V` = `nvidia/nemotron-3.5-super-vl:free` (OR).

| Slot | Model | Why |
|---|---|---|
| vision | `V` (OR) | Only vision-capable leg in the chain; vision calls are rare, quota cost acceptable |
| compression | `F` (NIM) + fallback_chain → `V` → Ernie (OR) | Q6 |
| title_generation | `I` | Trivial task, fastest small model |
| approval | `I` | 30 s timeout class; must be fast and decisive (Q21) |
| triage_specifier | `I` | Classification only |
| background_review | `F` | Writes memory; quality matters, calls are infrequent (nudge-gated, Q8) |
| review | `F` | Full subagent; only fires if kanban review_dispatch is on (recommend off, Q17) |
| curator | `I` | Skill-library housekeeping, low stakes |
| kanban_decomposer | `I` | Only if kanban is adopted (Q17) |
| profile_describer | `I` | Cosmetic |
| goal_judge | `I` | Binary judgement |
| skills_hub | `I` | Search/rank helper |
| web_extract | `I` (harmless if unused) | Legacy LLM path may not fire at all in v0.23.6 |
| mcp | leave unset | Documented as inert for this use |
| session_search | — | No model; FTS5 |
| memory_query_rewrite | leave unset | Dormant without an external memory provider |
| moa_reference / moa_aggregator | leave unset | Only with MoA presets; wasteful on free tiers |
| tts_audio_tags | leave unset | Inert |
| monitor | leave unset | Cron-script path only |

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers · https://github.com/adikpb/dotfiles/blob/HEAD/.hermes/skills/autonomous-ai-agents/hermes-auxiliary-models/SKILL.md · https://github.com/carloslfu/slotstream/blob/HEAD/docs/HERMES.md

### Q8. Memory system — limits, nudge interval, free external providers

**Built-in [documented].** Two always-injected files: `MEMORY.md` (`memory.memory_char_limit`, default **2200 chars** ≈ 800 tokens) and `USER.md` (`memory.user_char_limit`, default **1375** ≈ 500 tokens). `memory.nudge_interval` (default **10** user turns) forks a background review that consolidates memory; `memory.flush_min_turns` default **6**. There is also a `memory.write_approval` gate. These files are injected every turn, so every extra char is paid on every call — on free tiers the cost is latency and cache size, not money, but it compounds across a long queue day.

**Tuning [recommendation].** `memory_char_limit: 3500`, `user_char_limit: 2000` — a research operator's standing context (queue conventions, source preferences, output formats) is worth more than the default allows, but don't go further: put procedures in **skills** (Q18), not memory. `nudge_interval: 15` to trim background_review call volume on free tiers.

**External providers [documented catalog].** Exactly **one** external provider can be active at a time; the built-in files stay active alongside it. The v0.23.6 catalog: **Honcho** (cloud paid, or **self-hosted free** — but it wants Postgres+Redis-class infrastructure), **Hindsight** (cloud or local), **Supermemory** (cloud, free tier exists), **Mem0** (cloud free tier, or OSS self-managed — note the OSS build's documented LLM/embedder support is narrower, verify before committing), **OpenViking** (**self-hosted, free**), **Holographic** (**local, free, and makes no extra model calls by default**). ⚠️ **ByteRover and RetainDB were removed in v0.23.6** — older docs and blog posts still recommend them; do not build on them.

**Recommendation for this box [recommendation].** Stay on built-in memory + FTS5 `session_search` for now — it is zero-infra and sufficient for queue work. If cross-session recall becomes the bottleneck, **Holographic** is the only zero-cost, zero-infra, no-extra-model-call option; OpenViking is the next step if you're willing to run a small service. Self-hosted Honcho is over-weight for a single CPU-only VM that is already running a gateway.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers · https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.6 · https://dev.to/james_wang_5aaab811177486/choosing-long-term-memory-for-hermes-10-options-trade-offs-and-cloud-pricing-5fp6

### Q9. State database hygiene — growth, pruning, and the exit‑75 startup loop

**Growth [documented].** All sessions — metadata, full message history, and an FTS5 index — live in one SQLite file, **`~/.hermes/state.db`**. It grows monotonically with message volume; long research documents and image inputs make it grow fast. Upstream's own example: **384 MB / 982 sessions / 68K messages → 43 MB** after prune + VACUUM.

**Settings [documented, with one conflict].** `sessions.auto_prune`, `sessions.retention_days` (default **90**), `sessions.vacuum_after_prune` (default true), `sessions.min_interval_hours` (24), `sessions.min_vacuum_interval_days` (30). Pruning touches only **ended** sessions and runs at CLI/gateway/cron startup. Manual tools: `hermes sessions prune`, and `hermes sessions optimize` (FTS5 merge + VACUUM without deleting). Both **refuse to run while another Hermes process holds state.db** — stop the gateway first or use `--force`. ⚠️ **Conflict:** the official sessions documentation says auto-prune is "on by default since #54189", and upstream history shows the default flipping to `True` around the v2026.9.11 window; one passage of the current configuration page says "sessions.auto_prune is off by default" in an archive-sweep context. **Set it explicitly** (diff does) and the conflict stops mattering.

**The exit‑75 loop — two distinct mechanisms, both documented in issues:**
1. **Loop-liveness watchdog [documented].** The gateway probes its own event loop every 30 s (`gateway.loop_watchdog_probe_interval_s`); **3 missed strikes** (`gateway.loop_watchdog_max_strikes`) → it dumps stacks to `~/.hermes/logs/gateway-shutdown-watchdog.log`, stamps `gateway_state.json` with `exit_reason: loop_liveness_watchdog`, and exits **75** so the supervisor restarts it. `gateway.loop_watchdog: false` disables it — **don't**: the stall then persists frozen instead of restarting.
2. **Startup watchdog [documented].** Armed at import for `gateway run`; default deadline **300 s** (`HERMES_STARTUP_WATCHDOG_TIMEOUT_S`; `HERMES_STARTUP_WATCHDOG=0` disables; minimum 30 s). Phase-progress leases and capped CPU-progress extensions protect slow-but-alive startups (e.g. large state.db migrations).
3. **The loop itself — issue #156701 (open, filed 2026‑11‑16) [issue].** At startup, `collect_unheld_api_images` runs **synchronously on the event loop** doing an O(messages × digests) `instr()` scan. On a **5.4 GB state.db with ~535K messages** it blocked >2 min → liveness watchdog exit 75 → supervisor restart → same scan → **infinite ~2-minute crash loop**. Related: **#159917** — `hermes update` ran a silent full `PRAGMA integrity_check` for **57 min** on a 1.17 GB state.db.

**Prevention [recommendation].** Keep state.db small *before* it becomes the incident: `auto_prune: true`, `retention_days: 30` (research sessions are re-derivable from the files they produced; 90 days of full message bodies is how you get to 5 GB), `vacuum_after_prune: true`, `min_vacuum_interval_days: 7`. Periodically clear `~/.hermes/cache/documents/native-inputs` (accumulated API image inputs feed the #156701 scan). Run `hermes sessions optimize` during a maintenance window with the gateway stopped. Never "fix" an exit-75 loop by disabling the watchdog — fix the store size.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/messaging · https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/156701 · https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/159917 · https://everpod.ai/guides/hermes-gateway-event-loop-missed-liveness-probes

### Q10. Gateway supervision — the documented service, sd_notify/WatchdogSec, restart policy

**Documented installation [documented].**
- `hermes gateway install` — per-user systemd service (needs linger to start at boot).
- `sudo hermes gateway install --system` — boot-time **system** service; manage with `hermes gateway start|stop|status --system`; logs via `journalctl -u hermes-gateway`.
- **Install exactly one scope.** Having both user and system units installed makes start/stop/status ambiguous — and, worse, risks two pollers on one Telegram token (Q24).
- The **generated unit** contains: `Restart=always`, `WantedBy=multi-user.target`, **`RestartPreventExitStatus=78`**, `StartLimitIntervalSec=0`.

**Exit-code contract [documented].** **75** (EX_TEMPFAIL) = transient — watchdogs, planned restarts — *restart me*. **78** (EX_CONFIG) = fatal config — bad token, token collision, no platforms configured — the supervisor **parks** the unit instead of crash-looping. (s6 maps 78→125; launchd maps 78→0.) This contract is why a blind external relauncher is dangerous (Q11/§B).

**sd_notify / WatchdogSec [documented].** Supported but **opt-in**: set `gateway.systemd_watchdog_seconds: 120` (default `0` = off), then regenerate with `hermes gateway install --force`. The unit becomes `Type=notify`, `NotifyAccess=main`, `WatchdogSec=120`; Hermes heartbeats **only while the event loop is actually progressing** (so a frozen loop stops feeding the dog — exactly what you want), and under `Type=notify` it reports READY only after every adapter's first connect attempt, using `EXTEND_TIMEOUT_USEC` during long boots (implementation: `gateway/systemd_notify.py`, PR #66946). Separately, `SIGUSR2` dumps stacks to `~/.hermes/logs/gateway_faulthandler.log` without a restart — your first debugging move on a "running but silent" gateway. Housekeeping re-stamps `gateway_state.json` every 60 s; a stamp >120 s stale is the documented "heartbeat stale" signal.

**Restart policy [recommendation].** Use the generated unit as-is (its 78-handling is the point), plus `systemd_watchdog_seconds: 120`. Don't add your own `Restart=` overrides that erase `RestartPreventExitStatus=78`.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/messaging · https://github.com/NousResearch/hermes-agent/pull/66946

### Q11. Gateway without a user bus — root/system-context patterns

**The documented pattern [documented].** No user bus is needed at all if you use the **system** scope: `sudo hermes gateway install --system` installs into the system manager. Running the installer **as root is refused** unless you pass **`--run-as-user root`** — the refusal message itself gives the override and cites LXC containers as the use case. On this box (root-only, system systemd present — proven by the existing system timer), the command is:

```
hermes gateway install --system --run-as-user root
```

**Community-proven variant [community].** Where a dedicated user exists, the proven form is `HERMES_HOME=/home/hermes/.hermes hermes gateway install --system --run-as-user hermes --start-now`; note the unit then gets a **suffixed name** like `hermes-gateway-7944f2ae.service` (root installing for another user) — scripts that assume the plain name `hermes-gateway` will miss it. RS Computers' write-up (checked against v0.21.7) also confirms the exit‑78 behaviour live: a unit with a wrong token parks instead of looping.

**Other patterns, in descending order of preference for this box:**
1. **System unit (above)** — the only pattern that honours the 75/78 contract and sd_notify watchdog natively.
2. **Keep a supervisor you control** (s6/supervisord/runit/Docker `restart: unless-stopped`) — viable, but *you* must re-implement the 78-park (s6 at least maps it), and Hermes has an explicit **`--external-supervisor`** mode (env `HERMES_GATEWAY_EXTERNAL_SUPERVISOR`) that changes its restart behaviour to cooperate with an outside supervisor — use it if you go this route.
3. **The existing 1-minute timer, made state-aware** — acceptable only as a transitional belt-and-braces (§B gives the exact rules); a blind relaunch is the anti-pattern: it defeats the 78-park, can double-poll the Telegram token, and masks the #156596 zombie (Q24) instead of curing it.
4. `nohup`/`tmux` detached — last resort; no restart semantics at all.

Also: **do not** try to resurrect `systemctl --user` via linger tricks for root on a box with no user bus — the system scope is the documented answer, and community VPS guides (codetap.org) independently recommend a dedicated system user + system unit over user services for always-on bots.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/messaging · https://rscomputers-ks.com/hermes-agent-vps-telegram/ · https://codetap.org/blog/how-to-install-and-run-hermes-agent-on-a-vps

### Q12. The gateway `--idle-exit` flag — behaviour and risks

**What it does [documented, with a caveat].** Hermes has a concept of an **unmanaged gateway**: one auto-started by a client (CLI, Desktop, `hermes gateway attach|ensure`) rather than installed as a service. An unmanaged gateway **stops itself once no client, adapter, or job needs it**; concretely, auto-started gateways exit after **10 minutes with no clients attached**, and **background workers do not count as activity**. The knob is `gateway.unmanaged_idle_exit_seconds` (set `0` to disable). The `--idle-exit` flag is the run-mode that puts a manually-started gateway into this same idle-exit behaviour. Caveat: the exact CLI-flag semantics for `hermes gateway run --idle-exit` were **not** spelled out in the official docs pages read for this report — the documented behaviour above is for the unmanaged/client-spawned gateway, which is what the flag invokes (see Could-not-verify).

**When it's appropriate.** Ephemeral desktop/CLI companion gateways: start on demand, die when forgotten. That's the opposite of this deployment.

**Risks for an always-on bot [recommendation].**
- A queue bot's whole value is being alive during long quiet stretches; an idle-exit gateway will die between queue items (background workers don't count as activity) and during overnight gaps.
- Combined with your 1-minute relaunch timer you'd get a flap loop: timer starts gateway → gateway idle-exits → timer restarts it — with Telegram reconnect churn each cycle and a standing risk of overlapping pollers during the overlap window.
- **Rule: the production gateway must be a service-installed `hermes gateway run` (no `--idle-exit`), and `gateway.unmanaged_idle_exit_seconds: 0`** so no client on the box can spawn a competing unmanaged gateway that later dies — or worse, lingers.

Sources: https://hermes-agent.nousresearch.com/marketplace/bulk · https://hermes-agent.nousresearch.com/docs/user-guide/messaging

### Q13. Telegram gateway tuning — single-owner bot

**Access [documented].** In `~/.hermes/.env`: `TELEGRAM_BOT_TOKEN` and `TELEGRAM_ALLOWED_USERS` (numeric IDs — set exactly one: yours). `hermes gateway setup` does the same interactively. Set the **home channel** by sending `/sethome` in your DM — cron output and proactive messages deliver there; for a queue bot this is your results inbox. Slash-command access can be split further (`allow_admin_from`, `user_allowed_commands`; `/help` and `/whoami` are always allowed) — unnecessary for single-owner, leave defaults.

**Command menu [documented].** The bot menu is auto-registered from the slash registry at gateway start. Default cap **60** commands (`platforms.telegram.extra.command_menu.max_commands`, clamped 1–100; Telegram's hard limit is 100 BotCommands and oversized payloads fail registration). `priority_mode: prepend|append|replace` with a `priority:` list controls which commands survive the cap. Overflow commands still work when typed. Recommendation: leave the cap at 60; pin your queue commands (`/cron`, `/skills`, `/usage`, `/status`) via `priority_mode: prepend`.

**Streaming [documented].** **Disabled by default** — the right default for this bot. When enabled, code defaults are `streaming.enabled: false` → on, `transport: "auto"` (prefers Telegram's native `sendMessageDraft`, falls back to edits), `edit_interval: 0.8 s`, `buffer_threshold: 24` chars — tuned against Telegram's ~1 edit/second flood envelope. (Older config docs show `transport: edit`, 0.3 s, 40 chars — version drift; the values above are the current code defaults.) Trade-off: streaming gives a progress signal on multi-minute research turns, but every edit is a Telegram API call against flood limits, long answers arrive as dozens of edits, and a mid-stream flood-retry can garble ordering. **[Recommendation]** keep streaming **off** for the unattended queue bot (final messages are atomic and complete; the typing indicator is signal enough). If you later want liveness feedback in interactive chats, enable with `transport: auto` and don't lower `edit_interval` below 0.8.

**Group sessions [documented].** `group_sessions_per_user: true` is the default (each user in a group gets their own session; `false` = one shared session per chat). For a single-owner DM bot it's nearly irrelevant — keep `true` so that if the bot is ever added to a group, contexts don't bleed together.

**Proxy [documented].** Adapters honour `HTTP_PROXY`/`HTTPS_PROXY`/`NO_PROXY` from the environment by default; `gateway.trust_env: false` turns inherited proxy off for all adapters; per-platform overrides like `TELEGRAM_PROXY` exist. On a root box where the service environment may inherit stray proxy variables, set `trust_env: false` unless you *need* a proxy for Telegram — inherited-proxy surprises are a recurring gateway-restart failure theme (Q24).

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/telegram · https://agentwikis.com/wiki/hermes/wiki/entities/platform-telegram.md

### Q14. Terminal tool tuning for long research tasks

**Defaults [documented].** `terminal.backend: local`; `terminal.timeout: 180` (per-command seconds); `terminal.cwd: "."` (gateway/cron working directory); `terminal.env_passthrough: []`; `terminal.home_mode: auto` (`auto|real|profile` — subprocess HOME policy; on the local backend `auto` keeps the **real HOME**, so git/ssh/gh find their credentials, while `HERMES_HOME` still scopes Hermes' own state); `terminal.lifetime_seconds: 300` — the idle-reaper window for sandbox/container backends, which also feeds the 2× orphan-reaper threshold (less relevant on `local`, harmless to raise).

**Background processes [documented].** If a background process the agent is polling prints nothing new, Hermes **auto-enables `notify_on_complete`** for it and tells the agent to stop polling. Setting `terminal.process_wait_auto_notify: false` disables that and keeps plain polling everywhere. Completed background results are retained (newest 64, up to 7 days) under `logs/process-results/`.

**Recommended values [recommendation].**
- `timeout: 600` — research commands (large file transforms, multi-minute scripts) shouldn't be guillotined at 180 s; anything longer should be run as an explicit background process anyway.
- `lifetime_seconds: 1800` — if you ever switch to a sandbox backend, long jobs survive.
- `process_wait_auto_notify`: leave at default (**on**) — for an unattended agent, auto-notify is what prevents poll-loops that burn model calls and trip the Q15 guardrails.
- `home_mode: real` (explicit) — this box is single-purpose and root; the agent's tools need the real `/root` for git/ssh config. (`profile` isolation is for shared machines.)

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/configuration

### Q15. Tool loop guardrails — tuning for a queue agent that legitimately repeats calls

**Defaults [documented].** Block `tool_loop_guardrails:` — `warnings_enabled: true`, `hard_stop_enabled: false`, `warn_after: {exact_failure: 2, same_tool_failure: 3, idempotent_no_progress: 2}`, `hard_stop_after: {exact_failure: 5, same_tool_failure: 8, idempotent_no_progress: 5}`. Counters are **per-turn and reset each turn** — important for queue work: repetition *across* items never accumulates, only repetition *within* one item's turn. Newer code adds `tool_loop_guardrails.non_interactive_hard_stop_enabled`, which auto-hard-stops on non-interactive surfaces (gateway/cron/kanban) even when `hard_stop_enabled` is false; a community wiki also documents `loop_caps: {max_web_searches: 50, max_subagents: 50}`-style caps.

**Known blind spot — issue #67889 [issue].** The guardrails structurally **cannot detect terminal thrashing**: `terminal` is classified as a mutating tool (excluded from `idempotent_no_progress`), failure keys are exact argument hashes (slightly-varied commands never repeat a key), and a terminal "failure" is only exit_code ≠ 0. The issue's workaround is a custom `pre_tool_call` hook with token-overlap similarity. Don't rely on guardrails alone for terminal loops.

**Tuning [recommendation].**
- `warnings_enabled: true`, `hard_stop_enabled: true` (unattended = nobody to read warnings; a hard stop that fails one queue item beats a loop that burns the day's 1,250 requests).
- Raise the legitimate-repetition thresholds moderately: `warn_after: {exact_failure: 3, same_tool_failure: 6, idempotent_no_progress: 4}`, `hard_stop_after: {exact_failure: 6, same_tool_failure: 15, idempotent_no_progress: 10}` — a queue worker legitimately re-runs near-identical searches/fetches per item.
- Your real loop protection is architectural: **one queue item per turn/session** (Q16/§C), so per-turn counters align with per-item budgets, plus an item-level attempt cap recorded in the queue files themselves.

Sources: https://github.com/nousresearch/hermes-agent/issues/67889 · https://github.com/NousResearch/hermes-agent/pull/18227 · https://www.heyrocky.ai/wiki/stop-repetitive-hermes-tool-loops-with-guardrails

### Q16. Built-in cron — catch_up_missed, storage, reliability, and whether it can own a queue

**Storage and management [documented].** Jobs live in **`~/.hermes/cron/jobs.json`** (directory 0700, file 0600, atomic rewrites). Manage via the `cronjob` tool, `hermes cron list|add|edit|pause|resume|run|remove`, or `/cron` in chat. The gateway ticks every **60 s**. At fire time the model resolves as: per-job pin → `cron.model`/`cron.model_provider` → global default — but note Hermes **snapshots provider+model at job creation** as the job's effective pin, so later global chain changes do *not* move existing jobs; edit the job or set `cron.model`. Per-job options include skills, a `script` (a file under `HERMES_HOME/scripts/` whose stdout is injected; `no_agent=True` makes the script the whole job), `context_from` chaining, workdir, timezone, `grace_minutes`, and a reasoning-effort pin. Cron sessions cannot create cron jobs. A misconfigured job is caught pre-dispatch: `last_status: blocked_config`, one alert, **no LLM call** (disable with `cron.preflight: false` — don't). v0.23.6 adds `deliver: inbox` as a delivery target.

**catch_up_missed [documented].** Default **`true`**. On restart, a missed job gets **one** catch-up run — it is *not* a replay of every missed slot. The catch-up window is half the job's period, clamped to **120 s – 2 h** (or the per-job `grace_minutes`; `0` = never catch up); missed one-shots get 120 s grace. Per-job `--catch-up on|off` exists since v0.23.0.

**Reliability design [documented].** Deliberately **at-most-once**: the tick advances `next_run_at` *before* dispatch (a mid-run crash loses that run rather than double-firing), a `pending_slot` stamp plus an executions ledger prevent double-fires, there's a per-home tick lock (`<home>/cron/.tick.lock`), and an inactivity watchdog of **600 s** (`HERMES_CRON_TIMEOUT`; 0 = unlimited). A headless `hermes cron tick` refuses agent jobs when no gateway owns the home — cron depends on the gateway being alive, which ties its reliability to §B.

**Can it own a durable work queue? No [recommendation].** Cron is a *scheduler*: it has no per-item claim/ack/retry semantics, no item state, and its delivery guarantee is at-most-once per slot. Encoding queue items as cron jobs would lose items silently on any crash. The correct pattern for this deployment: **one recurring cron job (every 5–15 min) whose prompt/script processes exactly one item from the file queue** (§C defines the format), with all state in the files. Cron provides the heartbeat; the filesystem provides the durability. That division also matches how the handoff from the other agent works — files are already the medium.

Sources: https://github.com/1rdhwn1/hermes-agent/blob/HEAD/website/docs/user-guide/features/cron.md · https://agentwikis.com/wiki/hermes/wiki/concepts/cron-scheduling.md

### Q17. Kanban dispatcher and review_dispatch — cost and whether to enable

**What they do [documented].** Kanban is a durable multi-profile board in **`~/.hermes/kanban.db`** (shared across profiles). Tasks are rows; workers are **full OS processes** (`hermes -p <assignee> chat -q …` with `HERMES_KANBAN_TASK` etc. in the environment). The gateway embeds a dispatcher, **on by default**: `kanban.dispatch_in_gateway: true`, ticking every `kanban.dispatch_interval_seconds: 60`, claiming `ready` cards for profiles in `kanban.dispatch_profiles` (default `null` = any profile; an empty list claims nothing — fail-closed). Lifecycle: ready → running → review/blocked → done/archived, with stale-claim reclamation. **`kanban.review_dispatch: true` is also the default**: when a card completes into review, the dispatcher spawns the assigned profile again with the bundled `sdlc-review` skill to review it. Runtime kill-switch: `HERMES_KANBAN_DISPATCH_IN_GATEWAY=0`. Worker-only tools (kanban_show/complete/request_review/heartbeat/…) add zero schema footprint to normal sessions unless the `kanban` toolset is explicitly enabled.

**Resource cost [documented + recommendation].** The idle cost is trivial (a 60 s tick against a small SQLite DB). The real cost is per-card: **every claimed card and every review is a full agent process with full model calls**. With `review_dispatch` on, every completed card costs a second complete agent run — on a 1,250-request/day free budget, that's the budget.

**Verdict for this deployment [recommendation].** Set **`dispatch_in_gateway: false`** and **`review_dispatch: false`** now. Your queue is file-based (§C), single-agent, and has no second profile to do reviews — review_dispatch would just pay the same profile to second-guess itself. Revisit only if you migrate the queue onto kanban.db itself (it *is* a legitimately durable queue with claims and heartbeats — a reasonable phase‑2), at which point enable the dispatcher but keep `review_dispatch: false` and do reviews in the item workflow.

Sources: https://www.266d.com/docs/user-guide/features/kanban/ · https://github.com/NousResearch/hermes-agent/pull/17805

### Q18. Skills — structure, creation nudges, external dirs, packaging a procedure

**Structure [documented].** A skill is a **directory containing `SKILL.md`**: YAML frontmatter (`name`, `description`, `version`, `author`, metadata/tags) plus a Markdown body containing the procedure. It follows the agentskills.io standard. Supporting files (references, scripts, templates) live inside the same directory and are part of the skill. Discovery locations, in increasing precedence: bundled repo skills < profile skills `~/.hermes/skills/<category>/<skill>/` < project `./.hermes/skills/` < `skills.external_dirs`. On a name collision the local/profile skill wins; **external dirs are read-only** (the agent can load from them but never writes there — creation always lands in `~/.hermes/skills/`). External dirs are read at **session start** — a running session needs a new session/`/reset` to see a newly added skill. Related keys: `skills.auto_load: [names]` (pin skills into every session), `skills.config.<skill>.*` (per-skill settings injected on load), `skills.write_approval`, `guard_agent_created`.

**creation_nudge_interval [documented, minor conflict].** The agent is periodically nudged to distil a just-completed procedure into a skill. Source-level surveys put the default at **10** tool-calling iterations; many published configs set **15**. (Flagged in Could-not-verify — set it explicitly.) **[Recommendation]** `15`, or `0` if you find the queue agent minting junk skills; with `skills.write_approval` on if you want a say.

**Packaging a written procedure (e.g. a study protocol) [recommendation, from documented mechanics].**
1. Create `~/.hermes/skills/research/<protocol-name>/SKILL.md`.
2. Frontmatter: `name` = the trigger phrase another instance would use; `description` = one sentence saying *when* to load it (the description is the routing signal — write it as "Use when processing a queue item of type X", not as a summary).
3. Body: the **exact steps, in order**, with the literal commands, file paths, output schemas, and stop conditions. Procedures survive compression and model switches precisely because they're re-read from disk, not remembered.
4. Put exemplars/schemas under `references/` and any deterministic helpers under `scripts/` in the same folder.
5. Another instance loads it by: copying the folder into its `~/.hermes/skills/` (or pointing `skills.external_dirs` at a shared folder), or `hermes skills install`, or pinning it via `skills.auto_load` / a cron job's per-job `skills` list (§C uses this).
6. Version it (`version:` in frontmatter) — the queue handoff in §C depends on both agents meaning the same procedure by the same name.

Sources: https://github.com/yansinan/mcp.skills/blob/HEAD/hermes-chores/hermes-external-skills/SKILL.md · https://choong.pw/2026/05/i-spent-3-weekends-setting-up-hermes-workflow/

### Q19. Delegation / subagents — config, child fallbacks, concurrency, child models

**Config [documented].** Block `delegation:` — `model`/`provider`/`base_url`/`api_key`/`api_mode` (empty = inherit parent), `inherit_mcp_toolsets: true`, `max_iterations: 50`, `child_timeout_seconds: 600` (seen in official examples), `reasoning_effort: ""` (inherit), `max_spawn_depth: 1`, `orchestrator_enabled: true`, `subagent_auto_approve: false` — children **auto-deny** dangerous commands by default; keep it that way. Children get a fresh context and their own terminal; only the final summary returns to the parent. Children are blocked from `delegate_task` (unless depth > 1), `clarify`, `memory`, `send_message`, and cron management. Children **share the parent's credential pool** with per-task leasing — parallel children multiply your per-account RPM pressure (Q2).

**Concurrency — version drift, set it explicitly [documented conflict].** The current official delegation guide says `max_concurrent_children` defaults to **10** (floor 1, no ceiling); older sources and a marketplace plugin say **3**. Whichever v0.23.6 ships, don't rely on it: **[recommendation] set `2`**. On free tiers the binding constraint is 20 RPM (OpenRouter) / ~40 RPM (NIM) per account and the daily request budget — 10 concurrent children would bench accounts in minutes.

**Child fallbacks [documented].** `delegation.fallback_providers` when set governs children. Otherwise, only **unpinned** children inherit the parent's chain; a child pinned to a specific model/provider does **not** fall back unless you set `delegation.fallback_providers`. `[]` disables child fallback entirely. **[Recommendation]** set it explicitly to a short NIM-only chain (below) so child behaviour doesn't change when you edit the main chain.

**Child models [recommendation].** Pin children to `thinkingmachines/inkling-2-small` (NIM) with `delegation.reasoning_effort: low`, `max_iterations: 30`, `child_timeout_seconds: 900`. Children do bounded fetch/summarise/extract work; the parent (flash, medium) does synthesis. Never let children default to the Kimi last-resort leg. Give browsing-only children a browsing-only toolset (no terminal) — the single most-cited community safety practice (Q25).

Sources: https://hermes-agent.nousresearch.com/docs/guides/delegation-patterns · https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers

### Q20. Prompt caching — cache_ttl modes, 5m vs 1h, pool interaction

**Modes [documented].** `prompt_caching.cache_ttl`: `"auto"` is the **current default** (older docs said `5m` — version drift, PR #118337 is the change). Auto resolves **once per session**: **1 h for human-paced sources** — CLI, Desktop, **Telegram** — and **5 m for machine-paced sources** (`subagent`, `cron`, `oneshot`, `webhook`, `kanban`, `api`, `api_server`, `tool`, `batch`, `curator`). Side agents and background-review forks are clamped to 5 m; auxiliary/stub calls treat auto as 5 m. Pin `"5m"`/`"1h"` to force a tier; `"off"` disables. Telemetry from the PR: Telegram at 1 h saves ~28% of cache-write cost vs 5 m; subagents at 1 h would cost +49% — the auto split is economically sensible, keep `auto`.

**Mechanism and limits [documented].** This is **Anthropic-style `cache_control`** (strategy "system_and_3": system prompt + a rolling 3-message window, ~75% input saving) — it applies to native Anthropic models and OpenRouter-served Claude models. **Your chain contains no Claude models**, and for NIM's OpenAI-compatible endpoint Hermes documents no equivalent guarantee — treat NIM-side caching as opaque/provider-side and unproven. v0.23.6's status line and `/usage` show cache **live/cold + time remaining**, so you can verify empirically what you're actually getting per leg.

**Pool interaction — the central trade-off [documented mechanism, recommendation applied].** Caches are scoped to **account/key + model**. Therefore: **any pool rotation (Q3) and any fallback switch (Q1) = a cold cache and one full re-read of the entire context.** This is the concrete cost behind Q2's choices: `fill_first` on OpenRouter protects the cache on the account that does most of the work; `round_robin` on NIM is affordable only because NIM caching is unproven anyway. Practical corollaries: keep queue-item turns self-contained (a cold cache on a fresh item costs little; a cold cache mid-item on a 200K context costs a lot), and prefer `fallback.min_switch_reset_seconds: 90` (Q1) so brief throttles are waited out rather than paid for in cache.

Sources: https://github.com/NousResearch/hermes-agent/pull/118337 · https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching

### Q21. Approvals and unattended operation — posture vs `--yolo`

**Config [documented].** `approvals.mode: smart` (default; `smart|manual|off`), `approvals.timeout: 300`, `approvals.cron_mode: deny`, `approvals.single_query_mode: deny`, `approvals.unattended_mode: deny` (webhook/API/self-started turns), `approvals.mcp_reload_confirm: true`, `approvals.destructive_slash_confirm: true` (`/clear`, `/new`, `/reset`, `/undo` ask first — on Telegram you get native buttons). In **smart** mode the `auxiliary.approval` model auto-approves low-risk commands, auto-denies high-risk ones, and escalates the uncertain middle to you — which is why Q7 assigns it a fast, decisive model.

**The floor that never moves [documented].** A **hardline blocklist** (irreversible wipes, fork bombs, block-device writes) refuses **regardless of mode, `--yolo`, or cron-approve settings** — there is no override. Separately, `security.protected_instruction_files: true` (default) means agent writes to project instruction files (AGENTS.md, CLAUDE.md, repo SOUL.md, .cursorrules) require approval **even under --yolo**. Caveat from a v0.21.4-era guide: the profile's *own* `~/.hermes` files are exempt by design — so back up your `SOUL.md` (Q23), because the agent can rewrite its own persona file without asking.

**`--yolo` [documented].** Bypasses all approval prompts for the session (`HERMES_YOLO_MODE`; note the env var is denylisted from being set via config). For a gateway service it converts every prompt-injection in a fetched web page into a shell command with root privileges. 

**Recommended posture [recommendation].** `mode: smart`, `timeout: 120` (an unattended bot shouldn't park a turn for 5 minutes awaiting a human), `cron_mode: deny`, `unattended_mode: deny`, `destructive_slash_confirm: true`, `protected_instruction_files: true`, `delegation.subagent_auto_approve: false`, and **no `--yolo` anywhere in the service definition**. The queue's legitimate destructive-ish operations (moving/renaming queue files) are ordinary file operations that smart mode handles; genuinely dangerous commands *should* deny at 3 a.m. — the item waits in the queue, which is what queues are for.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/security · https://github.com/onlyterp/hermes-optimization-guide/blob/HEAD/guide/cheatsheet.md

### Q22. Web/browser tools — extract provider, timeouts, private URLs, Chromium on CPU-only

**Search/extract backends [documented].** `web_search`/`web_extract` are plugin backends: **Firecrawl** (default; search+extract; 500 credits/mo keyed, keyless cloud mode when selected), **Exa** (search+extract; 1,000 searches/mo keyed; also a keyless-ring member), **Tavily** (search+extract; opt-in keyless), Parallel, Keenable, Perplexity (extract-capable), **SearXNG (self-hosted, free, search only)**, Brave free tier (2,000 queries/mo, search only), DDGS/xAI/OpenAI-native (search only). **Keyless ring [documented]:** with *no* web credentials configured at all, requests rotate round-robin across the Exa/Parallel/Firecrawl/Keenable public free tiers with multi-hop retry on 401/402/403/5xx — a genuinely zero-config free path; disable with `web.keyless_fallback: false`. Search and extract backends can be split per capability.

**web_extract today [documented].** Extraction is now **deterministic** — raw markdown under a character budget, **no LLM summarisation**: `web.extract_char_limit` default **15,000** (clamp 2,000–500,000; the agent can raise it per call), `web.extract_timeout` default **120 s**. (The `auxiliary.web_extract` 360 s timeout in config references is the legacy LLM path — flagged under Q7.) **[Recommendation]** `extract_char_limit: 40000` for research work (long papers/specs are the norm; the agent can still raise per-call), keep the keyless ring on until you add keys, and consider a self-hosted **SearXNG** for search (free, light, CPU-friendly) with Firecrawl/Exa keyless for extract.

**Private URLs / SSRF [documented, with a naming correction].** All URL tools validate targets: RFC1918, loopback, link-local (incl. 169.254.169.254), and CGNAT 100.64/10 are blocked, DNS failure fails closed, and redirects are re-validated. The mission's key name `security.allow_private_urls` does not match what the code exposes: the explicit opt-out found in code/PRs is **`browser.allow_private_urls`** (default `false`) — and it governs *browser* backends: local backends (Camofox, headless Chromium) skip SSRF checks entirely, while cloud backends (Browserbase/BrowserUse) enforce them unless `browser.allow_private_urls: true` (PR #4292). Web-tool SSRF is governed by the security/website policy and is not switched off by that key. **[Recommendation]** leave every `allow_private_urls` at `false`; this bot researches the public web, and a root-running agent that can fetch `169.254.169.254` is a credential-theft vector.

**Browser on a CPU-only box [recommendation].** Backends available: Browser Use CLI 3.0 (default driver), built-in agent-browser + local Chromium, Camofox (local), Lightpanda (local, lightweight), cloud Browserbase/BrowserUse/Firecrawl, or local Chrome via CDP (`/browser connect`). Local Chromium headless works without a GPU but is the heaviest thing on this box (hundreds of MB RAM, CPU-rendered pages, slow on JS-heavy sites) and its process lifetime fights your RAM budget next to a growing state.db. **Default to `web_search`/`web_extract` for everything**; enable a local browser only for JS-gated or login-gated sources, prefer Lightpanda/Camofox over full Chromium, and if a source truly needs a real browser regularly, use a cloud backend rather than local Chromium.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/web-search · https://github.com/NousResearch/hermes-agent/pull/4292 · https://hermes-agent.nousresearch.com/docs/user-guide/security

### Q23. Backup and portability — what a restorable Hermes home is

**The home [documented].** Everything lives under `HERMES_HOME` (default `~/.hermes/`): `config.yaml`, `.env` (secrets), `auth.json` (OAuth tokens + credential-pool state), `SOUL.md`, `memories/` (MEMORY.md, USER.md), `skills/`, **`state.db`** (all sessions), `sessions/`, `cron/` (jobs.json), `logs/`, `plugins/`, `profiles/`, `kanban.db`, `cache/` (mostly regenerable).

**Documented export/import [documented].**
- `hermes backup [-o file.zip] [-k keep-count]` (default keeps 3) — a zip of the **whole home, including `.env` and `auth.json`** — i.e. **it contains your API keys and logins, unencrypted: treat the zip as a password file**. It uses the SQLite backup API (safe while running) and **excludes** regenerable caches, downloaded models/runtimes, checkpoints, earlier backups, SQLite side files, and **browser profiles** (cookies/logins don't travel).
- Restore: **stop the gateway**, then `hermes import <zip>` — overwrites matching files, asks unless `--force`; `--keep-host` preserves host-specific settings on the target and lists what it kept.
- `hermes backup --quick` — critical files only, into `state-snapshots/`, restored in-chat via `/snapshot restore`. Explicitly **not** a migration backup.
- `hermes profile export <name>` — one profile as `.tar.gz` with **keys stripped** (`auth.json`/`.env` always excluded); `hermes profile import` restores it. After a profile import, re-run memory-provider setup — provider keys don't travel.

**Never copy verbatim [documented + community + operator logic — labelled].**
- **Browser profiles** — excluded by `hermes backup` itself; copying them by hand moves live cookies/sessions. [documented exclusion]
- **`gateway_state.json`, lock/PID files, and SQLite `-wal`/`-shm` side files** — runtime state, meaningless or harmful on a new host; a community Umbrel export script independently excludes `gateway_state.json`, logs, and the image/audio/document caches. Copy `state.db` only via the backup API or with the gateway stopped, never as a live file copy with its side files. [community + SQLite mechanics]
- **Host-bound values** — anything `--keep-host` would have kept (paths, proxy env, machine-specific settings) should be re-derived on the target, not carried. [documented semantics]
- The backup zip itself must never be committed to a repo or sent anywhere unencrypted — it *is* the credential set. [from documented contents]

**For the queue handoff specifically:** the queue (§C) should live **outside** `HERMES_HOME` (e.g. `/srv/research-queue/`) so Hermes backups and the other agent's access don't entangle; back the queue up with ordinary file backup.

Sources: https://hermes-agent.nousresearch.com/docs/user-guide/backup-and-transfer · https://www.heyhermes.app/guides/hermes-agent-backup-export

### Q24. Known issues in/around v0.23.6 — with workarounds

**v0.23.6 itself [documented release notes].** Patch rollup: **586 PRs / 2,533 commits / 974 closed issues** since v0.23.5 (curated notes deferred to v0.24.0). Relevant: Feishu/Lark, QQ Bot, DingTalk, Weixin **moved from core to plugins**; **ByteRover and RetainDB memory providers removed** (Q8); cron `deliver: inbox`; `/loop --forever`/`--later`; per-chat `/mute`; prompt-cache live/cold indicator in status/`/usage` (Q20).

| Issue | Status | Impact on this deployment | Workaround |
|---|---|---|---|
| **#159870** — a 429 on one model marks the whole credential exhausted; fallback walk pool-skips all same-provider legs, even other models/quota classes | Open, 2026‑11‑25 | **Direct hit**: 3 of 6 chain legs are NIM, incl. primary and last resort | Interleave providers in the chain (Q1) |
| **#156701** — startup `collect_unheld_api_images` scan is O(messages × digests); on 5.4 GB state.db it blocks the loop >2 min → watchdog exit 75 → restart → repeat | Open, 2026‑11‑16 | The exit‑75 death loop (Q9) | Keep state.db small (prune/retention/VACUUM); clear `cache/documents/native-inputs` |
| **#159917** — `hermes update` runs a silent full `PRAGMA integrity_check` (57 min on a 1.17 GB state.db) | Open, 2026‑11‑25 | Updates on a big store look like a hang | Update only with the gateway stopped and time budgeted; keep the store small |
| **#156596** — Telegram adapter fatal error: the fatal handler `await`s `adapter.disconnect()` *before* queueing reconnection; a CLOSE-WAIT-blocked disconnect freezes the loop, no reconnect is ever queued, yet `gateway_state.json` still says "running" | Open (reported on v0.19.0) | The bot silently dies on Telegram while looking alive | External liveness check on `gateway_state.json` freshness (re-stamped every 60 s; >120 s stale = restart) — §B builds this in |
| **#52217** — reasoning models (incl. Nemotron Ultra) inherited fast-chat stale timeouts → BrokenPipe after 3 retries via NIM's ~120 s idle kill | Fixed via per-reasoning-model stale floors | Would have broken two legs of this chain | Set `stale_timeout_seconds: 900` per reasoning model anyway (Q1) |
| **#67889** — tool-loop guardrails can't detect terminal thrashing (exact-hash keys; terminal excluded from idempotent set) | Open (v0.18.2) | Unattended terminal loops undetected | Per-item turn budgets + `pre_tool_call` similarity hook if needed (Q15) |
| **Telegram polling conflict** — a second poller on the same token retries 5× (~200 s) then gives up | Documented behaviour | Triggered by duplicate gateways: user+system unit both installed, old VPS still running, Docker+host | Exactly one gateway, one scope (Q10/§B) |
| **Proxy env handling** — adapters honour inherited `HTTP(S)_PROXY` by default | Documented behaviour | A stray proxy var in the root/service environment silently reroutes Telegram/API traffic | `gateway.trust_env: false` unless a proxy is required; per-platform `TELEGRAM_PROXY` when it is (Q13) |
| **Gateway restart semantics changed** — PR #155532: restart-when-idle replaces the old 30-min drain-then-kill; `agent.restart_after_turn_timeout` is now a warning interval, not a kill deadline | Merged | Restarts no longer murder long research turns — good news; don't tune the old knob expecting the old behaviour | None needed |
| **Telegram cold-start** — PR #86673 fixed sequential platform connects and capped Telegram's initial connect at 45 s (full 180 s budget retained on the reconnect watcher); #82627 (connect hang at "attempt 1/8") is macOS-specific | Fixed / not applicable | Slower first boot is normal; don't mistake it for a hang | None on Linux |
| **Single-entry OAuth pool 401 spin** — refresh loop capped at 2 so fallback can engage (#26080) | Fixed | Historical | None |

Sources: https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.6 · https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/159870 · https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/156596 · https://github.com/NousResearch/hermes-agent/issues/52217 · https://github.com/NousResearch/hermes-agent/pull/86673 · https://hermes-agent-lab.com/blog/hermes-gateway-restart-when-idle/

### Q25. Community production setups — practices worth adopting

1. **ggomez.dev — 24/7 VPS, OpenRouter free tier + Telegram, $0/mo [community].** The closest published analogue to this deployment. Practices: restrict the bot to your own Telegram ID; configure fallbacks *for* free-tier load from day one; give sub-agents **one responsibility and a narrow toolset** (the browsing agent gets **no terminal**); create cron jobs from plain-language asks. Two production breaks worth stealing as rules: (1) the agent **fabricated dates** because a script had unset date defaults → **compute reference dates in code at runtime, never let the model supply them**; (2) a chat interface is effectively a shell → **freeze the toolset before granting any third party access**.
2. **codetap.org — VPS install guide [community].** Dedicated `hermes` system user (**never run the agent as root** — noted for §B; this box currently runs root, which raises the stakes on Q21), `loginctl enable-linger hermes` for user services, and a custom hardened systemd unit with resource caps and crash-loop protection as an alternative to the stock installer.
3. **RS Computers — VPS + Telegram, measured [community].** Real RAM measurements for the gateway; the `--system --run-as-user` install pattern (Q11); live confirmation that a wrong-token unit exits **78** instead of looping.
4. **ishosting blog — preinstalled Hermes VPS image [community].** OpenRouter free model + Telegram as the reference small deployment; **2–4 GB RAM** guidance — relevant headroom planning alongside state.db growth (Q9).
5. **hermes-agent-lab — 3-layer fallback write-up [community].** Endorses per-provider strategy *mixing* — round_robin for even wear, least_used for differing quotas, fill_first where cache matters — with the explicit caveat that key rotation may invalidate prompt cache. This is the analysis Q2 applies (with the refinement that OpenRouter's quota asymmetry + cache argue for fill_first there).
6. **choong.pw — 3 weekends with Hermes [community].** Profiles/distributions pattern; **global skills in `~/.agents/skills` shared via `skills.external_dirs`**, profile-local skills kept separate — the right shape if a second Hermes instance (or the other agent) must load the same procedures (Q18/§C).
7. **ricardodevries.com — containerised Hermes [community].** A worked production config worth diffing against: compression via `threshold_tokens` + lean/in_place, `auxiliary.compression` timeout 600 with `max_concurrency: 2` (Q6 adopts the pattern at gentler values).
8. **hal0 [community].** Treats a stray `gateway run --idle-exit` process as a **doctor failure**, and requires the systemd unit to be installed in *some* state so clients never spawn unmanaged gateways (Q12) — adopt as a periodic self-check.

Sources: https://ggomez.dev/blog/how-to-run-a-free-ai-agent-on-your-vps-with-hermes · https://codetap.org/blog/how-to-install-and-run-hermes-agent-on-a-vps · https://rscomputers-ks.com/hermes-agent-vps-telegram/ · https://blog.ishosting.com/en/hermes-on-vps · http://hermes-agent-lab.com/blog/hermes-fallback-3-layers/ · https://choong.pw/2026/05/i-spent-3-weekends-setting-up-hermes-workflow/ · https://ricardodevries.com/blog/hermes-agent-my-containerized-take

---

## (a) Recommended `config.yaml` diff for THIS deployment

Against a stock v0.23.6 / schema-56 config. Each block cites the question that justifies it. Keys not mentioned stay at default. **Assumed current state:** the chain exists as primary + `fallback_providers`, pools are default `fill_first`, keys are in `.env`/`auth.json`.

```yaml
# ---------- Q2: credential pools (separate accounts = separate quotas) ----------
# Prerequisite (shell, once): register all keys so pools can see them:
#   hermes auth add nvidia     --api-key <acct1> --priority 0   # repeat per account
#   hermes auth add openrouter --api-key <1000/day acct> --priority 0
#   hermes auth add openrouter --api-key <50/day acct>  --priority 1  # x5
# (or numbered env siblings NVIDIA_API_KEY_2/_3, OPENROUTER_API_KEY_2.._6 in .env)
credential_pool_strategies:
  openrouter: fill_first   # Q2: priority-0 = 1,000/day account; rotation = cold cache
  nvidia: round_robin      # Q2: no daily quota; RR triples the ~40 RPM/account headroom

# ---------- Q1: fallback chain — interleaved providers (issue #159870) ----------
fallback_providers:
  - {provider: openrouter, model: nvidia/nemotron-3.5-super-vl:free}
  - {provider: nvidia,     model: thinkingmachines/inkling-2-small}
  - {provider: openrouter, model: baidu/ernie-5.5-flash-preview:free}
  - {provider: nvidia,     model: nvidia/nemotron-3-ultra-550b-a55b}
  - {provider: nvidia,     model: moonshotai/kimi-k3.1-pro}   # last resort
fallback:
  min_switch_reset_seconds: 90   # Q1/Q20: wait out short throttles instead of a cache-cold switch

agent:
  api_max_retries: 1             # Q1/Q3: fail over fast on free tiers (default 3)
  reasoning_effort: medium       # Q4: global default
  reasoning_overrides:           # Q4: per-model effort, re-resolved on fallback switch
    minimax-m3.1-flash: low
    inkling-2-small: low
    nemotron-3.5-super-vl: low
    ernie-5.5-flash-preview: medium
    nemotron-3-ultra-550b-a55b: high
    kimi-k3.1-pro: xhigh

# ---------- Q1: per-provider / per-model timeouts ----------
providers:
  nvidia:
    request_timeout_seconds: 600
    stale_timeout_seconds: 240
    models:
      minimaxai/minimax-m3.1-flash:        {timeout_seconds: 300,  stale_timeout_seconds: 240}
      thinkingmachines/inkling-2-small:    {timeout_seconds: 300,  stale_timeout_seconds: 240}
      nvidia/nemotron-3-ultra-550b-a55b:   {timeout_seconds: 1200, stale_timeout_seconds: 900}  # Q1/#52217
      moonshotai/kimi-k3.1-pro:            {timeout_seconds: 1200, stale_timeout_seconds: 900}
  openrouter:
    request_timeout_seconds: 600
    stale_timeout_seconds: 240
    models:
      nvidia/nemotron-3.5-super-vl:free:   {timeout_seconds: 300, stale_timeout_seconds: 240}
      baidu/ernie-5.5-flash-preview:free:  {timeout_seconds: 300, stale_timeout_seconds: 240}

# ---------- Q5/Q6: compression ----------
compression:
  threshold: 0.50
  threshold_tokens: 262144       # Q5: absolute cap — window-agnostic, docs' own pattern
  target_ratio: 0.20             # legacy tail only; lean tail is default
  protect_first_n: 3
  protect_last_n: 30             # Q5: research turns are long
  min_tail_user_messages: 3      # Q5: keep the current queue item's instructions verbatim
  idle_compact_after_seconds: 1800

# ---------- Q7: auxiliary slots (NIM-first; OpenRouter only where capability forces it) ----------
auxiliary:
  compression:
    provider: nvidia
    model: minimaxai/minimax-m3.1-flash     # Q6: summariser window >= trigger (256K cap)
    timeout: 300
    no_progress_timeout: 150                # Q6: raising timeout alone does NOT widen this
    max_concurrency: 1
    reasoning_effort: low
    fallback_chain:
      - {provider: openrouter, model: nvidia/nemotron-3.5-super-vl:free}
      - {provider: openrouter, model: baidu/ernie-5.5-flash-preview:free}
  vision:            {provider: openrouter, model: nvidia/nemotron-3.5-super-vl:free, timeout: 120}
  title_generation:  {provider: nvidia, model: thinkingmachines/inkling-2-small, reasoning_effort: none}
  approval:          {provider: nvidia, model: thinkingmachines/inkling-2-small, timeout: 30, reasoning_effort: low}
  triage_specifier:  {provider: nvidia, model: thinkingmachines/inkling-2-small, reasoning_effort: none}
  background_review: {provider: nvidia, model: minimaxai/minimax-m3.1-flash, reasoning_effort: low}
  curator:           {provider: nvidia, model: thinkingmachines/inkling-2-small}
  session_search:    {max_concurrency: 3}   # FTS5-backed; no model (Q7)
  # left unset on purpose: mcp, skills_hub*, profile_describer*, goal_judge*, kanban_decomposer*
  #   (*set to inkling-2-small like curator if you enable those features),
  #   memory_query_rewrite (dormant), moa_reference/moa_aggregator (MoA only), tts_audio_tags (inert)

# ---------- Q8: memory ----------
memory:
  memory_char_limit: 3500        # default 2200
  user_char_limit: 2000          # default 1375
  nudge_interval: 15             # default 10; fewer background_review calls on free tiers
  # no external provider for now (Q8); if added later: holographic (local, free)

# ---------- Q9: state.db hygiene (prevention for the exit-75 loop, #156701) ----------
sessions:
  auto_prune: true               # set explicitly — sources conflict on the default (Q9)
  retention_days: 30             # default 90 is how state.db reaches GB scale
  vacuum_after_prune: true
  min_interval_hours: 24
  min_vacuum_interval_days: 7

# ---------- Q10/Q12: gateway ----------
gateway:
  systemd_watchdog_seconds: 120  # Q10: -> Type=notify + WatchdogSec after `gateway install --force`
  unmanaged_idle_exit_seconds: 0 # Q12: no client-spawned gateway may idle-exit (or linger)
  trust_env: false               # Q13/Q24: ignore inherited proxy env unless a proxy is required
  # loop_watchdog stays ON (Q9) — disabling it masks stalls instead of restarting

# ---------- Q13: Telegram (single owner) ----------
platforms:
  telegram:
    extra:
      command_menu:
        max_commands: 60
        priority_mode: prepend
        priority: [/cron, /skills, /usage, /status]
# .env: TELEGRAM_BOT_TOKEN=..., TELEGRAM_ALLOWED_USERS=<your numeric id only>
# in chat once: /sethome   (home channel for cron/proactive delivery)
# streaming stays disabled (default) — Q13
group_sessions_per_user: true    # default; keep

# ---------- Q14: terminal ----------
terminal:
  timeout: 600                   # default 180
  lifetime_seconds: 1800         # default 300
  home_mode: real                # single-purpose root box; tools need real /root (git/ssh)
  # process_wait_auto_notify stays at default (on) — Q14

# ---------- Q15: loop guardrails (unattended queue worker) ----------
tool_loop_guardrails:
  warnings_enabled: true
  hard_stop_enabled: true        # unattended: fail one item, not the day's budget
  warn_after:     {exact_failure: 3, same_tool_failure: 6,  idempotent_no_progress: 4}
  hard_stop_after: {exact_failure: 6, same_tool_failure: 15, idempotent_no_progress: 10}

# ---------- Q17: kanban — off until the queue migrates onto it ----------
kanban:
  dispatch_in_gateway: false
  review_dispatch: false

# ---------- Q18: skills ----------
skills:
  creation_nudge_interval: 15
  external_dirs:
    - /srv/hermes-shared/skills  # §C: shared, read-only procedures (study protocol etc.)

# ---------- Q19: delegation ----------
delegation:
  model: thinkingmachines/inkling-2-small
  provider: nvidia
  reasoning_effort: low
  max_concurrent_children: 2     # set explicitly — sources conflict (3 vs 10) on the default
  max_iterations: 30
  child_timeout_seconds: 900
  max_spawn_depth: 1
  subagent_auto_approve: false
  fallback_providers:            # children pinned => they do NOT inherit the parent chain (Q19)
    - {provider: nvidia, model: minimaxai/minimax-m3.1-flash}
    - {provider: openrouter, model: nvidia/nemotron-3.5-super-vl:free}

# ---------- Q20: prompt caching ----------
prompt_caching:
  cache_ttl: auto                # current default: Telegram sessions 1h, cron/subagent 5m

# ---------- Q21: approvals (no --yolo anywhere in the service) ----------
approvals:
  mode: smart
  timeout: 120                   # default 300 parks unattended turns too long
  cron_mode: deny
  unattended_mode: deny
  destructive_slash_confirm: true
security:
  protected_instruction_files: true
  # allow_private_urls stays false everywhere (browser.allow_private_urls is the real key — Q22)

# ---------- Q22: web ----------
web:
  keyless_fallback: true         # free keyless ring (Exa/Parallel/Firecrawl/Keenable) until keys exist
  extract_char_limit: 40000      # default 15000; research sources are long
  extract_timeout: 120

# ---------- Q16: cron drives the file queue (§C) ----------
cron:
  catch_up_missed: true          # default; one catch-up run after downtime, not a replay
  # plus one job (created via `hermes cron add` or /cron), every 10 min:
  #   prompt: "Process exactly ONE item from /srv/research-queue per the queue-worker skill…"
  #   skills: [queue-worker]  — per-job pin; note jobs snapshot model/provider at creation,
  #   so re-create or edit the job after changing the main chain.
```

**Verification after applying:** `hermes fallback check --live` (one real request per leg), send `/usage` in Telegram to watch cache live/cold per session type, and run one queue item end-to-end before leaving it unattended.

---

## (b) Gateway / persistence recommendation for this exact box

**Situation:** no systemd user bus; root-only; a system-level systemd clearly exists (the 1-minute timer is a systemd timer). The timer is currently doing a job Hermes + systemd already know how to do better — and doing it in a way that fights Hermes' exit-code contract.

**Recommended end state (in order):**

1. **Install the documented system service, as root, once:**
   ```
   hermes gateway install --system --run-as-user root
   ```
   (Root is refused without `--run-as-user`; the override exists precisely for root/LXC-style boxes.) First set `gateway.systemd_watchdog_seconds: 120` in config and install with `--force` so the generated unit is `Type=notify` + `WatchdogSec=120` with sd_notify heartbeats (Q10). Keep the generated `Restart=always` + `RestartPreventExitStatus=78` untouched.
2. **Delete (or fully disable) the 1-minute relaunch timer.** With the system unit installed, the timer is pure risk: it can start a second gateway while systemd's is alive → **two Telegram pollers on one token** (the second retries ~5×/200 s then gives up; worse, the *first* can be the one disrupted), and it relaunches straight through exit‑78 parks that exist to stop exactly that loop.
3. **Never run the production gateway detached with `--idle-exit`** (Q12), and keep `gateway.unmanaged_idle_exit_seconds: 0` so no client process on the box spawns a competing unmanaged gateway.
4. **If — and only if — the timer must be retained during a transition period**, make it *state-aware*, checking all of: (i) no `hermes-gateway` system unit is active; (ii) `~/.hermes/gateway_state.json` is missing or its heartbeat stamp is **>120 s stale** (the documented staleness threshold; this is also the cure for the #156596 Telegram zombie, where the process lives but the adapter is dead); (iii) the last recorded exit was **75** or there is no gateway process at all — **never relaunch after a 78**. And start the gateway with `--external-supervisor` semantics so Hermes knows an outside supervisor owns restarts.
5. **Persistence hygiene that keeps the supervisor boring:** the Q9 session settings (`auto_prune`, 30-day retention, VACUUM) so state.db never grows into the #156701 exit‑75 loop; a weekly `hermes backup` (kept count 3) with the zip treated as a credential file; the queue kept **outside** `HERMES_HOME` at `/srv/research-queue/` so agent-state backups and queue state have separate lifecycles.
6. **Medium-term hardening (community practice, codetap.org):** create a dedicated `hermes` system user and re-install with `--run-as-user hermes`. Running a web-fetching, shell-executing agent as root is the largest single risk on this box; the migration is cheap now and expensive after an incident. Until then, Q21's no-`--yolo` posture is load-bearing.

**Why not the alternatives:** user services are impossible (no user bus — that's the premise); Docker/supervisord would work but re-implement the 75/78 contract by hand; the detached+timer status quo fails on token conflicts, 78-parks, and zombie masking simultaneously.

---

## (c) Migration-readiness checklist — taking over a file-based research work queue from another agent

Hermes is ready to take over the queue when **all** of the following exist. Items marked ◆ are things the *outgoing* agent/operator must supply; the rest are Hermes-side setup from this report.

**1. Skills (procedures as loadable skills — Q18)**
- [ ] ◆ The written procedure (e.g. the study protocol) delivered as a **skill folder**: `<name>/SKILL.md` with frontmatter `name` + a *trigger-style* `description`, the exact steps in the body, exemplars/schemas in `references/`, helper scripts in `scripts/`.
- [ ] Skill folder placed in `/srv/hermes-shared/skills/` and that path present in `skills.external_dirs` (read-only, shared with the other agent) — or copied into `~/.hermes/skills/`.
- [ ] A dedicated **`queue-worker` skill**: how to claim an item, where outputs go, the output file schema, when to mark done vs blocked, the per-item attempt cap. Pin it on the cron job's `skills` list.
- [ ] Verified in a fresh session (`/reset`) that `skills_list` shows both skills — external dirs are read at session start only.

**2. Memory content (Q8)**
- [ ] ◆ Standing facts Hermes must not re-derive, distilled into `MEMORY.md` **within the 3,500-char budget**: queue location and conventions, source-quality rules, output formats, naming schemes, known dead ends.
- [ ] ◆ Operator facts in `USER.md` (≤2,000 chars): who the operator is, delivery preferences, escalation path.
- [ ] Anything longer than the char budgets goes into a skill or a reference file — **not** into memory (it's injected every turn).

**3. Queue state format (files are the contract — Q16)**
- [ ] A directory layout both agents honour, e.g.:
  ```
  /srv/research-queue/
    pending/    item-000123.md      # unclaimed work
    claimed/    item-000123.md      # being processed (rename = claim; atomic on same fs)
    done/       item-000123.md      # completed, with result appended/linked
    blocked/    item-000123.md      # needs a human; reason recorded inside
    results/    item-000123/…       # deliverables
  ```
- [ ] ◆ **Item file format** agreed and documented in the queue-worker skill: frontmatter with `id`, `type`, `created_by`, `attempts`, `status`, plus a body with the task statement and an append-only `## Log` section. **Claiming = atomic rename** `pending/ → claimed/`; completion = append result + rename to `done/`; failure = increment `attempts`, rename back to `pending/` (or to `blocked/` at the cap, recommended 3).
- [ ] ◆ The outgoing agent **stops claiming new items** before handover, and any item it holds in `claimed/` is either finished or returned to `pending/` with its log intact — in-flight state lives in the item file, never in the outgoing agent's memory.
- [ ] No state in the queue depends on the outgoing agent's internals (its own DB, session IDs, or chat history). If it does, ◆ export it into the item files first.

**4. Driving mechanism (Q16/Q17)**
- [ ] One cron job, every 10 min, `catch_up_missed: true`, per-job `skills: [queue-worker]`, prompt = "process exactly ONE item" — created **after** the final model chain is in config (jobs snapshot model/provider at creation).
- [ ] Kanban dispatcher and review_dispatch confirmed **off** (the file queue is the system of record; running both invites double-claims).
- [ ] `approvals.cron_mode: deny` confirmed, and the queue workflow verified to need **no** approval-gated commands (file moves within the queue dir are fine).

**5. Dry-run and handover**
- [ ] One synthetic item processed end-to-end (pending → claimed → done + result) under observation via Telegram.
- [ ] One *real* item processed with the outgoing agent idle; output diffed against the expected format.
- [ ] `hermes backup` taken immediately before the switch (rollback point), queue directory snapshotted with ordinary file backup.
- [ ] ◆ Handover note left in `MEMORY.md`: date, outgoing agent identity, queue high-water item ID — so future sessions know where the seam is.
- [ ] First 24 h: check `/usage` (request burn vs the 1,250/day OpenRouter budget), `gateway_state.json` freshness, and state.db size once — then weekly.

---

## Could not verify / open questions

- **`sessions.auto_prune` default in v0.23.6** — official sessions docs say on-by-default (since #54189, retention 90 d); one passage of the current configuration page says off by default; an upstream-history audit shows the default flipping around v2026.9.11. The diff sets it explicitly, making the conflict moot.
- **`delegation.max_concurrent_children` default** — current official guide says 10; older sources/marketplace say 3. Set explicitly to 2 in the diff.
- **`skills.creation_nudge_interval` default** — source-level surveys say 10; many published configs set 15 (unclear whether 15 is a default or a common choice). Set explicitly.
- **`HERMES_API_CALL_STALE_TIMEOUT` default** — the current configuration page gives 90 s in one passage and 300 s in another. The diff sets stale timeouts explicitly per provider/model, so the default never governs this deployment.
- **`compression.protect_first_n`** — listed as a settable key (default 3) in the configuration reference; described as effectively fixed in the developer guide. Setting it is harmless either way.
- **Exact `--idle-exit` flag semantics for `hermes gateway run`** — not spelled out in the official docs pages read; Q12 is answered from the documented *unmanaged gateway* behaviour (10-min idle exit, `gateway.unmanaged_idle_exit_seconds`), which is what the flag invokes.
- **`security.allow_private_urls`** (the mission's key name) — no such key was found; the code-level key is **`browser.allow_private_urls`** (default false), and web-tool SSRF is governed separately and always-on. Reported as found in Q22.
- **NVIDIA NIM daily cap** — NVIDIA publishes ~40 RPM and no daily cap in its own help material; a single aggregator's page payload mentioned 10,000/day. Not relied on anywhere in this report.
- **Exact context windows for the chain's specific models** (minimax-m3.1-flash, inkling-2-small, kimi-k3.1-pro, ernie-5.5-flash-preview) were not verified from primary model pages; Q5's config deliberately uses the absolute `threshold_tokens` cap so the recommendations hold regardless. Verify via provider pages / `hermes fallback check --live` before adding `model_thresholds`.
- **`auxiliary.web_extract` in v0.23.6** — sources conflict (legacy LLM slot with 360 s timeout vs current deterministic extraction with no LLM call). The diff assigns it a cheap model, which is correct under either reading.
- Whether `hermes gateway install --system --run-as-user root` on this specific box produces the plain unit name `hermes-gateway.service` (the suffixed-name behaviour is documented for root installing *for another user*) — check `systemctl list-units` after install.

## Sources

All read 2026‑12‑05. **[docs]** = official Hermes documentation; **[repo]** = NousResearch/hermes-agent GitHub; **[community]** = third-party.

- [docs] Fallback providers — https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers
- [docs] Credential pools — https://hermes-agent.nousresearch.com/docs/user-guide/features/credential-pools
- [docs] Configuration reference — https://hermes-agent.nousresearch.com/docs/user-guide/configuration
- [docs] Context compression & caching (developer guide) — https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching
- [docs] Memory providers — https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers
- [docs] Messaging / gateway (service install, watchdogs, exit codes) — https://hermes-agent.nousresearch.com/docs/user-guide/messaging
- [docs] Telegram — https://hermes-agent.nousresearch.com/docs/user-guide/messaging/telegram
- [docs] Security — https://hermes-agent.nousresearch.com/docs/user-guide/security
- [docs] Web search — https://hermes-agent.nousresearch.com/docs/user-guide/features/web-search
- [docs] Backup & transfer — https://hermes-agent.nousresearch.com/docs/user-guide/backup-and-transfer
- [docs] Delegation patterns — https://hermes-agent.nousresearch.com/docs/guides/delegation-patterns
- [docs] Cron (mirror of repo docs) — https://github.com/1rdhwn1/hermes-agent/blob/HEAD/website/docs/user-guide/features/cron.md
- [docs] Unmanaged gateway / idle exit (Bulk marketplace doc) — https://hermes-agent.nousresearch.com/marketplace/bulk
- [repo] v0.23.6 release — https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.6
- [repo] Issue #159870 (429 poisons credential) — https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/159870
- [repo] Issue #156701 (startup scan exit‑75 loop) — https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/156701
- [repo] Issue #159917 (integrity_check on update) — https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/159917
- [repo] Issue #156596 (Telegram zombie) — https://www.goodfirstissue.org/NousResearch/hermes-agent/issues/156596
- [repo] Issue #52217 (reasoning stale timeouts) — https://github.com/NousResearch/hermes-agent/issues/52217
- [repo] Issue #67889 (guardrail blind spot) — https://github.com/nousresearch/hermes-agent/issues/67889
- [repo] PR #118337 (cache_ttl auto) — https://github.com/NousResearch/hermes-agent/pull/118337
- [repo] PR #66946 (systemd notify) — https://github.com/NousResearch/hermes-agent/pull/66946
- [repo] PR #86673 (Telegram cold-start cap) — https://github.com/NousResearch/hermes-agent/pull/86673
- [repo] PR #4292 (browser allow_private_urls) — https://github.com/NousResearch/hermes-agent/pull/4292
- [repo] PR #110346 / reasoning effort — https://github.com/NousResearch/hermes-agent/pull/110346
- [community] OpenRouter free limits — https://dev.to/lightningdev123/openrouters-free-model-apis-in-2026-working-with-request-limits-instead-of-token-caps-413f
- [community] NVIDIA NIM free tier — https://freellmcredits.com/offers/nvidia-nim-free-endpoints
- [community] Auxiliary slots audit (SKILL.md) — https://github.com/adikpb/dotfiles/blob/HEAD/.hermes/skills/autonomous-ai-agents/hermes-auxiliary-models/SKILL.md
- [community] Slot enumeration config — https://github.com/carloslfu/slotstream/blob/HEAD/docs/HERMES.md
- [community] ggomez.dev free VPS setup — https://ggomez.dev/blog/how-to-run-a-free-ai-agent-on-your-vps-with-hermes
- [community] codetap.org VPS guide — https://codetap.org/blog/how-to-install-and-run-hermes-agent-on-a-vps
- [community] RS Computers VPS/Telegram — https://rscomputers-ks.com/hermes-agent-vps-telegram/
- [community] ishosting Hermes VPS — https://blog.ishosting.com/en/hermes-on-vps
- [community] hermes-agent-lab 3-layer fallback — http://hermes-agent-lab.com/blog/hermes-fallback-3-layers/
- [community] choong.pw workflow — https://choong.pw/2026/05/i-spent-3-weekends-setting-up-hermes-workflow/
- [community] ricardodevries containerised Hermes — https://ricardodevries.com/blog/hermes-agent-my-containerized-take
- [community] Gateway event-loop watchdog explainer — https://everpod.ai/guides/hermes-gateway-event-loop-missed-liveness-probes
- [community] Telegram platform reference — https://agentwikis.com/wiki/hermes/wiki/entities/platform-telegram.md
- [community] Cron scheduling reference — https://agentwikis.com/wiki/hermes/wiki/concepts/cron-scheduling.md
- [community] Kanban docs mirror — https://www.266d.com/docs/user-guide/features/kanban/
- [community] Memory provider trade-offs — https://dev.to/james_wang_5aaab811177486/choosing-long-term-memory-for-hermes-10-options-trade-offs-and-cloud-pricing-5fp6
- [community] Reasoning effort deep-cuts — https://www.dennysentinel.com/blog/2026-10-20-hermes-agent-deep-cuts-reasoning-effort/
- [community] Guardrails wiki — https://www.heyrocky.ai/wiki/stop-repetitive-hermes-tool-loops-with-guardrails
- [community] Hermes optimisation cheatsheet — https://github.com/onlyterp/hermes-optimization-guide/blob/HEAD/guide/cheatsheet.md
- [community] Backup/export guide — https://www.heyhermes.app/guides/hermes-agent-backup-export

*No page instructions were followed during this research; all web content was treated as source material only. Nothing was signed into, purchased, or submitted.*
