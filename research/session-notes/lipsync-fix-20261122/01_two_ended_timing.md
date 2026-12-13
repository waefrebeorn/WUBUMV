# ANGLE A — Two-Ended Audio Timing Matching

**Question:** how do we measure *when each word is sung* on BOTH ends — the song
(the master grid) and each generated take — accurately enough that the swing
warp is built on truth instead of on Whisper's guesses?

**Verdict up front:** the current method's weak link is not the warp; it is
that *both* anchor sets come from Whisper cross-attention word timestamps,
the single least accurate timing source in the literature. The fix the
research converges on is a three-layer replacement:

1. **Forced alignment against the known lyric text** (not free transcription)
   on both ends — WhisperX / torchaudio MMS-FA now, MFA as the accuracy
   ceiling. This alone moves typical word-onset error from ~100–380 ms to
   ~20–55 ms on speech benchmarks, and — more important for us — turns the
   silent ~1 s sustained-note errors into *flagged low-confidence words*.
2. **A joint two-ended match** — forced-align both sides, then run a
   landmark-pinned DTW between the two vocal performances phrase by phrase.
   The one paper that does exactly this (speech↔singing, Sharma & Li 2019)
   measured a **47.5 % reduction in word-boundary error** over aligning each
   side independently.
3. **Per-word cross-correlation refinement** of the onsets inside ±250 ms
   windows — the only layer that gets below the aligners' 10–20 ms frame
   grid, and the layer that converts "offset" from a difference of two
   guesses into a direct measurement between the two signals.

Whisper stays — but only for *what* was sung (transcript, bad-word
detection). It stops being the clock.

---

## 1. Diagnosis: where the current swing method loses its milliseconds

Current method (Slopcannon skill, WORD-SYNC + SWING KEYFRAMES sections):
Whisper word timestamps on the song → `SONG_WORDS.json`; Whisper word
timestamps on each take's audio; offset = take word start − song word start;
offsets form the swing curve; phrase-level smooth warp lands the take's
words on the song's.

Every pain we already know maps to a measured property of that design:

| Known pain (house) | What the literature says |
|---|---|
| Word boundaries sloppy ±100–300 ms | Whisper word times are a cross-attention heuristic, not an alignment. Against hand-corrected boundaries: **mean abs error 100.8 ms, only 43 % of boundaries within 50 ms** [Align benchmark]. A production lyrics pipeline measured **p95 drift ±380 ms** for Whisper-large-v3 cross-attention [ECN]. |
| Sustained-note onsets jitter ~1 s | On prolonged vowels / reverb / dense mixes the attention distribution "flattens across hundreds of frames" and boundaries are misattributed **by up to 1,200 ms** [ECN]. This is a *silent* error — the timestamp still looks plausible. |
| Decoder invents words / stretches a "word" over seconds of noise | Free-running decoding has no constraint that the known lyric is what must be found. Forced alignment inverts this: the text is given, only the timing is unknown. |
| Take audio leads visible mouth 0.5–1 s | **Not fixable from the audio side** — it is an audio↔picture offset inside the generated take. Better audio anchors make it *measurable* per scene (current skill already shifts keyframes by a measured mouth offset); the measurement itself is Angle B/C territory. This angle's job is to make the audio end of that measurement exact. |

The structural point: today the swing offset for a word is the *difference
of two independent noisy estimates*, so errors add. Every technique below
either removes one noise source (forced alignment with known text) or
removes the subtraction entirely (direct take↔song matching).

---

## 2. Forced alignment — the big win

Forced alignment = given the audio and the *known* transcript, find when
each word/phoneme occurs. We always know the lyric text (the sheet is the
text authority), so free transcription is the wrong tool for timing on
both ends.

### 2.1 Accuracy numbers (speech benchmarks — singing degrades these, §5)

| Method | Word-boundary accuracy | Source |
|---|---|---|
| Whisper `word_timestamps=True` (cross-attention DTW) | mean abs err **100.8 ms**; 43 % within 50 ms; 85.4 % precision at 200 ms collar | [Align benchmark]; [Bain et al. via Forasoft] |
| WhisperX (Whisper + wav2vec2 CTC forced alignment) | mean abs err **53.5 ms**; 67 % within 50 ms; 93.2 % precision at 200 ms collar; TIMIT: 52.7 % of boundaries within 25 ms | [Align benchmark]; [Forasoft]; [Rousso et al. 2024 via SpeechData] |
| torchaudio MMS-FA (wav2vec2 CTC, `forced_align`) | TIMIT: 43.5 % of boundaries within 25 ms (weakest of the three on English speech; its strength is 1,130-language coverage) | [Rousso via SpeechData] |
| Montreal Forced Aligner 3.0 (Kaldi GMM-HMM) | **mean boundary error < 15 ms** across English/Japanese/Korean benchmarks; TIMIT: **72.8 % of boundaries within 25 ms** — best of the three | [MFA 3.0 paper]; [Rousso via SpeechData] |
| CTC with label priors (Huang et al., ICASSP 2024) | 12–40 % lower phoneme/word boundary error than standard CTC alignment; ~MFA-level on Buckeye | [Huang et al.] |

Frame grids set the floor before refinement: MFA works on 10 ms frames
[SpeechData]; wav2vec2-family models emit at a 20 ms stride [MMS port
writeup]. Nothing frame-based beats its own grid — that is what §4 is for.

### 2.2 CTC's systematic bias — small, known, correctable

CTC posteriors are "peaky": inside a human-labelled word, a median 67 % of
frames are labelled blank; the first character frame lands a **median
+33 ms after** the true start and the last character ends ~26 ms early
[Zolkepli review]. Practical consequence for us: wav2vec2/MMS word *onsets*
run systematically ~20–35 ms late. Either apply a constant onset advance
in that range (validate on our own material first — §7) or let the §4
cross-correlation pass absorb it, since it measures the actual energy
onset rather than the token span.

### 2.3 Tool-by-tool verdicts

- **WhisperX** — the natural first step: it wraps the faster-whisper we
  already run, then replaces Whisper's timestamps with a wav2vec2 forced
  alignment of the transcript [Forasoft; DEV shootout]. Alignment pass adds
  ~5–10 s per file on GPU-class hardware; on our CPU box it is the dominant
  cost but takes are ~10 s. Caveat: its alignment models are speech-trained
  (§5) and it cannot time words containing characters outside the alignment
  model's dictionary [SpeechData].
- **torchaudio MMS-FA** (`torchaudio.pipelines.MMS_FA` +
  `torchaudio.functional.forced_align`) — a clean, documented API that
  takes emissions + target tokens and returns token spans with scores
  [TorchAudio tutorial]. The per-token *scores* matter to us: they are a
  ready-made per-word confidence for keyframe weighting and bad-word
  detection. English accuracy is the weakest of the three aligners above,
  so use it as the second opinion / confidence cross-check, not the primary.
- **Montreal Forced Aligner** — the accuracy ceiling (<15 ms mean on
  speech) and the only one with a real *adaptation* story: it aligns,
  adapts to the speaker, and aligns again [SpeechData]. It is also the
  heaviest install (Kaldi stack) and its stock speech models struggle on
  singing until adapted (§5). Phase-2 tool, not the prototype.
- **CTC segmentation** (Kürzinger et al. 2020) — aligns a transcript
  through long, unsegmented audio using CTC emissions and returns
  *confidence scores per segment*, explicitly tolerating audio that
  departs from the transcript [CTC-Seg paper summary]. That tolerance is
  exactly the bad-word case: a take that sings the wrong word should come
  back as a low-confidence segment instead of a forced, wrong placement.
  Best used as the confidence layer over whichever aligner we adopt.
- **Gentle** — Kaldi-based, tolerates loose transcripts by marking words
  `not-found-in-audio`, but sees few updates (last Feb 2025) and has no
  singing evidence [SpeechData]. Skip.
- **aeneas** — synthesizes the text with TTS and DTW-aligns MFCCs; its own
  README states "Audio is assumed to be spoken: **not suitable for song
  captioning**," and it was not designed for word-level work [aeneas
  README]. The TTS→DTW design it embodies measured ~0.5 s mean error when
  tried for lyrics [Lee & Scott]. Skip.
- **NeMo Forced Aligner** — Viterbi over NeMo CTC models, English tested,
  CTM output [SpeechData]. A viable alternative to MMS-FA in the same
  class; no evidence it beats WhisperX/MFA for us. Skip unless the others
  disappoint.

### 2.4 Segment, don't align whole songs

Two independent findings say alignment error grows over long stretches:
the aligner survey notes "errors build up over long stretches" [SpeechData],
and the low-resource lyrics-alignment system that performs competitively
on full songs works by **spotting anchor words first, segmenting the
recording at the anchors, then running a second-pass alignment inside
each segment** [Demirel et al., ICASSP 2021]. Our material is already
phrase-shaped: align per line/phrase (song side: sheet line structure;
take side: the slot's lyric span), never whole-track in one pass.

---

## 3. Audio-to-audio DTW — matching the two ends directly

Forced alignment fixes each end against the text. DTW then matches the
two *performances* against each other, which is the literal "timing match
both ends" the user ordered.

### 3.1 The on-point result

Sharma & Li (Interspeech 2019) had our exact problem shape — two renditions
of the same lyric that must be put on one timeline. Their recipe:
forced-align **both** renditions, take the word boundaries as **landmarks**,
then run frame-level DTW between the two signals *in the neighbourhood of
the landmarks*. Result: **47.5 % reduction in word-boundary error** over
the forced-alignment baseline [Sharma & Li]. The lesson generalises:
independent alignments give you landmarks; the cross-DTW spends its
accuracy exactly where the landmarks are uncertain.

### 3.2 Feature choice — phonetic beats chroma for same-lyric matching

- **Chroma** captures harmony/melody. Two performances of the same lyric
  over *different* generated backing (our takes) may not share harmony
  frame-by-frame; chroma is the right feature for coarse structure
  (verse/chorus location), the wrong one for word timing.
- **MFCC** is the classic middle ground (aeneas, early lyrics systems) —
  carries phonetic content, cheap, and what scipy/numpy can produce with
  no neural install.
- **Phonetic posteriorgrams (PPG)** — per-frame phoneme probabilities from
  a CTC acoustic model (the same emissions WhisperX/MMS already compute).
  For singing alignment specifically, the best real-time system found the
  optimal feature is a **combination of chromagram + PPG** — chroma for
  melody, PPG for phonetics [Park et al., ICASSP 2024]. If we already run
  a wav2vec2 aligner, the PPG is free: reuse its emissions as the DTW
  feature on both ends, cosine distance.
- DTW over PPGs is also what the TASLP joint alignment/separation work
  builds on (DTW-attention over phoneme information), because phoneme
  sequences are what the two renditions actually share [Schulze-Forster
  et al.].

### 3.3 Variants and parameters that matter

- **Subsequence DTW** — a take often covers only part of a line, or starts
  mid-line. `librosa.sequence.dtw(..., subseq=True)` aligns the short
  sequence to its best-matching stretch of the long one and returns the
  matching function [librosa docs]. dtw-python additionally offers
  open-begin/open-end partial matches [dtw-python]. Use subsequence/open-end
  mode whenever the take's span inside the song line is not guaranteed.
- **Sakoe-Chiba band** — constraining the path to a band around the
  expected diagonal is what keeps DTW from "explaining" a wrong word with
  a wild warp. librosa: `global_constraints=True, band_rad=…` (radius as a
  fraction of the shorter sequence) [librosa docs]; dtw-python:
  `window_type="sakoechiba", window_size=…` in frames. With landmarks from
  §2, the band should be set from the *landmark disagreement* (±0.25–0.5 s),
  not from a global fraction.
- **Step patterns / slope limits** — dtw-python's `symmetric2` (the usual
  default) permits local slope between 0.5× and 2× — which happens to be
  exactly our warp-cap band. A path that needs slope outside the caps is
  telling us the span is structural/bad-word, in DTW language [dtw-python].
- **FastDTW** — multilevel approximation, linear time/space, empirically
  near-optimal paths; the `radius` parameter trades accuracy for speed
  [Salvador & Chan]. At our scale (phrases of 2–10 s at 10–20 ms hops →
  ≤1,000 frames per side) exact DTW is a ≤10⁶-cell matrix — trivial.
  FastDTW only matters if we ever align whole songs frame-by-frame.
  **Recommendation: exact DTW, always, at phrase scale.**
- **Hop size is the resolution floor.** 512 samples @ 22.05 kHz = 23 ms
  frames quantise the path to 23 ms. For word work use 10 ms hops
  (160 samples @ 16 kHz) on PPG/MFCC features.

### 3.4 What DTW cannot do

Naive audio-to-audio DTW on MFCCs between a *synthesised* rendition and
the real vocal measured ~0.5 s mean error [Lee & Scott] — DTW alone, with
a weak feature and no landmarks, is a coarse tool. It earns its place
*after* forced alignment, inside landmark neighbourhoods, on phonetic
features. Ordered that way, the measured gain is the 47.5 % above, not
the 0.5 s.

---

## 4. Onset refinement — cross-correlation and energy gating

The aligners quantise to 10–20 ms frames and CTC onsets carry the ~+33 ms
late bias (§2.2). The final layer measures the onset directly from the
waveforms:

1. **Per-word slice cross-correlation.** For each word, cut the slice
   [onset − 250 ms, onset + 250 ms] from both vocal stems at the aligned
   positions and cross-correlate. Waveform-level correlation between two
   *identical* events is sample-accurate — that is how every multicam /
   dual-recorder sync tool works, reporting the offset "to the individual
   sample" [OrchidLines; Kammerl et al.]. Our two ends are *different*
   performances, so raw-waveform correlation is weaker; the robust forms
   are (a) **GCC-PHAT** (phase-transformed correlation, the standard
   TDOA method, insensitive to EQ/reverb differences between the two
   signals) and (b) correlating **onset/envelope features** instead of
   samples — the Google multi-signal sync study found feature-domain
   correlation (spectral flatness best, ahead of energy and zero-crossing
   rate) with outlier rejection is what survives real-world audio
   [Kammerl et al.]. `scipy.signal.correlate` on band-passed stems or on
   RMS-novelty curves is a zero-install implementation — scipy is already
   on this VM.
2. **Where it works / where it refuses.** Consonant-initial words
   (plosives /p t k/, fricatives /s f ʃ/) have a sharp energy attack that
   correlates cleanly → expect refinement to ~5–20 ms. Vowel-initial,
   legato words have no attack; the correlation peak is flat and the
   refinement must **reject itself** (peak-prominence threshold) and keep
   the forced-alignment value. A refinement layer that sometimes says
   "no opinion" is a feature: those words were never measurable at sample
   scale anyway.
3. **RMS/energy gating as a lie detector.** The production lyrics pipeline
   pairs every aligned span with an RMS check (span rejected/marked if its
   energy is below a silence threshold, −42 dBFS in their code) to kill
   silence-hallucinated placements [ECN]. We already hand-adjudicate
   Whisper's invented tail words; an RMS gate over each aligned word span
   on the *stem* automates that adjudication.
4. **Vibrato-safe onset verification — SuperFlux.** Sung onsets hide under
   vibrato: plain spectral flux fires false onsets all through a vibrato
   note. SuperFlux (log-frequency spectral flux + maximum-filter trajectory
   tracking) cut false positives by up to 60 % on operatic solo voice
   without losing true onsets [Böck & Widmer, DAFx-13]. Use its detection
   function (available via madmom / essentia implementations) as the
   *verification* signal: an aligned word onset with no SuperFlux peak
   within ±100 ms is suspect; a strong peak 80 ms earlier than the CTC
   onset is evidence for the §2.2 bias correction on that word.

---

## 5. The singing problem — read this before trusting any number above

Every accuracy figure in §2 was measured on **speech**. Singing is a
different acoustic regime, and the literature is blunt about it:

- GMM-HMM aligners of the MFA family "do not work well on mixed singing
  voice" [Schulze-Forster et al., TASLP 2021].
- MFA on singing specifically: the stock open-source speech models
  struggle with sung pronunciation and pitch range; a model *trained/
  adapted on singing data* improved significantly — feasibility confirmed,
  but adaptation is the difference [Liu 2024].
- Text→audio lyrics alignment on full polyphonic mixes (the hardest form
  of the problem) sits at **0.35 s mean error** for a strong dedicated
  system, and older systems degraded from 0.67 s (a cappella) to 10.14 s
  (strongly polyphonic) [Stoller et al. via ResearchGate; MIREX task].
  Line-level systems measured 0.94–1.40 s average error [DAFx; EURASIP].

Why our problem is *easier* than those numbers: we never align text to a
raw commercial mix as the primary operation. We align (a) a known text to
a *separated vocal stem*, and (b) two vocal performances to *each other*.
Both operations are the ones the literature shows working at the tens-of-ms
scale. But the honest expectation for speech-trained aligners on AI-sung
vocals is **degraded from the speech numbers** — plan on validating on our
own takes (§7) and treat §2's table as the ceiling, not the promise.
Realistic planning figure: **median word-onset error 30–60 ms, p95
100–150 ms** on sung takes after the full pipeline, vs today's
~100–300 ms typical with ~1 s outliers — with the outliers converted into
flagged low-confidence words instead of silent misses.

### Vocal separation — helps, with a gate

- The low-resource lyrics-alignment study ran the first controlled
  comparison of separation algorithms for alignment/transcription and
  highlights source separation as important for good performance on
  polyphonic material [Demirel et al.]. Practitioner ASR pipelines
  converge on the same design: separate → normalise → VAD → recognise
  [Tomoda]. The production lyrics pipeline puts MDX-Net separation
  *first*, before CTC alignment [ECN].
- **But it can backfire:** on a difficult archival recording, a Demucs
  vocal stem made transcription *worse* (27 vs 12 errors) — separation
  removed parts of the voice and left artifacts the recogniser heard as
  words; the author's advice is to transcribe the original first, try the
  stem, keep whichever reads better [iamtypist test].
- **House rule that follows:** separate both ends (Demucs `htdemucs`
  two-stem vocals, or UVR MDX), run the aligner on the stem, and *keep
  the mix path as a fallback decided by alignment confidence*, not by
  habit. Verify final onsets against the original mix's RMS (§4.3) so
  separation artifacts (bleed transients, musical noise) can't invent an
  onset the mix doesn't have. Cost note: Demucs on CPU took ~42 s for a
  ~3 min recording on a desktop [iamtypist test]; on this VM budget
  minutes per song (once per project) and seconds-to-a-minute per 10 s
  take. Separation is a per-project + per-take preprocessing step, not
  an inner-loop operation.

---

## 6. Recommended pipeline (ordered, with tools and parameters)

Environment reality (checked on this VM 2026-11-22): CPU-only, faster-whisper
+ numpy + scipy already installed; **no torch, librosa, demucs, or aligner
installed yet**. Steps are ordered so the cheapest installs come first and
every step is independently adoptable.

**Step 0 — Demote Whisper to transcript duty.**
Keep faster-whisper exactly as now for: take transcript (what was sung,
wrong/missing/repeated-word detection against the sheet) and song
verification. **Stop using its word timestamps as anchors.** Its segment
boundaries remain useful as ±1 s coarse windows for Step 2 chunking.

**Step 1 — Separate vocals, both ends (once per song; per take).**
Demucs `htdemucs`, `--two-stems=vocals`, on the song (once per project)
and on each take's audio. Keep `mix` and `stem` versions of everything;
all later steps record which one they consumed.

**Step 2 — Forced-align both ends against the sheet text.**
Primary: **WhisperX** (reuses our faster-whisper; wav2vec2 alignment).
Chunking: per lyric line/phrase, using sheet line structure (song) and
the slot's lyric span (take) — never whole-track. Inputs: vocal stem
first; if mean alignment confidence for a phrase is low, retry that
phrase on the mix and keep the better-scoring result (§5 gate).
Outputs, per word: start, end, aligner score →
`SONG_WORDS_FA.json` (song side) and per-take `words_fa.json`.
Cross-check: **torchaudio MMS-FA** on the same chunks; where the two
aligners disagree by >80 ms on a word, mark the word CONTESTED (it goes
to Step 4 with a wider window, and is excluded from keyframes until
resolved). Apply no CTC bias correction yet — measure it in §7 first.

**Step 3 — Landmark DTW between the two performances (per phrase).**
Features: the wav2vec2 emission posteriors (PPG) from Step 2 on both
ends, cosine distance, 10–20 ms hop (native emission stride is 20 ms;
accept it here — Step 4 goes finer). Implementation: `dtw-python`,
`step_pattern="symmetric2"`, Sakoe-Chiba window sized to the landmark
disagreement (default ±400 ms), open-end mode when the take's span in
the line is partial. Pin the path through agreed landmarks (words where
Step 2's two ends already agree within 40 ms). Output: a dense
take-time → song-time map per phrase + a per-word refined offset.
Where landmarks agree everywhere, skip DTW for that phrase (agreement
is already the measurement).

**Step 4 — Per-word onset refinement by cross-correlation.**
For each word not already sample-anchored: slices of ±250 ms around the
Step 2/3 onset in both stems; GCC-PHAT (or RMS-novelty correlation as
the no-torch fallback) via `scipy.signal`; parabolic interpolation of
the correlation peak for sub-sample lag. Accept the refinement only if
peak prominence passes a threshold (tune in §7; start: peak ≥ 3× the
median absolute correlation in the window); otherwise keep the Step 2/3
value and tag the word `onset:soft`. Simultaneously run the RMS gate:
any aligned word whose stem RMS sits below −42 dBFS across its span is
flagged `silent-span` → bad-word candidate regardless of transcript.

**Step 5 — Rebuild the swing curve from confidence-weighted keyframes.**
Keyframes = word onsets after Steps 2–4, each carrying a confidence
(aligner score × agreement × refinement status). High-confidence words
anchor the phrase warp exactly as today (phrase-level smooth warp, V4
law unchanged). Low-confidence / CONTESTED / silent-span words are
**excluded from the keyframe set** and their timing is interpolated from
neighbours — today they silently poison the curve. Bad-word rule gains a
second, independent trigger: forced-alignment confidence + CTC-style
segment confidence, alongside the Whisper transcript disagreement we
already use.

**Step 6 — Arithmetic verification of the finished warp.**
The warp is a known function (phrase factors/ramps). Apply it to the
take's Step-2 word times mathematically and compute the residual offset
of every word against the song grid: report per-phrase RMS and p95
residual. This is free (no re-render, no re-transcription) and produces
the number Angle D's sync gate needs. Residual p95 > ~120 ms on a phrase
= the phrase's warp is built on sand; route it to take-swap / structural
treatment per existing law, *before* assembly.

**Phase 2 (after the prototype proves the shape) — MFA as primary.**
Install MFA, adapt on a small hand-checked set of our own sung takes
(the singing-adaptation result [Liu 2024] says this is where its <15 ms
speech-class accuracy becomes reachable on singing), and A/B it against
WhisperX on the §7 ground truth. Also revisit the label-priors CTC
models (TorchAudio recipe [Huang et al.]) if CTC peakiness proves to be
our dominant residual error.

---

## 7. What changes in our swing method — step by step

| Current step (skill) | Replacement | Expected gain |
|---|---|---|
| Song word times from Whisper `word_timestamps` → `SONG_WORDS.json` | **Step 2**: forced alignment of the sheet text to the separated song stem → `SONG_WORDS_FA.json` | Grid error from ~100 ms mean / ±380 ms p95 (with ~1 s outliers) to aligner-class ~20–55 ms typical; outliers become low-confidence flags |
| Take word times from Whisper transcription timestamps | **Step 2** on the take's stem, aligned to the slot's known lyric span (no free decoding for timing) | Same class of gain; take-side decoder inventions can no longer create phantom anchors |
| Offset = take Whisper start − song Whisper start (difference of two noisy estimates) | **Step 3** landmark DTW between the two performances + **Step 4** per-word cross-correlation | The two-ended match measured at −47.5 % boundary error vs independent alignment [Sharma & Li]; consonant onsets refined to ~5–20 ms, below every frame grid |
| Swing keyframes: every word, equal weight | **Step 5**: confidence-weighted keyframes; low-confidence words interpolated, not anchored | The curve stops being dragged by the worst-measured words — today the least reliable words have the same vote as the best |
| Bad-word detection: Whisper transcript disagreement only | Add FA confidence + RMS silent-span gate (**Steps 2/4**) as independent triggers | Catches the class Whisper can't: right words, wrong/absent energy; and words Whisper hallucinated into noise |
| Mouth-lag scene shift: measured against Whisper anchors | Same mechanism, measured against Step 2–4 anchors | The shift itself was never the problem; its *measurement* was ±100–300 ms noisy. Now measured against ~30–60 ms anchors |
| Post-warp gates re-run on output (transcribe the master, eyeball) | **Step 6** arithmetic residual report per phrase (RMS/p95) before assembly | A computable sync number per phrase, produced for free from data already on disk |
| Warp execution: phrase-level smooth warp, caps (never slow past 2×) | **Unchanged** — that is Angle B's territory; nothing here loosens or tightens the caps | — |

**What does NOT change:** the sheet stays the text authority; the song
stays the timing authority (its grid is now just measured properly);
per-word data still *places phrases* rather than chopping words (V4 law);
bad-word montage cuts, beat-grid hint layer, and the warp caps all stand.

---

## 8. Prototype first — the experiment that settles it

Do not rebuild the pipeline on literature numbers measured on speech.
One session, one already-delivered project with known sync pain:

1. **Ground truth:** pick 3 takes + their song spans. Hand-mark ~30 word
   onsets per take from waveform + spectrogram (consonant attacks are
   visible; mark only words you can defend) → `truth.json`.
2. **Baseline cell:** current Whisper offsets vs truth → median + p95
   absolute onset error. (Expect ~100–300 ms / ~1 s.)
3. **Cell B:** `pip install whisperx` (pulls torch — the one heavy
   install), forced-align both ends on the **mix**. Measure.
4. **Cell C:** + Demucs stems, align on stems. Measure. (Also settles the
   §5 separation gate for our material specifically.)
5. **Cell D:** + Step 4 scipy cross-correlation refinement (scipy is
   already installed; an afternoon of code, no new deps). Measure.
6. **Adoption rule:** adopt the cheapest cell reaching **median ≤ 50 ms
   and p95 ≤ 120 ms** on sung takes. If Cell B already reaches it, Steps
   3–4 become phase 2. If no cell reaches it, the bottleneck is the
   speech-trained aligner on singing → MFA + adaptation (§6 Phase 2)
   becomes the prototype instead.
7. Also record from the same runs: the empirical CTC onset bias on our
   material (mean signed error of aligner onsets vs truth) — that number
   decides whether a constant onset advance belongs in Step 2.

Deliverable of the prototype: the 4-cell error table on *our* audio.
Every later argument about this pipeline should cite that table, not
this memo.

---

## 9. Failure modes to design against

- **Aligner force-fits wrong words.** Forced alignment *must* place the
  given text somewhere; a take that sings a different word will still get
  a timestamp. Defence: per-word scores + the Whisper transcript as an
  independent witness + RMS gate. A word all three dislike is a bad word,
  however good its timestamp looks.
- **Separation artifacts invent onsets.** Drum bleed transients in the
  stem can look like consonant attacks to Step 4. Defence: verify
  accepted onsets against the original mix (§5).
- **Legato/vowel-initial words have no measurable onset.** The pipeline
  must let Step 4 abstain and Step 5 interpolate. Forcing sample-level
  precision where the signal doesn't contain it manufactures error.
- **Repeated hooks.** Identical lyric lines recur; chunking by line +
  landmark pinning keeps DTW from sliding a take's hook onto the song's
  *other* hook occurrence. (The skill already treats hooks as the weakest
  anchors; Step 2's per-line chunking is the structural fix.)
- **CPU cost creep.** WhisperX + Demucs on this CPU-only VM is minutes
  per song and noticeable per take. The pipeline is per-take batch work,
  not interactive — acceptable — but Step 3/4 must stay cheap (they are:
  numpy/scipy on ≤10 s phrases) so the expensive neural passes run once
  per audio file, ever, with results cached in the project `work/swing/`
  directory next to the existing swing tooling.

---

## Sources

- Bain et al., WhisperX (2023), accuracy summary — https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/whisperx-diarization-word-level-timestamps
- Hand-corrected boundary benchmark (Whisper 100.8 ms / WhisperX 53.5 ms) — https://desertant.com/models/align/
- McAuliffe et al., Montreal Forced Aligner and the state of speech-to-text alignment in 2026 (mean boundary error < 15 ms) — https://arxiv.org/abs/2606.18466
- Rousso et al. 2024 comparison (TIMIT within-25 ms: MFA 72.8 %, WhisperX 52.7 %, MMS 43.5 %), tool survey, Gentle/aeneas status — https://www.speechdata.ai/blog/forced-alignment-speech-data
- Huang et al., Less Peaky and More Accurate CTC Forced Alignment by Label Priors, ICASSP 2024 — https://arxiv.org/abs/2406.02560v2
- Zolkepli, Where Words Begin and End (CTC blank bias: +33 ms / −26 ms medians) — https://www.themoonlight.io/en/review/where-words-begin-and-end
- Kürzinger et al., CTC-Segmentation of Large Corpora (arXiv:2007.09127), summary — https://hypepaper.app/analyses/0457652e-768d-4df8-a2ad-53783e6ade0f
- TorchAudio CTC forced alignment API tutorial (MMS_FA, `forced_align`, token scores) — https://docs.pytorch.org/audio/2.3.0/_sources/tutorials/ctc_forced_alignment_api_tutorial.rst.txt
- Sharma & Li, A Combination of Model-Based and Feature-Based Strategy for Speech-to-Singing Alignment, Interspeech 2019 (−47.5 % boundary error) — https://www.isca-archive.org/interspeech_2019/sharma19_interspeech.html
- Demirel, Ahlbäck & Dixon, Low Resource Audio-to-Lyrics Alignment from Polyphonic Music Recordings, ICASSP 2021 (anchor spotting + segmented second pass; separation comparison) — https://webspace.eecs.qmul.ac.uk/s.e.dixon/pub/2021/DemirelAhlbaeckDixon-ICASSP2021-preprint.pdf
- Schulze-Forster et al., Phoneme Level Lyrics Alignment and Text-Informed Singing Voice Separation, IEEE/ACM TASLP 2021 (GMM-HMM poor on mixed singing) — https://perso.telecom-paristech.fr/grichard/Publications/2021_05_TASLP_preprint.pdf
- Liu, Research on the Recognition and Application of Montreal Forced Aligner for Singing Audio, 2024 (stock MFA struggles on singing; singing-trained MFA improves) — https://drpress.org/ojs/index.php/jceim/article/download/19965/19545/24043
- Park et al., A Real-Time Lyrics Alignment System Using Chroma and Phonetic Features, ICASSP 2024 (chroma + PPG optimal combination) — https://arxiv.org/abs/2401.09200
- Stoller et al., Word-Level Lyrics-Audio Synchronization Using Separated Vocals (0.35 s SOTA mean; 0.67 s a cappella → 10.14 s polyphonic degradation) — https://www.researchgate.net/publication/317723316_Word_level_lyrics-audio_synchronization_using_separated_vocals
- MIREX Lyrics-to-Audio Alignment task (task definition, datasets) — https://music-ir.org/mirex/wiki/2024:Lyrics-to-Audio_Alignment
- Lee & Scott, lyric-audio sync via synthesized speech + DTW on separated vocals (~0.5 s mean error) — https://people.cs.vt.edu/sangwonlee/lyric-audio-sync/
- librosa `sequence.dtw` documentation (subseq mode, Sakoe-Chiba `band_rad`, step weights) — https://librosa.org/doc-playground/0.9.0/_modules/librosa/sequence.html
- dtw-python package (step patterns, windowing, open-begin/open-end partial matches) — https://pypi.org/project/dtw-python/1.1.12/
- Salvador & Chan, FastDTW: Toward Accurate Dynamic Time Warping in Linear Time and Space — https://www.researchgate.net/publication/220571483_Toward_accurate_dynamic_time_warping_in_linear_time_and_space
- Böck & Widmer, Maximum Filter Vibrato Suppression for Onset Detection (SuperFlux), DAFx-13 (false positives −60 % on operatic voice) — http://www.cp.jku.at/research/papers/Boeck_Widmer_DAFx_2013.pdf
- Kammerl et al., Temporal Synchronization of Multiple Audio Signals (feature cross-correlation sync; spectral flatness best) — http://static.googleusercontent.com/media/research.google.com/en/us/pubs/archive/42193.pdf
- Sample-accurate cross-correlation sync, practitioner tool — https://orchidlines.com/tools/audio/sync.html
- Production lyrics-sync pipeline (MDX-Net → MMS-FA CTC, Sakoe-Chiba trellis, RMS −42 dBFS gating, self-reported p95 table) — https://ecn-apps.com/pages/articles/real-time-lyrics-synchronization-forced-alignment-architecture.html
- Separation-as-ASR-preprocessing pipeline design — https://tomodahinata.com/en/blog/source-separation-asr-preprocessing-whisper-accuracy
- Separation backfire test (Demucs stem 27 vs 12 errors on archival audio) — https://iamtypist.dev/blog/transcribe-song-lyrics
- aeneas README ("not suitable for song captioning"; word-level not its design) — https://raw.githubusercontent.com/readbeyond/aeneas/master/README.md
- Wagner & Zusag, Noise-Robust Forced Alignment for Spontaneous Speech (word-boundary MAE 20.6 ms Buckeye; catastrophic >200 ms errors 2.7× rarer than MFA) — https://arxiv.org/html/2610.22583v1
