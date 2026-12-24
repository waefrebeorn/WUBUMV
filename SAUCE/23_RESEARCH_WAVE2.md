# Lipsync research wave 2 — slope-constrained DTW, mouth openness, WSOLA (2026-12-24)

Follow-up to [22 Research Lipsync](22_RESEARCH_LIPSYNC.md). Scope is the
three questions wave 1 left open: what a real slope constraint on DTW
looks like, which mouth-openness extractor to trust and how to normalize
it, and when WSOLA is the right retimer for audio. Research only; no code
changed. Sources are Keenable search + fetch results, listed at the end.

## Verdict up front

1. "Slope-constrained DTW" has a concrete, standard definition, and
   wave 1's named fixes are the right ones: a Sakoe-Chiba step pattern
   (`symmetricP1`/`symmetricP2` or an explicit `{(1,1),(2,1),(1,2)}` set)
   or a steepness penalty, diagonal cost 2 versus 1 for side steps, and
   path-length normalization [1][2]. The current 0.01 diagonal penalty is
   not a slope constraint. Copy the `dtw` package's `symmetric2`
   recursion verbatim and then restrict the step set.

2. The window has a hard failure mode worth encoding: if the band is
   narrower than `|N − M|`, the alignment is impossible, not merely
   worse [2]. Slant the band along the scaled diagonal and keep a margin
   larger than the expected duration difference.

3. Lip-sync-specific alignment work independently arrives at the same
   preferences wave 1 derived from perception: audio delay is preferred
   over audio advance, paths should be smooth, and the computation should
   be cheap [3]. That is corroboration for the asymmetric sync band and
   for smoothing anchors before PCHIP.

4. For mouth openness, `jawOpen` (a 0..1 blendshape score) and a
   landmark Mouth Aspect Ratio (MAR) are both defensible, but they are
   not interchangeable. Use one primary channel and one fallback, record
   which was used, and gate on head pose and speech activity [4][5][6].
   MAR normalization differs across papers — inter-ocular distance vs
   mouth width — and the choice changes what "open" means.

5. WSOLA is the right retimer for **audio** when pitch must be kept and
   the content is quasi-periodic solo voice, which is our case [8][11].
   It is not a video warp. The two parameters that decide quality are
   the analysis window and the similarity search tolerance, and the
   known failure is transient doubling/skipping at consonant attacks
   [8][9]. Transient preservation is a required patch, not a nice-to-have.

6. All three topics point at the same next validation step: build a
   synthetic fixture with a known held-vowel/attack sequence, then use
   it to check slope-constrained DTW does not plateau, the openness
   extractor recovers a known opening curve, and WSOLA keeps attacks
   single. Without that fixture, parameter changes are unfalsifiable.

## 1. Slope-constrained DTW for lip sync

### 1.1 The standard step patterns

The R `dtw` package documents the Sakoe-Chiba (1978) family as
`symmetricP0`, `symmetricP05`, `symmetricP1`, `symmetricP2` and the
`asymmetricP*` equivalents, where `P` is Sakoe's integer slope parameter
[1][2]. These are step-pattern constraints: they bound the local slope of
the warping path. They are distinct from the global window
(`sakoeChibaWindow`, `slantedBandWindow`, `itakura`), which bounds where
the path can go [2].

The baseline `symmetric2` recursion is the useful reference implementation
[1][2]:

```
g[i,j] = min(
    g[i,j-1]   + d[i,j],
    g[i-1,j-1] + 2 * d[i,j],
    g[i-1,j]   + d[i,j]
)
```

One diagonal step costs as much as two side steps, which is why the
accumulated cost can be divided by `N + M` for exact average-distance
normalization [1][2]. This is the diagonal-weight-2 / side-weight-1 rule
from wave 1, stated in implementable terms. A path that lives on the
diagonal does not get a discount relative to a path that crawls along the
axes, so flat (mouth-closed, quiet) regions stop winning.

### 1.2 Choosing a pattern for our 25–300% band

Our usable speed band is asymmetric (compress much further than stretch),
so the symmetric `P1` (slope 1/2..2) is probably too tight on the
slow side and too loose on the fast side. Two implementable options:

- **Custom step set.** Allow `(song,take)` steps of `(1,1)`, `(2,1)`,
  `(3,1)`, `(1,2)`, `(1,3)` with matched weights so the average slope can
  reach 1/3 and 3, while disallowing `(1,0)`/`(0,1)` entirely. A held
  mouth frame may match at most two consecutive song frames (`take` side)
  or vice versa, which directly bounds singularities at the 25% and 300%
  edges.
- **Start from `symmetricP1` and loosen.** The `P` parameter controls the
  maximum run of side steps; raising it is a small edit once the DP is
  written in the package's step-table form [1][2].

In both cases keep the weighted cost and normalization, or the step
restriction can be defeated by a longer path with cheaper steps.

### 1.3 Global window details

`slantedBandWindow` is the right shape when take and song durations
differ: it is centered on the line from `(1,1)` to `(N,M)` and has slope
`M/N` rather than 1 [2]. The `dtw` documentation warns that if the band
width is smaller than the absolute length difference, warping becomes
impossible [2]. Implementation rule: `band_halfwidth >= ceil(|N − M| / 2) + margin`,
and verify the DP still has a path before emitting anchors. That check
belongs in `syl_warp --dtw` as an error, not a silently empty result.

Also add the wave 1 recommendation here: once `take_sync` supplies a
global lag, center the slanted band on `measured_lag + scaled_diagonal`
and narrow it to roughly ±0.5 s. With a ±2 s band, the DP can still
beat-alias even with slope constraints, because slope constraints limit
local steepness, not long-range ambiguity.

### 1.4 Lip-sync evidence for smooth paths and delay preference

Halperin, Ephrat and Peleg [3] align speech to lip video with DTW over
deep audio-visual features, and state three explicit preferences for the
path: (i) audio delay is preferred over audio advance, (ii) a smooth path
is preferred because it produces higher-quality stretched audio, and
(iii) low computation. The first matches the ITU asymmetry in wave 1;
the second is a literature match for smoothing anchor speed changes
before PCHIP. It is an audio-to-video alignment rather than video-to-audio
like ours, but the path constraints transfer.

A newer alternative worth tracking, not adopting yet: PVSync [15] reports
offset recovery within one frame on 92.7% of held-out clips versus 87.4%
for MTD-VocaLiST and 80.0% for SyncNet, and combines offset estimation
with a phoneme-articulation score. That is a candidate independent QC
metric (a replacement for a raw envelope correlation check), not an
alignment algorithm for `syl_warp`.

### 1.5 Proposed `--dtw` contract changes

- Step set: no `(1,0)`/`(0,1)`; use `(1,1),(2,1),(3,1),(1,2),(1,3)` or
  `symmetricP1`-style bounded side steps [1][2].
- Cost: diagonal weight 2, side weight 1, then normalize by path length
  [1][2].
- Window: slanted band centered on measured lag; validate
  `band >= |N − M| + margin` and fail loudly if not [2].
- Boundary: trim to first/last activity, or open-begin/open-end (already
  P0 in wave 1); top boundary choice stays as recommended there.
- Output: report the unnormalized cost, path length and mean cost per
  step, so a suspiciously cheap path is visible.

## 2. Mouth openness extraction

### 2.1 Two channels, different failure modes

MediaPipe Face Landmarker returns 478 3D face landmarks and, optionally,
52 blendshape scores including `jawOpen` and `mouthClose` [4]. The scores
are in `[0,1]`; `Left`/`Right` refer to the subject, so a horizontally
mirrored input inverts them [4]. The task also applies temporal smoothing
when `numFaces` is set to 1, and exposes a 4x4 facial transformation
matrix for pose [4].

- **`jawOpen`** is the simplest channel: a learned 0..1 value that does
  not require landmark arithmetic and is less sensitive to a single noisy
  point. Its risk is that it is a model prediction, not a measurement;
  it can saturate or drift on profile/occluded faces and it mixes jaw
  drop with lip parting. ARKit usage maps `jawOpen` to open vowels and
  `mouthClose` to held lip closure [17].
- **MAR** is a geometric measure: vertical lip separation divided by a
  reference width. Papers disagree on both numerator and denominator.
  THEval uses mean upper-lip to mean lower-lip vertical distance divided
  by inter-ocular distance, computed from MediaPipe Face Mesh [5]. The
  Springer supplement averages four inner-lip vertical pairs
  `{(13,14),(82,87),(312,317),(0,17)}` and divides by mouth-corner width
  `||p61 − p291||` [6]. PIA uses central upper/lower lip height over
  lip width, with an epsilon to avoid division by zero [7]. The original
  browser demo used width/height ratio (inverse of height/width) [16].

These choices are not cosmetic. Mouth-width normalization can make an
"ee" (spread lips) look less open even though the jaw is lowered;
inter-ocular normalization keeps the reference independent of the mouth
shape but is more affected by facial scale and pose. Pick one, document
it, and do not compare absolute MAR values across extractors.

### 2.2 Recommended extractor spec

1. Primary: `jawOpen` from MediaPipe Face Landmarker (`outputFaceBlendshapes`
   enabled) [4]. Fallback: inner-lip MAR using landmarks 13/14 divided by
   inter-ocular distance, matching THEval [5]. Log which channel was used.
2. Pose gate: use the facial transformation matrix [4] or the landmark
   geometry to reject frames beyond a yaw/pitch threshold; in profile,
   vertical lip separation collapses and reads as a closed mouth. Flag
   the frame rather than interpolating through a long occlusion.
3. Speech gate: run a VAD or an RMS-energy threshold on the audio; silent
   frames are mouth-rest, not evidence of closure. THEval uses Silero
   VAD to select speech frames before comparing openness to RMS energy
   [5].
4. Audio comparison channel: per-window RMS energy, normalized to the
   clip's own peak, matching the THEval definition [5] and the practical
   window-RMS code used in active-speaker work [19]. For singing, use the
   vocal stem if available; do not mix in instrumental peaks.
5. Normalization: per-take robust scaling (median/MAD or percentile
   5–95) rather than absolute thresholds. Fixed MAR thresholds do not
   generalize across people (wave 1 already notes this).
6. Smoothing: zero-phase low-pass before DTW or correlation. Preserve
   the onset timing; do not use a causal filter that delays openness
   relative to audio. Note MediaPipe's own temporal smoothing when
   `numFaces=1` [4]; do not stack it with a wide filter without checking
   the delay.
7. Quality check: compute the lag between `jawOpen` and MAR on a short
   clip. If they disagree by more than one video frame around closures,
   the blendshape or the landmark set is not tracking this performer.

### 2.3 What not to use

Whole-frame pixel differences were already invalidated by the repo
testbed (SAUCE/20 MV-2). The research adds no reason to revisit that.
Blendshape weights from a different convention (Oculus vs ARKit vs
Live2D) are not interchangeable [18]; the 52 ARKit names in MediaPipe
are a fixed vocabulary [4]. A learned lip-sync metric such as LSE-C or
PVSync is a separate QC signal, not an openness source [15].

## 3. WSOLA retiming for audio

### 3.1 What WSOLA does and when it wins

WSOLA (Waveform Similarity Overlap-Add; Verhelst & Roelands, 1993) is a
time-domain TSM method. Analysis frames are copied into the output at
hops set by the stretch factor, but each input frame is allowed to move
within ±Δmax samples to maximize similarity with the tail of the previous
frame [8][9][11]. Because the waveform is copied rather than resynthesized,
a voice keeps its glottal pulse shape and consonants keep their attacks;
the cost is that transients can be duplicated or skipped [8][11].

Driedger and Müller characterise WSOLA as working best for small speed
changes and quasi-periodic, monophonic signals [8][10]. That is a close
description of solo singing. For steady harmonic material, a phase
vocoder can be cleaner on pitch but loses vertical phase coherence and
smears transients, which is heard as phasiness [8][9]. The review's
conclusion is to match the TSM method to the signal, and optionally
separate harmonic and percussive components before processing [8].

Context in this repo: the per-syllable warp operates on the take video to
follow the fixed song audio. WSOLA is therefore relevant only when audio
itself is retimed — a guide track, a demo vocal, or a delivery preview.
It is not a substitute for the video frame-map route. It is also the
implementation behind FFmpeg `atempo` (already cited in wave 1 [20]).
If we ever need audio TSM, use WSOLA rather than resampling and keep the
stretch factor in a modest range.

### 3.2 Parameters

The literature defaults cluster around one pitch period:

- Driedger & Müller: choose frame length `N` around 50 ms and tolerance
  `Δmax` around 25 ms, so the window spans at least one period at the
  lowest audible pitch (~20 Hz) and the search covers at least half a
  period [8]. If the fundamental's wavelength exceeds `N`, a single frame
  no longer determines the period and pitch artifacts appear [9].
- R package rodio-wsola: OLA window 10–20 ms, search interval 30–60 ms;
  smaller windows reduce latency but can add low-frequency artifacts
  [13].
- audiojs `@audio/stretch-wsola`: frame 40 ms, hop 60% of frame (16 ms),
  search ±8 ms, matching SoundTouch/`sox tempo` segment form [11].
- audiojs `shift-wsola`: tolerance defaults to `frameSize/4` [12].
- MathWorks: WSOLA searches `WSOLADelta` samples around the nominal hop
  for the window that minimizes phase jumps, iteratively relative to the
  previously chosen window [14].

These are not the same recommendation because the implementations use
different frame/hop definitions (some count full window, some count hop,
some search half-window). Pick one implementation's units and do not mix
defaults. For 44.1/48 kHz solo voice, start with window 40–50 ms and
search radius 8–25 ms; sweep on a fixture with sustained vowels and
plosive attacks.

### 3.3 The required transient-preservation patch

WSOLA's characteristic artifact is transient doubling when stretching
(α > 1) and transient skipping when compressing (α < 1) [8]. In speech
and singing, transients are consonant attacks and note onsets — exactly
the events lip sync cares about. The standard fix [8][9]:

1. Run a transient detector on the input.
2. Near a detected transient, temporarily set the analysis hop equal to
   the synthesis hop, so the region is copied unmodified and the
   transient cannot fall into two overlapping frames or into no frame.
3. Compensate the missed stretch in the regions between transients by
   adjusting the local stretch factor.

The alternative is to accept the artifact and only use WSOLA for gentle
whole-take correction (< ~10–15% speed). Given our known speed range
(25–300% per syllable), audio retiming at the extremes should not use a
single global WSOLA pass.

### 3.4 Interaction with per-syllable timing

If audio is ever warped syllable by syllable, use the same anchors as
the video warp so the two timelines agree, but feed WSOLA a time-varying
stretch map rather than a single factor. The Driedger thesis describes
exactly this: the stretch function is relaxed locally, and transient
regions suspend modification [9]. Validate by onset matching: every
consonant attack in the input should appear once, at the mapped time, in
the output. WSOLA also deviates slightly from the requested time map to
maximize similarity [9]; that deviation is small but should be measured
and reported, not assumed zero.

### 3.5 Alternatives, briefly

- **Phase vocoder / PVSOLA**: better steady-state harmonic quality, worse
  transient localization; phase resets (PVSOLA) recover some vertical
  coherence [8]. More code than WSOLA; only worth it if WSOLA onset
  duplication remains audible.
- **Rubber Band**: already cited in wave 1 [23]; a production library with
  phase resets and transient handling. Use the library rather than
  rewriting PVSOLA.
- **FFmpeg `atempo`**: WSOLA, chained for extreme factors (wave 1 [20][21]).
  Adequate for guide tracks; not a precision timing tool.

## 4. Recommended next steps (prioritized)

P0 — fixtures and correctness:
1. Add a synthetic DTW fixture: one series holds a plateau for 5 frames,
   the other does not. Assert the slope-constrained path never matches
   one frame to more than 2 consecutive frames, and that `symmetric2`
   normalization keeps the mean cost comparable across path lengths [1][2].
2. Add the band feasibility check: fail with a clear error when
   `band_halfwidth < ceil(|N − M| / 2)` [2].
3. Add a mouth-openness channel check to the extractor: compute `jawOpen`
   and inner-lip MAR on 10 s of a known take, log their correlation and
   lag, and reject the run if the required output is missing. Gate frames
   on pose and VAD [4][5].
4. Add a WSOLA onset fixture: one plosive at a known time, stretch
   0.7x and 1.4x, detect onsets in output. Failure is a duplicated or
   missing onset; success is exactly one per input onset [8][9].

P1 — accuracy:
5. Replace the 0.01 DTW penalty with an explicit step set and diagonal
   weighting [1][2]; rerun on the SAUCE/21 low-confidence rows and check
   that low-confidence count drops without any high-confidence lag
   flipping by a beat.
6. Center and narrow the slanted band after `take_sync` provides a global
   lag; compare resulting anchors against the current ±2 s band on the
   same rows.
7. If `syl_warp` emits anchors from DTW, include mean cost per step and
   path length in `--json`; audit the worst rows by hand.
8. Document the MAR vs `jawOpen` choice in SAUCE/20 so the next agent
   does not switch channels mid-project.

P2 — only if audio retiming is needed:
9. Wrap a vetted WSOLA implementation (SoundTouch, Rubber Band, or
   FFmpeg's WSOLA) rather than writing one. Add transient preservation if
   the implementation lacks it [8][9].
10. Use PVSync or LSE-C as an independent master-level QC signal, not
    as an openness extractor or an alignment input [15].

## Sources

[1] R `dtw` package, `stepPattern` documentation — Sakoe-Chiba
`symmetricP*` step patterns, normalized `symmetric2` recursion, slope
weighting, window types. https://search.r-project.org/CRAN/refmans/dtw/help/stepPattern.html
[2] R `dtw` package manual (PDF) — step patterns, Sakoe-Chiba and slanted
band windows, impossibility when the band is narrower than the length
difference. https://cran.r-project.org/web/packages/dtw/dtw.pdf
[3] Halperin, Ephrat, Peleg, Dynamic Temporal Alignment of Speech to
Lips (2018) — DTW over AV features; delay over advance, smooth path,
efficiency. https://arxiv.org/abs/1808.06250 and
https://ieeexplore.ieee.org/document/8682863
[4] Google MediaPipe Face Landmarker documentation — 478 landmarks, 52
blendshapes including `jawOpen`, temporal smoothing at `numFaces=1`,
facial transformation matrix, mirrored-image left/right swap.
https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker
[5] THEval, Evaluation Framework for Talking Head Video Generation —
mouth openness as mean upper/lower lip distance divided by inter-ocular
distance; RMS energy; Silero VAD gating. https://arxiv.org/html/2511.04520v4
[6] Application of blendshapes to oromotor movements — MAR formula with
four inner-lip pairs divided by mouth-corner width. https://media.springernature.com/original/springer-static/esm/chp%3A10.1007%2F978-3-032-37010-5_27/MediaObjects/699773_1_En_27_MOESM1_ESM.pdf
[7] PIA, Deepfake Detection Using Phoneme-Temporal and Identity-Dynamic
Analysis — MAR = lip height / lip width with epsilon; vowel vs closure
interpretation. https://ar5iv.labs.arxiv.org/html/2510.14241
[8] Driedger & Müller, A Review of Time-Scale Modification of Music
Signals (Applied Sciences, 2016) — WSOLA mechanics, frame 50 ms, tolerance
25 ms, transient doubling/skipping and transient preservation, PV trade-offs.
https://mdpi.com/2076-3417/6/2/57
[9] Driedger, Time-Scale Modification of Audio Signals (Master's thesis,
2011) — WSOLA vs phase vocoder, pitch artifacts when window < period,
transient suspension and stretch compensation. https://audiolabs-erlangen.de/content/05_fau/professor/00_mueller/01_group/2011_DriedgerJonathan_TSM_MasterThesis.pdf
[10] Driedger, Ewert, Müller, Efficient, High-Quality Time-Scaling of
Audio Signals (EUSIPCO 2009) — WSOLA best for small speed changes and
quasi-periodic monophonic signals; splice points as artifact locations.
https://eurasip.org/Proceedings/Eusipco/Eusipco2009/contents/papers/1569191672.pdf
[11] audiojs/stretch — WSOLA parameter table (frame 40 ms, hop 60%,
±8 ms), waveform-copy properties. https://github.com/audiojs/stretch
[12] audio.js `@audio/shift-wsola` — tolerance default `frameSize/4`,
trade-offs of WSOLA + sinc resampling. https://audio.js.org/package/shift-wsola
[13] rodio-wsola documentation — OLA window 10–20 ms, search interval
30–60 ms, latency/artifact trade-off. https://docs.rs/crate/rodio-wsola/latest
[14] MathWorks `stretchAudio` — WSOLA tolerance search around the nominal
hop, iterative relative to the preceding window. https://mathworks.com/help/audio/ref/stretchaudio.html
[15] PVSync, A Unified Lip-Sync Expert for Timing and Articulation —
offset within one frame 92.7% vs 87.4% (MTD-VocaLiST) and 80.0% (SyncNet);
viseme-level articulation score. https://arxiv.org/html/2610.09223
[16] TensorFlow, machine-learning lip sync in the browser — MediaPipe
FaceMesh mouth width/height ratio as openness proxy.
https://blog.tensorflow.org/2020/07/using-machine-learning-in-browser-to-lip-sync.html
[17] ARKit blend shapes explained — `jawOpen`, `mouthClose`,
`mouthPress`, `mouthFunnel` mapping to sounds. https://lobbyface.com/articles/arkit-blend-shapes-explained
[18] Application of blendshapes in tracking oromotor movements — 11
significant ARKit blendshapes for jaw opening; blendshape task sets are
not interchangeable. https://link.springer.com/article/10.1007/s12553-026-01053-2
[19] OpenShorts active-speaker code — per-window RMS envelope normalized
to peak; mouth region heuristic. https://github.com/jeturing/openshorts/blob/main/active_speaker.py
[20] FFmpeg `atempo` source — WSOLA implementation.
https://raw.githubusercontent.com/FFmpeg/FFmpeg/master/libavfilter/af_atempo.c
[21] FFmpeg wiki, speed up / slow down video — `setpts`, `atempo`
chaining. https://trac.ffmpeg.org/wiki/How%20to%20speed%20up%20/%20slow%20down%20a%20video
[22] Rubber Band Library technical notes — phase resets, transient
lamination. https://breakfastquay.com/rubberband/technical.html
[23] End to End Lip Synchronization with a Temporal AutoEncoder (2022) —
LSTM autoencoder predicts alignment on ~1 s windows; alternative to DTW
for future comparison. https://arxiv.org/html/2203.16224v1
