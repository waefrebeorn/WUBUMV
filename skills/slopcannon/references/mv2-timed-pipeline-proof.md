# MV-2 v5/v6 — timed-pipeline proof and the time-ratio rule

> Extracted verbatim from the slopcannon SKILL.md on 2026-12-14 (section: MV-2 v5 proof / MV-2 v6 time-ratio rule). The skill body carries the always-on law; this file carries the measured depth for that topic.

## MV-2 v5 proof (2026-11-02) — the timed-pipeline lessons, earned the hard way

MV-2 "Toll Roads Are Dumb" v5 is the proof cut: every take anchors only
to its own vehicle's line, at that line's own song position, in order.
It supersedes v3 (disputed sync) and v4 (Whisper-LCS matching, wrong
chorus occurrence, noise-merge anchor drops). Apply these on every
future build; they are gates, not notes:

- Prompt-grounded anchoring: the vehicle prompt (BEAT line) is the ground
  truth for what a take sings. A take anchors only to its own prompted
  line, at that line's song position. No cross-line matching, no
  noise-merge dropping of anchors, no shifting a first anchor to a
  visible open mouth — word identity outranks open-mouth state.
- Validate anchor-table indexing before building: anchor indices must be
  raw `take_words` indices, not filler-excluded numbering (v5 caught
  S16/S17/S18 written in filler-excluded numbering and fixed them).
- Never format a possibly-None timeline value in a flag/log line: the
  S21 zero-duration Whisper burst (song words 333–338 all at 205.20)
  crashed the first v5 build on exactly that.
- Freeze frames are selected by frame index, never by time +
  `end_frame=1`: `end_frame` is an absolute stream frame number, so the
  old form selected nothing and the first v5 render lost ~11.8s, shipping
  256.21s of video against 268.01s of audio.
- Enforce exact frame counts per segment before concat: each warped
  segment renders 1–3 frames long from fps-after-concat rounding, and
  that accumulates — the second v5 render drifted +0.99s by the tail
  (S26 vocal 1.05s late; a master frame at song 257.97 showed postvocal,
  mouth closed). Fix: force every intermediate to `round(span*24)`
  frames (trim tail / clone last frame), then re-concat. After the fix
  every vocal start sat within 0.062s of its song position.
- Verify the master the way v5 was verified, never from the cutlist
  alone: real video-stream duration + frame count, per-clip durations
  against cutlist spans, cumulative drift, AND frames pulled from the
  master itself at song word times (scene identity + facing + mouth).
  A cutlist's intended spans are not proof — two v5 renders proved it.
- Disclose the honest limit at delivery: v5 fixes WHICH words are on
  screen WHEN, at frame accuracy. It does not claim phoneme-perfect
  mouths — the generator's mouth lags its own take audio inside takes.

## MV-2 v6 time-ratio rule (2026-11-02) — v5 REJECTED by the user

v5 passed internal word-frame checks and was still rejected on
playback: words with no video covering them, frozen motion, and halted
moments from too-slow time splices. The audit of CUTLIST_V5.json
proved the mechanism, so this rule supersedes v5's warp/freeze modes:

- v5's numbers: 49.56 s of the 268.01 s master is frozen picture
  (36.72 s of pure freeze segments + 12.84 s frozen inside warped
  intervals via the >2.5x freeze branch) — 18.5% still image. Of 270
  warped word intervals, only 68 sit near natural speed (0.80–1.25x);
  74 are slowed 1.25–2.5x, 83 sped 0.4–0.8x, 32 squeezed below 0.4x,
  13 frozen outright. Frame-accurate word placement is worthless if
  the picture between the frames does not move at natural speed.
- TIME RATIO IS A GENERATION CRITERION, NOT AN ASSEMBLY FIX. For each
  candidate take, measure its prompted line against the song line it
  must cover: line ratio = song line duration / take line duration
  (first word onset to last word end, both sides). A take is usable
  only if its line ratio sits in 0.80–1.25 AND its word intervals do
  not need warping outside that band to land. Assembly may trim and
  cut on word boundaries; it may NOT setpts-warp a word interval
  outside 0.80–1.25x, may NOT freeze a frame while words are playing,
  and may NOT stretch, squeeze, or slow a mouth to fit.
- REROLL FOR RATIO. A take outside the band is a generation miss,
  not an assembly problem: reroll it with PACING as the named axis —
  prompt the line faster or slower to match the song slot, shorten or
  split the vehicle line so one take covers what fits the slot, or
  restage the scene around a shorter line. One variable per reroll,
  same volley cap (6 per volley), same two-denied-rerolls
  retirement. MEASURE THE TAKE'S SPOKEN SPAN BEFORE ACCEPTING THE SLOT: a
  5 s take whose tagged line runs 3.4 s cannot cover a 1.78 s song line without
  ~1.9x compression, and PCHIP will land the words while the mouth shapes drift
  most of a beat — the words are "on time" and the performance is visibly out of
  phase. Cast takes that speak the line in roughly the song line's own duration;
  a hook slot is worth a reroll for pacing even when identity and words pass. Worst v5 offenders, reroll first: S13 (0.34x — a 5.40 s
  take squeezed onto a 1.82 s song line), S23 (0.42x), S10 (0.46x),
  S05 (0.47x), S16 (0.51x), S06/R1 (1.49x/1.81x — stretched, then
  frozen), S08 (1.41x), S18 (1.41x).
- EVERY SONG OCCURRENCE GETS ITS OWN TAKE. A take anchors to its own
  line at its own song position, and that position only. Reused
  footage no longer covers vocal words: a repeated chorus line at a
  later song position needs a fresh take generated for that position,
  not a Chorus 1 take replayed. Reuse is retired as vocal coverage.
  Words with no take singing them in that position are a generation
  gap to fill by firing, never a freeze or a repeat to paper over.
- FREEZE IS BANNED DURING WORDS. Frozen frames are allowed only in
  true no-word windows (instrumental gaps, pre-first-word leader),
  and even there they must read as a held shot, not a stalled video.
  While any word plays, the picture must move.
- MOTION QC IS A GATE, NOT A STILL CHECK. v5's still-frame checks at
  word onsets could not see frozen or slowed motion. v6 verifies the
  delivered master itself across whole vocal segments: sample frames
  through each segment and require continuous frame-to-frame motion
  during words; any frozen run over ~0.5 s during words, or any
  interval playing noticeably slow or fast, is a QC fail and a reroll
  reason, not a disclosed nit. A cut that only passes as stills does
  not ship.
- 10-SECOND-FIT + PROPER CUTS (2026-11-02, user order + triple
  devil's-advocate adjudication, full plan in the MV-2 project
  V6_10S_CUT_PLAN.md). No assembly segment over 10 seconds.
  Hard cut on a word/line boundary only — never mid-word. A song
  line over 10s at natural pace is SPLIT before generation at a
  phrase/breath boundary into sub-slots each under 10s, each with
  its own take. Pacing words are a HYPOTHESIS, not a method: they
  move energy directionally, but no evidence shows a 2-3.4x span
  compression, so a pacing reroll is judged as a selection test,
  and the structural fixes are split/shorter lines, not a third
  pacing rewrite. The band is narrowed with a GREY ZONE:
  clear miss <0.60x or >1.60x = reroll/split; grey 0.60-0.80x
  or 1.25-1.60x = re-measure with forced alignment against the
  known lyric sheet plus ear check on first/last words before
  calling it a miss. Never QC on raw Whisper timestamps alone.
  Per-word warp figures are diagnostics, not gates. Report
  corrections folded in: Kling multi-shot per-shot seconds and
  Seedance 2.5 integer-second timestamps ARE documented (shot/
  beat level only, not word level) — neither changes the
  T2V-only word-timing verdict. FRAME RULE (2026-11-03, user:
  "anything with more frames is good, its less frames thats
  bad"): QC at native fps, not 0.5s samples — count frames
  that actually change INSIDE the vocal span and the longest
  near-duplicate run during the words. Gate (refined volley
  9: fraction alone misranks — S08 t9 is 49% changed but
  mean diff 1.92 with max run 3, moving at half rate,
  while S16 t4 is 29% with mean 0.35, essentially still):
  FAIL if vocal near-dup run >=24 frames (1s) during vocal
  OR vocal mean diff <0.5; changed fraction is a quality
  note, not the gate. The old 0.5s-sample motion gate
  passed frame-poor takes (S16 t4) and is superseded for
  the vocal window. Also check the RAW word list for
  repeat defects: the second-delivery scan flags full-line
  repeats only, so a repeated final word (R4 t4's second
  "done") slips past it — and the scan must check for ANY
  beat-word subsequence recurring after the first delivery,
  not just a full-beat recurrence from the beat start
  (volley 10: S16 t6 re-sang its tail "for a dollar and
  a dime" 5.52-8.04 after a grey first delivery, and S22
  t2 repeated its final "done" — both slipped past the
  full-line scan). A take sings its line exactly
  once, no part of it a second time. SPLIT-HALF RULE
  (volley 12): a zero-word full-clip Whisper result is NOT
  a no-line verdict — S22 t4's full-clip decode blanked on
  loud audio while the 0-5s half decoded the line cleanly.
  Split-half recheck before calling any take lineless.
  Mishear classes normalized before matching: tall=toll,
  told=toll, toe=toll, paid=pay, tell=sell (volley 12).
  Audio-driven lip-sync, Kling
  multi-shot, Seedance timestamps, and performance capture are
  the honest escalation ladder if T2V-only keeps missing; each
  needs its own user go-ahead and is not used by default.

