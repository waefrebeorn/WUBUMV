# Failures and fixes — Reflexion-25 ledger (2026-12-10)

Source: MV-36 v3 take taxonomy (487-line TAKE_MAP): words-reject 52, mouth 23,
mouth-onset 11; loop-reset mentions 41; freeze mentions 100. Systematic tokens:
pucker (53 REJECT lines), prayin (17), stool (16), regret/done-did/said (15), litany (12).
Each entry: failure → root cause → applied fix. Tools: `work/selfimprove/` in the
live MV-36 project; rules: `wubu-mv-c11` skill, `references/reflexion-25.md`.

## Generation

1. **Long lines collapse/fabricate** (AB volley 0/5). >12 words per 5s slot rushes
   the model. Fix: clause-split to ≤12 words before firing; preflight warns.
   (AC after split: 4/5 held.)
2. **Dialect normalization** (done did→didn't, stool→"stew" ×4). Fix: name the accent
   + "(never didn't, never don't)"; bank-search first — `mv36_v3_s13_stool` sang
   "stool" exact.
3. **Custom prompt prose trips server refusal** (6 bisections burned: plate, duration,
   footer, `<d>` tag, lyric, em-dash all exonerated; proven shape fires).
   Fix: only the canonical builder shape ever fires.
4. **OPEN plates → pucker onset / teeth-grin / loops.** Fix: NEUTRAL (closed-lip)
   plates default (AA03/AA04 first continuous keeps). Caveat: NEUTRAL_p03 renders
   daylight under night prompts — check before logging night coverage.
5. **Loop reset at 2.1→3.0s** on ~half of takes. Fix: fragment default; split at
   reset; porch-wide shots and anti-loop wording ("no looping motion", varied
   gestures) measurably help (AE: no 2.7s loops in AE01–03).
6. **Mid-line CLOSED / held pucker.** Fix: fragment spans only; never ship as continuous.
7. **Two-shot solo spawn** (S15b: Rallo never appears when only described).
   Fix: second character must be in the plate (`TWO_*` plates extracted from real frames).
8. **Chaining jump-cuts** (t01→t02). Fix: chain from the previous take's own
   last-good frame, described + camera-locked in the prompt.
9. **Merged-phrase normalization** (S12). Fix: clause-2 standalone with accent-naming.

## Firing / ops

10. **Captcha expiry mid-volley** burned Z/AA/AC/AD jobs. Fix: refresh per job
    (`fire_wrap.py`) + single retry.
11. **Refire risk** on reruns. Fix: skip names whose mp4 already landed.
12. **Zombie mvfire/ffmpeg** processes. Fix: sweep at fire start/end.
13. **Slow queue misread as hang.** 15–25 min/job is normal; check log mtime + ledger.
14. **Builder assert-crash cascades** (`cannot read json`). Fix: auto-fit demotes
    staging→accent→LEGATO, never lyric words (`build_lib`).
15. **Typo'd absolute path** (`emu5`) exit 127. Fix: preflight path check.
16. **Duplicate background volleys.** Fix: one fire owner per volley; check ledger.

## Gating

17. **ASR-only passes** with dead mouths (early v9). Fix: conjunctive gate
    (words exact AND visible articulation); teeth-grin = articulating, pucker on
    non-oo / CLOSED mid-line = fail.
18. **Copy-paste gate bug** (head filenames via slicing → vision calls failed).
    Fix: `gate_take.py`, one command per take.
19. **Lost verdicts** (`[no result recorded]` gaps). Fix: append verdict same turn.
20. **Prompt cap friction.** 2493 chars accepted by service; builders use 2490
    margin with auto-fit instead of assert loops.

## Assembly / delivery

21. **Wrong master audio** (track09.mp3 + `-shortest` → 4397 frames).
    Fix: probe durations; assert frame count vs `round(dur*24)`.
22. **Karaoke wrong JSON shape.** Fix: `mvass` needs `{"words":[...]}`; reuse the
    passing `karaoke_house.ass` (450 cues, 0 violations).
23. **Planner mismatch** (5731≠5783f, intro double-count). Fix: port shipped MV-35
    logic verbatim; assert totals before render.
24. **Trim filter kept closed-mouth first words.** Fix: `start >= ttrim`; log drops.
25. **Telegram oversize/gateway crashes.** Fix: ≤20 MB encodes, one send per artifact.

## Standing rule

Token with ≥3 REJECT lines ⇒ variable change (plate / phrasing / split), never a
blind reroll. Bank-first: search the take bank before firing anything new.
