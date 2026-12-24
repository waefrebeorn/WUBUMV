# Lipsync research — DTW, mouth openness, syllable timing, retiming (2026-12-24)

Live web research (Keenable search+fetch) against the current tools:
`syl_warp.c` (per-syllable PCHIP warp, 25–300% band, `--dtw` mouth-openness
to vocal-envelope, Sakoe-Chiba band, 100 Hz) and `take_sync.c` (envelope
correlation, global lag + RANSAC/Theil-Sen drift). Context: SAUCE/20, 21.
Citations [n] at the end.

**Status (2026-12-24, after commit c1dd72b):** implemented — P0 #3
(beat-alias margin report + scored confidence cap in `take_sync`),
P1 #7 partly (`syl_warp --lyrics` emits syllable-onset anchors from
lyric word times, 30 ms minimum spacing; no anchor smoothing yet), and
P0 #5 docs partly (SAUCE/20 anchor workflow expanded, SAUCE/17 measured
QC numbers). Everything else is still a proposal, marked **[OPEN]** in
place. Tests: `tools/c11/Makefile` `test` passes (including
`test_syl_warp.py`, `test_take_sync.py`).

## Verdict up front

The architecture is right and matches the literature: monotone shape-
preserving warp (PCHIP is C1, preserves monotonicity, does not overshoot
[12]), a hard speed band with cutaway outside it, envelope instead of raw
waveform for regenerated takes, whole-take global lag before windowed lags,
robust line fit instead of trusting every window. The gaps are specific:

1. DTW has no slope constraint — only the ±2 s band and a 0.01 diagonal
   penalty. Classical DTW singularities (one frame matched to a long run)
   are exactly what slope constraints exist to prevent [1][2].
2. DTW forces both endpoints (0,0)→(end,end). Lead-in/outro silence in a
   take will bend the whole path. Subsequence/open-end DTW is the standard
   fix [1]; trimming silence first is the cheap fix.
3. DTW cost is value-only on z-normalized series. Onset/derivative
   features are what improve temporal accuracy in music alignment [10][11];
   mouth-opening velocity vs envelope rise is our version of that.
4. Anchors are emitted every 0.25 s of song time, not at syllables.
   Forced-alignment error on singing is ~30 ms [8], so anchors much
   closer than ~120 ms mostly fit measurement noise and inject speed
   wobble through the PCHIP.
5. Envelope correlation aliases by one beat because autocorrelation of a
   periodic signal peaks at every multiple of the beat period [13][14].
   Current defences (global lag, ±250 ms window restriction, RANSAC) are
   the right shape; missing is an explicit beat-alias margin report and a
   tie-breaker feature that is not beat-periodic (mouth openness, lyrics).
6. The ±80 ms IN SYNC band is symmetric; human tolerance is not.
   Detectability is about +45 ms audio-leading / −125 ms audio-lagging,
   acceptability +90/−185 (ITU-R BT.1359) [15][16]. One side of our band
   is too lax, the other too strict (sign mapping below — verify it).
7. Render policy for the warp is unspecified. Frame sampling, blending
   and optical flow fail in different speed ranges [17][18]; a 25%
   syllable and a 300% syllable need different rendering, not one setpts.
   [Resolved against blending/flow by SAUCE/25 §4b: real frames only;
   see §6 banner.]

## 1. DTW alignment (syl_warp --dtw)

**[OPEN]** — `--dtw` still uses the classical step set with a 0.01
penalty, forced (0,0)/(end,end) boundaries, and uniform 0.25 s anchor
emission. None of the fixes below are implemented yet.

- Classical step set {(1,0),(0,1),(1,1)} lets one element match many
  consecutive elements of the other series — vertical/horizontal runs
  ("singularities"). Replacing it with {(2,1),(1,2),(1,1)} bounds local
  slope to 1/2–2 [1]. Sakoe & Chiba's slope constraint exists for the
  same reason: too steep/gentle a warp matches a short consonant
  transition to a whole steady vowel [2]. Our usable band is 25–300%, so
  the step set should encode that, e.g. steps (song,take) in
  {(1,1),(2,1),(3,1),(4,1),(1,2),(1,3)} with weights, or keep (1,0)/(0,1)
  but add a real slope penalty. A 0.01 penalty against squared z-score
  differences of order 1–4 is effectively no constraint.
- Weighting: to balance classical DTW's diagonal bias, the standard
  choice is diagonal weight 2, horizontal/vertical 1 [1]. Equivalent:
  normalize accumulated cost by path length. Without this, paths that
  take many cheap diagonal steps through flat (mouth-closed, quiet)
  regions win over correct paths.
- Global constraints: Sakoe-Chiba band (fixed width around diagonal) and
  Itakura parallelogram (slope-limited region) are the two standard
  shapes [1]. Ours is a band around the *scaled* diagonal, which is
  right when take and song durations differ, but ±2 s is wide enough to
  contain several beats — the DTW can beat-alias just like correlation
  does. Band should shrink once take_sync gives a global lag: centre the
  band on the measured offset, width ~±0.5 s, not ±2 s around zero.
- Boundary: DTW variants include subsequence matches [1] — free start/end
  on one series. Takes with breath/lead-in before the first syllable, or
  a held last frame, violate the forced (0,0)/(end,end) boundary and
  smear that error across the first/last anchors. Either trim both
  series to first/last activity above a threshold, or implement
  open-begin/open-end (initialize first row/column at local cost, take
  min over last row/column).
- Feature: music DTW traditionally uses chroma; adding onset cues
  improves temporal accuracy [10]. Onset novelty is typically spectral
  flux / half-wave-rectified difference spectrum [11]. Our pair is
  mouth openness vs vocal envelope: add the derivative channel —
  cost = (Δvalue)² + w·(Δderiv)², with song derivative half-wave
  rectified (envelope rises = syllable onsets; falls are releases and
  match mouth closing less reliably). This also fights beat aliasing:
  value envelopes of periodic music look alike one beat apart, onset
  patterns of a specific lyric line less so.
- Normalization: z-score over the whole take makes cost depend on how
  much of the take is mouth-open vs closed. Robust percentile scaling
  (map p5→0, p95→1, clip) is stabler across takes. Same for the song
  envelope, plus log compression so loud choruses don't dominate cost.
- Anchor emission: emit at song syllable onsets (from lyric timing or
  envelope-rise peaks) nearest the path, not on a uniform 0.25 s grid.
  Uniform anchors spend warp freedom where nothing happens and can miss
  the one onset that matters. Keep `--spacing` as a minimum, ~0.12 s.
- Report path quality: normalized cost per step and % of path in
  horizontal/vertical runs. A path that is 40% plateau is a held mouth
  or a failed alignment; SAUCE/20 already says mouth-never-opens is
  unshiftable — DTW should say so numerically instead of emitting
  anchors. Also emit per-anchor local slope so BAD-SYLLABLE is visible
  before the warp step.

## 2. Mouth openness measurement

**[OPEN]** — no openness extractor is in the repo yet; this is the spec
it needs.

- Two standard signals: (a) geometric mouth aspect ratio — vertical lip
  distance divided by mouth width (or inter-ocular distance) from facial
  landmarks [5][6]; (b) MediaPipe Face Landmarker: 478 3D landmarks plus
  52 blendshape scores including `jawOpen` [4]. Blendshape is probably
  the better primary signal (trained, pose-aware); MAR from landmarks is
  the dependency-light fallback and a cross-check.
- Fixed MAR thresholds do not generalize across faces — mouth geometry
  differs per person/character [6]. Per-take robust normalization
  (percentiles, above) is mandatory; never an absolute openness cutoff
  shared across characters. Stylized/generated faces will be worse than
  the webcam faces in that literature, not better.
- Pose: a distance ratio cancels scale, not head pitch foreshortening.
  Use the 3D landmarks / transformation matrix [4] to gate frames by
  yaw/pitch; interpolate openness across gated gaps up to ~150 ms, mark
  longer gaps as missing so DTW cost can skip them (cost 0 + slope
  constraint carries the path) instead of aligning to garbage.
- Smoothing must be zero-phase (forward-backward) or delay-compensated.
  A causal low-pass shifts every mouth onset late by its group delay and
  the warp will faithfully reproduce that error. Median filter (3–5
  frames) for landmark jitter, then zero-phase smoothing.
- Frame-rate honesty: at 24 fps, openness is sampled every 41.7 ms;
  resampling to 100 Hz for DTW does not create timing information.
  Anchor times from openness carry roughly ±1 frame uncertainty. That
  is inside the ~45–125 ms perception window [15] but it caps how much
  per-syllable correction is real: sub-frame anchor nudges are fiction.
- Independent QC: SyncNet-style scoring. LSE-D is mean lip/audio
  embedding distance (lower better), LSE-C is SyncNet confidence (higher
  better); real videos score LSE-D ≈ 6.7–7.0, LSE-C ≈ 6.9–7.8 [3].
  Not a C11 tool — a Python QC pass on finished masters, to catch what
  envelope correlation cannot (it measures the mouth, not the beat).
  Note SyncNet consumes lower-half face crops [3]; generated faces far
  from its training distribution may score poorly even when synced, so
  use it comparatively (before/after warp on the same take), not as an
  absolute gate, until measured on our own masters.

## 3. Per-syllable timing

**[PARTIAL, 2026-12-24]** — `syl_warp --lyrics` now turns lyric word
timings (span or onset form) into per-syllable anchors, splitting each
word span evenly and dropping anchors closer than 30 ms. That is the
allocation-inside-a-measured-span route below; it does not add anchor
smoothing or forced alignment, and even intra-word splits remain a
proposal. **[OPEN]**: SOFA forced alignment, 0.12 s minimum spacing,
speed-change-penalty smoothing.

- Forced alignment is the principled anchor source: SOFA is a
  singing-oriented forced aligner (wav + lyric transcription in,
  phoneme timings in TextGrid/htk out, MIT, PyTorch) and claims better
  singing performance than Montreal Forced Aligner [7]. MFA via
  MakeDiffSinger-style pipelines is the other established route [9].
  Either gives syllable/phoneme onsets on the *song*; the take side
  still needs openness onsets or DTW.
- Accuracy floor: RNN forced alignment averages 16.3 ms imprecision on
  speech, 29.8 ms on singing [8]. Singing syllable/phoneme segmentation
  evaluated at 25 ms tolerance reaches only ~75% onset F1 [19]. So
  syllable anchors are ±25–30 ms instruments. Consequences: (a) anchor
  spacing below ~120 ms fits noise; (b) a warp that moves a syllable by
  <30 ms is not measurably better; (c) speed computed from two anchors
  150 ms apart has huge relative error — smooth anchor times (monotone
  regression / penalized fit with a speed-change penalty) before PCHIP,
  or trust only anchors whose implied speed is inside the warn band
  unless a neighbour corroborates.
- Held vowels vs consonant clusters (SAUCE/20's 300%/25% rationale) is
  consistent with duration modelling in segmentation: syllable/phoneme
  boundaries are inferred with a prior duration model, not free [19].
  Our speed band is that prior, stated as a hard limit. A softer version
  — cost grows outside 50–200%, hard BAD outside 25–300% — matches the
  existing warn band; keep both.
- Anchor at onsets, not centres: mouth opening leads the vowel; the
  visible event is the opening gesture. If anchors come from forced
  alignment, phoneme onset of the syllable (consonant start) vs vowel
  onset differ by tens of ms — pick one convention, write it in
  SAUCE/20, and use it on both take and song sides. Mixed conventions
  look exactly like a fixed offset.

## 4. Beat aliasing in envelope correlation (take_sync)

**[PARTIAL, 2026-12-24]** — item 1 below is implemented: `take_sync`
reports `global_margin`, `alias_corr` (correlation ±1 beat either side)
and the rival peak, and caps confidence when the margin is a near-tie.
Items 2–5 remain **[OPEN]**. (Margin is scored at ±1 beat and against
the rival peak, not separately at ±1 bar.)

- Mechanism: autocorrelation/cross-correlation of a periodic envelope
  peaks at every multiple of the beat period; accent patterns can make
  the wrong multiple (half/double time, ±1 beat) the tallest peak.
  Octave errors in tempo estimation are the same phenomenon and are
  considered genuinely ambiguous from periodicity alone [13][14].
  A 1 s window at 120 BPM contains 2 beats — almost pure periodicity,
  almost no lyric-specific shape. SAUCE/21's low-confidence rows are
  this, measured.
- What already works and should stay: whole-take global lag (8–10 s of
  envelope shape is far less periodic than 1 s), restricting window
  search to global ±250 ms, RANSAC line continuity with slope cap,
  Theil-Sen drift, second-peak ambiguity flag in `--find-start`.
- Missing pieces, in order of value:
  1. **Alias margin report.** **[IMPLEMENTED 2026-12-24]** — for the
     global lag, `take_sync` now reports `global_margin`, `alias_corr`
     and `beat_period_ms` in text and JSON, and caps window hypotheses
     with an alias penalty. Not separately scored at ±1 bar.
     For the global lag, also score lag±1 beat
     and lag±1 bar (beat period from song BPM, supplied or estimated
     from envelope autocorrelation) and print best-vs-alias margin.
     `--find-start` already reports a second peak >2 s away; the
     dangerous alias is one beat away (~0.4–0.6 s), inside that radius.
     Low margin = measurement is a proposal, same language as SAUCE/21.
  2. **Onset-flux feature.** **[OPEN]** Correlate half-wave-rectified envelope
     derivative (or spectral flux [11]) alongside the envelope.
     Envelope says "loud here"; flux says "something started here",
     which is lyric-shaped, not just beat-shaped. Music alignment
     literature: onset cues improve temporal accuracy over chroma/
     envelope alone [10][11]. Cheap in C11: derivative of the existing
     100 Hz envelope, rectified, maybe log-compressed.
  3. **Tie-break with a non-periodic witness.** **[OPEN]** When alias margin is
     low, score the candidate lags against mouth-openness onsets or
     lyric syllable times. One beat of envelope ambiguity is usually
     zero ambiguity against the actual words. This is the independent
     check SAUCE/21 already calls for; make it a number, not a hope.
  4. **Vocal-band envelope.** **[OPEN]** Current envelope is full-band rectified
     audio smoothed 10 ms — kick drum and bass dominate it, i.e. the
     most beat-periodic part of the song. Band-limiting to roughly
     vocal range before rectifying, and/or longer smoothing (30–50 ms),
     shifts weight from beat to syllable. Test on the testbed: the
     25 low-confidence rows are the regression set. (Recommendation to
     measure, not a literature claim.)
  5. **[OPEN]** GCC-PHAT-style whitening sharpens correlation peaks for raw
     waveform delay estimation, but our raw-waveform path already fails
     on regenerated timbre (SAUCE/20); whitening the *envelope*
     spectrum is the analogous trick and is unproven here — experiment
     only, behind a flag, judged on the testbed.
- Window length trade: longer windows (2 s) alias less but localize
  drift worse. Two-pass is the standard shape: global/long window for
  offset, short windows only for drift around the established offset —
  which is what the tool does; keep window search restriction tied to
  alias margin (tighten ±250 ms when margin is low, since the window
  stage cannot out-vote a wrong global).

## 5. Audio time-stretch — WSOLA vs phase vocoder

**[OPEN]** — no shipped-audio stretch exists; guide use only.

Only relevant where take audio itself is stretched (guide tracks,
any future audio-side warp). The song is the master and is never
stretched; video warp carries the sync. Still, the choice matters if
atempo enters the pipeline: **ffmpeg `atempo` is WSOLA** [20], range
0.5–100 per instance, chain instances for extremes [21] — so atempo
below 0.5 in one step is impossible, and our 25% band edge needs
atempo=0.5,atempo=0.5 with double WSOLA artifacts.

- WSOLA: good on monophonic material; on polyphonic music it preserves
  the most prominent periodic pattern and the rest warbles; stretching
  doubles/stutters transients, compressing skips them. Typical frame
  ~50 ms, search tolerance ~25 ms [22].
- Phase vocoder: frame ~100 ms for frequency resolution; destroys
  vertical phase coherence → smeared transients and "phasiness"
  (reverberant, loss of presence). Fixes: identity phase locking,
  transient preservation/reset, harmonic-percussive separation (PV for
  harmonic part, short-window OLA for percussive) which beat either
  alone in the review's comparisons [22]. Rubber Band is the reference
  implementation shape: phase vocoder with phase resets on percussive
  transients, adaptive stretch between resets, "lamination" for
  vertical phase coherence [23].
- Rule for us: never stretch the master song. If take audio must stretch
  (e.g. checking a warp by ear), WSOLA/atempo inside 50–200% is fine for
  a guide; anything shipped wants a phase-vocoder-with-transient-reset
  (Rubber Band) or HPS approach, and extreme factors (>2× either way)
  will artifact under every method — same conclusion as the video band,
  for the same reason. Per-syllable *variable* stretch of audio is
  strictly harder than constant stretch (window/hop bookkeeping per
  segment); do not build it in C11 unless a shipped-audio need appears.

## 6. Video retiming / rendering the warp

**[SUPERSEDED 2026-12-24 by SAUCE/25 §4b — read this first.]** The
blend/mci policy proposed below is BANNED, not open: frame blending
averages neighbouring frames (ghost double images — Keenable check
2026-12-24, mediacoding.dev minterpolate guide) and optical flow
invents mouth shapes; the operator's verdict was time-morphing only,
never fade/blend/ghost/freeze. Rendering is real take frames only
(render_retime.py never blends). The table below stays as the record
of what was considered and why it fails on mouths; do not implement
the 50-80% / 25-50% rows.

Speed here is playback speed (take-seconds per song-second): 300% drops
2 of 3 frames, 25% holds each frame 4× at 24 fps.

- Frame sampling (nearest frame): choppy/stop-motion when slowing [17].
  Fine at ≥100% (frames are being dropped anyway) and near 100%.
- Frame blending: preferred roughly 100% down to 50%; blurry/ghosted
  below that or with low frame rate [17]. ffmpeg `minterpolate
  mi_mode=blend` [18]. Ghosting on a mouth reads as double lips —
  dangerous exactly where we are looking.
- Optical flow / motion-compensated interpolation: preferred below 50%
  and for low-fps slow motion, but warps/distorts with occlusion, fast
  motion, motion blur, low light/resolution [17]. ffmpeg
  `minterpolate mi_mode=mci` (dup/blend/mci are the three modes) [18];
  editor optical flow "hallucinating" on slow motion is a documented
  failure [24]. A mouth opening is an occlusion event (teeth/tongue
  appear) — flow will invent mouth shapes. That may still look better
  than 4× frame holds; it must be eyeballed per take, never assumed.
- Proposed render policy by segment speed (to validate on testbed
  takes, then write into SAUCE/20):
  - 80–125%: frame select (setpts/framemap as now). Invisible.
  - 125–300%: frame select; check consonant poses survive — at 300%
    a 120 ms syllable shows ~1 frame. If the syllable matters, it is
    BAD-SYLLABLE in practice even inside the band; cutaway.
  - 50–80%: blend or mci, compare on mouth crop; pick per take.
  - 25–50%: mci with artifact check on the mouth, else cutaway.
    Frame-hold judder at 25% is the worst-looking option.
  - Speed *changes*: PCHIP already eases speed continuously (warp is
    C1 [12]); acceleration jumps at anchors are the remaining jerk
    source. If visible, penalize anchor-to-anchor speed change during
    anchor smoothing (section 3) rather than changing interpolator.
  - BAD-span joins: cut on a beat or on action, never mid-vowel;
    a cutaway that starts/ends on syllable onsets reads as editing,
    mid-syllable reads as damage.
- Output fps: render the framemap at the delivery fps directly;
  setpts alone drops frames to hit speed [21]. If mci is used, run it
  as a pre-pass to a higher fps (e.g. 96) then frame-select from that —
  one interpolation, then exact sampling, instead of flow at delivery
  rate guessing every output frame.

## 7. Perception thresholds → QC numbers

**[OPEN]** — the asymmetric IN SYNC band and sign-check fixture below are
not implemented yet; `take_sync` still uses the symmetric ±80 ms
`IN_SYNC_MS` line. Measured testbed numbers live in SAUCE/17.

- ITU-R BT.1359-1 (official PDF [15]; positive value = sound advanced
  with respect to vision): detectability +45 ms audio-leading
  to −125 ms audio-lagging; acceptability +90/−185 [15][16]. Speech
  perception: systematic decrement only beyond ~80 ms audio delay;
  70% difference limens −78 ms sound-leading / +137 ms sound-lagging
  [25]. Asymmetry is real: audio early is noticed sooner, because in
  the physical world sound never arrives before the sight of its source
  at close range.
- Sign mapping (verify with a synthetic fixture before trusting):
  take_sync lag > 0 means the take event matches a *later* song time,
  i.e. the mouth moves before the sound — audio lagging video, the
  tolerant side (−125 detect / −185 accept in ITU sign). Lag < 0 is
  audio leading, the strict side (+45/+90). So IN SYNC should be
  roughly lag ∈ [−45, +125] ms for detectability, with a production
  target inside that, e.g. median lag ∈ [−40, +80] and |drift| ≤ 80 ms
  across the take. Current symmetric ±80 passes audio-leading errors
  viewers can see and fails audio-lagging ones they cannot.
- Drift budget: a take that starts at −40 and drifts to +80 crosses the
  whole window; verdict should check lag at both ends (Theil-Sen line
  evaluated at span ends), not median and drift separately.
- These thresholds are for a talking head filling the frame. Wide shots,
  small mouth, action cutaways: tolerance is larger. QC numbers should
  be stated per shot scale in SAUCE/17 terms, not one global band.

## 8. Recommendations, prioritized

P0 — correctness, small diffs:
1. **[OPEN]** `syl_warp --dtw`: slope-constrained step set or real
   slope penalty;
   diagonal weighting (2/1/1) or path-length normalization [1][2].
   Fixture: held-mouth series must not produce plateau-then-jump path.
2. **[OPEN]** `syl_warp --dtw`: trim series to activity or open begin/end [1];
   centre band on take_sync global lag when provided (`--offset`),
   default band ±0.5 s after offset, ±2 s only without one.
3. **[IMPLEMENTED 2026-12-24, partly]** `take_sync`: alias margin in
   output + JSON (`global_margin`, `alias_corr`, `beat_period_ms`) and
   a scored confidence grade capped to low on a near-tie alias. Margin
   covers ±1 beat and the rival peak; ±1 bar is not scored separately.
4. **[OPEN]** `take_sync`: asymmetric IN SYNC band per section 7, after a
   synthetic sign-check fixture (known +200 ms mouth-early take);
   `IN_SYNC_MS` is still symmetric ±80 ms.
5. **[PARTIAL 2026-12-24]** Docs: SAUCE/20 anchor workflow expanded and
   SAUCE/17 measured QC added. Still open: explicit anchor-onset
   convention, render policy table, QC band per shot scale.

P1 — accuracy:
6. **[OPEN]** DTW derivative channel (mouth velocity vs rectified envelope rise)
   + robust percentile normalization + log envelope [10][11].
7. **[PARTIAL 2026-12-24]** `syl_warp --lyrics` emits syllable-onset
   anchors from lyric word timings (even intra-word split, 30 ms minimum
   spacing). Still open: 0.12 s minimum spacing, anchor smoothing with
   speed-change penalty before PCHIP [8][19].
8. **[OPEN]** `take_sync --flux`: onset-flux correlation channel; vocal-band
   envelope option. Judge both on SAUCE/21's 25 low-confidence rows —
   success = fewer low-confidence, no high-confidence row flips lag
   by a beat.
9. **[OPEN]** Mouth-openness extractor spec (section 2): jawOpen primary, MAR
   fallback, pose gating, zero-phase smoothing, per-take percentile
   normalization [4][5][6].

P2 — independent QC / only if needed:
10. **[OPEN]** SyncNet LSE-C/LSE-D pass on masters, comparative before/after [3].
11. **[OPEN]** SOFA forced alignment for song syllable anchors [7]; compare
    against lyric-timing anchors on one song before adopting.
12. **[OPEN]** Render pre-pass: mci to 96 fps for <80% segments, mouth-crop
    artifact check [17][18][24]. No shipped-audio stretch; if it ever
    appears, Rubber Band-class PV, not atempo beyond guide use
    [20][22][23].

## Sources

[1] Müller, FMP: DTW variants — step conditions, slope bounds 1/2–2,
weighting w_d=2, singularities, Sakoe-Chiba/Itakura.
https://audiolabs-erlangen.de/resources/MIR/FMP/C3/C3S2_DTWvariants.html
[2] Sakoe & Chiba, Dynamic programming algorithm optimization for spoken
word recognition (slope constraint).
https://jeffe.cs.illinois.edu/teaching/compgeom/refs/Sakoe-Chiba-DTW.pdf
[3] Prajwal et al., A Lip Sync Expert Is All You Need (Wav2Lip; LSE-C/D
definitions, real-video scores). https://arxiv.org/html/2008.10010v1
[4] Google, MediaPipe Face Landmarker (478 landmarks, 52 blendshapes
incl. jawOpen). https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker
[5] Mouth openness ratio from landmarks (lip distance / inter-ocular).
https://docs.sunfounder.com/projects/ai-lab-kit/en/latest/mediapipe/mp_2_face_emotion.html
[6] Personalized EAR/MAR thresholds (fixed MAR thresholds don't
generalize). https://arxiv.org/html/2604.22479v1
[7] SOFA: Singing-Oriented Forced Aligner.
https://github.com/qiuqiao/SOFA
[8] Teytaut & Roebel, Phoneme-to-Audio Alignment with RNNs (16.3 ms
speech / 29.8 ms singing imprecision).
https://isca-archive.org/interspeech_2021/teytaut21_interspeech.pdf
[9] MakeDiffSinger acoustic forced alignment (MFA pipeline).
https://github.com/openvpi/MakeDiffSinger/blob/main/acoustic_forced_alignment/README.md
[10] Oezer et al., music synchronization (DTW + chroma, onset cues
improve temporal accuracy).
https://audiolabs-erlangen.de/content/05_fau/professor/00_mueller/03_publications/2022_OezerIAM_MusicSync_ISMIR_ePrint.pdf
[11] Grosche, Müller, Ewert, onset features / spectral flux novelty.
https://audiolabs-erlangen.de/content/05_fau/professor/00_mueller/03_publications/2009_GroscheMuellerEwert_OnsetFeatures_DAGA.pdf
[12] SciPy PchipInterpolator (shape-preserving, monotone, C1).
https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.PchipInterpolator.html
[13] Tempo/BPM ambiguity, autocorrelation peaks at beat multiples,
octave errors. https://libsonare.libraz.net/docs/glossary/analysis/tempo-bpm.html
[14] Peeters, periodicity estimation and octave errors (ICASSP 2006).
http://recherche.ircam.fr/anasyn/peeters/ARTICLES/Peeters_2006_ICASSP_Periodicity.pdf
[15] ITU-R BT.1359-1, Relative timing of sound and vision for
broadcasting (1998) — detectability +45/−125 ms, acceptability
+90/−185 ms; positive value = sound advanced wrt vision.
https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf
[16] Subjective study of A/V desynchronization (ITU thresholds, speech
sensitivity). https://arxiv.org/html/2212.01686v1
[17] Boris FX, optical flow vs frame blending (speed ranges, artifacts).
https://borisfx.com/blog/optical-flow-vs-frame-blending-main-difference
[18] FFmpeg minterpolate modes dup/blend/mci.
https://ayosec.github.io/ffmpeg-filters-docs/8.0/Filters/Video/minterpolate.html
[19] Singing voice phoneme segmentation by syllable/phoneme onset
inference (25 ms tolerance, ~75% onset F1, duration prior).
https://arxiv.org/html/1806.01665v1
[20] FFmpeg atempo source: WSOLA implementation.
https://raw.githubusercontent.com/FFmpeg/FFmpeg/master/libavfilter/af_atempo.c
[21] FFmpeg wiki, speed up / slow down video (setpts, atempo limits
0.5–100, chaining, frame dropping).
https://trac.ffmpeg.org/wiki/How%20to%20speed%20up%20/%20slow%20down%20a%20video
[22] Driedger & Müller, A Review of Time-Scale Modification of Music
Signals (WSOLA/PV/HPS artifacts and parameters).
https://mdpi.com/2076-3417/6/2/57
[23] Rubber Band Library technical notes (phase resets, lamination).
https://breakfastquay.com/rubberband/technical.html
[24] Larry Jordan, Final Cut Pro slow motion optical flow hallucination.
https://larryjordan.com/articles/caution-slow-motion-in-apple-final-cut-pro-tends-to-hallucinate
[25] Consequences of audiovisual asynchrony for speech perception
(>80 ms decrement; DLs −78/+137 ms). https://doi.org/10.1121/1.2021386
