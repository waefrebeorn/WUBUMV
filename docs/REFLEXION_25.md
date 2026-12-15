# Reflexion ledger — 25 cycles (2026-12-10, user-ordered self-improvement pass)

Source of truth: qc_v9/TAKE_MAP_V9.md taxonomy (487 lines): words 52, mouth 23,
mouth-onset 11, loop mentions 41, freeze mentions 100. Systematic tokens:
pucker 53 REJECT lines, prayin 17, stool 16, loop 16, regret 15, litany 12.
Each cycle = failure -> root cause -> fix APPLIED (tool/skill/memory), not advice.

## Generation failures
1. LONG LINES collapse/fabricate (L53 20w, L55-56 20w, AB 0/5). Root: >12 words/5s,
   model rushes (web-confirmed). Fix: clause-split to <=12 words BEFORE firing;
   preflight in build_lib.py warns >12. AC proved 4/5 held after split.
2. DIALECT normalization (done did/said -> didn't; stool->stew 4x). Fix: name the
   accent + "(never didn't, never don't)"; bank-search before rerolling (s13_stool
   sang stool exact). Codified as STUBBORN table in build_lib.py.
3. SHIPPED-FORM prose trips server refusal (6 bisections burned: V2-V10).
   Root: custom prompt shape, not plate/duration/lyric/footer/<d>/em-dash.
   Fix: ONLY the proven builder shape (LOOK+LEG+job()) ever fires. Banned custom prose.
4. OPEN plates -> pucker-onset/teeth-grin/loops (Phosphene/Claudia confirmed).
   Fix: NEUTRAL (closed-lip) plates default; AA03/AA04 first continuous keeps on NEUTRAL.
   WARNING: NEUTRAL_p03 renders DAYLIGHT — night jobs get daylight renders (disclosed on AA04).
5. LOOP RESET 2.1->3.0s on ~half of takes (41 mentions). Fix: treat as FRAGMENT by
   default; split at reset in assembly; porch-wide shots (Z01) break it; anti-loop
   wording added ("each gesture different... no looping motion") — AE testing.
6. MID-LINE CLOSED/PUCKER-HOLD (AB04, Z04, AC03). Fix: fragment spans only; never
   ship a take whose mid-line sampled frames are closed/held-pucker as continuous.
7. TWO-SHOT solo failure (S15b: Rallo never appears when only described).
   Fix: second character must be IN the plate (TWO_* plates); preflight warns.
8. CHAINING from source plate (t01->t02 jump cut). Fix: chain from PREVIOUS take's
   own last-good frame + describe/lock that frame (researched, applied t03).
9. VOICE normalization on merged phrases (S12y collapsed, S12z normalized).
   Fix: clause-2 standalone with accent-naming (S12aa held 'done said').

## Firing/ops failures
10. CAPTCHA mid-volley expiry burned Z02-Z05, AA04-05, AC02-05, AD03-05 (token
    refresh only at volley start). Fix: fire_wrap.py refreshes PER JOB + one retry.
11. No landed-take guard -> refire risk on reruns. Fix: fire_wrap skips existing mp4.
12. mvfire zombies / stale processes (pid 3354, 13332, 10840... seen across sweeps).
    Fix: fire_wrap sweeps + warns at start/end.
13. SLOW QUEUE misread as hang (AC02 20min). Fix: poll log mtime + ledger, not just
    tail; 15-25min/job is normal on bad-queue nights. Documented in skill.
14. Builder assert-crash loop (2509/2490/2527...): one char over = zero jobs written,
    then 'cannot read json' cascade. Fix: build_lib auto-fit demotes staging->accent->LEG,
    NEVER touches lyric text.
15. TYPO PATH fire (emu5) exit 127 + wasted cycle. Fix: preflight path check; always
    copy-paste the canonical constants, never retype.
16. Duplicate background batches (S/T double-fire, proc_20dbdace dup). Fix: one fire
    owner per volley; check ledger names before firing.

## Gate/QC failures
17. ASR-only gates passed garbage mouths early (s39 usable-span error). Fix (standing
    law): SINGING = ASR exact AND mouth articulates at onset/every sampled vowel;
    teeth-grin counts articulating, pucker on non-oo word / CLOSED = fail.
18. Copy-pasted gate snippet bug: head filenames via name[8:11] -> ad04/ad05_head
    never written, vision calls failed. Fix: gate_take.py (one command, full paths).
19. '[no result recorded]' verdict gaps (S09/S17i/S15f sheets lost). Fix: gate_take
    prints all four artifacts in one run; append verdict in same turn, never batch later.
20. Prompt-length cap friction (<=2495 working; builders asserted 2480 wrongly).
    Fix: CAP=2490 in build_lib; assert removed in favor of auto-fit.

## Assembly/master failures
21. WRONG MASTER AUDIO (track09.mp3 172s + -shortest -> 4397f). Fix: track01.ogg
    (240.96s) named in ASSEMBLY_PLAN; ffmpeg probe duration BEFORE mux; assert frames.
22. Karaoke built from wrong JSON shape ('no words'). Fix: mvass needs {"words":[...]}
    dict; house karaoke PASS 450 cues is the keeper — reuse, don't rebuild blind.
23. Planner mismatch (5731 vs 5783 frames, intro double-count). Fix: port shipped
    MV-35 planner logic verbatim; assert total==round(dur*24) before render.
24. Trim filter kept closed-mouth first words (end>ttrim). Fix: start>=ttrim; drops
    logged honestly (g3 'I', g6 'Thirty', g9 'promisin').
25. Telegram >20MB oversize + gateway crashes on repeat sends. Fix: <=20MB encodes,
    one send per artifact, MEDIA: path only.

## Standing rules added this pass
- REFLEXION-25: before any new volley, run reflexion_tools.py audit; any token with
  >=3 REJECTs gets a VARIABLE CHANGE (plate/phrasing/split), never a blind reroll.
- BANK-FIRST: search_bank.py before firing; audit_failures/coverage.py before assembly.
- TOOLS: work/selfimprove/{build_lib,fire_wrap,gate_take,search_bank,reflexion_tools}.py
- Coverage at pass time: 67/96 FA lines ASR-matched in bank (some false-positive
  matches on repeated 'Thirty years...' lines — treat as candidate, verify by ear/eye).

## Reflexion-26 (2026-12-14) — the re-derivation time sink

The kit above was hardcoded to MV-36, so every new project re-derived it. Fixed:
all five tools resolve `MV_PROJECT` / `MV_QC` / `MV_TAKE_MAP` / `MV_CREDS` /
`MV_FIRE_LEDGER` at import (MV-36 stays the default), and `reflexion_tools.py`
gained a `timesink` mode that measures script/plan/master family churn.
Measured: MV-37 had 91 work scripts, 35 plan artifacts, 47 MP4s (2.26 GB) and
30 superseded siblings; archiving the 13 `cap*.mjs` probes took it to 78 scripts
/ 18 siblings. Full record: `docs/TIMESINK_AUDIT.md`.

- TIMESINK-1: before writing any script for an MV project, run
  `reflexion_tools.py timesink`. If the job exists in `tools/selfimprove/`, add a
  flag there instead of a new file. A family with more than one variant is a
  defect to report, not a workspace to choose from.
