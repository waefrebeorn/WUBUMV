# Multi-key throughput evidence (gathered 2026-12-05, index searches)

## OpenRouter — keys do NOT multiply (definitive, docs-based)
- OpenRouter limits page (via TeamDay, tested 2026-11-15): "Making additional accounts or API keys will not affect your rate limits, as we govern capacity globally." Limits are per account across ALL :free models combined: 20 RPM always; 50 req/day if lifetime credit purchases < $10; 1,000/day once >= $10 purchased all-time. Day = UTC. Failed attempts count toward daily quota (OmniRoute issue #6842, citing OR docs). Counter visible via GET https://openrouter.ai/api/v1/key -> free_model_daily_requests {used, limit, remaining}.
  - https://www.teamday.ai/blog/openrouter-free-model-limits-2026
  - https://github.com/cheaper-inference/OmniRoute/issues/6842
  - https://resettoken.com/openrouter/ (account-wide, not per-model or per-key)
  - https://klymentiev.com/blog/openrouter-free-tier (rechecked 2026-11-28: "More accounts or keys do not add quota")
  - https://www.datastudios.org/post/openrouter-api-key-free-limits-free-routes-paid-access-and-byok (updated 2026-11-16: "additional accounts or API keys do not change rate limits, since capacity is governed globally")
- Upstream 429s are separate from account quota: TeamDay got 127 upstream 429s in 19 days while under own limits.

## NVIDIA NIM — account-level ceiling; per-model claim contested
- Forum reply on rate-limit-increase thread: "The 40 RPM ceiling on personal NVIDIA Developer accounts is the published free-tier cap and is not adjustable on a per-account basis." https://forums.developer.nvidia.com/t/request-for-nvidia-nim-api-rate-limit-increase-40-200-rpm/369798
- FreeLLMAPI (checked 2026-12-04): "The limit is per account, so all models share the same requests per minute"; treats NVIDIA as one pool of 40 RPM for the whole account; NVIDIA staff (Sept 2025, forum): limits vary per model and are not published; dashboard top-right shows personal limit. https://freellmapi.co/nvidia-nim-rate-limit
- byreference.net: "Rate limit is per account; creating additional accounts does not help" (40 RPM, no daily cap). https://byreference.net/how-to-use-claude-code-for-free/
- learningatlas: "multiple keys under one account share the same limit."
- CONTESTING source (single community skill, tests dated Jun 2026): claims 429 lockout is per-model not per-account (switching model on same key works after a 429; >12 min cooldown on the throttled model; no Retry-After header). https://github.com/herzxxvi/hermes-skill-9router/blob/HEAD/skills/account-provisioning/references/nvidia-nim-provider.md
- Synthesis used in report: two different layers. (1) 429 rate-limit layer ~40 RPM is account-level per most sources -> 3 keys on one account do NOT give 120 RPM. (2) 503 queue layer (max_wait_ms) is per-model GLOBAL shared capacity across all free users -> keys irrelevant; only switching models/providers escapes it. Even if the per-model 429 claim is partly true, model rotation (not key rotation) is the lever either way.

## TeamDay OpenRouter free benchmark (tested Oct 28 - Nov 6, 2026; 282 requests)
https://www.teamday.ai/blog/free-openrouter-models-benchmark-2026
- Only 5 of 16 free models answered every request: Nemotron 3.5 Super VL (20/20 answered, 20/20 passed, median 106 tok/s), Nemotron 3 Ultra (20/20, 20/20, 29 tok/s, "flawless and slow", 6.7s/req), Nemotron 3.5 Lightning (20/20 answered but only 12/20 passed; 0/7 JSON - reasoning burned the 400-token cap without parseable JSON), Cohere North Mini Code (20/20, 18 passed), Dots3-Note Preview.
- Both Gemma 4 free models answered 0/20 - every miss a 429 "temporarily rate-limited upstream" while OpenRouter showed endpoints at 100% uptime. => OpenRouter "uptime" != availability.
- Tool calling: 44/44 answered tool-call requests across nine models named right function + args. Failures are 429s, not bad calls.
- Inkling misses were 403 (endpoints only serve agentic coding harnesses).
- Router test (2026-11-11): openrouter/free 24/24 HTTP 200 vs 6/26 failures calling individual free models directly. https://www.teamday.ai/blog/openrouter-free-router-2026 — but in router test Nemotron 3 Ultra returned empty messages on 2 tool requests (stopped early); Flint and Nano Omni made correct calls.

## Kilo Code (context only - Q4 dropped per scope correction; NOT in recommendations)
Kilo Gateway serves the same :free Nemotron models at 200 req/hr per IP, no account; Hermes has a native kilocode provider. Noted only because its free lane re-serves OpenRouter free models; scope correction says no new providers in the recommended chain, so excluded from recommendations.
