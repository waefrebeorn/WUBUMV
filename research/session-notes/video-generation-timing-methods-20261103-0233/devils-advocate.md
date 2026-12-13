# Devil's-advocate pass against the video-generation timing research
## Date: 2026-11-03 | Status: adversarial review of `report.md` (same research dir)
## Method note
This note attacks the research report's load-bearing claims; it does not re-measure
any MV-2 take. All v5/v6 numbers quoted below are the project's own audit figures
(as reported to this review: `V6_TIME_RATIO_AUDIT.md`, `WORD_MATCH_V5.json`,
`SONG_WORDS_BASE.json`), not fresh measurements. No video was generated, and the
MV-2 project folder, takes, masters, vehicles, and repo ledgers were not touched.
Sources are web search results from this pass; vendor documentation outranks
secondary guides, and secondary guides outrank blog folklore throughout.

## Verdict up front
- **Pass 1 (pacing words don't move timing): PARTLY SUSTAINED, and it is the
  most dangerous finding.** Tempo words move overall energy/pace directionally,
  but nothing found shows they can compress a sung line's vocal span by the
  2–3.4x that v6 volley 1 demands. The pacing axis survives only as a
  hypothesis to A/B-test, not as a production method.
- **Pass 2 (timing is model-internal and uncontrollable): FAILS in its absolute
  form, SURVIVES in its narrow form.** Documented steering mechanisms exist
  (duration parameters, Pikaframes transitions, Kling per-shot durations,
  Seedance 2.5 integer-second timestamps, audio-driven lip-sync), but none of
  them steers *word* timing inside a single text-to-video shot. The narrow
  claim — word timing inside one T2V shot is model-internal — stands.
- **Pass 3 (ratios are transcription artifacts): FAILS for the extreme cases,
  PARTLY SUSTAINED at the margins.** Raw Whisper timestamps really are too
  unreliable for word-level claims, but no plausible transcription error moves
  a 0.30x or 0.49x line ratio into the 0.80–1.25 band, and it cannot create
  49.56s of frozen picture. The band rule survives at *line* level; per-word
  warp statistics do not survive as precise evidence.

## Pass 1 — "Pacing words don't move generator timing"

### Claim attacked
The v6 plan's pacing axis: adding one pacing sentence ("brisk, clipped
delivery" / "slow, held notes") to a vehicle will move a take's vocal span into
the 0.80–1.25 band — e.g. S13 from a 5.10s take span to ~1.5s, S23 from 3.74s
to ~1.38s, S05 from 4.38s to ~1.92s, S10 from 7.22s to ~3.18s, S16 from 6.20s
to ~3.02s. Those are compressions of 2.05x (S16) to 3.40x (S13), not nudges.

### Strongest counter-evidence FOR pacing words (what the attack must beat)
- Tempo words are a real, widely evidenced *directional* lever. Slow-motion
  guidance is consistent: "slow motion comes from the words, not from a
  frame-rate setting"; name one moving subject, lock/slow the camera, use one
  tempo family per prompt. Sources:
  https://cortexdigitalhub.com/blog/slow-motion-ai-video-prompts/ and
  https://creatide.ai/blog/ai-video-slow-motion-why-clips-look-too-slow-and-how-to-fix-it
- Diffusion models have a documented bias toward gradual motion (large
  frame-to-frame change raises artifact risk, so "safer gradual pacing becomes
  the unwanted default"), which implies the reverse lever exists: specifying
  pace clearly should move the model off its slow default. Source:
  https://creatide.ai/blog/ai-video-slow-motion-why-clips-look-too-slow-and-how-to-fix-it
- Practitioner side-by-side: "Speed words beat style words. 'Steady pace' or
  'sudden' changes the result more than extra adjectives." Source:
  https://dev.to/vidlarkai/comparing-ai-video-models-side-by-side-what-i-learned-planning-one-prompt-through-veo-kling-and-1jdm
- Prompt guides for Kling treat beat/timeline structure as a real input
  ("Beat 0-4s: …", "Beat 4.5s: SFX: … will sync a sound to an action"),
  showing that time-ordered, paced language is not pure noise. Source:
  https://hackernoon.com/one-script-five-dialects-how-to-turn-a-screenplay-into-ai-video-prompts-for-any-tool

### Strongest counter-evidence AGAINST pacing words (the attack's case)
- **Magnitude gap — the killer.** Nothing found quantifies a tempo word as a
  2x, let alone 3.4x, change in a *sung line's* duration. The guides talk
  about "stretching the action", "gentler pace", "cleaner real-time action" —
  tens-of-percent energy shifts, not a clock. S13 needs its line delivered
  3.4x faster than its v5 take; no source supports a word doing that.
- **No vendor documents a word-to-seconds mapping.** The research report's
  folklore table (§4.2) stands on this point for T2V: "brisk / clipped / held /
  lingering will stretch or compress a *specific word*" is unproven at word
  level, and second counts in prompts are folklore. This pass found no vendor
  doc contradicting that for single-shot T2V.
- **Stochastic onset variance swamps the nudge.** The report (§4.3) notes
  multiple takes of the *same* prompt start the line at different points.
  If same-prompt variance is already large, a one-word pacing change cannot
  be credited with a measured span change from a single reroll — the v6
  post-fire gate (one fresh take, measure once) cannot distinguish "pacing
  worked" from "this take happened to be faster."
- **The slow-motion guides themselves disclaim precision.** QuestStudio's
  proposed "finishes early in the shot" test prompt is explicitly "not a
  timing guarantee"; Creatide's fixes are framed as choosing "the next useful
  experiment", not as controls. Source:
  https://queststudio.io/blog/fix-ai-video-slow-motion

### What survives
- Pacing words survive as a **directional tendency**: one tempo family per
  prompt, early in the prompt, one action, locked camera. They do not survive
  as a **clock**: they cannot be relied on to land a specific line span.
- The honest mechanism behind any volley-1 "success" would most plausibly be
  **selection variance** (a new random take happens to be faster) plus **line
  shortening/splitting** (less to say = less time), not the pacing adjective.

### What it changes about the v6 plan
1. **Demote the pacing sentence from method to hypothesis.** Volley 1 should
   be run as the report's own test A4 (tempo word, single family, separate
   batches, ≥4 takes per cell) — not as six single rerolls expected to pass.
   A single take inside the band proves nothing about the pacing word; a
   batch shift in the expected direction would.
2. **Do not let a pacing reroll be the only change.** The variables that can
   actually move a span 2–3x are: a shorter/split line (fewer words), a
   different duration parameter, and selection over many takes. If volley 1
   fires one take per scene, a miss tells you nothing and a hit tells you
   almost nothing.
3. **Keep the 0.80–1.25 band as a *selection* criterion, not as a
   *prompting* promise.** The band judges takes; it does not follow from
   pacing words.

## Pass 2 — "Timing is model-internal and uncontrollable"

### Claim attacked (strongest version)
Duration and word timing inside a generated clip are decided by the model, not
steerable by any documented parameter, modality, or prompt technique. If true,
the whole v6 approach (reroll until the timing is right) is a lottery, and
the only honest fixes are outside generation (edit, audio lip-sync, or a
different tool).

### Strongest counter-evidence (mechanisms that DO steer timing)
These are documented, and each one narrows — but does not kill — the claim:
- **Total duration parameter (documented, exact).** Every surveyed API
  exposes discrete durations (Veo 4/6/8s, Kling up to 30s, MiniMax H3 4–15s,
  Seedance up to 30s). Total length is steerable; interior timing is not.
- **Pika Pikaframes per-transition durations (documented parameter).**
  `transition_durations_s`, 1–10s per transition — a real timetable, but for
  image-to-image transitions, not words.
- **Kling per-shot durations — CORRECTION TO THE REPORT.** The report (§1.2,
  §2.1) says no published per-shot second allocation was found for Kling
  multi-shot. This pass found the opposite on current surfaces:
  - Kling 3.0's `multi_prompt` field takes an ordered list of beats, each
    with its own prompt *and its own duration in seconds*, rendered as one
    continuous shot; one secondary test reports the output at 12.04s for a
    4+4+4s beat list — "exactly the sum of the three beats". Source:
    https://www.krea.ai/blog/kling-3-0-api-access-guide-pricing-code-examples-for-multi-shot-ai-video
  - Kling 4.0's guide templates label shots with clock ranges
    ("SHOT 1 — 0:00–0:03", "SHOT 2 — 0:03–0:06") and say each shot gets one
    primary idea. Source:
    https://lumalabs.ai/learning-center/articles/kling-4-complete-guide
  - An independent Kling O3 test reports cuts at 1.96s and 4.0s against
    asked 2s and 4s — near-exact *shot-cut* placement. Source:
    https://fuser.studio/articles/kling-o3-prompt-guide
  - Caveat: these are *shot* boundaries, not word boundaries, and
    availability depends on the endpoint (official Kling API vs hosted
    surfaces). The report's "unverified" verdict is too strong for Kling
    3.0/4.0 as of late 2026, but the correction does not reach word timing.
- **Seedance 2.5 integer-second timestamps — CORRECTION TO THE REPORT.**
  The report (§1.2) says no tool documents a timestamp syntax. Seedance 2.5's
  vendor prompt guide does: integer-second timestamps in interval, time-point,
  and relative styles ("0-3 seconds… 3-7 seconds…", "at the 2-second mark").
  Multiple secondary guides confirm it, and all agree on the limit: timestamps
  are whole-second *beats*, "do not guarantee frame-exact cuts", and a beat
  "can land a few tenths early or late". Sources:
  https://ofox.ai/blog/how-to-use-seedance-2-5-prompts-timestamps-cost-2026/ ,
  https://blog.laozhang.ai/en/posts/seedance-2-prompt-guide ,
  https://www.seeddance.io/blog/seedance-2-5-timestamp-prompts ,
  https://www.screenweaver.ai/blog/prompting-seedance-guide
  Note Seedance 2.0 explicitly warned the opposite ("support for precise
  timing is unstable") — the 2.5 change is real but version-specific.
- **Audio-driven lip-sync (documented, exact by construction).** HeyGen
  Audio-to-Video: output length follows the audio (up to 30 min); Runway
  Lip Sync: uploaded audio onto video (up to 45s). Where audio drives the
  mouth, timing is not model-internal at all — the audio *is* the timeline.
  This is outside the pipeline's current T2V-only constraint, which is
  exactly why the constraint matters.
- **Performance capture.** A driving video's timing transfers to the
  character (Runway Act-Two, Kling Motion Control). Timing = the
  performance, not the prompt.

### Strongest evidence FOR the claim (the narrow version)
- Research on video diffusion transformers: temporal dynamics are "only
  indirectly influenced through conditioning or training dynamics, rather
  than being modeled as explicit, independently controllable variables",
  and making time editable requires extending the model with an explicit
  temporal module — i.e. it is an architecture change, not a prompt trick.
  Source: https://arxiv.org/html/2606.10183 (preprint proposing such a
  module; not a shipping tool — cited for the diagnosis, not as a product).
- No surveyed vendor documents a *word*-level timing parameter for T2V.
  Kling multi-shot times shots; Seedance 2.5 times whole-second beats;
  Pikaframes times transitions. None times a sung word.

### What survives
- **Absolute version: DEAD.** Timing is steerable at the levels of total
  duration, shot/beat boundaries (Kling, Seedance 2.5), transitions
  (Pikaframes), and — decisively — by audio input.
- **Narrow version: SURVIVES INTACT.** Inside one text-to-video shot, with
  no audio input, no keyframe timeline, and no per-shot structure, word
  timing is model-internal and uncontrollable. That narrow version is
  precisely the pipeline's current constraint — which is why the report's
  conclusion ("the edit is the timing tool, generation only has to deliver a
  usable performance window") still holds for T2V-only work.

### What it changes about the v6 plan
1. **The T2V-only constraint is the binding constraint, not the pacing
   vocabulary.** If v6 keeps failing the band under T2V-only, the honest
   escalation ladder is: (a) per-shot/beat structure on a tool that supports
   it (Kling multi-shot, Seedance 2.5 timestamps) — helps shot placement,
   not words; (b) audio-driven lip-sync — the actual word-timing fix;
   (c) performance capture. Each step needs its own go-ahead, since (b) and
   (c) leave the current modality constraint.
2. **Correct the report in two places** (do not silently rely on the old
   wording): §1.2 "no published per-shot second allocation" (Kling) and
   §1.2 "no tool documents a timestamp syntax" (Seedance 2.5). Both
   corrections are beat/shot-level only and do not change the word-timing
   verdict.
3. **Verify against the pipeline's actual generation tool.** The report
   surveys many tools; the v6 rerolls use one media tool whose parameter
   surface (duration options, keyframes, multi-shot, audio input) was not
   pinned in the report. "Uncontrollable" is tool-relative: if that tool
   exposes Kling-style multi-shot or Seedance-style timestamps, shot-level
   steering is available; if it is plain T2V, the narrow claim applies
   in full.

## Pass 3 — "Measured ratios are transcription artifacts"

### Claim attacked
The 0.80–1.25 usable band and the v5 audit (49.56s frozen of 268.01s;
only 68 of 270 warped word intervals near natural speed; slowest S06 8.25x,
S24 4.88x; fastest S16/S12 0.08x) rest on Whisper-derived word timestamps,
so the whole "v5 failed on timing" verdict — and the band built on it —
could be measurement error rather than generator error.

### Strongest counter-evidence FOR the attack (Whisper timing really is weak)
- **Whisper does not provide word-level timestamps natively.** Its own
  timestamps are segment-level and drift; the entire WhisperX project exists
  because of this, adding wav2vec2 forced alignment on top. WhisperX reports
  93.2% vs 85.4% precision at a 200 ms tolerance on telephone speech
  (forced-aligned vs raw Whisper) — i.e. even the *fixed* pipeline misses
  ~7% of words outside a 200 ms collar, and raw Whisper is worse. Source:
  https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/whisperx-diarization-word-level-timestamps
- **Raw Whisper timestamps "can be several seconds off"** on long-form
  audio, via 30-second window sliding and drift; word-level timestamps are
  described as "rough guesses". Same source, and:
  https://arxiv.org/html/2408.16589v1 (CrisperWhisper: "Whisper does not
  provide word-level timestamps natively").
- **Singing is much harder than clean speech.** Clean-speech Whisper
  Large v3 benchmarks at ~4.5% WER (Coval, 30-day average):
  https://benchmarks.coval.ai/models/whisper-large-v3 — but lyrics
  transcription faces accompaniment masking, vibrato, melisma, backing
  vocals, and non-lexical vocables; even with perfect vocal isolation,
  Whisper systematically deletes over half of non-lexical vocables
  ("ooh"/"ah") and backing vocals. Source:
  https://www.alphaxiv.org/abs/2506.15514v1 (source-separation + Whisper
  lyrics study, Jam-ALT/MUSDB-ALT). LyricWhiz needed a GPT-4 correction
  layer on top of Whisper to reach state-of-the-art lyrics WER. Source:
  https://arxiv.org/html/2306.17103v1
- **Edge words dominate span error.** A line ratio is (song span)/(take
  span), and each span is defined by its first and last words — exactly
  where onset/offset detection is weakest, and where deletions/insertions
  are most likely. One missed edge word moves a span by a whole sung word
  (~0.3–0.7s). For a 1.52s song line, that alone is a ±20–45% ratio swing.
  Short lines are therefore the most measurement-fragile — and S13's line
  is the shortest in volley 1.

### Why the attack still fails for the verdict (sensitivity analysis)
Worked from the project's own numbers, asking "how big would the error have
to be to change the verdict?":
- **S13: take 5.10s vs song 1.52s = 0.30x.** To reach the band floor
  (0.80x), the true take span would have to be ≤1.90s — i.e. Whisper would
  have to *overstate* the take span by ≥3.20s (63%). Timestamp error is
  measured in tenths of seconds (occasionally ~1s at segment boundaries),
  not 3.2s on an isolated short line. Even a generous ±0.5s error on both
  spans moves 0.30x only to ~0.22–0.45x. **Verdict survives.**
- **S23 (0.37x), S05 (0.44x), S10 (0.44x), S16 (0.49x):** same argument.
  Reaching 0.80x would require 1.4–2.3s of pure measurement error on a
  single line span. Implausible. **Verdicts survive.**
- **S06 (1.51x) and S08 (1.41x):** these sit near the band edge. A ±0.5s
  span error *could* move S08 (3.28s take, 4.62s song) in or out of the
  band. **Edge cases do NOT survive as firm misses** — treat 1.25–1.60x as
  a grey zone pending forced-alignment re-measurement.
- **Frozen picture (49.56s / 18.5%):** this does not rest on transcription
  at all. The 36.72s of pure freeze segments are assembly constructs
  (leader/holds), and the 12.84s freeze-branch intervals are assembly
  decisions triggered by warp factors >2.5x. Transcription error cannot
  manufacture 36.72s of freeze. **Survives completely.**
- **Warp distribution (68/270 near natural):** per-*word* warp factors are
  the fragile part — a single word interval is ~0.3–0.8s, so a ±0.2s
  boundary error can swing an individual word's warp factor wildly
  (including the extreme 0.08x and 11.75x tails). The *distribution's*
  shape (only ~25% near natural) is too lopsided to be pure noise, but
  individual word warp numbers should not be quoted as precise. **Shape
  survives; tails do not survive as exact figures.**
- **The user's playback verdict is independent of transcription.** The
  rejection ("frozen motion, halted moments, too slow time splice") came
  from watching the delivered master, not from a transcript. Even if every
  ratio were wrong, the freeze/halt complaint stands on its own evidence.

### What survives
- The band rule survives at **line level** for clear misses (ratio <0.6x or
  >1.6x, roughly): no plausible transcription error explains those.
- The band does **not** survive as a sharp 0.80/1.25 cutoff for edge cases
  (1.25–1.60x), nor do per-word warp factors survive as precise numbers.
- The freeze verdict survives entirely.

### What it changes about the v6 plan
1. **Apply the band at line level with a grey zone.** Clear miss
   (<0.6x or >1.6x) = reroll/split. Grey zone (0.60–0.80x, 1.25–1.60x) =
   re-measure with forced alignment against the known lyric sheet (the
   report's own ranked item 1: lyric sheet as transcript, not free ASR)
   plus a 0.25x ear/eye check before calling it a miss. Do not burn
   rerolls on grey-zone takes that might already pass.
2. **Never QC a v6 take on raw Whisper timestamps alone.** Use
   forced alignment (WhisperX-style wav2vec2 alignment, or any phoneme
   aligner) against the scene's known BEAT line, and confirm the first
   and last words by ear. This is cheap and removes the attack's best
   ammunition.
3. **Re-derive the song-side spans the same way.** If SONG_WORDS_BASE
   came from free ASR on the song track rather than forced alignment
   against `lyrics.txt`, the song side carries the same error class.
   The band's denominator deserves the same rigor as its numerator.
4. **Keep per-word warp stats as diagnostics, not gates.** Gate on
   line ratio + motion QC on the delivered master (the v6 rule's motion
   gate is unaffected by this attack — frozen motion is visible without
   any transcript).

## Cross-pass synthesis: what the v6 plan should now look like
1. **The band rule survives, narrowed:** line-level gate, grey zone
   0.60–0.80x / 1.25–1.60x re-measured by forced alignment, clear misses
   rerolled or split. Per-word warp figures demoted to diagnostics.
2. **The pacing axis does not survive as a method.** It survives as test
   A4 (batch A/B, ≥4 takes per cell, blind-judged direction of shift).
   Volley 1's six single rerolls cannot validate it; if they are fired
   as-is, judge them purely as *selection lottery tickets*, and expect
   most to miss — the required compressions (2.05–3.40x) are far outside
   any evidenced pacing-word effect size.
3. **The structural fix is modality, not vocabulary.** Word timing inside
   a T2V shot is model-internal (Pass 2 narrow claim). Shot/beat timing
   is available on Kling multi-shot and Seedance 2.5 (report corrections
   above); true word timing needs audio-driven lip-sync or performance
   capture. If T2V-only volleys keep missing the band, that is evidence
   for lifting the modality constraint, not for rewriting the pacing
   sentence a third time.
4. **The motion gate is the most attack-proof part of the v6 rule.**
   Frozen/halted motion needs no transcript, no prompt theory, and no
   vendor parameter — it is visible on the delivered master, and it is
   what the user actually rejected. Keep it as the primary gate; the
   ratio band is secondary evidence for *why* takes freeze.
5. **Two report corrections to fold into the skill/txt aggregation:**
   (a) Kling multi-shot per-shot durations are documented on current
   surfaces (parameter + prompt-label forms; shot-level, not word-level);
   (b) Seedance 2.5 supports integer-second timestamps (vendor guide;
   whole-second beats, not frame-exact). Neither changes the T2V-only
   word-timing verdict, but both stop the plan from citing a claim that
   is now false.

## Single biggest risk to the v6 plan
**The magnitude gap in Pass 1: volley 1 asks pacing words to do 2–3.4x
work that all available evidence says they do at most in tens of percent.**
If volley 1 is fired as six single pacing rerolls expected to land in the
band, the likeliest outcome is six measured misses that prove nothing —
not even that pacing "doesn't work", since single-take variance alone
could explain any one result. The plan's real risk is not that the band
is wrong (it survives) or that timing is uncontrollable in principle
(it isn't, at other levels) — it is that the chosen *instrument*
(a pacing adjective) is orders of magnitude too weak for the *job*
(2–3.4x span compression), and the experiment design (one take per
scene) cannot detect even the effect it claims to test.
