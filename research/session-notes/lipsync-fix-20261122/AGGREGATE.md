# LIPSYNC FIX WAVE — AGGREGATE (2026-11-22)

Parent-facing synthesis of the four research angles in this directory:

- `01_two_ended_timing.md` — Angle A: two-ended timing matching
- `02_time_warp_execution.md` — Angle B: warp execution
- `03_scene_practice_and_backends.md` — Angle C: scene practice + repaint backends
- `04_sync_measurement_gate.md` — Angle D: computable sync gate

This file does NOT edit the Slopcannon skill. It gives the parent:
the adopted ruleset (§1), the conflicts resolved (§2), the rejected
claims (§3), the sync gate spec (§4), the repaint-lane verdict (§5),
and draft skill amendments in house voice (§6), ready to fold.

**One-paragraph verdict.** The pipeline's weak link is measurement,
not effort. Both swing anchor sets come from Whisper cross-attention
word timestamps — the least accurate timing source in the literature
(100.8 ms mean abs error) — and the warp is executed as per-phrase
setpts ramps whose slope jumps land exactly on line onsets, then
checked by ear and word-match samples nobody quantifies. The fix is
three-layered: (1) measure both ends by forced alignment of the known
lyric text, matched two-ended by landmark DTW and refined per word by
cross-correlation; (2) execute the warp as a whole-take PCHIP map
through a frame-map renderer, with RIFE synthesis confined to the
slow band and gated on a prototype; (3) gate the finished master with
a computed sync measurement (G8) whose zero and bands are calibrated
on masters the user has already judged. Caps, bad-word law, V4 law,
sheet = text authority, song = timing authority: all unchanged.

Housekeeping note: in this directory, plain `COMPLETION.json` is
Angle B's record; the other angles are `COMPLETION_01.json` (A),
`COMPLETION_03.json` (C), `COMPLETION_04_sync_measurement_gate.json`
(D). No renaming done here.

---

## 1. ADOPTED RULESET — the L-rules

Format: rule · supporting angle(s) · measured evidence.

### Timing measurement (Angle A)

**L1 — Anchors come from forced alignment of the known lyric text, on
both ends — never from Whisper word timestamps.** WhisperX primary,
torchaudio MMS-FA as cross-check; words where the two aligners
disagree by >80 ms are CONTESTED. Outputs: `SONG_WORDS_FA.json`
(song) and per-take `words_fa.json`, each word with start, end,
aligner score. · A · Whisper `word_timestamps`: mean abs error
100.8 ms, 43% of boundaries within 50 ms, production p95 drift
±380 ms, up to ~1,200 ms misattribution on sustained vowels.
WhisperX: 53.5 ms mean, 67% within 50 ms. MFA: <15 ms mean on
speech benchmarks (the ceiling, not the promise — see L9).

**L2 — Whisper is demoted to transcript duty only.** It answers
*what* was sung (G7 word-match, bad-word witness, song verification).
It is never the clock. Its segment boundaries remain ±1 s coarse
windows for chunking alignment. · A · Same numbers as L1; free-running
decoding also invents words and stretches "words" over seconds of
noise — failure classes forced alignment structurally cannot produce.

**L3 — Align per line/phrase, never whole-track.** Song side chunked
by sheet line structure; take side by the slot's lyric span. ·
A · Aligner error builds up over long stretches (aligner survey);
the competitive full-song lyrics system works by spotting anchor
words, segmenting at them, then second-pass aligning inside each
segment (Demirel et al., ICASSP 2021).

**L4 — Match the two ends directly: landmark-pinned DTW per phrase.**
Forced-align both performances, pin the path through landmarks where
the ends already agree within 40 ms, run frame-level DTW between
them on phonetic-posterior (PPG) features (the aligner's own
emissions, cosine distance), Sakoe-Chiba band sized from landmark
disagreement (default ±400 ms), `symmetric2` steps, open-end mode
for partial spans, exact DTW (never FastDTW at phrase scale). Skip
DTW for phrases where landmarks agree everywhere. · A · Sharma &
Li (Interspeech 2019), the one paper with our exact problem shape:
**47.5% reduction in word-boundary error** vs aligning each side
independently. Chroma rejected as the word feature (harmony, not
phonetics); PPG+chroma is the published optimum for singing
alignment (Park et al., ICASSP 2024) and the PPG is free from L1.

**L5 — Refine onsets per word by cross-correlation, with
self-rejection.** Slices of ±250 ms around the aligned onset in both
vocal stems; GCC-PHAT (or RMS-novelty correlation as the no-torch
fallback) via scipy; parabolic peak interpolation. Accept only if
peak prominence ≥ threshold (prototype starts at 3× median absolute
correlation in the window); otherwise keep the alignment value and
tag the word `onset:soft`. · A · Waveform/feature correlation
between matched events is sample-accurate in the sync-tool
literature; consonant-initial words (plosives, fricatives) refine
to ~5–20 ms, below every frame grid. Vowel-initial legato words
have no attack — the layer must abstain rather than manufacture
precision. SuperFlux onset verification (false positives −60% on
operatic voice, Böck & Widmer) is the named cross-check signal.

**L6 — Separate vocals on both ends, with a confidence gate and
mix verification.** Demucs `htdemucs` two-stem on the song (once
per project) and each take. Align on the stem first; if a phrase's
mean alignment confidence is low, retry on the mix and keep the
better score. Verify every accepted onset against the original
mix's RMS. RMS silent-span gate: any aligned word whose stem RMS
sits below −42 dBFS across its span is flagged `silent-span` →
bad-word candidate regardless of transcript. · A · Separation-first
is the production-pipeline consensus (MDX-Net → CTC alignment;
Demirel et al. controlled comparison) — but a Demucs stem made one
documented archival transcription *worse* (27 vs 12 errors), so the
gate and the mix-RMS verification are part of the rule, not
options. The −42 dBFS figure is the production lyrics pipeline's
published gate.

**L7 — Keyframes are confidence-weighted; unreliable words never
anchor.** Each word carries confidence = aligner score × two-aligner
agreement × refinement status. CONTESTED, low-confidence, and
silent-span words are excluded from the keyframe set and
interpolated from neighbours. Bad-word detection gains two
independent triggers beside Whisper transcript disagreement:
forced-alignment confidence and the silent-span gate. The CTC
onset bias (first character frame lands a median +33 ms late) is
**measured on house material in the prototype before any constant
advance is applied** — no blind correction. · A · CTC posteriors
are peaky: median 67% of frames inside a labelled word are blank;
onsets run ~20–35 ms late systematically (Zolkepli review). Label-
priors CTC cuts boundary error a further 12–40% (Huang et al.,
ICASSP 2024) — a Phase-2 revisit, not v1.

**L8 — Report the warp's arithmetic residual before assembly.**
Apply the finished warp map mathematically to the take's aligned
word times; report per-phrase residual RMS and p95 against the song
grid. Residual p95 > ~120 ms routes the phrase to take-swap /
structural treatment before assembly spends a render on it. Free:
no render, no re-transcription. · A (Step 6), D (Tier A) · This is
the pre-assembly half of the sync gate; see conflict C3 for why it
predicts but does not gate.

**L9 — The house prototype decides adoption; speech numbers are
ceilings, not promises.** Four cells on one delivered project with
known sync pain (~30 hand-marked word onsets × 3 takes): A =
current Whisper, B = WhisperX on mix, C = WhisperX on Demucs stems,
D = C + cross-correlation refinement. Adopt the cheapest cell
reaching **median ≤ 50 ms and p95 ≤ 120 ms** on sung takes. If no
cell reaches it, MFA + singing adaptation becomes the prototype
(stock MFA struggles on singing; singing-adapted MFA improves
significantly — Liu 2024). Planning figure until the table exists:
median 30–60 ms, p95 100–150 ms on sung takes. · A · Every accuracy
figure in L1 was measured on speech; text→audio alignment on full
polyphonic mixes sits at 0.35 s mean error for a strong dedicated
system (Stoller et al.), and GMM-HMM aligners "do not work well on
mixed singing voice" (Schulze-Forster et al.). Our problem is
easier (stem-to-text, performance-to-performance) — but the
prototype table on our own audio outranks every citation.

### Warp execution (Angle B)

**L10 — The sung warp is a whole-take PCHIP map, not per-phrase
setpts factors/ramps.** Fritsch–Carlson monotone piecewise cubic
through the eligible anchors, fit with `scipy.interpolate.
PchipInterpolator` (scipy 1.11.4 verified installed on this VM).
Per-word setpts stepping stays banned; natural cubic splines and
Catmull-Rom are disqualified. · B · PCHIP is C1 (speed continuous —
no lurch at anchors), monotone by construction (time never
reverses), overshoot-free, and local (one bad anchor poisons only
its two adjacent intervals). Cubic splines "are not monotone" on
mixed steep/flat data — exactly a swing curve. House evidence:
MV-5 v3 per-word stepping = 89 judder steps, hooks 6/30 open;
v4 phrase-smooth = 0 steps, 29/29. The remaining defect of the
phrase method is that its slope jumps sit on line/hook onsets —
the frames the master gate reads.

**L11 — Map anchors are sparse by rule.** Anchor phrase edges, hook
onsets, stressed words, and any word whose measured offset deviates
from its neighbours by >1 frame. The map carries the words in
between. Anchors are drawn only from L7-eligible (high-confidence)
words; hooks still get their own mouth-verified anchor per
occurrence (V4 law unchanged). · B, A · Adjacent-word offsets inside
a phrase are strongly correlated (drift is smooth; per-word ASR
jitter is noise), so per-word anchors mostly inject measurement
noise into the map. NLE practice agrees: sculpt the speed graph,
avoid "tiny, crowded keyframes" (After Effects guidance); Nuke's
OFlow/Kronos retime is a keyframed map smoothed by the tool, not
per-segment constants.

**L12 — Render warps with a frame-map renderer; the map is a ledger
artifact.** `swing_keyframes.py` emits `warp_map.json` per take
(anchors actually used, after eligibility + density filtering and
the mouth-lag shift). New `work/swing/render_warp.py`: fits PCHIP,
verifies monotonicity and realized per-frame speed numerically,
logs cap violations *before* rendering (a violation is a structural
finding, not a render error), renders the output PNG sequence from
the inverse map, and writes `warp_render_log.json` (per-word
realized onset error, per-frame speed min/max, synthesis jobs).
Output frame count = round(span × 24) by construction. setpts
expressions remain for non-sung covers only. · B · setpts
expressions can encode at best piecewise-linear maps (slope jumps
return at every anchor) and leave fps-conform rounding direction
uncontrolled; segment-and-concat has already cost the house one
frame-exactness failure (the MV-17 joined-duration rule).

**L13 — Snap mouth anchors to the EARLIER frame.** When an anchor's
ideal position falls between frames, the mouth event goes on the
earlier frame; same bias for real-frame onset snapping (nudge
anchors ≤½ frame so line/hook onsets land on real source frames
where caps allow). · B · AV perception is asymmetric: detectability
at +45 ms (sound ahead of picture) vs −125 ms (sound behind)
(ITU-R BT.1359-1); EBU R37 operational limits +40/−60 ms. At
24 fps, earlier-frame snapping makes the worst case −41.7 ms
(inside tolerance) instead of +41.7 ms (at the detectability edge).
Costs nothing; buys a full frame of margin on the dangerous side.

**L14 — Frame synthesis is confined to the slow band and never
carries an onset.** Practical-RIFE v4.26 arbitrary-timestep
synthesis only where local speed is 0.50–0.80; FILM is the
large-motion fallback; ffmpeg minterpolate `mci` is emergency-only;
frame blending is banned on mouths; DAIN is rejected. Never
interpolate across a scene cut. A synthesized frame never
substitutes for a real onset frame; synthesized onset frames pass
the mouth-state gate + eye check like real frames. Synthesis is
prototype-gated: until the §6 prototype passes, slow-band spans
render nearest-frame and are disclosed grey — the pipeline never
blocks on RIFE (not installed; CPU cost on this VM unmeasured). ·
B · RIFE synthesizes at arbitrary t ∈ (0,1) — exactly what a warp
renderer needs; in a held-out-frame test RIFE and FILM rebuilt real
frames while minterpolate "breaks the board" despite close PSNR
(RIFE ≈1.1 s GPU compute per second of 720p video; FILM parity
within 0.6 dB at ~5× the time). The binding caution is Adobe's
LiFi study: SOTA interpolators fail faithful *speech*
interpolation — "the lips stay static while the person is still
speaking" — a synthesized frame can be temporally right and
visemically wrong. Blending shows both mouth shapes at once
(double mouth); DAIN is superseded (RIFE 4–27× faster, better)
and research-licence-only.

**L15 — Warp caps do not move.** Comfort band 0.80–1.25: nearest
real frame, no synthesis. Slow floor 0.5× for sung content,
synthesis or not. Speedups uncapped but disclosed. Out-of-cap
intervals are structural (swap take / beat-cut montage) — no
execution trick overrides this. · B, A · The audio domain found
the same band independently: WSOLA is clean at roughly ±15–20%
and degrades beyond; two unrelated measurement programs agreeing
is what a cap should look like. Below 0.5×, synthesized frames
outnumber real ones and the viseme error rate (L14), not the warp
math, becomes the binding constraint.

**L16 — Speedups get shutter integration and uniform cadence.**
Above 1.25× local speed, each output frame integrates the source
over ≈0.5 × its source span (at speed s, average ~s/2 source
frames, box or triangle weights; ffmpeg-side `tmix`, renderer-side
weighted PNG average). Cadence uniformity is automatic when a
smooth map is evaluated once per output frame. · B · Judder *is*
uneven frame timing; the documented fix is temporally equidistant
output positions (telecine/judder patent literature). The 180°
shutter rule: blur spanning ~half the inter-frame displacement is
what makes 24 fps motion read as continuous; a sped-up frame
sampled from a single instant strobes. Integration blurs the mouth
during fast motion — what a real camera does — and does not move
the onset, which the map sets.

**L17 — Log realized speed per segment; slope-step flags trigger
anchor review, not silent acceptance.** `warp_render_log.json`
records max slope step and frames outside the comfort band per
segment. A realized Δspeed > 0.25 within one output frame flags an
anchor review. · B · PCHIP bounds node derivatives by neighbouring
secants but does not bound acceleration; the renderer verifies
numerically rather than assuming. The 0.25 figure is a prototype
tunable from NLE S-curve practice, **not a published constant and
not a gate line** (see C8).

**L18 — No audio-side warp, ever.** WSOLA / rubberband / phase
vocoder on the take's audio is not a sync treatment: the master
audio is the song, untouched (tempo gospel), and the take's audio
is never heard in the product — it is a measurement source only.
Warping it changes nothing the viewer sees or hears. · B · The
audio literature's only transferable content is the calibration
evidence folded into L15.

### Scene practice (Angle C)

**L19 — Measure every singing take's SyncNet lag curve at QC;
classify before warping.** Per take, against the take's own audio:
global AV offset + confidence and the lag-over-time curve
(`syncnet-python`; internal measurement only — research-licensed
weights, scores never appear in deliverables). Rank competing takes
by min |offset| / max confidence. Classify mechanically: constant
lag → shift; growing lag → drift (the warp's exact input); low
confidence throughout → wrong performance (reroll or cover, never
warp). · C · This is a productized loop, not a theory:
Hypernatural's `hn4a-lipsync-check` runs SyncNet + face tracking on
*every* take before picking it, measuring lag every 0.2 s and
flagging drift spans — it exists because even native
audio-conditioned output drifts (MiniMax H3 lip output measured
running 3–5% slow). Scope limit from Angle D applies — see C1.

**L20 — Bone's diagnosis taxonomy is the QC language; the bilabial
check is a named row for hero lines.** Before any reroll, check a
clear consonant near the take's beginning and another near its end:
whole performance displaced similarly → **offset**; mismatch that
grows → **timing/speed**; timing roughly right but the mouth
performs a different phrase → **wrong performance** ("revising the
performance generation is more relevant than sliding the audio").
Named QC row: verify one clear B/P/M closure near the start and
one near the end of each hero line against the song. · C · Two
independent sources converge: Bone's Director's Wiki lip-sync page
("Diagnose before rerolling") and Kult Studios' production guide
("on hard consonants, B, P and M, any delay shows immediately").
Bone's named mistakes adopted as prohibitions in L23.

**L21 — Budget sync effort to hero lines at plan time.** Mark hero
lines in the cue sheet (chorus keys). Hero sung close-ups get the
rerolls and the warp effort; non-hero sung lines are planned as
coverage from the start instead of arriving there after failed
pulls. · C · Kult Studios: "A few sung close-ups, chosen well. The
key lines of the chorus and lyric, not the whole song" — coverage
(wides, profiles, hands, backs, details) for the rest. This moves
the house's existing structural-coverage decision earlier, to the
plan, where it is cheap.

**L22 — Cut per-phrase vocal stems at plan stage.** The song's
isolated vocal, in phrases, is a standing project artifact (cached
in `work/swing/`). · C, A, D · Every downstream consumer needs it:
forced alignment (L1/L6), SyncNet's audio input (L19, §4), the
envelope source for the gate (§4), and any future repaint or
audio-conditioned lane (repaint input consensus across creator and
research sources: isolated vocal stem, phrase by phrase, never the
full mix — MusicAvatar's vocal/BGM decoupling is the research form
of the same rule). Costs nothing now; is the precondition for
everything later.

**L23 — Two prohibitions, stated explicitly.** (1) Never shift or
slide audio to disguise a wrong-phrase take. (2) Never judge held
sung vowels by speech standards — singing adds held vowels, breaths
and exaggerated articulation; a sustained note is evaluated as a
performance, not as a spoken line. · C · (1) is Bone's named
mistake, verbatim in substance; the house already forbids warping
the song — this extends the refusal to *sliding* it. (2) Bone's
Wiki + VocaLiST (Interspeech 2022), which documents exactly the
speech→singing transfer gap.

**L24 — Prompt-only sync has no successful practitioner; measurement
is the method on this backend.** Every winning pipeline gives the
model the actual audio (Slopcannon's server-cut scene audio; Kling
Lip Sync tool, Hedra, MiniMax H3, Seedance accepting an external
track) or measures sync after generation and selects/warps against
the measurement. Our generator accepts no audio file, no word
timings, no lip-sync parameter — so the house method (timed plan +
measure + select + warp) is not a compromise, it is the only branch
of the taxonomy available, and L1–L23 are its completion. · C ·
Slopcannon's architecture (server scene audio + timed plan +
first-scene gate + never-buy-twice) confirmed from both Bone's Wiki
and the vincitamore plugin; the dedicated-tool market (Freebeat et
al.) converges on the same shape: analyze track → word timings →
shot plan → audio-conditioned or measured sync.

### The sync gate (Angle D)

**L25 — Gate the finished master with G8 MEASURED SYNC; MAR anchors
are the primary signal.** Per singing insert on the warped master:
per-word mouth-anchor error e = t_mouth − t_song, where the mouth
anchor is the MAR (mouth-aspect-ratio) rising edge nearest the
word, matched monotonically in word order. Tier A (take screen,
pre-assembly) formalizes the same statistics on existing swing
offsets; Tier B (the master) is the gate. Full spec in §4. ·
D · MAR is a legitimate sync signal, not a proxy of convenience:
mouth-opening area correlates with the acoustic envelope at r up
to 0.742, both modulated in the 2–7 Hz band (Chandrasekaran et
al., PLoS Comput Biol 2009). The gate measures the thing the
viewer sees, on the artefact that ships — including every error
the warp itself introduced.

**L26 — Coverage law and verdict composition.** Unscored ≠ passed.
Coverage = anchored words / sung words per insert, face-presence
audited per frame; face-not-found spans count against coverage.
≥80% → scored; 60–80% → scored, capped at WARN; <60% →
INCONCLUSIVE (routed to eye/structural decision; a master with any
INCONCLUSIVE singing insert cannot report a clean PASS). Declared
cover slots are listed, never scored. Composition (CineQC rule):
any insert FAIL → master FAIL; any insert WARN or INCONCLUSIVE →
master capped at PASS WITH FLAGS, flags disclosed at delivery. ·
D · The no-face-no-score failure mode is our worst historical one
(MV-3 S13's painted smile would have "passed" a gate that treats
no output as pass). LatentSync's pipeline independently adopts a
confidence floor (drops training clips with sync confidence < 3).

**L27 — The bands are asymmetric because perception is.** Per
insert, on calibrated error e′ (§4): bias |median| PASS ≤1f /
WARN ≤2f / FAIL >2f; late share (e′ > +1f) PASS ≤10% / WARN ≤25% /
FAIL >25%; early share (e′ < −3f) PASS ≤10% / WARN ≤25% / FAIL
>25%; scatter (MAD) PASS ≤1f / WARN ≤1.5f / FAIL >1.5f; drift
PASS ≤1f end-to-end / WARN ≤2f / FAIL >2f; any window-offset jump
≥2f = FAIL with frame address; gap score PASS ≥0.80 / WARN
0.65–0.80 / FAIL <0.65. · D · Late line: audio-lead detectability
≈+45 ms ≈ 1.1f at 24 fps (ITU-R BT.1359-1). Early line: audio-lag
tolerance ≈−125 ms ≈ 3.0f, same source. Bias lines bracket the
broadcast operational limits (EBU R37 +40/−60 ms; ATSC IS/191
+15/−45 ms at encoder input). Scatter gets its own tight band
because jitter is detected at thresholds as low as 40 ms even
under a constant delay of up to 100 ms (TU/e HVE 2000), while
constant offsets are tolerated across a simultaneity window of
hundreds of ms (Conrey & Pisoni 2006). Drift line: with ±25 ms
(≈0.6f) absolute-zero uncertainty, a claimed drift must exceed
~1f across the insert to be a finding rather than noise.

**L28 — Calibrate the gate's zero on user-approved masters; LSE is
baseline-relative and veto-only.** Natural mouths lead voice by
100–300 ms (preparatory gestures), so the gate reports calibrated
error e′ = e − e₀ with e₀ measured per method on the positive
corpus — zero is not zero. Windowed SyncNet offsets corroborate
(median, drift fit, jumps); LSE-C/LSE-D are read only against the
house baseline distribution from approved masters: disagreement
downgrades PASS to WARN for eye review; LSE never creates a pass.
· D · SyncNet recovers the true offset within one frame on only
80.0% of held-out in-the-wild clips (PVSync benchmark, 3,698
clips) — a per-clip read is evidence, not proof. LSE is gameable
by construction: Wav2Lip, trained against a SyncNet expert,
scores *better than real footage* on LSE-D (6.39 vs real LRS2
6.74). SyncNet is additionally documented weak on singing (SFQA
benchmark vs human MOS; Hi-Singers Sync-C flatness).

**L29 — The gap score is a gate component.** From SONG_WORDS + stem
activity: gaps ≥0.5 s where the insert's singer face is visible,
excluding the 3f before the next onset (legitimate anticipation);
score = closed-lip fraction inside gaps, MAR against the insert's
own closed baseline. · D · This catches the failure class onset
statistics structurally cannot see: mouthing through pauses and
instrumental spans. The 0.80 PASS line is borrowed calibration
(HighSync's silence test puts competent real models at 0.81–0.93
closed-lip fraction under silence) and is labelled as such until
Phase-1 calibration replaces it with a house number.

**L30 — The gate earns blocking power by validation, in phases,
and its bands move at most once.** Phase 0: synthetic controls
(±2f shifts, 1.02×/0.98× re-warps of approved inserts; recovered
bias within ±0.5f on 6/6, drift sign correct) — if Phase 0 fails,
fix the estimator, not the bands. Phase 1: calibration on the
positive corpus. Phase 2: separation on the negative corpus; if
it fails, recalibrate once (FAIL lines at the positives' worst
observed values plus margin) and re-run once; if it still fails,
the MAR method is indicted and the gate falls back to
SyncNet-windowed-offsets only, re-validated from Phase 0.
Phase 3: shadow mode (report-only) on the next two builds; G8
blocks only after agreeing with the user's playback verdict on
both. · D · House precedent: gates earn blocking power by agreeing
with the user's ear, not by being well-derived.

**L31 — Exclusions and measurement hygiene.** F-27 flow warping
error is excluded from all sync verdicts (TESTED 2026-11-14: does
not separate, inverted, on the MV-8 v2/v3 pair; it remains a
warp-damage audit only). F-19 Synchformer (0.2 s offset classes —
5× coarser than one frame) and F-36 LipDA (no public code) are
report-only/research, never gate components in v1; F-40 BAS is a
report-only companion (the only signal over held notes). MAR uses
raw Face Mesh landmark geometry only — never MediaPipe blendshape
coefficients (jawOpen is in the documented dead-parameter set).
Face detection/presence audit runs on YuNet via onnxruntime,
which is already installed on this VM (zero-install tier). · D ·
MediaPipe detection itself is the strongest of the compared tools
on synthetic faces (99.3%, AIP Conf. Proc. 2024); the weak point is
derived parameters, hence geometry-only.

---

## 2. CONFLICTS — resolved

**C1 — SyncNet's role: Angle C installs it at take QC; Angle D
demotes it to corroboration.** C proposes SyncNet lag curves as the
take-classification instrument; D documents that SyncNet has
1-frame resolution, recovers the true offset within one frame on
only 80.0% of clips, is weak on singing, and is gameable — and
makes MAR the master gate's primary signal. **Resolution: both
stand, tiered.** At Tier A / take QC (C's ground), SyncNet lag
curves rank takes and classify offset/drift/wrong-performance —
advisory measurements where a wrong call costs a reroll decision,
not a shipped verdict. At Tier B / the master gate (D's ground),
MAR anchors are primary, SyncNet windowed offsets corroborate, and
LSE can veto a PASS down to WARN but never create one. Neither
angle's evidence contradicts the other once tiered: C never
proposed SyncNet as a master pass/fail line; D never proposed
removing it from QC.

**C2 — Anchor density: Angle A measures every word; Angle B
refuses to anchor every word.** A's pipeline produces per-word
onsets with confidences and builds keyframes from them; B's
density rule anchors only phrase edges, hook onsets, stressed
words and >1-frame deviants, because adjacent-word offsets are
correlated and per-word anchors inject ASR jitter into the map.
**Resolution: measurement is dense, the map is sparse.** Every word
gets a measured time + confidence (A) — used for keyframe
eligibility (L7), the residual report (L8) and the gate statistics
(L25). The warp map anchors only the B subset, drawn from
A-eligible words (L11). Per-word *stepping* stays banned (V4 law);
both angles agree on that independently.

**C3 — Angle A's arithmetic residual vs Angle D's measured gate.**
A's Step 6 calls the arithmetic post-warp residual "the number
Angle D's sync gate needs." D's gate instead measures the shipped
picture (MAR on the master), because warp math cannot see mouth
lag, render errors, or anything the map didn't model.
**Resolution: both, in sequence.** The arithmetic residual is
adopted as Tier A reporting (L8) — free, pre-assembly, catches
warps built on sand before a render is spent. Tier B (G8) measures
the master and is the only tier that gates. A's number predicts;
D's number verdicts.

**C4 — Angle A's anchors are audio-side; house V4 law anchors on
visible mouth events.** V4 (earned on MV-5) holds that anchors are
visible mouth events because take audio can lead the visible mouth
by ~0.5–1 s inside a take. A's forced alignment is an audio-side
measurement and does not by itself fix that offset. **Resolution:
A replaces the audio-word *source*; the mouth-lag correction stays
as a separate measured step on top.** The per-scene mouth offset is
still measured (now against L1–L5 anchors instead of Whisper
guesses — A's §7 states exactly this) and the keyframes/map are
shifted by it before rendering; `warp_map.json` records the shift
(L12). Better anchors make the lag *measurable*; they do not make
it zero, and no draft amendment below removes the mouth-state gate
at onsets.

**C5 — Separation: Angle A says separate first; Angle A's own
evidence, Angle D, and the skill's snapper model all distrust
stems.** A prescribes Demucs stems as the alignment input, and also
reports a Demucs stem worsening a transcription 27 vs 12 errors;
D notes Demucs artefacts move envelope edges and the house snapper
model already measures stem-vs-mix divergence at a median 32–48 ms.
**Resolution: separation is adopted with its own safeguards as part
of the rule (L6)** — confidence-gated mix fallback per phrase, and
every accepted onset verified against the original mix's RMS so a
separation artefact (bleed transient, musical noise) cannot invent
an onset the mix doesn't have. The stem is an input, never an
authority.

**C6 — Angle B's RIFE synthesis vs house "warp, never freeze" and
the M6 dup-run gate.** Synthesized frames are generated motion, not
repeated frames, so they do not violate the freeze ban — but they
introduce a failure the ban never contemplated: a frame that moves
and is visemically wrong (LiFi). **Resolution: synthesis is
admitted only inside L14's fence** — slow band only, never across
cuts, never substituting for a real onset frame, synthesized
onsets pass the mouth-state gate + eye check, and the M6 dup-run
gate runs on synthesized spans too (B's own QC additions). It is
prototype-gated (L14) precisely because the house has no measured
evidence on it yet.

**C7 — Angle C's repaint proposal vs the skill's standing gate:
"NOT built, NO spend without user go-ahead."** No substantive
conflict. C's verdict is *worth proposing*, not *adopt*; the
skill's protocol already exists and already requires the user's
go-ahead. **Resolution: the lane verdict is LATER (§5)** — the
parent puts the bounded two-horse test to the user; until then
zero spend, and the draft amendment (§6.8) only updates the
protocol's backend list and preconditions.

**C8 — Two numbers arrive dressed as constants but are tunables:
B's Δspeed 0.25 slope-step flag and A's CTC +33 ms onset bias.**
B flags its own 0.25 as "a prototype tunable, not a published
constant"; A prescribes measuring the CTC bias on house material
before applying any correction. **Resolution: both are adopted as
measure-first tunables (L7, L17)** — they may flag and log, they
may not gate, until the house prototypes (L9, §4 validation) return
measured values.

---

## 3. REJECTED CLAIMS — do not cite, do not build on

1. **"~99% lip-sync" (the Bone snail-post figure).** UNVERIFIED
   across all four angles and every prior pass; Bone's own Wiki
   text makes no accuracy percentage claim. Never cite as fact.
2. **Speech-benchmark accuracy as a promise for singing.** MFA
   <15 ms, WhisperX 53.5 ms etc. are speech numbers. Singing is a
   documented harder regime (0.35 s mean for a strong dedicated
   system on polyphonic mixes; GMM-HMM poor on mixed singing).
   The house prototype table (L9) is the only authority for our
   material.
3. **aeneas for lyrics timing.** Its own README: "not suitable for
   song captioning"; the TTS→DTW design it embodies measured
   ~0.5 s mean error for lyrics.
4. **Gentle as an aligner candidate.** Minimal maintenance, no
   singing evidence.
5. **Chroma as the word-timing DTW feature.** Captures harmony, not
   phonetics; two takes over different generated backing may not
   share harmony frame-by-frame.
6. **FastDTW at phrase scale.** Unnecessary: ≤1,000 frames per side
   makes exact DTW a ≤10⁶-cell matrix — trivial.
7. **Natural cubic spline and Catmull-Rom warp maps.** Both can go
   non-monotone on swing-shaped data; a time map that locally
   reverses is physically unrenderable.
8. **Frame blending on mouths.** Cross-fade ghosting shows both
   mouth shapes at once — a double mouth at every viseme
   transition.
9. **DAIN.** Superseded by RIFE on its own benchmarks (4–27×
   slower, worse) and research-only licence.
10. **minterpolate `mci` as a quality path.** Respectable PSNR
    while the picture visibly shreds into blocks; emergency-only.
11. **Audio-side time-stretch (WSOLA / rubberband / phase vocoder)
    as a sync treatment.** The take's audio is never heard; there
    is nothing to move (L18).
12. **Wav2Lip, VideoReTalking, Sonic in any shipped path.**
    License-disqualified (non-commercial / CC BY-NC-SA /
    non-commercial weights). SadTalker is additionally the wrong
    tool class (image animator, not a repaint).
13. **LSE-C / LSE-D as absolute pass lines.** SyncNet-judged and
    gameable by SyncNet-trained models (Wav2Lip beats real footage
    on LSE-D); cross-paper values are not comparable (Wav2Lip's
    HDTF Sync-C is 8.2 in one eval, 9.054 in another); human
    ratings disagree with the metric ranking. Baseline-relative,
    veto-only (L28).
14. **F-27 flow warping error as a sync verdict.** TESTED on house
    material: does not separate, inverted, on the MV-8 v2/v3 pair.
15. **MediaPipe blendshape coefficients for mouth measurement.**
    jawOpen is in the documented dead-parameter set; raw landmark
    geometry only (L31).
16. **InfiniteTalk "1.8 mm lip error."** Third-party
    vendor-adjacent blog figure; unverified, not relied on.
17. **Seedance 2.5 audio-reference details.** Secondary guide
    source only, not verified against ByteDance primary docs.
18. **Runway standalone Lip Sync tool availability.** Conflicting
    secondary sources; standing UNCONFIRMED (carried over from the
    skill's existing correction record).
19. **OmniSync's code license.** Not verified against its repo in
    this wave; must be checked before any test use (§5).
20. **Hedra Character-3's 10-minute ceiling.** Hedra's current
    model page says up to 10 min; older third-party reviews say
    60–90 s. Vendor page governs the claim, but no lane is adopted
    on it, so the discrepancy is parked, not resolved.
21. **Shifting/sliding audio to rescue a wrong-phrase take.**
    Bone names it a mistake; house law forbids it (L23).
22. **DTW alone (weak feature, no landmarks) as a timing method.**
    Measured ~0.5 s mean error in that form (Lee & Scott). DTW
    earns its place only after forced alignment, inside landmark
    neighbourhoods, on phonetic features (L4).

---

## 4. SYNC GATE SPEC — G8 MEASURED SYNC (from Angle D)

**Name and slotting.** G8 MEASURED SYNC. Runs on the finished
master, after assembly, beside G7 — it is the measured form of the
skill's existing GATE ON THE MASTER paragraph. G5 judges the
assembly's placement math; G7 catches wrong lyrics; neither
measures the shipped picture. G8 does. A take-side Tier A reuses
the same statistics at QC, where they are cheap.

**Sign convention.** e = t_mouth − t_song (ms or frames at 24 fps;
1f = 41.7 ms). Positive = mouth after the heard word (audio leads)
— the direction viewers detect first and tolerate least.

### 4.1 Inputs (all already on disk in the house layout)

- The finished master (`masters/*_16x9.mp4`).
- `SONG_WORDS.json` — song word onsets (timing authority; after the
  L1 fold, produced by forced alignment as `SONG_WORDS_FA.json`).
- The assembly record (`work/swing/plan.json` / segment map):
  insert boundaries, which take and which words each insert
  carries, which slots are declared COVER.
- Per-take word data (production's per-take alignment output —
  Tier A input and the word→insert assignment cross-check).
- The vocal stem (Demucs, cached per project per L22): SyncNet's
  audio input and the envelope source.

### 4.2 Tiers

- **Tier A (take screen, pre-assembly):** the §4.5 statistics
  computed on (take word onset − song word onset) from the swing
  data, plus the L8 arithmetic residual after the warp map is
  built. Flags takes whose offsets cannot land inside the caps
  *before* assembly spends a warp on them. Tier A predicts; only
  Tier B gates.
- **Tier B (master gate):** everything below, measured on the
  warped master itself.

### 4.3 Coverage and confidence (computed before any score)

Per insert: coverage = anchored words / sung words the insert
carries; face presence audited per frame (YuNet detection + Face
Mesh agreement); face-not-found spans count *against* coverage.

- coverage ≥ 80% → insert is scored.
- 60–80% → scored, verdict capped at WARN (eye review named).
- < 60% → INCONCLUSIVE: not a pass, not a fail — routed to the
  eye/structural decision (swap take, or declare the slot cover).
  A master with any INCONCLUSIVE singing insert cannot report a
  clean PASS.
- Declared COVER slots are listed in the output, never scored.

### 4.4 Computation

1. **MAR anchor series (primary).** Face Mesh landmarks per frame →
   MAR series (landmarks 13/14 over 61/291), lightly smoothed.
   Closed baseline = the insert's own low decile of MAR; openness
   normalised per insert (MAR thresholds are per-face). Each sung
   word's mouth anchor = the last upward crossing of (baseline +
   25% of the insert's MAR range) before the MAR peak falling
   within ±0.6 s of the song word onset. Assignment is monotonic in
   word order (words and edges matched as sequences, never
   independently). Words with no qualifying edge are *unanchored*
   and count against coverage. Raw landmark geometry only — never
   blendshape coefficients (L31).
2. **Envelope cross-check.** Band-limit both the MAR curve and the
   vocal-stem envelope to 2–7 Hz and cross-correlate per insert:
   an independent offset estimate with no learned model in the
   loop, used to catch systematic anchor bias per insert.
3. **Windowed SyncNet offsets (corroboration, F-37 form).**
   Windows = sung lines (split at the plan's cut list, never
   across a cut; windows under ~1.5 s merge with the neighbour).
   Per window: `syncnet-python` against the **vocal-stem slice**
   (external audio path), returning offset (frames), LSE-C, LSE-D.
   Series reduction per insert: median offset, robust line fit
   (drift, frames across the insert), adjacent-window steps ≥2f
   (jump list — 1f steps sit inside the ±25 ms ≈ 0.6f absolute-zero
   noise plus 1-frame quantisation). LSE pair read against the
   Phase-1 house baseline: agreement = within baseline IQR;
   disagreement downgrades PASS to WARN (LSE can veto a pass,
   never create one).
4. **Gap score (F-38 component).** Per L29: closed-lip fraction
   inside song-silent gaps ≥0.5 s with the singer's face visible,
   excluding the 3f before the next onset.
5. **Report-only companions (never gated in v1).** F-40 BAS per
   insert (face velocity peaks vs measured beat grid, Gaussian
   kernel σ = 0.2 s) + raw peak-offset MAE in frames — the only
   signal over held notes. F-36 coupling approximation (lip-energy
   vs head-energy correlation), labelled experimental when
   reported.

### 4.5 Statistics and bands (per insert, on calibrated e′ = e − e₀)

| Statistic | PASS | WARN (eye review) | FAIL |
|---|---|---|---|
| bias = median e′ | \|median\| ≤ 1f (42 ms) | ≤ 2f (83 ms) | > 2f |
| late share (e′ > +1f) | ≤ 10% of words | ≤ 25% | > 25% |
| early share (e′ < −3f) | ≤ 10% | ≤ 25% | > 25% |
| scatter = MAD of e′ | ≤ 1f | ≤ 1.5f | > 1.5f |
| drift across insert | ≤ 1f end-to-end | ≤ 2f | > 2f |
| jumps (window series) | none ≥ 2f | — | any ≥ 2f, frame address reported |
| gap score | ≥ 0.80 | 0.65–0.80 | < 0.65 |
| coverage | ≥ 80% | 60–80% (caps verdict) | < 60% → INCONCLUSIVE |

Band provenance: +1f late line from ITU-R BT.1359-1 detectability
(+45 ms audio-lead ≈ 1.1f); −3f early line from the same source's
−125 ms audio-lag tolerance (≈3.0f); bias lines bracket EBU R37
(+40/−60 ms) and ATSC IS/191 (+15/−45 ms); scatter band from jitter
detectability ~40 ms under tolerated constant delay (TU/e HVE
2000) vs the wide simultaneity window for constant offsets (Conrey
& Pisoni 2006); drift line from the ±25 ms absolute-zero
uncertainty (≈0.6f); gap-score 0.80 is borrowed (HighSync silence
test, competent models 0.81–0.93) until Phase 1 replaces it.

### 4.6 Verdict composition and behaviour

- Any insert FAIL → master FAIL.
- Any insert WARN or INCONCLUSIVE → master capped at **PASS WITH
  FLAGS**; flags are disclosed in the delivery message (house
  disclosure rule).
- All scored inserts PASS and no INCONCLUSIVE singing insert →
  PASS.
- An inconclusive component never penalises beyond the cap and
  never lets the master claim a clean PASS (CineQC composition).

### 4.7 Output

`work/qc/sync_gate.json` + a GATE_LOG.md section: per-insert rows
(every statistic, verdict, frame addresses of jumps and worst
words — inspectable intervals, so the eye review the gate calls
for starts at the exact frame), the master verdict, and the list
of unscored cover slots. Script home:
`detection-research/sync_gate.py` (precedent:
`f27_warping_error.py`).

### 4.8 Tooling tiers (VM verified 2026-11-22)

- **Tier 0 — zero installs:** YuNet face detection/presence audit
  via onnxruntime (already installed) + the 233 KB OpenCV Zoo
  ONNX; Tier A statistics on existing swing data (numpy/scipy);
  envelope extraction from the stem (scipy Hilbert).
- **Tier 1 — one pip line, no torch:** `pip install mediapipe
  opencv-python-headless` → the MAR extractor (the gate's primary
  measurement). CPU-fine; a 3-min master at 720p ≈ 4,500 frames,
  minutes-scale batch.
- **Tier 2 — torch CPU venv:** CPU torch wheel + `syncnet-python
  >=0.2.3` (pin scenedetect <0.7 per the package's own warning) +
  the two Oxford weights → §4.4.3 windowed SyncNet offsets + LSE
  corroboration.

Deliberately not in gate v1: Synchformer (0.2 s classes, heavy,
CPU inference unproven), PVSync and IC-SyncNet (no verified
runnable release), LipDA (no code), LatentSync's retrained SyncNet
(weights ride inside a generation repo; revisit only if Tier 2
disappoints).

### 4.9 Validation against verdicts already given

Corpus verified on disk 2026-11-22. **Note on the brief's named
negative:** the parent brief named MV-2 v1; Angle D's disk-verified
corpus instead uses **MV-2 v6** — the master from the 2026-11-12
lyrics-redo saga the user judged "wrong, no alignment to the
music" — against its approved twin **MV-2 v7**, the same-song A/B
pair, which is the cleanest separation test the house owns. MV-2
v1 (rejected 2026-11-01, sync not timed up) can be added as an
extra negative without changing the plan.

**Positive controls (user-approved sync):**
- MV-8 v3 — `MV-8_wipe-and-its-still-there/masters/mv8_wipe_and_its_still_there_v3_16x9.mp4` (accepted)
- MV-7 rebuild2 — `MV-7_the-nobody-man/masters/mv7_im_the_nobody_man_16x9_rebuild2.mp4` (standing known-good)
- MV-5 v4 — `MV-5_easy-now-easy-now/masters/mv5_easy_now_easy_now_v4_16x9.mp4` (shipped after the v3 rejection; confirm against the delivered flag before use)
- MV-2 v7 — `MV-2_toll-roads-are-dumb/masters/mv2_toll_roads_are_dumb_v7_16x9.mp4` (approved; A/B twin of the v6 negative)
- MV-23 and MV-29 approved batch masters (character/style spread)

**Negative controls (user-rejected for sync/timing):**
- MV-8 v2 — `MV-8_wipe-and-its-still-there/masters/mv8_wipe_and_its_still_there_v2_16x9.mp4` (bad lipsync timing; standing known-bad)
- MV-5 v3 — `MV-5_easy-now-easy-now/masters/mv5_easy_now_easy_now_v3_16x9.mp4` (the warp-judder generation)
- MV-2 v6 — `MV-2_toll-roads-are-dumb/masters/mv2_toll_roads_are_dumb_v6_16x9.mp4` (2026-11-12 redo rejection)

**Phase 0 — synthetic controls (estimator truth first).** From
MV-8 v3 inserts, manufacture +2f and −2f constant shifts and
1.02×/0.98× picture re-warps (known drift ±0.2 s across 10 s).
Pass bar: recovered bias within ±0.5f of injected on 6/6 controls;
drift sign correct, magnitude within ±0.5f across a 10 s insert.
If Phase 0 fails, the estimator is wrong — stop and fix the
estimator, not the bands.

**Phase 1 — calibration (positives).** Run the full gate on the
positive corpus. Outputs: house zero e₀ per method (MAR anchors,
envelope correlation, SyncNet windows); LSE baseline
distributions; MAR face-detection rate per character class
(photoreal-ish vs stylised — measured, never assumed); gap-score
distribution on approved material (replaces the borrowed 0.80
line if the house number differs). Pass bar: with e₀ applied,
≥90% of scored positive inserts PASS under §4.5 and no positive
master FAILs.

**Phase 2 — separation (negatives).** Pass bar: every negative
master FAILs at master level; each negative has ≥1 insert-level
FAIL; MV-2 v6 scores strictly worse than v7 on median |e′| and
late share. If Phase 2 fails: recalibrate **once** (FAIL lines at
the positives' worst observed values plus margin) and re-run once.
If it still fails, the MAR anchor method is indicted: fall back to
a SyncNet-windowed-offset-only gate under the same composition
rules and repeat Phase 0–2 for that estimator.

**Phase 3 — shadow mode.** G8 runs report-only on the next two MV
builds, beside the ear verdict and the user's playback verdict.
Promote to blocking only if the gate's verdict agrees with the
user's on both builds.

**Named risks.** (1) Stylised-face MAR detection rate is the
gate's single point of failure — if Face Mesh finds our cartoon
faces on <60% of frames, Tier B collapses to SyncNet-only on
exactly the material we ship most; Phase 1 measures this first,
per character class. (2) Held vowels and melisma smear MAR rising
edges; the ±0.6 s monotonic assignment may mis-anchor in dense
passages — the envelope cross-check exists to catch systematic
anchor bias per insert. (3) The stem is an estimate (median 32–48
ms stem-vs-mix divergence in the house snapper model), which is
why SyncNet-on-stem corroborates rather than leads.

---

## 5. REPAINT-LANE VERDICT (from Angle C)

**Verdict: LATER — worth proposing to the user as a bounded test;
not adopt-now, not never.**

**Why not now.** The skill's standing rule gates any repaint spend
behind the user's go-ahead, and two preconditions are unmet:
OmniSync's code license is unverified, and this VM (CPU-only,
~8 GB RAM) cannot run either diffusion backend locally — LatentSync
1.6 wants 18 GB VRAM. A test therefore implies cloud-GPU spend or
new compute, which is the user's call, not a fold-in.

**Why not never.** Repaint is the only treatment for the one class
the warp pipeline provably cannot treat: structural slots whose
performance is wrong in ways time cannot fix (GAP-B at 0.438×, S12
at 0.258×, S11, S02 — all currently shipped as covers because no
warp lands them). Warping retimes a performance; it cannot create
articulation that was never generated. If the test passes,
structural sung slots gain a third treatment — warp the greys,
repaint the structural, cover only what fails both. That is the
largest single quality lever this wave found.

**The test (when triggered).** Exactly the skill's existing
protocol, amended to two horses: one short, front-facing,
face-visible **flat-cartoon** take repainted to its isolated vocal
slice (phrase by phrase, never the full mix), word-checked by
ear/Whisper plus the frame gate, on a sung line. Backends:
**LatentSync 1.6 vs OmniSync**. Plausibility order: GAP-B first,
then S12, then S11 (S02 stays covered regardless unless a test
proves sub-second viseme discrimination). Fallback if neither
diffusion backend runs on available compute: MuseTalk 1.5 (MIT,
real-time, 256×256) **only** with vocal-activity gating.

**The number that decides it.** Published sync scores are earned on
photoreal speech and are SyncNet-judged (§3.13). For our cast the
deciding figure is generation success on stylized characters
(OmniSync paper, AIGC-LipSync benchmark, 615 videos): **LatentSync
35.56% vs OmniSync 87.78%** (overall success 74.96% vs 97.40%).
LatentSync remains the sync-accuracy leader where it succeeds
(Sync-C 8.9 on HDTF, Apache-2.0, 512×512 face at v1.6, silence
test 0.81 vs MuseTalk's 0.68) — the test exists to learn which
property survives our faces.

**Cost.** Zero until the user approves. On approval: one license
check (OmniSync repo — free, parent task), one cloud-GPU session
or equivalent compute for two backend runs on one take, plus the
QC passes the protocol already specifies. No per-generation
hosted billing in the test design: Kling's hosted Lip Sync tool is
a legitimate *production* route later but is explicitly not the
test vehicle (a black box cannot answer "does repaint beat warp on
our faces" as cleanly as a local, inspectable backend).

**Trigger condition.** User go-ahead on the bounded test as
specified. Absent that, the lane stays exactly where the skill has
it: protocol written, no spend, structural slots ship as covers.

**Explicitly not proposed, at any trigger:** Wav2Lip or
VideoReTalking in any shipped path (license); Sonic (license +
wrong tool class); SadTalker (wrong tool class); InfiniteTalk as
the first test (Apache-clean, but re-renders the whole performance
— a bigger change to a take than the test question asks, at 14B
compute).

---

## 6. DRAFT SKILL AMENDMENTS (for the parent to fold)

House voice throughout: terse, imperative, caps for rule names.
Each amendment names its target section heading in
`~/workspace/custom-skills/slopcannon/SKILL.md` and whether it
REPLACES or INSERTS. The CONFORMANCE + ADHERENCE (2026-11-22)
section (R1–R34) is not touched by any amendment below.

### 6.1 Under `### 1. Timeline (measure, never guess)` — INSERT after the existing paragraph

```
WORD GRID (2026-11-22, lipsync fix wave): SONG_WORDS.json stays
the timing authority, but its word times are produced by FORCED
ALIGNMENT of the sheet text against the separated vocal stem
(see WORD-SYNC, MEASURE BOTH SIDES), written as
SONG_WORDS_FA.json with a per-word aligner score. Whisper
transcription of the track is a verification read (performed vs
sheet differences, chant garble), never the source of word
times. Per-phrase vocal stems are cut at this stage and cached
in work/swing/ — the input every later measurement consumes
(alignment, SyncNet windows, envelope checks, any future
repaint test).
```

### 6.2 Under `## WORD-SYNC (2026-11-04, user standard) — the whole game` — REPLACE the "MEASURE BOTH SIDES" bullet

Replace the existing bullet beginning "MEASURE BOTH SIDES: the
song's word times come from LYRIC_TIMELINE.md / SONG_WORDS.json…"
with:

```
- MEASURE BOTH SIDES (anchors re-based 2026-11-22, lipsync fix
wave): the song's word times and each take's word times come
from FORCED ALIGNMENT of the known lyric text — never from
Whisper cross-attention word timestamps. Whisper word times
measure at 100.8 ms mean abs error (43% of boundaries within
50 ms; production p95 drift ±380 ms; up to ~1.2 s
misattribution on sustained vowels) — the least accurate
timing source in the literature, and the swing offset was the
difference of two such guesses, so the errors added. Pipeline:
(1) SEPARATE vocals both ends (Demucs htdemucs two-stem; song
once per project, each take on arrival). Keep the mix: if a
phrase's alignment confidence is low, retry that phrase on the
mix and keep the better score, and verify every accepted onset
against the original mix's RMS — separation artefacts invent
onsets the mix does not have. (2) FORCED-ALIGN per line/phrase,
never whole-track (alignment error builds over long stretches):
WhisperX primary, torchaudio MMS-FA as cross-check. Words
where the two aligners disagree by >80 ms are CONTESTED.
Outputs: SONG_WORDS_FA.json (song side) and per-take
words_fa.json — every word carries start, end, aligner score.
(3) LANDMARK DTW between the two performances per phrase:
pin the path through words where the two ends already agree
within 40 ms, DTW on phonetic-posterior features (the
aligner's own emissions), Sakoe-Chiba band set from landmark
disagreement (default ±400 ms), open-end mode for partial
spans. Measured: −47.5% word-boundary error vs aligning each
side independently (Sharma & Li 2019). Skip DTW where
landmarks agree everywhere — agreement is already the
measurement. (4) PER-WORD ONSET REFINEMENT by
cross-correlation in ±250 ms windows (GCC-PHAT, or RMS-novelty
correlation): accept only on peak prominence, else tag the
word onset:soft and keep its alignment value — vowel-initial
legato words have no attack and the refinement must abstain
rather than manufacture precision. (5) RMS SILENT-SPAN GATE:
a word whose stem RMS sits below −42 dBFS across its span is
flagged silent-span — a bad-word candidate regardless of
transcript. Whisper's job is now TRANSCRIPT ONLY: what was
sung (G7, bad-word witness). It is no longer the clock. Slot
alignment is not word alignment: a take placed by its window
while its words sit elsewhere in that window is NOT synced,
and never ships as sync.
```

### 6.3 Under `## WORD-SYNC` — REPLACE the warp-shape sentence inside the V4 CORRECTION bullet

Replace the sentence "The warp actually applied is PHRASE-LEVEL
AND SMOOTH — one factor (or one linear ramp) per sung phrase,
never per-word setpts steps inside a phrase." with:

```
The warp actually applied is a WHOLE-TAKE PCHIP MAP
(2026-11-22, lipsync fix wave — supersedes the phrase
factor/ramp): a monotone piecewise-cubic (Fritsch–Carlson)
time map through the eligible anchors, rendered by the
frame-map renderer (Stage 6). PCHIP is C1 (speed continuous —
no lurch at anchors), monotone by construction (time never
reverses), overshoot-free, and local (one bad anchor poisons
only its two adjacent intervals). Per-word setpts steps stay
banned (MV-5 v3). Per-phrase factor/ramp warps are retired
for sung content: they concentrate every slope jump on
line/hook onsets — the frames the master gate reads. Natural
cubic splines and Catmull-Rom are disqualified: both can go
non-monotone on swing-shaped data (dense words, then a held
note).
```

### 6.4 Under `## WORD-SYNC` — AMEND the "SWING KEYFRAMES + BAD-WORD MONTAGE CUTS" bullet

Insert after the bullet's first sentence ("…the per-word warp is
built from SWING KEYFRAMES measured off the take's own generated
audio.") — and the phrase "measured off the take's own generated
audio" is superseded by the forced-alignment pipeline of §6.2 —
the following:

```
KEYFRAME ELIGIBILITY (2026-11-22, lipsync fix wave): every
word carries a confidence (aligner score × two-aligner
agreement × refinement status). A word anchors the curve only
if it is high-confidence: not CONTESTED, not silent-span, not
onset:soft without corroboration. Ineligible words are
INTERPOLATED from their neighbours, never anchored — the
least reliable words no longer vote with the same weight as
the best. MAP ANCHOR DENSITY: the warp map anchors only
phrase edges, hook onsets, stressed words, and words whose
measured offset deviates from their neighbours by >1 frame;
the map carries the words in between. (Adjacent-word offsets
are correlated — drift is smooth, per-word jitter is noise;
per-word anchors inject the noise into the map.) Hooks still
get their OWN mouth-verified anchor per occurrence (V4 law).
BAD-WORD detection gains two independent triggers beside
Whisper transcript disagreement: forced-alignment confidence
and the silent-span RMS gate. A word all three dislike is a
bad word however good its timestamp looks. RESIDUAL REPORT:
after the warp map is built, apply it arithmetically to the
take's aligned word times and report per-phrase residual RMS
and p95 against the song grid. Residual p95 > ~120 ms = the
phrase's warp is built on sand: route to take-swap /
structural treatment BEFORE assembly. Free — no render, no
re-transcription.
```

The remainder of the existing bullet (beat-mix hint layer,
bad-word montage mechanics, mouth-lag caution, tooling line)
stands unchanged; the mouth-lag caution now reads against the
forced-alignment anchors.

### 6.5 Under `## WORD-SYNC` — AMEND the "GATE ON THE MASTER" bullet

Append to the existing bullet:

```
The measured form of this gate is G8 MEASURED SYNC (Stage 6,
2026-11-22): per-word mouth-anchor errors measured on the
finished master itself, with coverage law, asymmetric bands,
and verdict composition — not a word-match sample alone. The
ear check and the word-match sample stay; G8's numbers sit
beside them, report-only until its validation phases promote
it (Stage 6).
```

### 6.6 Under `### 3. Plan (the contract)` — INSERT

```
HERO LINES (2026-11-22, lipsync fix wave): mark the hero sung
lines in the cue sheet at plan time — chorus keys, the lines
the video is remembered by. Hero lines get the reroll budget,
the warp effort, and the bilabial QC row (Stage 5); non-hero
sung lines are planned as coverage from the start instead of
arriving there after failed pulls. Sync effort is budgeted,
not spread evenly: a few sung close-ups, chosen well (Kult
Studios' rule).
```

### 6.7 Under `### 5. QC (scored gates, triage, no silent passes)` — INSERT after the G7 WRONG-LYRIC GATE paragraph

Also amend the gate enumeration in the stage's opening paragraph
to read "…G7 wrong-lyric — what the take actually sings; G8
MEASURED SYNC joins at Stage 6, on the finished master)".

```
SYNC CLASSIFICATION AT QC (2026-11-22, lipsync fix wave):
every singing take is measured before it is warped.
(1) SYNCNET LAG CURVE against the take's own audio
(syncnet-python; INTERNAL measurement only — research-
licensed weights, scores never appear in deliverables):
record global AV offset + confidence and the lag-over-time
curve. Classify mechanically, in Bone's taxonomy: constant
lag → OFFSET (shift); lag that grows → DRIFT (warp input);
low confidence throughout → WRONG PERFORMANCE (reroll or
cover — never warp it, never slide audio to disguise it).
When several takes cover a slot, rank by min |offset| / max
confidence. (2) BILABIAL SPOT-CHECK (hero lines): verify one
clear B/P/M closure near the take's start and one near its
end against the song — the cheapest catch for the
constant-offset class; a named QC row for hero lines.
(3) TIER A SYNC STATS: the G8 statistics (bias, late/early
share, scatter, drift) computed on the take's swing offsets,
plus the swing residual report (WORD-SYNC). A take whose
offsets cannot land inside the caps is flagged before
assembly spends a warp on it. Tier A predicts; only Tier B
(G8, Stage 6) gates.
```

### 6.8 Under `### 6. Assembly (window-first section-timing)` — INSERT the renderer + G8 blocks

Insert after the existing paragraph (the stage's standing text —
"WORD-SYNC standard applies: place by measured word times…"
— is superseded for sung segments by the first block):

```
FRAME-MAP WARP RENDERER (2026-11-22, lipsync fix wave —
replaces per-phrase setpts warps for SUNG segments):
(1) work/swing/swing_keyframes.py emits, beside the keyframe
table, warp_map.json per take: the anchor list actually used
(after eligibility + density filtering and the mouth-lag
shift). The map is a ledger artifact — reproducible,
diffable, not an ffmpeg command line. (2) work/swing/
render_warp.py fits PchipInterpolator (scipy, installed) to
warp_map.json, verifies monotonicity and realized per-frame
speed numerically, and logs cap violations BEFORE rendering
— a violation is a structural finding, not a render error.
It renders the warped PNG sequence from the inverse map:
comfort band 0.80–1.25 → nearest real frame; speedups →
nearest frame, with SHUTTER INTEGRATION above 1.25x (average
≈ s/2 source frames per output frame at speed s — the 180°
equivalent; kills strobing, does not move onsets); slow band
0.50–0.80 → RIFE arbitrary-t synthesis at exact fractional
positions, GATED on the warp prototype (§6.11) — until it
passes, slow-band spans render nearest-frame and are
disclosed grey; the pipeline never blocks on RIFE. Output
frame count = round(span × 24) BY CONSTRUCTION — the
frame-exactness gate becomes arithmetic, and the gate still
verifies. (3) QUANTIZATION BIAS: when an anchor's ideal
position falls between frames, snap the mouth event to the
EARLIER frame (worst case −41.7 ms, inside the −125 ms
tolerance, instead of +41.7 ms at the +45 ms detectability
edge). Same bias for real-frame onset snapping: nudge
anchors ≤½ frame so line/hook onsets land on real source
frames wherever the caps allow. (4) SYNTHESIS DISCIPLINE:
never interpolate across a cut; a synthesized frame never
substitutes for a real onset frame — synthesized onset
frames pass the mouth-state gate + eye check like real
frames (interpolators can be temporally right and
visemically wrong — Adobe LiFi: lips stay static in
synthesized frames while speech continues); frame blending
is banned on mouths (double-mouth ghosting); minterpolate
mci is emergency-only; FILM is the large-motion fallback.
The M6 dup-run gate runs on synthesized spans too.
(5) Assembly notes gain two mandatory lines per sung segment,
from warp_render_log.json: "warp: PCHIP, anchors N, onset
error mean/max X/Y frames" and "synthesis: RIFE k frames /
none". A realized Δspeed > 0.25 within one output frame
flags an anchor review (prototype tunable, not a gate line).
Non-sung covers, montage and bad-word spans render as today
(setpts/concat). CAPS UNCHANGED: comfort band 0.80–1.25
(nearest-frame, no synthesis); slow floor 0.5x for sung
content, synthesis or not; speedups uncapped but disclosed;
out-of-cap intervals are structural — swap take or beat-cut
montage. No execution trick rescues an out-of-band ratio.

G8 MEASURED SYNC (2026-11-22, lipsync fix wave — runs on
the finished master, after assembly, beside the master
word-match check): per singing insert, measure per-word
mouth-anchor error e = t_mouth − t_song ON THE MASTER.
Mouth anchor = the MAR rising edge nearest each sung word
(Face Mesh landmarks 13/14 over 61/291, raw landmark
geometry only — never blendshape coefficients; openness
only, never frame-diff, per the MOUTH-OPENNESS RULE),
matched monotonically in word order. Calibrate the zero on
user-approved masters (natural mouths lead voice by
100–300 ms): report calibrated error e′ = e − e₀. Windowed
SyncNet offsets (vocal-stem audio, windows = sung lines,
never across a cut) corroborate: median offset, drift fit,
jumps ≥2f. LSE-C/LSE-D are read only against the house
baseline from approved masters — LSE can downgrade a PASS
to WARN, never create one (the scores are gameable: Wav2Lip
beats real footage on LSE-D). Gap score: closed-lip fraction
inside song-silent gaps ≥0.5 s where the singer's face is
visible, excluding the 3f before the next onset. COVERAGE
LAW: unscored ≠ passed. Coverage = anchored words / sung
words per insert; face-not-found spans count against it.
≥80% scored; 60–80% scored but capped at WARN; <60%
INCONCLUSIVE — routed to the eye/structural decision, and a
master with any INCONCLUSIVE singing insert cannot report a
clean PASS. Declared cover slots are listed, never scored.
BANDS (per insert, on e′): bias |median| PASS ≤1f / WARN
≤2f / FAIL >2f. Late share (e′ > +1f) PASS ≤10% / WARN
≤25% / FAIL >25%. Early share (e′ < −3f) PASS ≤10% / WARN
≤25% / FAIL >25%. Scatter (MAD) PASS ≤1f / WARN ≤1.5f /
FAIL >1.5f. Drift PASS ≤1f end-to-end / WARN ≤2f / FAIL
>2f. Any window jump ≥2f = FAIL, frame address reported.
Gap score PASS ≥0.80 / WARN 0.65–0.80 / FAIL <0.65 (the
0.80 line is borrowed — HighSync's silence-test floor —
until Phase-1 calibration replaces it with a house number).
The asymmetry is perceptual law, not slop: viewers detect
audio leading at ≈+45 ms (≈1f) and tolerate audio lagging
to ≈−125 ms (≈3f) (ITU-R BT.1359-1); jitter is detected at
~40 ms even under a tolerated constant delay, which is why
scatter gets its own band. VERDICT COMPOSITION: any insert
FAIL → master FAIL; any insert WARN or INCONCLUSIVE →
master capped at PASS WITH FLAGS, flags disclosed at
delivery. Output: work/qc/sync_gate.json + a GATE_LOG.md
section with per-insert rows and the frame addresses of
jumps and worst words. Script: detection-research/
sync_gate.py. VALIDATION BEFORE BLOCKING: Phase 0 synthetic
controls (±2f shifts, 1.02×/0.98× re-warps of MV-8 v3
inserts; recovered bias within ±0.5f on 6/6) → Phase 1
calibration on approved masters (MV-8 v3, MV-7 rebuild2,
MV-5 v4, MV-2 v7, MV-23, MV-29) → Phase 2 separation on
rejected masters (MV-8 v2, MV-5 v3, MV-2 v6 — every
negative must FAIL; MV-2 v6 strictly worse than v7) →
Phase 3 shadow mode, report-only, on the next two builds.
G8 blocks only after its verdict agrees with the user's
playback verdict on both shadow builds. Bands move at most
once, per the Phase-2 recalibration rule. F-27 flow warping
error is EXCLUDED from sync verdicts (tested inverted on
the MV-8 v2/v3 pair); F-40 BAS and the F-36 coupling
approximation are report-only companions.
```

### 6.9 Under `### Warp-rescue method (sanctioned rescue for held greys)` — INSERT at the end of the section

```
(2026-11-22, lipsync fix wave: a rescue warp on a sung span
renders through the frame-map renderer (Stage 6); the 1.5x
bound, the band-edge target, and the re-run gates are
unchanged. Audio-side time-stretch of the TAKE's audio —
WSOLA / rubberband / phase vocoder — is not a sync treatment
and is never used: the take's audio is never heard, so there
is nothing to move. Its only lesson is calibration: WSOLA's
independent ±15–20% comfort band lands on the house's
measured 0.80–1.25 picture band — two unrelated measurement
programs agreeing is what a cap should look like.)
```

### 6.10 Under `### Repaint-test protocol (future, gated — NOT built, NO spend without user go-ahead)` — REPLACE the section's first bullet

Replace the existing first bullet (beginning "If an audio/repaint
backend is ever approved…") with:

```
- If a repaint lane is ever approved, the test is a TWO-HORSE
test (amended 2026-11-22, lipsync fix wave): one short,
front-facing, face-visible FLAT-CARTOON take repainted to its
isolated vocal slice (phrase by phrase, never the full mix),
then word-checked by ear/Whisper plus the frame gate, on a
sung line (not clean speech) — LatentSync 1.6 vs OmniSync.
Why two horses: LatentSync leads published sync (Sync-C 8.9
on HDTF, Apache-2.0, 512×512 face region, 18 GB VRAM) but
its generation success on STYLIZED characters is 35.56%
against OmniSync's 87.78% (AIGC-LipSync benchmark) — for our
cast the stylized number, not the headline metric, decides.
OmniSync's code license must be verified from its repo
BEFORE the test (unverified in the 2026-11-22 pass).
MuseTalk 1.5 is the compute fallback only (MIT, ~256px face
region, real-time) and only with vocal-activity gating — its
silence-test score is 0.68, i.e. it mouths through non-vocal
spans. LICENSE DISQUALIFICATIONS for any shipped path:
Wav2Lip (non-commercial), VideoReTalking (CC BY-NC-SA 4.0),
Sonic (non-commercial weights; also a photo animator, not a
repaint). SadTalker is image+audio only — not a repaint.
InfiniteTalk is Apache-2.0 but re-renders the whole
performance at 14B compute — not a first test. Preconditions
unchanged: visible face every frame, no mic/hand occlusion
of the mouth, a vocal stem (not a full mix) where the source
requires one. Side angles, fast-speech jaw lag, and music-bed
audio all degrade results. Plausibility order unchanged:
GAP-B, then S12, then S11; S02 stays covered regardless
unless a test specifically proves sub-second viseme
discrimination. A failed singing test closes the backend
thesis for that slot even though the input channel is
correct. What a pass changes: structural sung slots gain a
third treatment — warp the greys, repaint the structural,
cover only what fails both.
```

The section's existing correction records (Runway standalone Lip
Sync availability UNCONFIRMED; the Bone snail post / "99%-from-90%
lipsync" claim UNVERIFIED — never cite; the Runway MCP note) carry
over verbatim below the replaced bullet.

### 6.11 Prototype obligations created by these amendments (note for the parent, not skill text)

Two prototypes gate the folds above; neither is optional if the
amendments land:

1. **Angle A timing prototype** (L9): 4-cell A/B (Whisper /
   WhisperX-mix / WhisperX-stems / +xcorr) on one delivered
   project, ~30 hand-marked onsets × 3 takes; adopt the cheapest
   cell at median ≤50 ms, p95 ≤120 ms; record the empirical CTC
   onset bias from the same runs.
2. **Angle B warp prototype**: MV-28 S21/L39 (the delivered
   master's worst disclosed grey warp, k=0.57) rendered three
   ways — A control (shipped phrase setpts), B PCHIP frame-map
   nearest-frame with earlier-frame bias, C B + RIFE arbitrary-t
   (also measuring RIFE CPU wall-time per second of video on this
   VM). Pass bar: onset error ≤1 frame on ≥90% of words, zero
   above-threshold slope steps outside anchors, no new gate
   failures; C additionally requires zero synthesized onset
   frames failing the mouth-state read. B-only adoption is a
   designed outcome if C fails on mouths. Nothing ships from
   either prototype without a separate parent call.

---

*Aggregate of the lipsync fix wave, 2026-11-22. Sources: the four
angle files in this directory and their COMPLETION records; the
Slopcannon skill as read 2026-11-22 (WORD-SYNC, Stages 1/3/5/6,
warp-rescue, repaint-test protocol). No skill edits, no media
generated, no commits.*
