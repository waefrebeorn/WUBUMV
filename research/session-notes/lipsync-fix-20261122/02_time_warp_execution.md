# LIPSYNC FIX WAVE — ANGLE B: VIDEO TIME-WARP EXECUTION

User order 2026-11-22: "focus on fixing lipsync its your biggest weakness —
easily fixed by hammering online research into how to timing match both
ends and time warp." This file covers the EXECUTION half: given word
anchors measured on both ends (Angle A's problem), how should the picture
actually be warped so the mouths land — without judder at the joints,
without smearing mouths on slow-downs, and frame-exact at 24 fps.

Companion context (read first, not repeated here): Slopcannon SKILL.md
WORD-SYNC section. Current method in one paragraph: per-word data PLACES
phrases; the warp actually applied is PHRASE-LEVEL — one factor or one
linear ramp per sung phrase via ffmpeg setpts, segments concatenated.
Caps: never slow past 2x (speed < 0.5x), speedups unrestricted but
disclosed, take-usability band 0.80–1.25 line ratio, whole-clip
warp-rescue ≤1.5x for held greys. Swing keyframes come from take-side
ASR word times, corrected to VISIBLE MOUTH EVENTS (V4 correction);
anchors can carry a mouth lag of ~0.5–1s inside a take. Bad words are
never warped — they get beat-cut montage. Warp, never freeze.

House evidence already on record that this research confirms and
explains: MV-5 v3 (per-word setpts stepping) produced 89 in-phrase
judder steps and hooks 6/30 open-mouthed; v4 (phrase-level smooth warp)
took judder steps to 0 and hooks to 29/29. The remaining pains this
angle attacks: (1) slope jumps still occur at PHRASE joints, and phrase
joints are line onsets — the most-watched frames in the video;
(2) inside a phrase, a single factor/ramp lets mid-phrase words drift
by the full residual; (3) slow-downs toward the 0.5x floor smear or
dup frames; (4) setpts + fps-conform quantizes anchor placement to
the 24 fps grid with uncontrolled rounding direction.

---

## 1. Warp shapes: the mapping is the product

A time warp is a function M: take time → song time (equivalently its
inverse, evaluated per output frame). Everything about how a warp
FEELS is a property of M's derivatives: M′ is local speed; a jump in
M′ is an instantaneous speed change, which the eye reads as a lurch;
M must be monotone non-decreasing or time locally runs backwards.

### 1.1 Piecewise-constant speed (per-word setpts steps) — REJECTED, again

Speed is a step function; M is piecewise-linear with a slope break at
every word. The house measured this directly (MV-5 v3: 89 judder
steps). VFX practice says the same thing in different words: After
Effects time-remapping guidance is to sculpt the SPEED GRAPH into
smooth S-curves with Bezier handles and to avoid "tiny, crowded
keyframes" — a keyframe per word is exactly the crowded case
(https://www.sonicmusicrecords.com/top-10-time-remapping-and-speed-effects-in-adobe-after-effects/).
Status: already banned by the V4 correction; research changes nothing.

### 1.2 Piecewise-linear M, one ramp per phrase (CURRENT) — the joint problem

Slope breaks move from every word to every phrase edge. That was the
right first fix, but it concentrates every discontinuity on line/hook
onsets — the frames the master gate itself treats as decisive (mouth
state is read at onsets). It also cannot correct intra-phrase drift:
with one ramp, a word mid-phrase sits wherever the ramp puts it.
Nuke's retime tools show the industry shape instead: Kronos/OFlow
"Source Frame" timing is a KEYFRAMED MAP — "at frame 100 in the output
clip, I want to see frame 50 of the source clip" — i.e. anchors
exactly like ours, with the curve between them smoothed by the tool,
not replaced by per-segment constants
(https://learn.foundry.com/nuke/12.0/content/comp_environment/temporal_operations/oflow_retiming.html).

### 1.3 Natural cubic spline — DISQUALIFIED

C2-smooth, but a plain cubic spline through monotone data can
overshoot and locally DECREASE — a non-monotone time map would need
frames from the future, then the past. The PCHIP literature states
the general failure plainly: monotonicity "is preserved by linear
interpolation but not by cubic interpolation," and splines misbehave
where data mixes steep and flat sections — which is precisely a swing
curve (dense words, then a held note)
(https://www.osti.gov/etdeweb/biblio/21352500).

### 1.4 Catmull-Rom / cardinal Hermite — DISQUALIFIED (unbounded slopes)

C1, but node slopes come from central differences with no bound
relative to the neighbouring secants; overshoot and local
non-monotonicity are both possible. Fine for camera paths; wrong for
a function whose monotonicity is a hard physical constraint.

### 1.5 PCHIP (monotone piecewise cubic Hermite) — RECOMMENDED

Fritsch–Carlson PCHIP is C1 (speed is continuous — no lurch at
anchors), monotone BY CONSTRUCTION (time never reverses, speed never
goes negative), and overshoot-free: the interpolant stays between
neighbouring anchor values, and node derivatives are weighted
harmonic means of the adjacent secant slopes, so local speed stays in
the neighbourhood of the speeds the anchors themselves demand. It is
LOCAL: one bad anchor poisons only its two adjacent intervals, not
the whole take (a global spline would smear one ASR error across the
song). It is also already installed here: `scipy.interpolate.
PchipInterpolator`, scipy 1.11.4, verified on this VM 2026-11-22.

Anchor DENSITY rule that follows from §1.1–1.2 and the V4 correction:
do NOT anchor every word. Anchor phrase edges, hook onsets, stressed
words, and any word whose measured offset deviates from its
neighbours by >1 frame; let PCHIP carry the words in between. This is
the AE "avoid crowded keyframes" rule with a measurable threshold,
and it matches how the data actually behaves: adjacent-word offsets
inside a phrase are strongly correlated (the drift is smooth; the
noise is per-word ASR jitter), so per-word anchors mostly inject
measurement noise into the map.

Acceleration limiting: PCHIP gives continuous speed, not bounded
acceleration. Add a post-check, not a new interpolant: the renderer
(§5) evaluates realized speed per output frame and logs any frame
where speed changes by more than a tunable step (prototype starts at
Δspeed > 0.25 within one output frame) — those spots get an anchor
review, not silent acceptance. (Parameter is a prototype tunable,
flagged as such; the S-curve practice it encodes is the AE/Nuke
norm, not a published constant.)

---

## 2. Frame synthesis for slow-downs

Slowing to speed s < 1 means some output frames have no real source
frame. Four ways to fill them, ranked by evidence on FACES:

### 2.1 Hold / duplicate — banned during words (house law, unchanged)

A repeated frame during a sung word is a freeze, and a freeze is a
fail. Nothing in the literature rehabilitates it for speech.

### 2.2 Frame blending (minterpolate mi_mode=blend, tblend average) — never on mouths

Blending is a cross-fade: at a viseme transition it shows BOTH mouth
shapes at once — a double mouth. Interpolation surveys are blunt:
blending "produces visible artifacts including motion ghosting" and
is a quick-test tool, not a quality path
(https://copyprogramming.com/howto/is-it-good-to-use-minterpolate-in-ffmpeg-for-reducing-blurred-frames).
Blending has exactly one legitimate job in this pipeline: shutter
integration on SPEED-UPS (§3), where ghosting across a 1–2 frame span
reads as motion blur, not as two mouths.

### 2.3 ffmpeg minterpolate mci — emergency fallback only

Block-matching motion estimation from 2015. In a held-out-frame test
(16 fps Wan clips, every other frame dropped and rebuilt), RIFE and
FILM reconstructed the real frames while "ffmpeg's free interpolation
scores close and still breaks the board" — its PSNR looks respectable
while the picture visibly shreds into blocks; the same source warns
against swapping it in to save GPU seconds
(https://limitededitionjonathan.com/video-lab/rife-vs-film-frame-interpolation-on-the-spark).
Independent skill guidance agrees: minterpolate produces "jelly" and
edge halos on occlusions; use it "only when there's no GPU and no
Python" (https://skillmd.com/skills/damionrashford/media-interpolate).
House ffmpeg (8.1.2, verified) has it; settings if ever forced:
`mi_mode=mci:mc_mode=aobmc:vsbmc=1`, applied BEFORE setpts, short
spans only, never across a cut, mouth-state gate on every synthesized
onset.

### 2.4 RIFE (Practical-RIFE v4.26) — RECOMMENDED synthesis engine

Learned intermediate-flow estimation (IFNet), ECCV 2022. Two
properties make it the right tool for warp execution specifically,
not just for fps conversion:

- ARBITRARY TIMESTEP: RIFE takes a temporal encoding t ∈ (0,1) and
  synthesizes the frame at exactly that fractional position between
  two real frames — which is precisely what a warp renderer needs
  when an output frame's source position falls between frames
  (https://arxiv.org/html/2011.06294v11; Practical-RIFE v4.x exposes
  arbitrary float timesteps, https://www.hazenstudio.com/maclc/blog/what-is-rife/).
- Speed: in the held-out test above, RIFE doubled a 5 s 1280×704
  clip in ~5–7 s of GPU compute (~1.1 s per second of video, <1 GB
  VRAM); FILM matched quality within 0.6 dB at ~5x the time. CPU
  cost on this VM is UNMEASURED — the prototype (§8) must measure it
  before any production reliance; `rife-ncnn-vulkan` is not
  currently installed (checked 2026-11-22).

### 2.5 FILM — the large-motion fallback

Google Research, ECCV 2022; scale-agnostic motion estimation built
for LARGE in-between motion, best on the Xiph large-motion benchmark
(https://arxiv.org/html/2202.04901). Use when RIFE visibly fails on a
fast head-turn or big gesture span. Its interface is recursive
midpoint doubling (`--times_to_interpolate`), less direct than
RIFE's arbitrary-t for warp sampling, and ~5x slower — fallback, not
default.

### 2.6 DAIN — do not adopt

Superseded by RIFE on its own benchmarks (RIFE is 4–27x faster with
better results, per the RIFE paper above) and carries a
research-only licence (https://skillmd.com/skills/damionrashford/media-interpolate).

### 2.7 THE SPEECH WARNING — read before trusting any of §2.3–2.5

Adobe's LiFi study (linguistically informed frame interpolation)
found that state-of-the-art interpolators, despite high PSNR/SSIM,
FAIL at faithful speech interpolation: "the lips stay static while
the person is still speaking for most interpolated frames" — the
models do not understand visemes, so a synthesized frame can be
temporally plausible and articulatorily WRONG (a mouth shape that
never happened) (https://adobe.mdsr.live/publication/lifi/;
paper: https://arxiv.org/html/2010.16078). General artifact surveys
agree on the mechanism: mouths "change shape quickly," the model
"has to invent what it can't see," so "lips go soft"; hands and
faces are the named failure zone
(https://www.soundverse.ai/blog/article/how-frame-interpolation-works-ai-music-video-tools).

Consequences, written as rules:

- Synthesis is for IN-BETWEEN frames inside a word's steady portion,
  never a substitute for a real onset frame. At 2x slow, half the
  output frames are synthesized — including, half the time, the
  frame the gate reads at an onset. Mitigation: REAL-FRAME ONSET
  SNAPPING — when building the map, nudge anchors by ≤½ frame so
  line/hook onsets land on real source frames wherever the caps
  allow; where they can't, the synthesized onset frame gets the
  existing mouth-state gate (open / transitional / closed at onset
  and +0.15 s) plus an eye check, exactly like a real frame.
- Never interpolate across a scene cut (morphs two shots into a
  smear frame — same survey). Cut detection before synthesis, always.
- The slow cap does NOT move: 0.5x speed floor for sung content
  stays, synthesis or not, until the §8 prototype produces
  mouth-verified evidence at the floor. LiFi is the reason: below
  0.5x, synthesized frames outnumber real ones and the viseme
  error rate, not the warp math, becomes the binding constraint.

### 2.8 Decision table (per output frame, by local speed s = M′)

| Local speed | Rendering |
|---|---|
| s ≥ 1.25 | Frame-map sampling + shutter integration (§3) |
| 0.80 ≤ s < 1.25 | Nearest real frame from the map (comfort band — no synthesis) |
| 0.50 ≤ s < 0.80 | RIFE arbitrary-t synthesis at exact fractional positions; FILM fallback on large-motion failure |
| s < 0.50, sung | BANNED — structural: swap take or beat-cut montage (existing law) |
| s < 0.50, non-sung cover | RIFE/minterpolate permitted; no mouths at risk |

The 0.80 boundary is not arbitrary: it is the house's measured
comfort band (MV-2 v6: of the warped word intervals, only those near
0.80–1.25 read as natural), and §4 shows the audio domain found the
same band independently.

---

## 3. Speed-up discipline

Speedups are the uncapped direction, but "uncapped" is not "free":

- UNIFORM CADENCE: judder is uneven frame timing. The telecine/
  judder literature's fix is to space output frames at "equivalent
  time intervals, or temporally equidistant positions"
  (https://patents.google.com/patent/US8749703B2/en). A smooth map
  evaluated once per output frame produces near-uniform source steps
  automatically; clustered drops (drop 3, keep 5, drop 3) are what a
  hand-built segment warp produces and what the eye catches. This is
  a free win of the §5 renderer: cadence regularity is a property of
  the map, not of editor discipline.
- SHUTTER INTEGRATION (temporal anti-aliasing): a sped-up frame
  sampled from a single instant strobes — each frame is unnaturally
  sharp for its displacement. The 180° shutter rule exists because
  blur spanning ~half the inter-frame displacement is what makes
  24 fps motion read as continuous
  (https://www.diyphotography.net/180-degree-shutter-rule/). The
  retiming version: each output frame should INTEGRATE the source
  over a window of ≈ 0.5 × (source span per output frame) — at 2x
  speed, average ~2 source frames per output frame (box or triangle
  weights); at 4x, ~4. ffmpeg-side this is `tmix` (verified present)
  over a high-rate conform; in the frame-map renderer it is a
  weighted average of the PNG frames inside each output frame's
  source interval — cheap and exact. A temporal-resampling patent
  describes the same architecture (output frames built from a
  plurality of input frames under a smooth FIR weighting) as the way
  to get "a much more accurate motion look"
  (https://patents.justia.com/patent/20170094221).
- Mouth caveat: integration blurs the mouth DURING fast motion,
  which is what a real camera does; it does not move the onset —
  onset timing is set by the map, and the gate reads the integrated
  frame. Keep integration windows ≤ the 180° equivalent; wider
  windows smear viseme transitions into each other.

---

## 4. Audio-side micro-warp: the comparison that settles the side

Question posed: should any of the correction move to the TAKE audio
(WSOLA / rubberband / phase vocoder) instead of the picture?

Short answer: there is nothing to move. The master audio is the SONG,
untouched (tempo gospel — house law, not re-litigated here). The take
audio is never heard in the product; it exists only as a measurement
source (ASR word times). Warping take audio would change nothing the
viewer sees or hears — the mouth is in the picture. Picture-warp is
not the preferred side; it is the ONLY side. What the audio research
contributes is calibration evidence for the picture caps:

- WSOLA (and ffmpeg's `atempo`, same family) is clean for "moderate
  tempo adjustments (roughly ±15% to 20%)" and degrades beyond —
  stutter/flutter on complex material
  (https://salivity.github.io/audacity/article/audacity-time-stretch-algorithm-explained).
- The classic phase vocoder loses phase coherence between harmonics
  and goes metallic/"phasy" even at small ratios, worsening with
  ratio (https://dev.to/orca_forge/the-problem-of-robotic-voice-when-changing-speech-speed-from-phase-vocoder-to-wsola-4f5i).
- Rubber Band (phase vocoder + transient tracking + phase-coherence
  correction; present in this VM's ffmpeg as the `rubberband` filter,
  verified) is the best-in-class engine and still an artifact
  gradient, not a free lunch
  (https://salivity.github.io/audacity/article/audacity-time-stretch-algorithm-explained).

The transferable law: in EVERY time-scale domain, small ratios are
nearly free and quality degrades superlinearly with ratio. The audio
domain's independent ±15–20% comfort band lands on the house's
measured 0.80–1.25 picture band — two unrelated measurement programs
agreeing is what a cap should look like. It also predicts the shape
of failure outside the band: not gradual softening but a qualitative
break (phasiness there, judder/smear here), which matches the MV-2
v6 rejection data. Conclusion: keep warping the picture, keep the
band, and stop expecting execution tricks to rescue out-of-band
ratios — those slots are structural (existing law).

---

## 5. Practical execution: filtergraphs vs a frame-map renderer

### 5.1 setpts with a generated expression (pure ffmpeg)

setpts evaluates its expression per frame against the input PTS, so
a piecewise map CAN be encoded as nested `if(between(T,a,b), …)`
terms, and the house already knows the ordering law (setpts FIRST,
then fps=24 conform — MV-22 lesson). Three measured weaknesses:
(1) the expression is piecewise-LINEAR at best — PCHIP cannot be
expressed in ffmpeg's expression language, so slope jumps return at
every anchor; (2) expression length grows with anchor count and
becomes unmaintainable past a phrase or two; (3) after setpts, the
fps conform picks frames by its own rounding — the direction of the
±½-frame quantization error is uncontrolled (see §5.4 for why the
direction matters). Verdict: acceptable for one-factor phrase warps
(non-sung covers), not the sung path.

### 5.2 Segment-and-concat (current sung path)

Per-phrase factors are exact within a phrase, but every phrase joint
is a potential slope step AND a concat boundary; frame-exactness of
the joined file has already bitten the house once (the joined-
duration rule exists because of MV-17). The joints sit on line
onsets. Verdict: retire for sung content (§7).

### 5.3 Frame-map renderer (RECOMMENDED)

Offline, per take, in Python (numpy 1.26.4 + scipy 1.11.4 verified
on this VM — no new dependencies):

1. Extract the take to a PNG sequence (existing house practice for
   QC strips).
2. Build anchors (take mouth-event time → song time) per §1.5's
   density rule; fit `PchipInterpolator`; verify monotonicity and
   realized per-frame speed numerically; log cap violations BEFORE
   rendering (a violation is a structural-slot finding, not a
   render error).
3. For each output frame n (song time τ = n/24), compute source
   position via the inverse map; emit: nearest real frame
   (comfort band / speed-ups, with §3 integration where s > 1.25),
   or a RIFE arbitrary-t job at the exact fractional position
   (slow band), or mark the span structural.
4. Assemble the PNG sequence at exactly 24 fps; mux against the song
   span. Output frame count = round(span × 24) BY CONSTRUCTION —
   the frame-exactness gate becomes arithmetic, not probing.

Accuracy properties: anchor placement error is computable per word
before any encode (report mean/max onset error in frames in the
assembly notes); cadence is uniform by construction; quantization is
the only remaining error and §5.4 controls its direction.

### 5.4 24 fps quantization and the asymmetric tolerance

One frame at 24 fps = 41.67 ms; nearest-frame rounding leaves up to
±20.8 ms. Perception is NOT symmetric around zero. ITU-R BT.1359-1:
detectability at +45 ms (sound AHEAD of picture) vs −125 ms (sound
BEHIND picture); acceptability +90 / −185. EBU R37 end-to-end is
+40 / −60; film practice holds ±22 ms
(https://en.wikipedia.org/wiki/Audio-to-video_synchronization;
https://tech.ebu.ch/docs/r/r037.pdf). Translated to our geometry
(the song is fixed; the mouth moves): a mouth event that lands LATE
puts the sound ahead of the picture — the + side, detected at
+45 ms, i.e. barely more than one frame. A mouth event landing
EARLY puts sound behind picture — tolerated to −125 ms, three
frames. RULE: when an anchor's ideal position falls between frames,
snap the mouth event to the EARLIER frame. Worst case becomes
−41.7 ms (comfortably inside tolerance) instead of +41.7 ms (at the
detectability edge). This costs nothing and buys a full frame of
safety margin on the dangerous side. The same bias applies to
real-frame onset snapping (§2.7).

---

## 6. Recommended warp stack (the spec)

1. MAP: whole-take PCHIP through mouth-verified anchors (phrase
   edges, hook onsets, stressed words, >1-frame deviants), scipy
   PchipInterpolator. Per-word stepping and per-phrase factor/ramps
   retired for sung content.
2. CAPS (unchanged where evidence says unchanged):
   - Comfort band 0.80–1.25: nearest-frame sampling, no synthesis.
   - Slow floor 0.5x for sung content — WITH RIFE synthesis in
     0.50–0.80, nearest/sampled rendering still allowed but
     disclosed as grey (as today).
   - Speedups: uncapped but disclosed (existing law), now with
     mandatory shutter integration above 1.25x.
   - Out-of-cap intervals: structural → swap take / beat-cut
     montage (existing law). No execution trick overrides this.
3. SYNTHESIS: Practical-RIFE v4.26 arbitrary-t, slow band only,
   never across cuts, onset frames prefer real frames (snapping),
   synthesized onsets pass the mouth-state gate + eye check. FILM
   fallback for large-motion spans. minterpolate emergency-only.
   DAIN rejected.
4. RENDERER: frame-map (PNG sequence + PCHIP + per-frame sampling
   decisions logged), replacing segment-and-concat setpts for sung
   segments. setpts expressions remain for non-sung covers.
5. QUANTIZATION: earlier-frame bias on all anchor snapping (§5.4).
6. QC ADDITIONS: realized-speed log per segment (max slope step,
   frames outside comfort band), per-word realized onset error
   (frames) computed from the map — reported in assembly notes
   alongside the existing gates; M6 dup-run gate unchanged and now
   also run on synthesized spans.

---

## 7. What changes in our assembly (exact replacement)

Current step (Slopcannon Stage 5/6 sung path): "compute per-phrase
factor or linear ramp → setpts per phrase segment → concat segments
→ verify joined duration/frames."

Replacement, step for step:

1. swing_keyframes.py gains a second output: alongside the existing
   keyframe table, `warp_map.json` per take — the anchor list
   actually used for the map (after the §1.5 density filter and the
   mouth-lag shift), so the map is a ledger artifact, reproducible
   and diffable, not an ffmpeg command line.
2. New tool `work/swing/render_warp.py` (per project, built once,
   reused): reads warp_map.json + take PNG sequence, fits PCHIP,
   validates caps/slope steps, writes the warped PNG sequence +
   `warp_render_log.json` (per-word realized onset error, per-frame
   speed min/max, synthesis jobs list). Replaces the setpts segment
   commands in the assembly build script for every SUNG segment.
3. RIFE step (new, gated): for spans logged as slow-band,
   render_warp.py emits the two bracketing frames + t values;
   a small runner calls Practical-RIFE (install under
   ~/workspace/tools/, CPU cost measured in the prototype before
   adoption) and places results into the sequence. Until the
   prototype passes, slow-band spans render nearest-frame and are
   disclosed grey — the pipeline never blocks on RIFE.
4. Non-sung covers, montage, and bad-word spans: unchanged
   (setpts/concat as today).
5. Assembly notes gain two mandatory lines per sung segment:
   "warp: PCHIP, anchors N, onset error mean/max X/Y frames" and
   "synthesis: RIFE k frames / none". The existing gates (frame
   count, mouth state at onsets, M6) run on the output exactly as
   today — the renderer makes frame count exact by construction,
   but the gate still verifies.

Nothing else in the skill changes: measurement (Angle A), caps law,
bad-word rule, montage doctrine, and the master spec are untouched.

---

## 8. Prototype plan — one delivered segment, three renders

TARGET: MV-28 "Pull Me Into Your Orbit", S21 / L39 — the delivered
master's worst disclosed grey warp, k=0.57 (slow band, just above
the floor), per MV-28 COMPLETION.json ("Grey-zone warps: worst S21
L39 k=0.57") and GATE_LOG.md. It is delivered and approved, so the
prototype is a pure A/B against a known-weak shipped result; nothing
ships from the prototype without a separate parent call.

RUNS (same KEEP take, same anchors from the project's work/swing/
plan.json + beat_grid.json):
- A — CONTROL: reproduce the shipped segment's phrase setpts warp.
- B — PCHIP frame-map, nearest-frame sampling, earlier-frame bias,
  shutter integration n/a (slow span).
- C — PCHIP frame-map + RIFE arbitrary-t synthesis for the slow
  span; measure RIFE CPU wall-time per second of video on this VM
  (the number §2.4 says is unmeasured).

MEASUREMENTS (all three, same script):
- Per-word realized onset error vs song word times (frames; mean,
  max, % within ±1 frame).
- Judder: per-frame realized-speed series; count of slope steps
  > 0.25 between adjacent output frames; M6 longest dup-run in the
  span (house gate: flag > 0.10 with dup-run ≥ 0.30 s).
- Mouth state at every line/hook onset in the span (existing gate
  protocol, eye-read from full-res strips).
- C only: count of synthesized frames; eye-grade each synthesized
  onset frame for viseme plausibility (LiFi check).

PASS BAR for adopting B (and C) into the skill: onset error ≤1 frame
on ≥90% of words (vs control's measured value), zero slope steps
above threshold outside anchor points, no new gate failures, and —
for C — zero synthesized onset frames failing the mouth-state read.
If B passes and C fails on mouths, adopt B alone and keep slow-band
synthesis banned; that is a designed outcome of the prototype, not a
failure of it.

---

## Sources

- Slopcannon skill, WORD-SYNC + MV-2 v6 time-ratio sections
  (house record: MV-5 v3/v4 judder and hook evidence; MV-2 v6 band
  evidence; MV-28 COMPLETION.json grey-warp list) —
  ~/workspace/custom-skills/slopcannon/SKILL.md
- PCHIP / monotone cubic interpolation — Fritsch PCHIP package
  record: https://www.osti.gov/etdeweb/biblio/21352500
- Nuke OFlow retiming (Source Frame keyframed mapping; Kronos
  preferred): https://learn.foundry.com/nuke/12.0/content/comp_environment/temporal_operations/oflow_retiming.html
- After Effects time-remapping practice (speed-graph S-curves,
  crowded keyframes, Pixel Motion artifact zones):
  https://www.sonicmusicrecords.com/top-10-time-remapping-and-speed-effects-in-adobe-after-effects/
- Temporal resampling with smooth FIR weighting (output frames from
  multiple input frames): https://patents.justia.com/patent/20170094221
- RIFE paper (arbitrary-timestep via temporal encoding; 4–27x
  faster than DAIN/SuperSlomo): https://arxiv.org/html/2011.06294v11
- Practical-RIFE v4.x arbitrary float timesteps:
  https://www.hazenstudio.com/maclc/blog/what-is-rife/
- RIFE vs FILM held-out-frame test (speeds, quality parity,
  minterpolate block-shredding, large-gap failure):
  https://limitededitionjonathan.com/video-lab/rife-vs-film-frame-interpolation-on-the-spark
- FILM paper (large motion, scale-agnostic estimation):
  https://arxiv.org/html/2202.04901
- minterpolate modes and limits (blend ghosting, mci cost):
  https://copyprogramming.com/howto/is-it-good-to-use-minterpolate-in-ffmpeg-for-reducing-blurred-frames
- Interpolation skill guidance (RIFE default, FILM for large motion,
  DAIN research-only, minterpolate last resort):
  https://skillmd.com/skills/damionrashford/media-interpolate
- LiFi: linguistically informed frame interpolation (SOTA models
  fail speech; lips stay static in interpolated frames):
  https://adobe.mdsr.live/publication/lifi/ and
  https://arxiv.org/html/2010.16078
- Interpolation artifact survey (mouths/hands failure zone, cut
  smearing, ghosting fallback):
  https://www.soundverse.ai/blog/article/how-frame-interpolation-works-ai-music-video-tools
- Judder = uneven frame timing; equidistant spacing as the fix:
  https://patents.google.com/patent/US8749703B2/en
- 180° shutter rule (blur ≈ half the inter-frame displacement):
  https://www.diyphotography.net/180-degree-shutter-rule/
- AV-sync tolerances (ITU-R BT.1359-1 +45/−125 detectability,
  +90/−185 acceptability; EBU R37 +40/−60):
  https://en.wikipedia.org/wiki/Audio-to-video_synchronization and
  https://tech.ebu.ch/docs/r/r037.pdf
- WSOLA comfort band ±15–20%; SoundTouch/Audacity algorithm survey:
  https://salivity.github.io/audacity/article/audacity-time-stretch-algorithm-explained
- Phase vocoder phasiness vs WSOLA:
  https://dev.to/orca_forge/the-problem-of-robotic-voice-when-changing-speech-speed-from-phase-vocoder-to-wsola-4f5i
- ffmpeg variable-speed practice (setpts conditionals, atempo
  pairing, minterpolate-before-setpts ordering):
  https://ffmpeg-cookbook.com/en/articles/change-video-speed/ and
  https://skillmd.com/skills/damionrashford/ffmpeg-speed-time

Local verification (2026-11-22, this VM): scipy 1.11.4
(PchipInterpolator importable), numpy 1.26.4; ffmpeg filters present:
setpts, minterpolate, tmix, tblend, rubberband; rife-ncnn-vulkan NOT
installed.
