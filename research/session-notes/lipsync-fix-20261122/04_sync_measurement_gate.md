# ANGLE D — SYNC MEASUREMENT: A GATE WE CAN COMPUTE

Lipsync fix wave, 2026-11-22 (user order: "focus on fixing lipsync its
your biggest weakness — hammering online research into how to timing
match both ends and time warp").

**Deliverable:** the design of a measured sync gate — what it
computes, the thresholds and the literature they come from, the
tooling that runs on this VM, and the validation plan against masters
whose sync verdicts the user has already given. This angle extends
the banked finders (F-01/F-03/F-19/F-27/F-36/F-37/F-38/F-40 in
`musicvideo/detection-research/DETECTION_FINDERS.md`); it does not
re-derive them, and it edits neither the bank nor the skill — the
parent aggregates.

**Sign convention used everywhere below:** `e = t_mouth − t_song`
(ms, or frames at 24 fps; 1f = 41.7 ms). Positive e = the mouth moves
AFTER the word is heard (audio leads) — the direction viewers detect
first and tolerate least. Negative e = mouth early (audio lags).

---

## 1. Where we stand: the banked finders, honestly graded

| Finder | What it measures | Status today | Role in this gate |
|---|---|---|---|
| F-01 SyncNet LSE-C/LSE-D + AV offset | learned mouth↔audio embedding distance, per face track | UNTESTED | corroborating offset estimator (windowed, §4) |
| F-03 MAR curve vs word onsets | visible mouth openness per frame (MediaPipe landmarks 13/14/61/291) | UNTESTED | **primary per-word anchor measurement** |
| F-19 Synchformer | AV offset in 0.2 s classes + synchronizability | UNTESTED | not in gate v1 (classes too coarse, §2.4) |
| F-27 flow warping error | motion-compensated temporal residual | **TESTED 2026-11-14 — DOES NOT SEPARATE (inverted) on the v2/v3 pair** | **excluded from the sync gate**; remains a warp-damage audit with its own caveats, never a sync verdict |
| F-36 LipDA lip/head coupling | physiological naturalness of lip vs head motion | UNTESTED, **no public code** | excluded from gate v1; research track only (§3.4) |
| F-37 windowed AV-offset series | offset as a time series: median, drift slope, jumps | UNTESTED | **the gate's measurement form** (§4) |
| F-38 silence test / SILENT gap score | closed-lip fraction where the song is silent | UNTESTED | gate component (§4.5) |
| F-40 facial Beat Alignment Score | face velocity peaks vs beat grid | UNTESTED | report-only companion in gate v1 (§4.6) |

The current production reality (Slopcannon skill, WORD-SYNC
section): sync is BUILT from per-take ASR word times vs song word
times (swing keyframes, phrase-level smooth warp), and the master is
checked by a word-match sample plus the ear. Two measured weaknesses
in that loop are already banked in the skill itself:

- Take audio words are HINTS — they can lead the visible mouth by up
  to ~1 s inside a take. The warp is therefore built on a signal
  known to be biased against the thing the viewer sees.
- The snapper error model (2026-11-13): stem-snap word positions
  differ from mix positions by a median 32–48 ms and agree within
  one 16 ms STFT frame on only ~1/3 of words — word-boundary
  timestamps from ASR carry tens of ms of noise by construction.

So even a perfectly executed warp lands words with an error
distribution nobody currently measures on the finished master. That
distribution is what this gate computes.

---

## 2. SyncNet and descendants — what the research actually says

### 2.1 The original expert (Chung & Zisserman, ACCV 2016)

Two-stream ConvNet: 0.2 s mouth-image clips (5 frames at 25 fps)
against MFCC audio (100 Hz), contrastive joint embedding. The
offset is found by sliding one stream against the other and taking
the shift of minimum embedding distance — **resolution is 1 frame at
the model's native 25 fps (40 ms)**; there is no sub-frame estimate.
The Wav2Lip paper formalised the two summary scores: LSE-D (mean
embedding distance at the best offset; real LRS2 video ≈ 6.74) and
LSE-C (correlation confidence; real LRS2 ≈ 7.84).

Measured accuracy, from the PVSync paper's held-out benchmark
(3,698 in-the-wild clips): SyncNet recovers the true offset **within
one frame on 80.0% of clips** (context K=12), against 87.4% for
MTD-VocaLiST and 92.7% for PVSync stage 3. In other words, on one
clip in five the best learned estimator of this family is off by
more than a frame even on real speech — a per-clip offset from
SyncNet is evidence, not proof, and must be aggregated over windows
(§4) rather than read once.

Pretrained availability is good and boring, which is what a gate
wants: `pip install syncnet-python` (≥0.2.3; earlier versions
silently break against scenedetect 0.7) wraps the original model +
S3FD face tracker, runs `--device cpu`, and takes an **external
audio path** — which matters in §4.4, because the gate feeds it the
vocal stem, not the mix. Weights are the two Oxford VGG files
(`syncnet_v2.model`, `sfd_face.pth`), SHA-256 prefixes published on
the package page. The package authors report ~191 fps pipeline
throughput on a modern laptop CPU at crop scale — per-insert runs
on this VM are minutes, not hours (§5).

### 2.2 The descendants, and why most stay on the bench

- **Wav2Lip's sync expert** — a retrained SyncNet used as a
  discriminator. Its cautionary legacy: a generator trained against
  a SyncNet expert can score *better than real footage* on LSE-D
  (6.39 vs 6.74 on LRS2). Any model in this family can be gamed by
  exaggerated lip motion (the Kandinsky S2V note already banked
  under F-01). Consequence for the gate: LSE-C/LSE-D are
  corroboration with a locally measured baseline, never an absolute
  pass line, and never read without the MAR evidence beside them.
- **LatentSync's improved SyncNet** (ByteDance, 2024): same
  architecture family, training fixed — sync accuracy 91% → 94% on
  HDTF. Its data pipeline also drops training clips with sync
  confidence below 3: a coverage/confidence floor as a first-class
  concept, which the gate adopts (§4.3).
- **IC-SyncNet** (Park et al., 2024): convolutional sync-net with a
  probabilistic output — "probability at offset" and "offscreen
  ratio" — reaching 96.5% sync-classification accuracy on LRS2 vs
  75.8% for the original SyncNet. The probabilistic offset profile
  is the right shape for a gate; code availability for our purposes
  is unverified, so it is a re-check item (same discipline as F-02's
  release watch), not a dependency.
- **PVSync** (F-02): best published numbers in the family (92.7%
  within-one-frame; per-window offset std ≈ 1.7–1.9f at 25 fps) and
  the only one scoring articulation — still **unreleased** as of the
  2026-11-21 re-check banked in F-02. Not a dependency.
- **Synchformer** (F-19): the sparse-cue champion, but its offset
  classes are 0.2 s steps — five times coarser than one of our
  frames. An insert-level sanity check at best; excluded from
  gate v1.

### 2.3 Behaviour on singing

This is the family's weakest documented flank, and our material is
all singing:

- The **SFQA benchmark** (5,184 singing-face videos from 12
  generation methods, with human MOS) benchmarked off-the-shelf
  SyncNet among 14 quality methods: SyncNet and the LMM-based
  models scored *lower* against human judgements than fine-tuned
  AVQA approaches, and the authors conclude current general
  frameworks are insufficiently suited to singing-face content.
- The **Hi-Singers** benchmark (banked under F-40) found Sync-C
  comparatively *flat* across singing-head models whose rhythmic
  quality differed widely — the score saturates where singing
  quality actually varies.
- SyncNet was trained on TV speech (LRS/VoxCeleb lineage). Sung
  vowels are longer, mouth openings larger and slower, and the
  audio is a voice over a music bed — three simultaneous domain
  shifts. **Design consequence:** every SyncNet number in the gate
  is interpreted against a baseline measured on our own approved
  masters (§6, Phase 1), and the gate's primary measurement is the
  MAR anchor series (§3), which makes no learned-domain assumption.

### 2.4 Failure modes (all sourced, all designed for)

- **No face, no score.** The pipeline begins with S3FD detection;
  profile views, occluded mouths, turned heads and painted-smile
  faces produce no track and therefore *no number at all*. A gate
  that treats "no output" as "pass" would bless exactly our worst
  historical failure (MV-3 S13's painted smile). Rule adopted:
  unscored ≠ passed (§4.3).
- **Short clips are noisy.** Nayak et al.'s deep dive into SyncNet
  evaluation (ICMI 2022) found scores largely invariant to face
  angle and duration but with **markedly larger variance on short
  videos**, and scores that worsen on noisy in-the-wild material
  and shift across datasets/languages. Our inserts are 5–10 s —
  the noisy end. Mitigation: window aggregation + per-insert
  confidence reporting, never a single whole-insert read.
- **Music bed.** SyncNet's audio stream expects speech MFCCs; a
  full mix under the vocal is out-of-distribution input. Mitigation
  in §4.4: feed the F-16 Demucs vocal stem via the package's
  external-audio path. (SyncProof's own published caveat — music/
  effects under the voice lower confidence — is the practitioner
  form of the same warning, banked in F-37.)
- **Cartoons / stylised faces.** Both S3FD and the embedding were
  trained on real faces. There is no published SyncNet accuracy on
  cartoon faces; the honest statement is *unmeasured*, and the gate
  treats stylised-face inserts as a separate calibration class in
  validation (§6) instead of assuming transfer.

---

## 3. Mouth-landmark measurement — the primary signal

### 3.1 The science: mouth area tracks the envelope, and leads it

Chandrasekaran et al. (*The Natural Statistics of Audiovisual
Speech*, PLoS Comput Biol 2009) measured the foundation this gate
stands on: the **area of the mouth opening correlates robustly with
the acoustic envelope** (per-sentence r up to 0.742 in their GRID
corpus analysis), both signals are modulated in the **2–7 Hz**
band, and mouth movements in natural production **precede voice
onset by 100–300 ms** (preparatory gestures). A 2022 modulation-
transfer-function study over ~4,000 speakers refines the band:
envelope fluctuations at **3–4 Hz correlate with mouth motion**
(the syllable rate), 1–2 Hz with global face/head motion.

Three design consequences:

1. **MAR is a legitimate sync signal, not a proxy of convenience.**
   Cross-correlating the band-limited (2–7 Hz) MAR curve against
   the vocal-stem envelope gives an independent per-insert offset
   estimate with no learned model in the loop.
2. **The zero is not zero.** Natural mouths lead voices; SyncProof
   independently measured the same effect in its product form
   ("absolute zero ±25 ms because lips move slightly before
   sound"). The gate therefore calibrates its zero on
   user-approved masters (§6 Phase 1) and reports calibrated error
   e′ = e − e₀. Bands (§4.7) apply to e′.
3. **Band-limit before correlating.** Raw MAR contains head-bob and
   sway energy at 1–2 Hz; filtering both MAR and envelope to
   2–7 Hz before cross-correlation keeps the estimate on the
   articulation band. (The skill's MOUTH-OPENNESS RULE already
   establishes the companion law: frame-diff in a mouth box is an
   invalid mouth signal — openness only.)

### 3.2 The anchor measurement (per word)

Per insert, on the warped master:

1. Face Mesh landmarks per frame → MAR series (F-03's formula,
   landmarks 13/14 over 61/291), lightly smoothed.
2. Per-face closed baseline = the insert's own low decile of MAR;
   openness normalised per insert (MAR thresholds are per-face —
   F-03's standing caveat).
3. Mouth anchor for each sung word = the MAR rising edge nearest
   the word: the last upward crossing of (baseline + 25% of the
   insert's MAR range) before the MAR peak that falls within
   ±0.6 s of the song word onset. Assignment is monotonic in word
   order (words and edges are matched as sequences, never
   independently) — the same discipline as the swing method, run
   on the picture instead of the take audio.
4. e_w = anchor_time − SONG_WORDS onset, per word. Words with no
   qualifying edge are *unanchored* and count against coverage.

This is deliberately the visual twin of what production already
computes from take audio. The difference is that it measures the
thing the viewer sees, on the artefact that ships — including every
error the warp itself introduced (GAP-2's warped-render principle,
already house law in F-37).

### 3.3 Landmark tooling reliability on generated faces

- In a published three-way comparison on deepfake imagery
  (MTCNN vs dlib vs MediaPipe, AIP Conf. Proc. 2024), **MediaPipe
  was the most accurate face tool at 99.3%** — detection on
  synthetic faces is not the weak point.
- The weak point is *derived parameters*: MediaPipe's blendshape
  outputs include documented dead parameters (jawOpen among the
  unreliable set in practitioner measurement reports). **Rule: the
  gate uses raw landmark geometry only (distances between points),
  never blendshape coefficients.**
- Landmark *geometry* on generated faces carries measurable error
  (anatomy-aware work reports MediaPipe symmetry error on fakes
  that physics-based correction reduces by ~19%) — one more reason
  MAR is normalised per insert and anchors are read as rising
  edges, not absolute shapes.
- **YuNet** (OpenCV Zoo, 233 KB ONNX, WIDER Face AP
  0.884/0.866/0.750 easy/medium/hard, ~12 ms/image CPU in
  practitioner tests) is the gate's detector front-end and
  face-presence auditor. It runs under **onnxruntime, which is
  already installed on this VM** — face detection needs zero new
  dependencies. Its 5 landmarks include both mouth corners (a
  tracking aid) but not lip top/bottom, so it cannot replace Face
  Mesh for MAR; it decides *where and whether* a face is, Face
  Mesh measures the mouth.

### 3.4 What landmarks cannot do (kept out of the gate's claims)

- **Articulation** (did the mouth form the right viseme): F-02's
  bilabial-closure approximation (MAR must dip to baseline inside
  /p b m/ windows, timings from F-21 forced alignment) is a
  compatible later add-on, not gate v1.
- **Naturalness** (F-36 LipDA): no code exists; its approximation
  (lip-energy vs head-energy coupling) is a flag for eye review,
  explicitly never an auto-fail, and deadpan/locked-off takes are
  its known false-positive class. Research track, not gate.
- **Held notes and wordless singing**: no onsets → no anchors.
  F-40's BAS is the only banked signal there; gate v1 reports it
  (§4.6) and gates nothing on it.

---

## 4. THE GATE — "G8 MEASURED SYNC" (proposed)

### 4.1 Slotting

G5 (audio-sync placement) judges the assembly's placement math;
G7 catches wrong lyrics. Neither measures the shipped picture.
**G8 runs on the finished master, after assembly, beside G7** —
it is the measured form of the skill's existing "GATE ON THE
MASTER" paragraph ("What ships is measured word placement, or
disclosed cover"). A take-side Tier A (§4.2) reuses the same
statistics earlier, at QC, where they are cheap.

Verdict composition follows the CineQC rule banked in F-37: a
conclusive FAIL forces FAIL; an inconclusive component never
penalises but also never lets the master claim a clean PASS.

### 4.2 Inputs

Per project, all already on disk in the house layout:

- the finished master (`masters/*_16x9.mp4`)
- `SONG_WORDS.json` (song word onsets — timing authority)
- the assembly record: `work/swing/plan.json` / segment map —
  insert boundaries, which take and which words each insert
  carries, and which slots are declared COVER (montage slots are
  listed, never scored — the skill's rule that a cover slot is
  legitimate picture, QC-flagged "not a mouth-sung slot")
- take words per insert (production's per-take ASR output — Tier A
  input and the gate's word→insert assignment cross-check)
- the vocal stem (F-16 Demucs output, cached per project) —
  SyncNet's audio input and the envelope source

**Tier A (take screen, pre-assembly):** the distribution statistics
of §4.7 computed on (take word onset − song word onset) from the
existing swing data. This already exists as production data; the
gate formalises its stats and bands so a take whose offsets cannot
land inside the caps is flagged *before* assembly spends a warp on
it. Tier A predicts; only Tier B gates.

### 4.3 Coverage and confidence (before any score)

Per insert: coverage = anchored words / sung words the insert
carries, with face-presence audited per frame (YuNet + Face Mesh
detection agreement). Face-not-found spans count *against*
coverage (F-03/F-38 rule).

- coverage ≥ 80% → insert is scored
- 60–80% → scored but capped at WARN (eye review named)
- < 60% → **INCONCLUSIVE**: not a pass, not a fail — routed to the
  eye/structural decision (swap take, or declare the slot cover).
  A master with any INCONCLUSIVE singing insert cannot report a
  clean PASS.

### 4.4 Windowed SyncNet offsets (F-37 form)

Per insert, windows = sung lines (split at the plan's cut list,
never across a cut; windows under ~1.5 s merge with the neighbour —
SyncProof's minimum-shot rule). For each window: syncnet-python
against the **vocal-stem slice** for that window (external audio
path), returning offset (frames), LSE-C, LSE-D.

Series reduction per insert: median offset (bias corroboration),
robust line fit (drift, reported in frames across the insert),
adjacent-window steps ≥ 2f (jump list — 1f steps are inside the
±25 ms ≈ 0.6f absolute-zero noise plus 1-frame quantisation, so
the jump line sits at 2f), and the LSE pair against the Phase-1
house baseline (agreement = within baseline IQR; disagreement
downgrades a PASS to WARN for eye review — §2.2's gaming caveat is
why LSE can veto a pass but never create one).

### 4.5 Gap score (F-38 component)

From SONG_WORDS + stem activity: gaps ≥ 0.5 s where the insert's
singer face is visible, excluding the 3f before the next onset
(legitimate anticipation). Score = closed-lip fraction inside gaps
(MAR at/below the per-face closed baseline). This catches the
failure class onset statistics structurally cannot see: mouthing
through pauses and instrumental spans.

### 4.6 Report-only companions (gate v1)

- **F-40 BAS** per insert (face kinematic velocity peaks vs the
  measured beat grid, Gaussian kernel σ = 0.2 s) + raw peak-offset
  MAE in frames. Reported, not gated: its kernel is coarse beside
  our ±2f grid, but it is the only signal over held notes.
- **F-36 coupling approximation** (lip-energy vs head-energy
  correlation): reported only when computed, always labelled
  experimental.

### 4.7 The statistics and the bands

Per insert, from the calibrated per-word errors e′_w (§3.2):

| Statistic | PASS | WARN (eye review) | FAIL |
|---|---|---|---|
| bias = median e′ | \|median\| ≤ 1f (42 ms) | ≤ 2f (83 ms) | > 2f |
| late share (e′ > +1f) | ≤ 10% of words | ≤ 25% | > 25% |
| early share (e′ < −3f) | ≤ 10% | ≤ 25% | > 25% |
| scatter = MAD of e′ | ≤ 1f | ≤ 1.5f | > 1.5f |
| drift across insert (F-37 fit) | ≤ 1f end-to-end | ≤ 2f | > 2f |
| jumps (window series) | none ≥ 2f | — | any ≥ 2f, frame address reported |
| gap score (F-38) | ≥ 0.80 | 0.65–0.80 | < 0.65 |
| coverage | ≥ 80% | 60–80% (caps verdict) | < 60% → INCONCLUSIVE |

Master verdict: any insert FAIL → master FAIL. Any insert WARN or
INCONCLUSIVE → master capped at "PASS WITH FLAGS", flags disclosed
in the delivery message (the house disclosure rule). All scored
inserts PASS and no inconclusive singing insert → PASS.

**Where the band edges come from** (the evidence chain, §7 has the
full table):

- The **+1f late line**: viewers detect audio leading video at
  ≈ +45 ms (ITU-R BT.1359-1 detectability, as quoted in Chung &
  Zisserman 2016) ≈ 1.1f at 24 fps. A word whose mouth lands more
  than a frame after its sound is, on the literature, a word a
  viewer can catch.
- The **−3f early line**: audio lagging video is tolerated to
  ≈ −125 ms on the same source ≈ 3.0f. The asymmetry is the single
  most replicated finding in this literature — the bands are
  asymmetric because perception is.
- The **bias lines** sit inside the broadcast *operational* limits,
  which are stricter than raw detectability: EBU R37 allows
  +40/−60 ms end-to-end; ATSC IS/191 allows +15/−45 ms at the
  encoder input. A 1f bias PASS / 2f FAIL brackets those.
- The **scatter (MAD) line**: constant offsets are tolerated far
  beyond detectability in simultaneity judgements (Conrey & Pisoni
  2006 report speech judged synchronous across a window hundreds
  of ms wide), but **jitter is detected at thresholds as low as
  40 ms even under a constant delay of up to 100 ms** (TU/e HVE
  2000 study). Warp errors are jitter, not constant offsets — so
  scatter gets its own tight band (≈1f) instead of hiding inside
  the bias tolerance.
- The **drift line**: F-37's own quantisation argument — with
  ±25 ms absolute-zero uncertainty (≈0.6f), a claimed drift must
  exceed ~1f across the insert to be a finding rather than noise.
- The **gap-score line** is borrowed calibration, labelled as
  such: HighSync's silence test puts competent real models at
  0.81–0.93 closed-lip fraction under silence; 0.80 is the floor
  of that range. Phase 1 (§6) replaces it with a house number.

### 4.8 Output

`work/qc/sync_gate.json` + a GATE_LOG.md section: per-insert rows
(every statistic, verdict, and the frame addresses of jumps and
worst words — inspectable intervals in CineQC's style, so the eye
review the gate calls for starts at the exact frame), the master
verdict, and the list of unscored cover slots. The script lives
beside the bank's other reference code:
`detection-research/sync_gate.py` (precedent: `f27_warping_error.py`).

---

## 5. Tooling shortlist — runnable on this VM

VM verified today (2026-11-22): python 3.12, numpy 1.26.4, scipy
1.11.4, faster-whisper 1.2.1, **onnxruntime 1.31.1**, ffmpeg 8.1.2,
pip 24.0; ~4 vCPU (shared), ~8 GB RAM. **Missing: torch, cv2,
mediapipe.**

| Tier | Install | Unlocks | Cost/risk |
|---|---|---|---|
| 0 — today, zero installs | — | YuNet face detection/presence audit via onnxruntime + the 233 KB Zoo ONNX; Tier A statistics on existing swing data (numpy/scipy); envelope extraction from the stem (scipy Hilbert) | none |
| 1 — one pip line, no torch | `pip install mediapipe opencv-python-headless` | F-03 MAR extractor (the gate's primary measurement), YuNet via cv2 if preferred | pure wheels, CPU-fine; Face Mesh at 720p over a 3-min master ≈ 4,500 frames — minutes-scale batch |
| 2 — torch CPU | dedicated venv: CPU torch wheel + `syncnet-python>=0.2.3` + the two Oxford weights | §4.4 windowed SyncNet offsets + LSE corroboration | torch CPU wheel is the one heavy download (~200 MB class); pin scenedetect <0.7 per the package's own warning |

Deliberately **not** shortlisted for gate v1: Synchformer (0.2 s
classes; heavy AST+Motionformer encoders; CPU inference unproven),
PVSync and IC-SyncNet (no verified runnable release), LipDA (no
code), LatentSync's retrained SyncNet (its weights ride inside a
generation repo; revisit only if Tier 2 disappoints).

---

## 6. Validation plan — prove the gate on verdicts already given

The corpus is masters whose sync the user has already judged.
All files verified on disk 2026-11-22.

**Positive controls (user-approved sync):**
- MV-8 v3 master — `MV-8_wipe-and-its-still-there/masters/mv8_wipe_and_its_still_there_v3_16x9.mp4` (accepted)
- MV-7 rebuild2 master — `MV-7_the-nobody-man/masters/mv7_im_the_nobody_man_16x9_rebuild2.mp4` (the bank's standing known-good)
- MV-5 v4 master — `MV-5_easy-now-easy-now/masters/mv5_easy_now_easy_now_v4_16x9.mp4` (shipped after the v3 rejection; confirm against the delivered flag before use)
- MV-2 v7 master — `MV-2_toll-roads-are-dumb/masters/mv2_toll_roads_are_dumb_v7_16x9.mp4` (approved; the A/B twin of the v6 negative below)
- Two approved batch masters (MV-23, MV-29) for character/style spread

**Negative controls (user-rejected for sync/timing):**
- MV-8 v2 master — `…/mv8_wipe_and_its_still_there_v2_16x9.mp4` (verdict: bad lipsync timing; the bank's standing known-bad)
- MV-5 v3 master — `…/mv5_easy_now_easy_now_v3_16x9.mp4` (rejected; the warp-judder generation)
- MV-2 v6 master — `…/mv2_toll_roads_are_dumb_v6_16x9.mp4` (superseded in the 2026-11-12 lyrics-redo saga the user judged "wrong, no alignment to the music"; v6 vs v7 is a same-song A/B pair — the cleanest separation test we own)

**Phase 0 — synthetic controls (estimator truth, before any
calibration).** From MV-8 v3 inserts, manufacture: +2f and −2f
constant shifts, and 1.02× / 0.98× picture re-warps (known drift
±0.2 s across 10 s — F-37's test design). Pass bar: recovered bias
within ±0.5f of injected on 6/6 controls; drift sign correct and
magnitude within ±0.5f across a 10 s insert. *If Phase 0 fails, the
estimator is wrong and nothing downstream means anything — stop
and fix the estimator, not the bands.*

**Phase 1 — calibration (positives).** Run the full gate on the
positive corpus. Outputs: house zero e₀ per method (MAR anchors,
envelope correlation, SyncNet windows); LSE baseline distributions;
MAR face-detection rate per character class (photoreal-ish vs
stylised — measured, never assumed, per F-03); gap-score
distribution on approved material (replaces the borrowed 0.80 line
if the house number differs). Pass bar: with e₀ applied, ≥90% of
scored positive inserts PASS under §4.7 and no positive master
FAILs.

**Phase 2 — separation (negatives).** Pass bar: every negative
master FAILs at master level; each negative has ≥1 insert-level
FAIL; MV-2 v6 scores strictly worse than v7 on median |e′| and
late share. If Phase 2 fails: the bands are wrong, not the corpus —
recalibrate once, setting FAIL lines at the positives' worst
observed values plus margin, and re-run Phase 2 once. If it still
fails, the MAR anchor method itself is indicted: fall back to a
SyncNet-windowed-offset-only gate under the same composition rules
and repeat Phase 0–2 for that estimator.

**Phase 3 — shadow mode.** Run G8 report-only on the next two MV
builds beside the ear verdict and the user's playback verdict.
Promote to blocking only if the gate's verdict agrees with the
user's on both builds. (House precedent: gates earn blocking power
by agreeing with the user's ear, not by being well-derived.)

---

## 7. Evidence table — thresholds and their sources

| Claim used | Value | Source |
|---|---|---|
| Viewer detectability of AV offset | +45 ms (audio leads) / −125 ms (audio lags) | ITU-R BT.1359-1, as quoted in Chung & Zisserman 2016, *Out of time* (robots.ox.ac.uk) |
| Broadcast operational limit, end-to-end | +40 ms / −60 ms | EBU R37 (2007), via the 2026 drift-statistics aggregate (voxbooster.com) |
| Broadcast limit at encoder input | +15 ms lead / −45 ms lag | ATSC IS/191, via same aggregate |
| Jitter detectability | thresholds as low as 40 ms, even under ≤100 ms constant delay | *Sensitivity to auditory-visual asynchrony and to jitter in auditory-visual timing*, HVE 2000 (research.tue.nl) |
| Simultaneity window, speech | judged synchronous across a window of hundreds of ms | Conrey & Pisoni, JASA 2006, via same aggregate |
| Natural mouth↔envelope coupling | r up to 0.742; modulation band 2–7 Hz; mouth leads voice 100–300 ms | Chandrasekaran et al., PLoS Comput Biol 2009 (doi:10.1371/journal.pcbi.1000436) |
| Syllabic AV band | envelope 3–4 Hz ↔ mouth motion; 1–2 Hz ↔ head/global motion | Modulation transfer functions for audiovisual speech, PLoS Comput Biol 2022 (DOAJ) |
| Natural chained-syllable asynchrony | 20 ms audio lead to 70 ms audio lag | Schwartz & Savariaux, PLoS Comput Biol 2014 (PMC4117430) |
| SyncNet offset accuracy | within 1 frame on 80.0% of held-out clips (K=12) | PVSync paper, Table 1 (arxiv.org/html/2610.09223v1) |
| SyncNet real-video reference scores | LSE-D 6.736 / LSE-C 7.838 (LRS2); Wav2Lip output scores *better* than real | Wav2Lip paper values via UVL audit (uncensoredvideolab.com) |
| SyncNet on singing content | off-the-shelf SyncNet underperforms fine-tuned AVQA vs human MOS; Sync-C comparatively flat across singing models | SFQA dataset paper (arxiv.org/html/2601.20385); Hi-Singers via F-40 |
| SyncNet score instability | variance grows on short clips; scores shift across datasets/languages | Nayak et al., *A Deep Dive Into Neural Synchrony*, ICMI 2022 (anranw.github.io) |
| Windowed-offset product validation | 56/56 shifted-audio cases, worst error 2.3 ms; absolute zero ±25 ms; ±35 ms at "good" confidence 99% | SyncProof, banked in F-37 (getsyncproof.com) |
| Silence-test reference range | competent models 0.81–0.93 closed-lip fraction under silence | HighSync, banked in F-38 (arXiv:2605.16918) |
| MediaPipe on synthetic faces | 99.3% detection accuracy, best of MTCNN/dlib/MediaPipe on deepfake imagery | AIP Conf. Proc. 3097 (2024) (pubs.aip.org) |
| YuNet cost/accuracy | 233 KB ONNX; WIDER AP 0.884/0.866/0.750; ~12 ms/img CPU | OpenCV Zoo model card (huggingface.co) + practitioner tests (discuss.huggingface.co) |

## 8. Risks and open questions

1. **Stylised-face MAR detection rate is the gate's single point of
   failure.** If Face Mesh finds our cartoon faces on <60% of
   frames, Tier B collapses to SyncNet-only on exactly the
   material we ship most. Phase 1 measures this first, per
   character class, before any band is trusted.
2. **Sung-word anchor ambiguity.** Held vowels and melisma smear
   MAR rising edges; the ±0.6 s monotonic assignment may mis-anchor
   in dense passages. The envelope-correlation cross-check (§3.1)
   exists to catch systematic anchor bias per insert.
3. **The stem is an estimate.** Demucs separation artefacts move
   envelope edges; the snapper error model (median 32–48 ms
   stem-vs-mix divergence) bounds how far the stem-based estimates
   can be trusted, and is why SyncNet-on-stem corroborates rather
   than leads.
4. **Bands are broadcast-derived, not MV-derived.** Phase 1–2 may
   legitimately move them; the plan says how, and forbids moving
   them twice.
5. IC-SyncNet's probabilistic offset profile is the better
   long-term estimator shape; its code availability joins the
   F-02-style release watch.

---

*Angle D of the lipsync fix wave, 2026-11-22. Companion angles own
two-ended timing (A), warp execution (B), and scene practice +
repaint backends (C). This file is research/design only — no skill
or bank edits; the parent aggregates.*
