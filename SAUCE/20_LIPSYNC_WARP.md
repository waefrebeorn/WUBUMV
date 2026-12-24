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
## Per-syllable anchor workflow, from the lyrics
Anchors have two sides and both must be earned: song-side syllable
onsets from the audio, take-side onsets from the mouth. The lyric
sheet supplies spelling and syllable splits only — never timing.

1. Song-side word times, from audio. Use the standing hybrid
   (tools/lyrics, SAUCE/15 §5): faster-whisper large-v3-turbo,
   int8, pinned "en", condition_on_previous_text=False, beam 1,
   NO VAD, no_repeat_ngram suppression OFF on hooks. The audio
   decides; if word timing cannot be got, flag estimates as
   estimates and do not warp on them.
   Pick one timing reference and stay on it: word starts measured
   on a separated vocal stem ran 0.3-1.1 s earlier than on the
   full mix (SAUCE/15). Anchor against the full-mix timeline the
   master will use, or measure the stem-to-mix offset for that
   song — never assume it is zero. A 0.3 s reference error dwarfs
   every threshold in SAUCE/17.
2. Split words into syllables, honestly. There is no syllable
   aligner in this repo, so intra-word syllable onsets are
   allocations inside the measured word span, not measurements.
   Anchor only syllables with a clear onset you can defend:
   line starts, stressed first syllables, held-vowel ends, lips
   closing at line end. Sparse honest anchors beat dense invented
   ones — PCHIP eases between anchors, so a missing anchor costs
   a little shape, a wrong anchor costs the syllable. Label each
   anchor with its syllable text.
3. Take-side onsets, from the mouth. Build the take's
   mouth-openness series (how open the mouth is; whole-frame
   comparison is invalid, MV-2) and let `syl_warp --dtw
   take_open.csv song_env.csv` propose anchors against the song
   vocal envelope. DTW anchors are proposals: verify each against
   the frames (mouth actually opening on that syllable, lips
   closing at line end) before warp. Mouth never opens =
   unshiftable, restage; no warp fixes it (guide §7).
4. Place before you warp. Run take_sync --envelope first and
   classify the error's shape (SAUCE/17/21): FIXED OFFSET gets a
   single shift, GROWING DRIFT gets the per-syllable warp,
   IN SYNC (|lag| and |drift| <= 80 ms, inherited line — see
   SAUCE/17 for its honest status) gets left alone. Raw lag is
   mostly placement (testbed median |lag| 632 ms, median |drift|
   168 ms); warping an unplaced take bakes the placement error
   into every syllable.
5. Confidence gate. Low-confidence or ambiguous measurements do
   not get warped unverified — envelope lags on beat-periodic
   music alias by one beat, and in the testbed 17 of 32 non-sync
   takes were NOT-FIXABLE-AMBIGUOUS. Leaving a take unwarped is a
   normal outcome, not a failure to force. Verify an ambiguous
   lag against mouth-openness anchors or by eye/ear first; if it
   stays ambiguous, cut to action coverage for that span.
6. Write anchors.csv: `take_s,song_s,label`, strictly increasing
   on both sides, spanning the full line (first onset to line-end
   lip close, plus take head/tail endpoints so the warp covers
   the whole span, not just the anchored middle). Dedupe; a
   non-monotone row is an error (exit 3), not something to sort
   away silently — it means an anchor is wrong.
7. Run syl_warp, read the flags. Per-syllable secant speed must
   sit in the 25%-300% band (fixture-derived, SAUCE/17); keep
   secants ~35%-250% when neighbours differ wildly or easing
   peaks blow past the edge (measured 438-509% before clamping).
   BAD-SYLLABLE span = cut away to an action take for exactly
   that span. Never widen the band, never delete the anchor to
   hide the flag.
8. Render: framemap.csv (song,take,speed% per frame) -> ffmpeg
   setpts/frame select; BAD spans replaced by the action cutaway.
9. Verify independently, then report. Re-measure with take_sync
   --envelope AND check by an independent route — mouth-openness
   alignment or eye/ear on the cut. Re-measuring with the same
   windows that supplied the anchors is circular: it proves the
   machinery, not the sync (SAUCE/21). Report lag/drift/confidence
   before and after together. Testbed expectation: 15 retimed,
   3 landed IN SYNC, 7 reached |lag| <= 80 ms, median after
   |lag| 299 ms / |drift| 94 ms — partial improvement is normal.
   If the after-number is worse or the lag flipped sign, revert
   and suspect a beat alias; do not re-warp on the same anchors.
10. Record it: anchor source (lyrics word times + DTW/eye),
    confidence, before/after numbers, BAD spans cut away — in the
    project notes/GATE_LOG, so the next agent can tell a measured
    sync from a hoped one.

## Tool upgrades (25 passes, 2026-12-24)
syl_warp: --help/--version, validated options, NaN/negative rejection,
CRLF/comments, --strict exit 4, stdin anchors, --json, --ffmpeg setpts,
exact analytic speed extrema, DTW memory guard + diagonal preference +
--spacing, deduped series input. take_sync: arg checks, --json, parabolic
sub-step lag, WAV bounds clamp, 16/24/32-bit + float WAV. lint_cast:
zero warnings, --help. Makefile: test edge cases, sanitize (ASAN/UBSAN),
bench. Full log: tools/c11/PASSES.md.

## Testbed on old HF takes (2026-12-24; full results SAUCE/21)
Old delivered MVs are testbeds. Findings:
- Raw waveform correlation FAILS on regenerated singing takes (MV-14 s01,
  MV-3 s01: 0 trusted windows) — timbre differs from song. New
  `take_sync --envelope`: rectify + 10ms smoothing + DC removal, then
  correlate. MV-14: 15 windows; MV-3: 17 windows.
- Beat periodicity aliases envelope lags. The early 350 ms
  largest-cluster readings (MV-14 +785/-101 ms, MV-3 -832/-177 ms)
  are SUPERSEDED by the final method in SAUCE/21 (global-lag window
  restriction, RANSAC line continuity, Theil-Sen drift): MV-14
  reads +785/-17 ms FIXED OFFSET, MV-3 reads -1472/+218 ms
  GROWING DRIFT, both low confidence. Quote SAUCE/21, not the
  early numbers — the method changed under them.
- Whole-catalog sweep (SAUCE/21): 36 projects, 33 measured,
  3 NO-MEDIA; GROWING DRIFT 21, FIXED OFFSET 11, IN SYNC 1;
  median |lag| 632 ms (mostly placement, see SAUCE/17), median
  |drift| 168 ms; confidence high 8, low 25. Retimed 15, of which
  3 landed IN SYNC and 7 reached |lag| <= 80 ms; 17 were
  NOT-FIXABLE-AMBIGUOUS and left unwarped. Retime anchors came
  from the same windows used to re-measure, so that proves the
  warp machinery, not independent sync.
- Closed loop proof (machinery only, synthetic warp): MV-14 master
  slice warped 125% measured drift +497ms (envelope); syl_warp
  anchors at 80% retime, re-measured median +9.7ms, drift -21ms,
  IN SYNC. This shows the spline can undo a known warp; it is not
  evidence that envelope anchors on a real take land in sync —
  the catalog retime above (3 of 15) is that evidence, and it is
  weaker. Do not quote the proof without the catalog number.
