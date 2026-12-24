# Lipsync warp — per-syllable timing splines (2026-12-24)
Tool: tools/c11/syl_warp.c (C11, libc/libm, zero warnings).
## Basic assumptions killed
1. One ratio per take -> anchors at every syllable onset.
2. Linear between anchors (mouth jerks at joins) -> monotone cubic
   Fritsch-Carlson PCHIP easing; never overshoots, never backwards.
   Ordinary cubic splines ring — do not use.
3. Warp fixes anything -> speed band 25%-300% checked per syllable;
   outside = BAD-SYLLABLE, cut to action take for that span
   (same law as c11_tsm BAD-WORD alpha<0.5, now wider because
   per-syllable anchors spend extreme speed inside one syllable:
   held vowel 300%, consonant cluster 25%).
4. Anchor timing assumed -> --dtw aligns take mouth-OPenness series
   to song vocal envelope (Sakoe-Chiba banded DTW, 100 Hz).
   Openness only; frame-diff invalid (MV-2, r0.93 shuffled).
5. Mouth never opens -> unshiftable, restage; no warp (guide §7).
## Measured easing-peak law (fixture, 2026-12-24)
Secant speed at band edge + easing = instantaneous peak beyond edge:
300% secant next to 25% neighbour peaked 438-509% before band-limit
slope clamping; realistic 50-200% syllables peaked 37-257%, all ok.
Rule: keep secants inside ~35%-250% when neighbours differ wildly;
tool warns on easing peaks, BAD beyond 1.5x band / secant outside.
Band-limiting must re-impose FC disk or speed goes negative (-10%
measured) — tool does both passes.
## Workflow
lyrics word times -> syllable anchors CSV (take,song,label) ->
syl_warp -> framemap.csv (song,take,speed% per frame) -> ffmpeg
setpts/frame select; BAD spans replaced by action cutaway.
DTW anchors are proposals: verify against vis_first before warp.

## Tool upgrades (25 passes, 2026-12-24)
syl_warp: --help/--version, validated options, NaN/negative rejection,
CRLF/comments, --strict exit 4, stdin anchors, --json, --ffmpeg setpts,
exact analytic speed extrema, DTW memory guard + diagonal preference +
--spacing, deduped series input. take_sync: arg checks, --json, parabolic
sub-step lag, WAV bounds clamp, 16/24/32-bit + float WAV. lint_cast:
zero warnings, --help. Makefile: test edge cases, sanitize (ASAN/UBSAN),
bench. Full log: tools/c11/PASSES.md.

## Testbed on old HF takes (2026-12-24)
Old delivered MVs are testbeds. Findings:
- Raw waveform correlation FAILS on regenerated singing takes (MV-14 s01,
  MV-3 s01: 0 trusted windows) — timbre differs from song. New
  `take_sync --envelope`: rectify + 10ms smoothing + DC removal, then
  correlate. MV-14: 15 windows; MV-3: 17 windows.
- Beat periodicity aliases envelope lags. Largest-cluster continuity
  filter (350ms) keeps the real cluster: MV-14 5/15, median +785ms,
  drift -101ms; MV-3 6/17, median -832ms, drift -177ms. Both verdict
  GROWING DRIFT — per-syllable warp territory, not a global nudge.
- Closed loop proof: MV-14 master slice warped 125% measured drift
  +497ms (envelope); syl_warp anchors at 80% retime, re-measured
  median +9.7ms, drift -21ms, IN SYNC.
