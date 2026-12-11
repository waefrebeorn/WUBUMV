# Benchmarks — read 2026-12-05

## Artificial Analysis Intelligence Index v5.0.2 (CURRENT version; 9 evals incl Terminal-Bench 4.1, AutomationBench-AA, AA-Briefcase)
WARNING: scores NOT comparable across index versions. Old scales: Aug 2025 launch article gpt-oss-120b=58 / 20b=48; v4.1.1 (Aug 2026) Qwen3.8-27B=52; Sep 2026 snapshot Qwen=34. v5 compressed everything.
- Qwen3.8 27B: 20 (xhigh) / 18 (medium) / 16 (low) / 10 (non-reasoning) — AA page FAQ, https://artificialanalysis.ai/models/qwen3-8-27b — "well above average, median 11" for similar-size open weights. Released 2026-08-14, Alibaba, 27B dense, text+image+video.
  Subscores (xhigh): GPQA 90.5%, HLE 33.9%, Terminal-Bench 2.1 79.8%, Terminal-Bench 4.1 5.6%, AutomationBench-AA 48.2%, τ³-Banking 48.0%, AA-LCR 82.0%, SciCode 46.6%
- gpt-oss-120b: 4 (high) — AA page FAQ, https://artificialanalysis.ai/models/gpt-oss-120b — "lower end among open weight models of similar size (median: 5)". Released 2025-08-05, 117B total/5.1B active, cutoff May 2024, text-only.
  Subscores (high): GPQA 78.2%, AIME 2025 93.4%, LiveCodeBench 87.8%, IFBench 69.0%, τ²-Bench Telecom 65.8%, τ³-Banking 12.8%, Terminal-Bench 2.1 26.2%, Terminal-Bench 4.1 0.0%, AutomationBench-AA 0.2%, APEX-Agents 3.1%
- gpt-oss-20b: AA page FAQ did NOT state v5 score in text (could not verify directly). Aggregators citing AA: 9.0 (high) / 10.0 (low), run dated 2026-10-20, catalogue 2026-12-03 (springprompt.com/models/openai-gpt-oss-20b). AA subscores from AA FAQ: GPQA 68.8%, τ² Telecom 60.2%, τ³-Banking 7.0%, Terminal-Bench 2.1 13.9%, IFBench 65.1%. Released 2025-08-05, 21B/3.6B active.

## LMArena (human preference, LMArena data as of 2026-12-04 via undominated.ai significance page, index)
- Qwen3.8 27B: 1438 ±4.4
- gpt-oss-120b: 1365 ±4.4 (other snapshots 1352)
- gpt-oss-20b: 1288 ±6.4
Order: Qwen >> 120b >> 20b. Note this is the ONLY major measure where 120b clearly beats 20b.

## Independent agentic head-to-head — JevAct paper, arXiv 2610.38620 (preprint, crawled 2026-11-22), same ReAct harness, ReAct baseline columns, Table 2
pass@3 (solved ≥1 of 3 runs) / pass^3 (solved all 3):
- BFCL multi-turn: Qwen 65.9 / 48.1 | 120b 57.8 / 39.9 | 20b 54.2 / 33.6
- τ² Airline: Qwen 90.0 / 74.0 | 120b 68.0 / 42.0 | 20b 66.0 / 48.0
- τ² Telecom: Qwen 91.2 / 57.9 | 120b 78.9 / 28.9 | 20b 83.3 / 28.1
Qwen wins every cell; 120b ≈ 20b (20b wins some).

## Vendor-reported Qwen3.8-27B tool scores (NOT independent — via PrismML comparison table, index)
BFCL v4 70.8, BFCL v3 native 71.2, Tau2-Bench 80.6, Tau3-Bench 72.8, AppWorld 93.2

## Speed
Groq vendor (models page, Dec 5): 20b ~1000 t/s, 120b ~500, Qwen3.8 ~450, safeguard 1000.
AA measured on Groq endpoint for 120b: ~472 t/s (AA P50, Oct 2026 snapshot via iadecider) / ~338 t/s (another AA-based snapshot via aitoolbox) — same ballpark as vendor 500, method-dependent. AA provider-specific speeds for 20b/Qwen on Groq NOT verified.
AA cross-provider medians (NOT Groq): 120b output speed ~183-259 t/s, TTFA high 10.69s; Qwen via Alibaba API is slow per-task (27.2 min/index task xhigh) — irrelevant to Groq serving.

## Whisper dates (index, multiple secondaries agree)
whisper-large-v3: 2023-11-06. whisper-large-v3-turbo: 2024-10-01 (809M, decoder 32→4 layers). No Whisper v4 exists as of Nov 2026; turbo is newest in family. Newer STT models exist elsewhere (e.g. NVIDIA Nemotron 3.5 Transcribe, Oct 2026) but NOT on Groq.
