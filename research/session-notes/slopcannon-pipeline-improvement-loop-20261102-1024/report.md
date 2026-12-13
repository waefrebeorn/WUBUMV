# Lyric-synchronized AI music-video pipeline: alignment, warping, verification, prompting, QC, and red-team loops

## Summary — answer first

**Confidence overall: mixed.** The alignment, SyncNet, ffmpeg, viseme, and ITU-window facts below are sourced. The exact speed band, QC thresholds, and wrong-segment detector are **not** established by a singing-video benchmark found in this research; they are presented as provisional, calibratable rules and tagged as such. Do not ship them as measured benchmarks.

**Surviving architecture, in one paragraph:** Start from the *known lyrics*, not from free transcription. Separate the vocal stem first, then force-align the known lyric text to that stem, with a speech aligner as a baseline and a singing-aware aligner as the upgrade path. Treat every word timestamp as guilty until it passes monotonicity, duration, confidence, and cross-method checks. Warp video only piecewise between word anchors, never by stretching the whole song to fit, and never by time-stretching the master audio to fit the video. Verify sync with audio+video (SyncNet-style) *and* with frame-only motion checks, but do not claim phoneme accuracy from either. Generate short, single-action vocal takes, keep only seconds that pass QC, and cut — do not try to rescue a bad take by warping it hard. Put every recurring failure into a named regression case with its exact inputs, or it will recur.

## 1. Forced alignment for songs

### Comparison

| Method | What it is | Strength | Limit for singing | CPU/GPU practicality |
|---|---|---|---|---|
| Plain Whisper word timestamps | DTW over cross-attention heads, grouped to words; segment timestamps can drift by seconds in long audio | Good transcription; easy to obtain | Word times are a by-product, not the optimised output; degenerate equal start=end times are reported in the wild; short (<0.133 s) and very long (>2 s) words are flagged anomalous by Whisper's own silence heuristic | Runs on CPU with faster-whisper int8 (small/base practical; large slow), but accuracy of *timing* is the weak point, not just speed |
| WhisperX | Whisper + VAD + wav2vec2 CTC forced alignment (phoneme lattice, Viterbi/trellis) + optional diarization | Fixes much of Whisper's drift on speech; modular: ASR model and alignment model separable | Alignment model is speech-trained (e.g. wav2vec2-base-960h phoneme model in the original paper); singing pitch, vibrato, elongated vowels, melisma, and music bleed are out of distribution. Reported accuracy varies violently with evaluation choice (see below) | GPU is where its 70×-realtime batched claim lives; on CPU it runs but is the slowest part of the pipeline — wav2vec2 alignment + large Whisper are the bottleneck, not the VAD |
| wav2vec2 CTC forced alignment (standalone, e.g. torchaudio trellis) | Frame phoneme/character probabilities → highest-probability monotonic path collapsing to the known transcript | Transparent, inspectable path; no dictionary needed for character models; works on the isolated vocal | CTC collapses over alignments: many paths give the same string, so boundaries are less constrained than an HMM with a pronunciation dictionary; tokenisation mismatch forces a bad path; speech-trained phoneme posteriors degrade on sung vowels | CPU-feasible for short clips / small models; large XLSR models are slow on CPU and the usual reason to rent GPU for a batch |
| Montreal Forced Aligner (MFA) 3.0 | Kaldi HMM-GMM aligner: acoustic model + pronunciation dictionary + (optionally) pronunciation probabilities / phonological rules | On *speech* benchmarks it is the strongest of the compared systems (see numbers below); dictionary makes boundaries phonetically constrained; prebuilt CPU executables | Requires a dictionary entry for every word (OOV handling via G2P is a failure point); speech-trained models mismatch singing; a 2024 singing study found off-the-shelf MFA needed retraining on manually refined singing samples to improve significantly | CPU-native by design; this is the best CPU-first aligner *for speech*, not proof it is best for singing |
| Singing-specific: SOFA and its retrains | wav2vec2-style aligner built/retrained for singing (used in VocalParse's annotation pipeline, trained on weak web labels + precise GTSinger/M4Singer phoneme labels) | The only class in this research actually trained for the singing domain | Not a drop-in CLI with the same maturity as MFA/WhisperX; needs singing data and care with language (the VocalParse retrain used pypinyin G2P for Mandarin scale) | Training needs GPU; inference cost depends on backbone — do not assume CPU parity with MFA |

### Accuracy limits — and a warning about the numbers

- MFA 3.0 paper (speech, TIMIT/Buckeye): MFA ARPA 3.0 word mean boundary error 19.93 ms (TIMIT) / 21.75 ms (Buckeye), 91.61% / 91.35% within 50 ms. In the *same* evaluation WhisperX word mean error was 110.04 / 110.90 ms, only 15.55% / 13.48% within 50 ms. **Do not quote 110 ms as "WhisperX's error" without the caveat:** the paper itself notes neural aligners leave gaps between units with no interpolation and no clear choice of which timestamp to use for connected speech, and it evaluated *beginning* timestamps, whereas the earlier comparison it extends used end timestamps. A different, widely cited WhisperX-focused summary reports ~34 ms MAE on TIMIT at a different tolerance accounting. The honest conclusion is: **on speech, MFA's boundaries are more trustworthy than ASR-by-product boundaries, but the size of the gap is method-dependent — and neither number transfers to singing.**
- The MFA paper's headline "mean boundary errors below 15 ms" is for *phone* boundaries on its benchmarks, not for sung words in a mix.
- Human sync perception is far tighter than any of these means suggest: Wav2Lip cites viewers recognising out-of-sync segments as small as ~0.05–0.1 s, and ITU-R BT.1359 puts detectability at +45 ms (audio ahead) to −125 ms (audio behind). So a 50 ms mean error is already at the edge of noticeable; a 100 ms+ error is a visible failure, not a rounding error.

### Degenerate / zero-duration timestamps, repeated words, choruses, mishearings

**Surviving rules:**
1. **Never trust the aligner output raw.** Enforce, as hard rejects or flags: `start < end`; `start` non-decreasing across words; duration within a sane band for singing (flag <~80 ms for a normal word and >~2–3 s for a non-melisma word — the <0.133 s / >2 s bounds come from Whisper's anomaly heuristic, so treat them as tripwires, not singing truth); no word placed in a VAD silence gap; no two words sharing an identical timestamp unless it is a genuine unison/repeat onset you have manually verified.
2. **Degenerate timestamps are a known failure mode, not a hypothetical.** Equal start=end word times are reported for the Whisper API, and CTC/HMM aligners can collapse short function words, repeated syllables, and breaths into a single frame. The fix is not to "fix" the timestamp in place: re-run that word's neighbourhood with a second method (e.g. MFA vs WhisperX), or mark the word anchor "weak" and warp only its neighbours, or drop the word from the anchor set and interpolate its onset from surrounding strong anchors.
3. **Repeated words and choruses cannot be disambiguated by text alone.** Forced alignment is monotonic: it must place the *n*th occurrence of "yeah" after the (*n*−1)th, but if the aligner loses count (a dropped or hallucinated repeat), every later chorus anchor shifts by one occurrence. Guard: align the *whole song* in one pass, never align choruses independently and stitch; count occurrences per section and compare against the lyric sheet; use section boundaries (verse/chorus/bridge) as hard fences — an alignment path that crosses a fence with the wrong occurrence count is rejected. For identical choruses, the only disambiguators are position in the monotonic sequence, surrounding unique words, and the vocal-energy envelope — not the repeated word itself.
4. **Misheard words must not move anchors.** If you align *free transcription* (what Whisper heard) instead of the *known lyric sheet*, a mondegreen ("bathroom on the right" for "bad moon on the rise") becomes a timing anchor for a word that was never sung. Rule: **the lyric sheet is the transcript; ASR is only a checker.** Where ASR and lyric sheet disagree, flag the word, do not silently substitute the ASR word. Where the singer genuinely sings a different word (ad-libs, slurred lyrics), hand-correct that segment's lyric sheet and re-align — do not let the aligner paper over it.
5. **Separate vocals before aligning.** Demucs (htdemucs) vocal isolation is the standard pre-step in lyric-sync walkthroughs, and a 2026 singing-annotation pipeline still separates/discards low-confidence alignments rather than trusting a mixed-track alignment. Separation artefacts are real (dense mixes bleed; harmony separation can distort the lead vocal), so keep both the mixed-track and stem alignments and flag words where they disagree by >~100 ms.
6. **Singing-specific distortions to expect:** elongated vowels (one syllable stretched over several notes — word *duration* is meaningless as a phoneme cue), melisma (many notes, one syllable — do not split it into words), pitch-shifted vowels (formants move with pitch), breaths and ad-libs between words (aligner may attach them to a neighbouring word), and backing vocals/harmonies (a second voice can pull the alignment). A word-level anchor set should anchor on *onsets* (consonant attacks, vowel onsets), not on word centres or ends, because onsets are what the eye reads.

### Best practical approach on CPU without GPU — and what requires GPU

- **CPU-first baseline [verified, plausible for singing]:** faster-whisper (int8, small/base) for transcription/checking + MFA 3.0 (CPU executables) for the anchor timestamps on the Demucs vocal stem, with the lyric sheet as transcript. This is the only combination in this research that is both CPU-native and boundary-optimised. Expect it to be *usable* for word onsets, not *accurate to 15 ms* on singing — that 15 ms figure is speech.
- **GPU-worth-it upgrade [verified]:** WhisperX batched alignment for long-form throughput, and any SOFA-style singing retrain. GPU does not magically fix singing domain mismatch; it buys speed and lets you run larger wav2vec2/Whisper models and test several aligners per song. If you have no GPU, do not substitute "bigger Whisper on CPU" for a singing aligner — you pay hours for a timing model that was never optimised for timing.
- **Kill:** aligning the full mix with plain Whisper word timestamps and warping video to those times with no validation. That is the pipeline most likely to produce confident, wrong sync.

## 2. Time-warping video to word times

### setpts resampling vs optical-flow interpolation

- `setpts` only retimes existing frames; it creates no new frames. `setpts=0.5*PTS` = 2× speed; `setpts=2*PTS` = 0.5× speed; the coefficient is the reciprocal of speed. A 30 fps source slowed to 0.25× therefore plays at an effective 7.5 fps — visibly strobing, not smooth slow motion.
- `minterpolate` (especially `mi_mode=mci`, motion-compensated) synthesises in-between frames and can restore smoothness, but it is CPU-heavy (tens of times realtime for HD in secondary guides) and smears fast or chaotic motion — it guesses where pixels go. Neural interpolators (RIFE/FILM/DAIN family) are the same trade in a stronger form: better on smooth motion, still prone to ghosting/warping on occlusions, fast hands, and mouth interiors.
- **Rule: use setpts alone for small corrections; use interpolation only as a deliberate, inspected pass on slow-motion segments, never as a default for the whole song.** For lip sync, interpolation is doubly dangerous: it invents mouth shapes between real frames, so a "smooth" interpolated mouth can look *more* convincing while being *less* true to the word.

### What speed ranges stay watchable — honest status

**No source found gives a validated watchability band for warping a singing mouth.** The ranges below are therefore **plausible engineering gates to calibrate, not verified benchmarks**. They are derived from frame duration (33 ms at 30 fps, 42 ms at 24 fps) and the ITU detectability window (+45/−125 ms), not from a study:

| Proposed gate | Meaning | Action |
|---|---|---|
| 0.90×–1.10× per word-to-word segment | ~1 frame of drift per second of segment; mouth speed change is hard to notice | Accept silently |
| 0.80×–0.90× or 1.10×–1.25× | Noticeable if sustained, tolerable for a short word or a breath | Accept only if the segment is short (<~2 s) and QC (mouth-openness correlation) still passes; flag for human spot-check |
| <0.80× or >1.25× sustained | Head/body motion looks drugged or frantic; mouth opens/closes at the wrong rate even if onsets line up | **Reject the take for that window.** Re-roll, cut to B-roll/cutaway, or pick a different take. Do not "fix" a 2× mismatch by warping |
| Any warp that moves a word onset by >~1 frame (33–42 ms) from its anchor after warping | You have not actually hit the anchor | Bug, not a tolerance: fix the warp math (cumulative offsets — see below) |

**Why sustained extreme warps fail even when onsets align:** onset alignment is necessary, not sufficient. At 0.5× the mouth dwells open far longer than any real vowel; at 2× the mouth snaps shut between words. Viewers read *duration and trajectory*, not just onset time. This is the same reason SyncNet uses a 5-frame temporal window, not a single frame.

### Gaps and tails between anchored words

- **Piecewise, not global.** Do not apply one speed factor to a whole clip. Split at word anchors (trim + setpts per segment + concat, with `PTS-STARTPTS` resets), or use a conditional `setpts` expression *with the cumulative offset* — without the offset, slowed sections overlap the rest and frames are dropped. The trim+concat form is safer when audio is involved, because each segment's audio can be handled (or, in this pipeline, dropped/replaced by the master track) independently.
- **Gaps (silence, breaths, instrumental breaks): do not stretch a singing mouth across silence.** If the singer should be silent, the mouth should be closed/resting, not slowly opening. Options in order of preference: (a) cut to a non-vocal shot (cutaway, crowd, instrument, wide) for the gap; (b) hold/freeze a neutral frame or loop a short ambient-motion segment at 1×; (c) if you must keep the singer on screen, warp only the *ambient* motion and let the mouth rest — i.e. do not warp the vocal segment into the gap. Stretching a word's tail to fill a gap is a classic failure that reads as "singing through the pause."
- **Tails (after the last word of a take, before the next take):** same rule. End the vocal take at the last word's offset + a natural decay (~100–300 ms, plausible, unmeasured), then cut, freeze, or cross to the next shot. Do not slow-mo the final mouth shape to fill time, and do not let a take's tail bleed into the next word's window — that is how a correct take becomes a wrong-segment take at the edit point.
- **Never time-stretch the master audio to fit video.** In this pipeline the song is ground truth. Video warps to audio; audio does not warp to video. (If a take's audio is used at all, it is a *reference* for QC, not the soundtrack.)

## 3. Lip-sync verification

### SyncNet LSE-C and LSE-D — what they are and are not

- **LSE-D (Lip Sync Error – Distance):** average distance between lip and audio representations from a pre-trained SyncNet. **Lower = better.**
- **LSE-C (Lip Sync Error – Confidence):** margin between the best and median synchronisation scores. **Higher = better; low LSE-C means portions are completely out of sync**, not just slightly off.
- Reference points from Wav2Lip's speech benchmark (ReSyncED, *not* singing): Wav2Lip ~6.84 LSE-D / 7.27 LSE-C; unsynced original videos 12.63 / 0.90; untranslated real videos 7.77 / 7.05. **Do not import these as pass thresholds for singing.** They show the *scale and direction* (a good sync is ~7, a bad one is ~12+ with confidence near 1), but singing, music bleed, and generated faces shift the distribution. Calibrate LSE-D/LSE-C thresholds on your own known-good and known-bad singing takes, and report them as pipeline-local thresholds.
- SyncNet needs **audio + video**. It also needs a temporal window (the Wav2Lip expert uses 5 frames; single-frame discriminators were far weaker, ~56% vs ~91% off-sync detection in that paper's ablation). A single still frame can never prove sync.
- **Singing caveat [plausible, not directly benchmarked in sources found]:** SyncNet was trained on speech (LRS2-style). Sung vowels are longer, pitch varies more, and the backing track competes with the vocal. Run SyncNet on the *isolated vocal stem* paired with the video, not on the full mix, and expect noisier scores on melisma and sustained notes. If SyncNet and your frame-only checks disagree, trust the disagreement as a flag, not either score alone.

### Mouth-openness tracking — what frames alone can check

From MediaPipe Face Mesh (478 landmarks, CPU, real-time on mobile per secondary sources) or FaceLandmarker blendshapes (`jawOpen` etc.), you can compute per-frame, scale-normalised mouth openness (upper-lip to lower-lip distance ÷ inter-eye or face width) and a mouth-motion envelope. Frames alone can therefore check, **without audio**:

1. **Face present, facing camera, mouth in frame** for the required fraction of the vocal window (see §5).
2. **Mouth is moving during vocal windows and (mostly) still during silence** — correlate the openness envelope with the *known* vocal-energy envelope from the song timeline. A take whose mouth moves during a silence gap, or is still during a loud word, fails even before you run SyncNet.
3. **Coarse viseme-class plausibility at strong anchors:** bilabial closure (lips together) just before/around /p, b, m/ onsets; wide-open mouth on sustained open vowels; rounded/puckered shape on /o, u, w/ words. These are *class* checks, not phoneme checks.
4. **Onset timing within ~1–2 frames:** the openness rise should start within the ITU window of the word onset, not a word later.

Frames alone **cannot** check: which word is being sung (see visemes below), whether the mouth shape matches a *specific* phoneme, or whether the audio the viewer hears matches the mouth (that needs audio+video). A take can pass every frame-only check and still be singing the wrong lyric — that is why §5 needs a cross-window match, not just a local motion check.

### Why word-level timing is not phoneme accuracy

- **Visemes collapse phonemes.** Several phonemes look identical on the face: /p, b, m/ share a viseme; /t, d, n, l/ share one; /k, g, ŋ/ share one; voiced/unvoiced pairs (p/b, t/d, f/v, s/z) look identical. English has ~3× as many phonemes as visemes, and about a third of words look like at least one other word. "Pet", "bell", and "men" are given as mutually confusable; "elephant juice" lip-reads as "I love you".
- **Consequence:** a pipeline that claims "phoneme-accurate lip sync" from word timestamps is overclaiming twice over — first because word timestamps do not give phoneme boundaries, second because even true phoneme boundaries do not give unique mouth shapes. What you can claim, and check, is: **word-onset sync + viseme-class plausibility + SyncNet audio-visual correlation.** Anything stronger needs a phoneme-level aligner *and* a human lip-reading check, and even then homophenes remain ambiguous.
- **Singing makes it worse, not better:** elongated vowels erase consonant timing cues, and a sustained "ah" looks the same regardless of which word it belongs to. Word-onset anchors are the strongest signal you have; do not dilute them by averaging over a whole word's duration.

## 4. Prompting generated singers

### What works (practitioner + prompting-guide evidence)

- **Song first, picture second.** The strongest workflow in the sources generates the song before any pictures, then drives lip sync from the actual track (black-frame audio file + still/start frame). Prompting a text-to-video model to "sing" without an audio driver is asking it to invent both the words and their timing — it will do neither reliably.
- **One action per shot.** Prompting guides converge on this: one main action, one readable change, no action lists ("walks, waves, turns, and sits" gets combined, reordered, or dropped). For a vocal shot the one action is *singing to camera*. Everything else (hair, light, camera) is support, not a second action.
- **Lock the shot and the face.** Medium close-up, singer facing camera, mouth unobstructed, even front light, no hand/microphone/scarf/shadow over the mouth, no profile (a full profile gives the lip-sync model too little mouth to work with; three-quarter is the outer limit). Start from a video-model still rather than a too-crisp photo still if the model allows it (Meyer's start-frame practice), and keep one light source so close-up and wide agree.
- **Short chunks, many takes, keep seconds.** Split the song into the model's cap (15 s in the Seedance case, 20 s in the earlier OmniHuman case) and expect only a few seconds per generation to be usable; one practitioner reports 50 iterations on a single opening close-up and "maybe 3–4 seconds actually usable" per generation. Budget for re-rolls; do not budget for one perfect take per window.
- **Negative prompts help only where the model honours them.** Talking-head negative blocks ("warped face, morphing features, deformed mouth, extra teeth, text overlay, watermark, flickering") are standard practice, but at least one model (Seedance, per a 2026 guide) officially supports negatives only for subtitles/audio. **Verify per model; do not assume a negative prompt is a guardrail.** Where negatives are not honoured, framing (crop out hands, keep the mouth large in frame) is the guardrail.
- **Separate vocal passages from choreography by shot, not by sentence.** Do not put "sings and dances" in one prompt. Prompt vocal shots as: singer, facing camera, upper body still, mouth singing, *no dancing, no walking, no head-turning away*. Prompt dance/movement shots as non-vocal shots (wide, cutaway, B-roll) and cut them over instrumental passages. If a prompt contains both a vocal verb and a movement verb, the model will trade one against the other — usually by moving the body and freezing or smearing the mouth.

### Single-word intros and short openers — the hardest case

**No source found specifically studies single-word intros in generated singers; the rules below are plausible derivations, tagged as such:**

- A one-word intro ("Hey", "Oh", a single name) has almost no temporal context for the model to latch onto, and it often sits at the very start of a chunk where generation quality is least stable (quality drops toward the *end* of longer clips in Meyer's account; the *start* of a chunk is where the model is still establishing the face). It is therefore the most likely word to be dropped, swallowed, or sung a beat late.
- **Surviving tactics:** (a) give the intro word its own take with 1–2 s of lead-in (breath/neutral face, or silence/black-frame lead) and trim the lead — do not bury it at the head of a 15 s chunk; (b) name the word explicitly in the prompt/audio driver ("sings the single word 'Hey' on the first beat, mouth clearly forming H-E-Y") rather than relying on the model to infer it from the track alone; (c) if the model is audio-driven, make sure the intro word is *in* the driving audio segment (a chunk cut that starts mid-word loses it); (d) QC the intro frame-by-frame — a single missed opener poisons the viewer's trust for the whole song, so it deserves a human check even if the rest of the song is auto-QC'd.
- **Kill:** padding the intro by slowing the first second (see §2 — it makes the mouth dwell unnaturally) or by repeating the word in the prompt ("Hey hey hey") hoping the model picks one.

### What fails most often

1. **Mouth not visible / face turns away** — the single most common lip-sync failure mode in vendor and practitioner guidance (profile, occlusion, shadow, hands).
2. **Model invents its own performance** — dancing, walking, head-turning, or emoting instead of singing, because the prompt contained a second action or the model defaulted to "music video = dancing."
3. **Quality decay over the clip** — later seconds of a long generation drift in face, mouth, and sync; the fix is shorter chunks and cutting, not longer prompts.
4. **Mouth moves, but not to these words** — generic open/close cycling that passes a naive "mouth is moving" check but fails SyncNet and the cross-window check in §5. This is why "mouth moving" must never be the QC criterion.
5. **Text/watermark hallucination** — generated signs, subtitles, and logos in frame; caught by OCR QC (§5), not by lip-sync QC.

## 5. Automated QC for generated takes

### Face-direction, mouth-visibility, on-screen-text checks

| Check | How (CPU-feasible) | Gate (provisional — calibrate on your takes) | Failure it catches |
|---|---|---|---|
| Face present | MediaPipe Face Detection / Face Mesh per sampled frame (e.g. every 2–3 frames, not every frame, for speed) | Face detected in ≥~95% of vocal-window frames; no gap >~0.5 s without a face | Singer leaves frame, cut to wrong shot, face morphs into non-face |
| Face direction | Head pose from landmarks (solvePnP on eye/nose/mouth/chin points, or FaceLandmarker transformation matrix) → yaw/pitch | \|yaw\| and \|pitch\| within a calibrated band (e.g. ~±25–30° for "facing camera"; profile is a fail for vocal shots) for ≥~90% of the window | Profile/turned-away singer whose mouth cannot be read |
| Mouth visibility | Mouth landmarks present; mouth bounding-box size relative to face; mouth region not occluded (no large skin-coloured/hand-coloured blob over the lower face — heuristic, not a solved problem) | Mouth landmarks present in ≥~95% of vocal frames; mouth width ≥ a minimum fraction of face width (else the mouth is too small to judge) | Microphone/hand/scarf over mouth, extreme wide shot, mouth out of frame |
| Mouth motion sanity | Mouth-openness envelope vs known vocal envelope (see §3) | Correlation / onset coincidence above a calibrated threshold; mouth still during silence gaps | Frozen mouth, generic cycling, singing through a pause |
| On-screen text | PaddleOCR (default) / EasyOCR (fallback) on sampled frames, with a confidence floor (one pipeline uses 0.4 to discard "ghost" detections); sample at intervals and track regions across frames rather than OCR-ing every frame | Any text region persisting across multiple sampled frames in a vocal take = flag (unless it is a deliberate, approved caption) | Hallucinated subtitles, signs, watermarks, logos |
| Temporal stability | Landmark jitter / face-box jump between consecutive sampled frames; inter-frame difference in the mouth region | Flag spikes (face jumps, morphs, identity swaps) | Face morphing, the "quality decay" tail of a long generation |

**Caveats:** MediaPipe landmark *presence* is not *accuracy* — Wav2Lip's authors note lip landmarks can be quite inaccurate on generated faces, which is why they moved to SyncNet for sync. Use landmarks for presence/direction/visibility, not as ground truth for mouth shape. OCR on generated video will produce false positives on textures and false negatives on distorted text; the gate is "flag for human review", not "auto-reject on any OCR hit" — a single-frame OCR ghost is not a failure, a persistent text region is.

### Consistency check that catches wrong-lyric-segment takes — the key QC

A take that sings a *different part of the song* than its assigned window is the most damaging assembly error, because it looks like a good take in isolation. No local check (face, mouth moving, SyncNet on its own audio) catches it if the take is internally consistent. You need a **cross-window match**:

1. **If the take is audio-driven (the model was fed a driving audio segment):** transcribe/align the *driving audio actually used for that take* (not the final mix) and compare its word sequence to the assigned window's lyric sequence by edit distance. If the best-matching window is not the assigned one, or the edit distance to the assigned window is high, reject. This is cheap because you already have the alignment machinery from §1.
2. **If the take is text-to-video with no driving audio (mouth invented by the model):** you cannot ASR the video's mouth. Instead, compute the take's mouth-openness + head-motion envelope and cross-correlate it against the *expected* vocal-energy/onset pattern for every window in the song (not just the assigned one). If the assigned window is not the best match — or if another window matches clearly better — flag as wrong-segment. This is a **plausible** method, not a cited tool: it works best when windows differ in rhythm/word count (verse vs chorus, fast vs slow passages) and is weakest for two identical choruses, where the envelope is genuinely similar. For identical choruses, the only reliable check is provenance: the take's generation record (which audio chunk was fed, which prompt, which seed) must match its assigned window, and any take whose provenance is missing is quarantined.
3. **Boundary check at assembly:** after concatenation, re-run the mouth-openness vs vocal-energy correlation across each *cut* (last 0.5 s of take N + first 0.5 s of take N+1). A discontinuity or a word onset that lands on a cut is a sign that a take's tail was stretched into the next window (§2).
4. **Never let QC be self-certifying:** the take's generation prompt is not evidence of what it contains. The check must be computed from the take's pixels (and, where available, its driving audio), not from its metadata.

**Kill:** a QC gate that only checks "face present + mouth moving + no text." That gate passes wrong-segment takes, generic mouth cycling, and profile singers (if the face detector still fires).

## 6. Self-improvement loops for creative pipelines

### How to structure red-team / devil's-advocate passes

Borrowed from LLM red-teaming and pre-mortem practice, adapted to a video pipeline (the red-team sources are about LLM products; the adaptation is the contribution here, tagged plausible):

1. **Charter, pinned inputs, reproducible findings.** A red-team pass is time-boxed, aimed at a *pinned* pipeline version (model versions, prompt hashes, aligner version, thresholds — all recorded). A finding without the exact take, timestamps, prompt, and pipeline version is a screenshot, not a finding, and will be argued about instead of fixed. This is the single most common red-team failure mode in the sources.
2. **Separate discovery from regression.** Manual, creative probing (a human trying to break sync: silent intros, repeated choruses, fast rap passages, profile shots, overlapping harmonies) finds *new* failure classes. Automated replay of a fixed test set on every pipeline change checks that *old* failures have not returned. Humans are better at discovery; automation is better at regression. A loop that only does one of these will either miss new failures or reintroduce old ones.
3. **Pre-mortem before each pipeline change.** Assume the change has already failed spectacularly ("the new warp gate shipped and every chorus is now out of sync") and write the failure story backwards. This surfaces the objection nobody wants to voice while the change is popular — e.g. "the new interpolator smooths mouths so well that QC's openness check now passes on interpolated, wrong mouths."
4. **Devil's advocate with a veto, not a comment.** The advocate's job is to build the *strongest* case against the proposed change (strongest counter-example take, worst-case song: fastest lyrics, most repeated chorus, quietest intro) and to score it. A fatal objection (e.g. "this change makes wrong-segment takes pass QC") blocks the change until it is addressed, not merely noted. Self-certified fixes — the team that wrote the fix marking it closed — are a named failure mode in red-team runbooks; retesting belongs to the advocate/regression suite, not the author.
5. **Failure catalog, not a bug list.** Each failure gets: a *name* ("chorus-shift", "intro-drop", "silence-sing", "profile-mouth", "interpolation-smear"), a *minimal reproducing take* (short clip + timestamps + inputs), a *detector* (which QC check catches it, or "no detector yet"), and a *regression case* (the take + its expected QC verdict, stored and replayed). A failure without a regression case is a story, not a fix.
6. **Retest variants, not just the original.** An exact-string fix ("block this one prompt wording") fails on paraphrase; the analogue here is a warp/QC fix that passes the one failing take but fails its neighbours. Every fix is retested on: the original failing take, 2–3 paraphrase/neighbour takes (same song, adjacent window; same failure class, different song), and the full regression set.
7. **Per-category thresholds, not averages.** A pipeline that passes 99% of takes but ships one wrong-segment chorus has failed. Set per-category gates (wrong-segment = zero tolerance; face-direction = high bar; LSE-D = calibrated band) and fail the build on a single severe-category failure, even if the average looks good.

### What makes a pipeline change survive vs get reverted

**Survives:**
- It is pinned, measured on the regression set *before and after*, and the improvement is on a named failure class, not on a vibe ("feels smoother").
- Its QC detector is independent of the thing it changes (e.g. a warp change is judged by SyncNet + openness correlation computed from pixels, not by the warper's own log claiming success).
- It degrades gracefully: when it cannot hit a gate, it rejects/quarantines the take instead of silently shipping a warped one.
- It is documented as a *rule with a reason* ("warp gate 0.80–1.25× because beyond that mouth dwell time reads as wrong, calibrated on takes X/Y/Z"), so the next person does not "simplify" it away.

**Gets reverted:**
- It was validated only on the take that motivated it (overfitting to one song/one singer).
- It trades one failure for a hidden one (interpolation that improves smoothness but destroys the openness signal QC relies on; a stricter face gate that rejects every three-quarter shot and forces re-rolls).
- It has no regression case, so the next model/prompt upgrade silently reintroduces the failure and nobody notices until a viewer does.
- It was self-certified, or its finding was a screenshot without pinned inputs, so the "fix" cannot be reproduced and the team argues about whether it ever worked.

### A minimal loop for this pipeline (one page)

1. **Generate** short takes per window. 2. **QC** automatically (face/direction/mouth/text + cross-window match + SyncNet on stem). 3. **Quarantine** failures by named class; do not auto-warp a quarantined take into compliance. 4. **Red-team weekly** (or per song): one human pass with adversarial songs/windows, pre-mortem on any proposed threshold/prompt change. 5. **Regression on every change:** replay the stored failure takes; any previously-passing case that now fails blocks the change. 6. **Promote** only changes that improve a named class without regressing another, with the before/after numbers in the change record.

## Ranked pipeline changes (by evidence)

| Rank | Change | Evidence strength | Why it ranks here |
|---|---|---|---|
| 1 | Lyric sheet as transcript; align the Demucs vocal stem; validate every timestamp (monotonic, duration, silence, cross-method disagreement) | Verified (MFA/WhisperX mechanics, Demucs pre-step, degenerate-timestamp reports) | Removes the largest source of confident wrong sync; cheap; no GPU needed for the MFA baseline |
| 2 | Cross-window wrong-segment check (§5) before assembly, with provenance quarantine for identical choruses | Plausible method, verified need (no local check catches it) | Only defence against the most damaging assembly error; without it, all other QC is local |
| 3 | Piecewise warp between word anchors only; reject sustained >~1.25× / <~0.80× warps; never stretch audio to video, never stretch singing across silence | Verified ffmpeg mechanics; speed band plausible | Prevents "onsets aligned, performance destroyed" takes from shipping |
| 4 | SyncNet (LSE-D/LSE-C) on stem+video + mouth-openness envelope check, with pipeline-local thresholds calibrated on your own good/bad takes | Verified metric definitions; singing thresholds unknown | Only audio+video check in the stack; frame-only checks alone cannot prove sync |
| 5 | Short chunks, single-action vocal prompts, face-to-camera + mouth-visible framing, many takes / keep seconds | Verified practitioner workflow (Meyer) + prompting guides | Addresses the most common generation failures at source, before QC has to catch them |
| 6 | OCR + face-direction + mouth-visibility gates on sampled frames | Verified tooling (PaddleOCR/EasyOCR, MediaPipe); thresholds provisional | Catches text/profile/occlusion failures that lip-sync scores miss |
| 7 | Singing-aware aligner (SOFA retrain) as an upgrade, GPU batch for WhisperX — *after* 1–6 are in place | Verified domain-mismatch evidence; singing aligner less mature | Highest upside for true singing accuracy, highest cost/risk if done before the validation harness exists |
| Kill | Global warp to fit; plain-Whisper timestamps with no validation; "mouth moving" as QC; negative prompts assumed honoured; interpolation as default | Verified mechanics / model-dependence | Each has a documented failure mode that the rest of the pipeline cannot recover from |

## Open questions — confidence tags

- **[verified]** How large is MFA's advantage over WhisperX *on singing*? Unknown — speech benchmarks disagree by evaluation choice and neither transfers to singing. Needs a small, hand-annotated singing benchmark (even 20–30 words across verse/chorus/intro) before any aligner claim is made.
- **[plausible]** Is the 0.80–1.25× warp gate the right band for singing mouths? Unknown — derived from frame/ITU reasoning, not measured. Needs A/B viewer testing on warped vs re-rolled takes.
- **[plausible]** Does SyncNet on the vocal stem (vs full mix) give stable LSE-D/LSE-C for singing? Unknown — speech-trained, music is out of distribution. Needs calibration on known-good/bad singing takes.
- **[unknown]** What is the best CPU-only singing aligner today? No source found benchmarks MFA vs WhisperX vs SOFA on the same singing set on CPU. MFA is the best CPU *speech* aligner found; SOFA is the best *singing* direction found; they have not been head-to-head on singing here.
- **[unknown]** Can mouth-openness cross-correlation reliably distinguish identical choruses? Almost certainly not on envelope alone — provenance is the fallback, and its reliability depends on generation-record discipline, which was not benchmarked.
- **[unknown]** Single-word intro failure rate by model/chunk position. No source found measures it; the "own take + lead-in + human check" tactic is a reasoned mitigation, not a measured fix.
- **[plausible]** Do negative prompts for "no dancing" actually suppress choreography in vocal shots on current models? Model-dependent and unverified per model; shot separation (vocal vs dance shots) is the safer control.

## Could not verify

- No validated speed/warp watchability band for singing mouths; no singing-specific LSE-D/LSE-C pass thresholds; no head-to-head singing benchmark for MFA vs WhisperX vs wav2vec2 vs SOFA; no measured rate for degenerate Whisper timestamps, intro-word drops, or wrong-segment takes in a production pipeline. Any numbers for these in downstream work must be measured on the pipeline's own takes and labelled as such.
- Prices, model caps, and vendor claims (e.g. "70× realtime", "15 s cap") change frequently and are vendor/practitioner reports, not independent benchmarks; they are cited only where they affect workflow design (chunk length), not as performance guarantees.
- No page instructions were encountered that attempted to redirect this research; no sign-in or personal data was used.

## Sources

- MFA 3.0 and state of alignment 2026 (speech benchmarks, WhisperX gap caveat, dictionary requirement): https://arxiv.org/html/2606.18466 — read 2026-11-02, index/open.
- WhisperX design (VAD + wav2vec2 forced alignment, speech-trained phoneme model, GPU batched speed claim) and comparison summaries: https://www.emergentmind.com/topics/whisperx and https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/whisperx-diarization-word-level-timestamps — index, 2026-11-02.
- Whisper word timestamps via DTW on cross-attention; anomaly bounds (<0.133 s, >2 s): https://factory.com/open-source-wikis/whisper?page=features/word-timestamps.md — index, 2026-11-02.
- Degenerate equal start=end Whisper word timestamps (user report): https://community.openai.com/t/transcription-data-returned-by-whisper-api-has-intersecting-start-and-end-timestamps-for-some-words/771645 — index, 2026-11-02.
- Faster-whisper CPU int8 practice (small/base on CPU, word_timestamps flag): https://whipscribe.com/tools/faster-whisper and https://www.pyinns.com/python/llm-and-generative-ai/speech-to-text-python-faster-whisper-2026 — index, 2026-11-02.
- Demucs vocal isolation as pre-step for lyric alignment / transcription: https://dev.to/abelharriman/from-raw-audio-to-searchable-text-an-engineering-guide-to-audio-denoising-vocal-separation-and-2ce9 and https://guissmo.com/blog/audio-alignment-using-huggingface-wav2vec2-models-1/ — index, 2026-11-02.
- Singing MFA study (off-the-shelf vs retrained on singing samples): https://drpress.org/ojs/index.php/jceim/article/download/19965/19545/24043 — index, 2026-11-02.
- SOFA singing aligner retrain + confidence <0.35 discard (VocalParse): https://arxiv.org/html/2605.04613v1 — index, 2026-11-02.
- ffmpeg setpts / atempo / variable-speed / minterpolate: https://ffmpeg-cookbook.com/en/articles/change-video-speed/ — opened and read 2026-11-02.
- Wav2Lip / SyncNet LSE-D/LSE-C definitions and ReSyncED values, 5-frame window, 0.05–0.1 s perceptibility: https://ar5iv.labs.arxiv.org/html/2008.10010 — opened and read 2026-11-02.
- ITU-R BT.1359 detectability (+45/−125 ms): https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows — index, 2026-11-02.
- Visemes, many-to-one phoneme mapping, homophenes: http://en.wikipedia.org/wiki/Viseme and https://graphsearch.epfl.ch/en/concept/315084 — index, 2026-11-02.
- MediaPipe Face Mesh (478 landmarks, CPU) and head-pose via landmarks/solvePnP: https://www.assemblyai.com/blog/mediapipe-for-dummies and https://readmedium.com/head-pose-estimation-using-python-d165d3541600 — index, 2026-11-02.
- PaddleOCR/EasyOCR video-text pipeline, interval sampling, 0.4 confidence floor example: https://deepwiki.com/overcrash66/video-translator/4.2-visual-text-translation-(ocr-pipeline) and https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/paddleocr-text-detection-video — index, 2026-11-02.
- Meyer AI music-video workflow (song first, black-frame audio, 15–20 s chunks, 3–4 s usable, 50 takes): https://www.thedaringcreatives.com/creator-stories/simonmeyer-director-ai-music-video-lip-sync/ — opened and read 2026-11-02 (sponsored Kling material; workflow evidence, not a benchmark).
- One-action prompting, negative-prompt model dependence: https://sceneos.io/kb/believable-human-movement/ and https://www.domoai.app/blog/image-to-video-prompt-one-action and https://lzyprompt.com/blog/negative-prompts-ai-video-guide/ — index, 2026-11-02.
- Red-team process (pinned inputs, reproducible findings, no self-certified fixes, regression on every release, per-category thresholds): https://www.aicassindra.com/blogs/llm_security/red_team_process.html and https://mlflow.org/articles/red-teaming-llm/ and https://owasp.github.io/DevSecOpsGuideline/2-Process/2-4-Test/2-4-6-AI-LLM-Application-Security-Testing/ — index, 2026-11-02.
- Pre-mortem / devil's advocate (Klein, prospective hindsight, groupthink): https://themindcollection.com/premortem-analysis/ and https://www.tempo.io/blog/premortem — index, 2026-11-02.
