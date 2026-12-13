# Triple Devil's-Advocate: Why Rerolling Fails to Control Sung-Line Timing

**Date read:** 2026-11-03. **Method:** web-index search + text-fetch of selected pages. No live-browser
verification of a vendor console was performed, and no price, model name, or capability is asserted
beyond what the cited pages state. Where a page is secondary/aggregator rather than the vendor, it is
flagged as such. The project's own 70+ takes are treated below as *data under attack*, not as
conclusions — the numbers quoted from the mission are the mission's, not independently re-measured here.

**Mission parameters restated, so the verdict is testable:** one song, one sung line per 10-second
clip, text prompt only, fixed 10 s / 720p / 24 fps output, no timing / audio / lip-sync / model /
frame-rate parameter. Take quality is the ratio *generated sung-line duration ÷ song's true line
duration*. Acceptance band: **0.80×–1.25×**. A ratio < 1 means the take is *too short / too fast*;
> 1 means too long / too slow.

## Summary — answer first

**Verdict: rerolling will not, in any practical sense, converge for the stuck 4-word chorus hook.**
It is not logically impossible — a fixed distribution with a tiny tail inside the band would
eventually produce one — but the evidence points to a distribution whose centre is far below the
band and whose prompt-shift is an order of magnitude smaller than the gap. Continuing to reroll the
same vehicle is sampling noise, not steering. The single most promising alternative is to **stop
asking a text prompt to invent timing and instead supply timing as audio**: record, isolate, or
re-sing the hook at the song's true tempo and drive an audio-driven portrait/avatar model whose
output length follows the audio. That is the only shipping route in which word timing is an input
rather than an emergent accident.

The arithmetic that drives the verdict:

| Observed ratio | × needed to reach 0.80 (band floor) | × needed to reach 1.00 (true duration) |
|---|---|---|
| 0.40 | 2.00 | 2.50 |
| 0.55 | 1.45 | 1.82 |
| 0.63 (best discarded "grey") | 1.27 | 1.59 |
| 0.73 (best discarded "grey") | 1.10 | 1.37 |

The mission's own empirical finding is that pacing words move delivery only "tens of percent at
most." Even a generous +30% prompt shift moves 0.55 → 0.72 and 0.40 → 0.52 — still below the band.
A +30% shift applied to the discarded grey takes, by contrast, moves 0.63–0.73 → 0.82–0.95, i.e.
*into* the band. That asymmetry — the reroll rule discarded takes that were within prompt-shift
distance of the band and replaced them with takes that are not — is the core failure, and it is a
failure of the *selection rule*, not just of the model.

## Findings

### 1. How modern video models that output singing actually work

**The short answer: in a text-to-video model, sung timing is not scheduled. It is inferred.**
When audio and video must both be generated from text alone, "duration, rhythm, and prosody must
all be inferred by the model itself" because "none of this temporal information is available as
input" — that is the explicit framing of the joint audio-video literature, not an inference from
the project's data (Talker-T2AV paper, index):
https://arxiv.org/html/2604.23586

Three architectures are routinely conflated, and the distinction decides everything that follows:

1. **Joint / native-audio generation (one pass).** Video and audio are generated together and
   auto-aligned. Veo 3.1 is described in secondary guides as generating dialogue, sound effects,
   and music "simultaneously with the video" in one pass, with pacing and pauses that "respond to
   scene context rather than sounding like a text-to-speech overlay":
   https://www.bottlerocketcontent.com/veo-3-1s-native-audio-explained-what-it-does-and-why-it-changes-the-workflow/
   A vendor-survey page summarises the field the same way: "Route one: native speech. The model
   writes the audio and the mouth movement in the same generation. You supply words in the prompt.
   Veo 3.1, Sora 2, Seedance, LTX and Grok Imagine all work this way":
   https://prompt-architects.com/blog/310-dialogue-and-lip-sync-in-ai-video
   (text-fetch, 2026-11-03; itself a survey of vendor docs, checked by its author 2026-08-29, not a
   vendor page — treat vendor-specific rows as second-hand.)

2. **Dubbed / cascaded generation (video first, audio after, or vice versa).** Google DeepMind's
   V2A research is the canonical public example: video pixels + text prompt are encoded, a
   diffusion model iteratively refines audio from noise, and the waveform is combined with the
   video (primary source, text-fetch 2026-11-03):
   https://deepmind.google/blog/generating-audio-for-video/
   DeepMind is unusually candid about the failure mode this creates: "the paired video generation
   model may not be conditioned on transcripts. This creates a mismatch, often resulting in uncanny
   lip-syncing, as the video model doesn't generate mouth movements that match the transcript."
   If the project's unknown tool is cascaded in this way, then the mouth was never conditioned on
   the sung line at all — which would neatly explain why delivery-mode wording ("chant") is ignored
   while staging changes still move the picture.

3. **Audio-driven generation (audio first, as a conditioning signal).** Here timing *is* an input,
   because the audio waveform's phonemes arrive frame by frame. This is a different product class
   (see §4), not a prompt trick inside class 1 or 2.

**What determines delivery speed inside a generated clip?** In diffusion-transformer (DiT) video
models — the dominant architecture family — text enters through cross-attention / token
conditioning on a latent video sequence, and denoising is iterated over the whole fixed-length
clip at once; there is no per-word clock in that interface. Microsoft Research's 2026 survey puts
it plainly: DiTs "have become the dominant paradigm for high-fidelity video generation, yet their
ability to perform high-level semantic planning remains limited," and text-only conditioning is
weaker than explicit intermediate planning tokens:
https://www.microsoft.com/en-us/research/publication/beyond-text-conditioning-a-systematic-study-of-mllm-dit-fusion-for-video-generation/
A DiT technical description likewise lists conditioning as text + image features via
cross-attention, with timestep embeddings for the *diffusion* timestep (noise level) — not for
word onset times:
https://deepwiki.com/bytedance/BindWeave/5.1-diffusion-transformer-(dit)

So delivery speed is, in practice, **emergent from learned motion/audio priors**: the model has
absorbed, from training video, how long a sung phrase of a given shape "usually" lasts, how a
singer's mouth and body move through it, and how that fits into a fixed 8–10 s container. Pacing
adjectives ("brisk", "unhurried") are weak, high-level semantic nudges to that prior — they bias
the *distribution* of durations by tens of percent, exactly as the project observed — they do not
set a duration. This is consistent with Veo guides that say tonal direction "influences speech
delivery" (influence, not control) and that speech "competes with the clip length" so an
over-long line is rushed or clipped:
https://www.bottlerocketcontent.com/veo-3-1s-native-audio-explained-what-it-does-and-why-it-changes-the-workflow/
https://www.veo3ai.io/blog/veo-3-text-to-speech-voiceover-guide-2026

**Is there phoneme-level or word-level timing conditioning in any shipping model?**
**No — not as a user-facing parameter in any shipping text-to-video tool found in this research.**
What exists is *coarser*:

- Quoted dialogue text (Veo, Sora, LTX): the words are an input, their *timing* is not.
- Integer-second shot timestamps (Seedance 2.5 only, §2): shot-level, not word-level.
- Shot-duration grammars (Kling): shot lengths summing to a total, not phoneme onsets.
- Audio-file conditioning (Kling Lip Sync / Avatar, Wan2.2-S2V, OmniHuman): phoneme timing
  arrives *with the audio*, not as numbers typed in a prompt.

Research systems do have explicit duration predictors — e.g. a text-driven talking-face paper
that adds "a duration predictor which predicts the time length of each phoneme" and a length
regulator, trained with forced alignment (Montreal Forced Aligner) between phonemes and speech:
https://arxiv.org/html/2306.16003v2
That is the missing component, and its presence in research papers is evidence of its absence in
shipping prompt-only tools: if a shipping tool had it, it would be its headline parameter. The
vendor survey is blunt on this point for Veo 3.1 and Sora 2: lip sync is "Not published, zero
mentions" / "Not published" in vendor docs:
https://prompt-architects.com/blog/310-dialogue-and-lip-sync-in-ai-video

**Why "chant" is ignored and singing defaults to sustained delivery.** Singing *is*, physiologically,
sustained speech: "vowels are elongated to provide more time for pitch and tone to shine through,"
consonants are gotten "out of the way," and a held note lengthens the vowel further:
https://dynamicmusicroom.com/singing-voice-vs-speaking-voice/
A model trained on singing therefore has a strong prior that a sung line is delivered with long
vowels — precisely the 0.9–1.2 s/word behaviour reported for the hook if the true hook sustains
each word for ~2–3 s (the mission does not give the true duration, so that conversion is
illustrative, not asserted). A prompt word like "chant" must fight that entire training prior
through a single cross-attention nudge, with no audio example to anchor it. The project's
observation that chant wording "appears ignored entirely" is therefore *expected*, not anomalous,
under either the joint or the cascaded architecture. The same literature notes singing is harder
for lip-sync systems than speech for exactly this reason: "Sustained notes, vibrato, and loud
music beds make mouth mapping harder than plain speech":
https://creatide.ai/blog/ai-lip-sync-not-working-7-fixes-for-natural-results
and "Sustained vowels, fast lyrics, harmonies, expressive head movement… make errors easier to
notice":
https://freebeat.ai/articles/8-best-ai-music-video-generators-with-lip-sync-in-2026

**Unknowns that must stay unknown:** the project's tool name, whether its audio is joint or
dubbed, whether its audio reaches the video model at all, and whether the generated audio is the
intended final soundtrack or will be replaced by the original song. No source in this research
identifies a text-prompt-only 10 s / 720p / 24 fps tool uniquely, and inventing an identification
would be worse than useless — the recommendation in §4 is deliberately tool-agnostic for this
reason. Note also the earlier research pass's finding, which this pass corroborates: no shipping
text-to-video tool timetables a sung line word-by-word inside a clip; total clip length is the
only exact timing control.

### 2. Timing controls that DO exist in shipping tools — and their honest limits

| Control (shipping) | What it actually sets | Honest limit for word-accurate sung timing |
|---|---|---|
| **Total clip duration** (Veo 4/6/8 s in API wrappers; Kling 5/10 s; Seedance 4–30 s) | Length of the whole container. | Sets the box, not where words fall inside it. A 4-word hook can still be rushed into the first 2 s of a 10 s clip. Sources: https://docs.magnific.com/api-reference/image-to-video/veo-3-1/overview (4/6/8 s, audio on/off flag), https://ofox.ai/blog/how-to-use-seedance-2-5-prompts-timestamps-cost-2026/ (Seedance 4–30 s) |
| **First / last frame** (Veo 3.1 "Frames to Video", Kling/others image-to-video) | Start and end images; model interpolates motion between them. | Controls visual endpoints, not audio onsets. An end-frame of a mouth closed does not schedule the last word. Source: https://picir.ai/m/veo/veo-3-1 ("generating the in-between sequence along with accompanying audio" — audio still generated, not scheduled). Note: one aggregator reports Veo 3.1 preview models scheduled for shutdown 2026-10-22 with a successor named — treat current availability as *to be re-checked at purchase time*, not as settled: https://www.aifreeapi.com/en/posts/veo-3-1-modes-tutorial |
| **Keyframe / shot timestamps, integer-second** (Seedance 2.5) | Which shot occupies 0–3 s, 3–8 s, etc.; dialogue attached to a shot in `{}` braces. | The closest shipping thing to a timetable — and it is still **shot-level, 1-second granularity**, not word-level. Seedance 2.0 explicitly did *not* support this: its guide warned "The model's support for precise timing (such as 0–3 seconds) is unstable, and forcibly limiting duration may lead to abnormal generation results." 2.5 reverses that for shots, not for phonemes. Sources: https://fuser.studio/articles/seedance-2-5-prompt-guide , https://ofox.ai/blog/how-to-use-seedance-2-5-prompts-timestamps-cost-2026/ , https://www.prompt-architects.com/blog/216-how-to-prompt-seedance-2-0 |
| **Shot-duration grammar** (Kling 3.0 Omni) | `"shot n, m, words"` — shot lengths summing to the total, ≥1 s each, 1–6 shots. | Same ceiling: shot lengths, not word onsets. And Kling's native audio is *off by default* (`settings.audio`), so a text-only Kling prompt may be silent unless audio is opted in — a trap the survey flags explicitly: https://prompt-architects.com/blog/310-dialogue-and-lip-sync-in-ai-video |
| **Scene extension / continuation** (Veo 3.1 Fast, Sora storyboard, Kling multi-shot) | Next clip continues from the previous clip's final second/frame. | Chains containers; it does not retime words inside any one container, and drift compounds across joins. Source: https://picir.ai/m/veo/veo-3-1 |
| **Audio-driven generation** (Kling Avatar, Wan2.2-S2V, OmniHuman 2) | Audio file + still image → video whose length follows the audio. | **This is the only control that is word-accurate, and it works by changing the input modality** (audio, not text). See §4. It is not available in a text-prompt-only tool by definition. |
| **Lip-sync repaint** (Kling Lip Sync, MuseTalk, LatentSync, HeyGen/Sync) | Mouth/lower face repainted to match a supplied audio track; rest of frame untouched. | Fixes *lip shape given audio*, not *audio duration*. If the supplied audio is at the wrong duration, repainting cannot fix the song fit — and the tools warn that audio/video length mismatch causes drift. See §4. |
| **Performance transfer** (Runway Act-Two / Act-One) | A filmed performance (face/body) drives a character. | Timing is inherited from the *performer's* timing — which is exact if the performer sings at true tempo — but it requires filming a performance, and Act-One's own documentation distinguishes this from audio analysis: it "captures the visual mouth movements from your video, not from audio analysis." Secondary summary: https://artificial-intelligence-wiki.com/best-ai-tools/ai-image-and-video-generators/runway-act-one-lip-sync-guide/ ; Runway's own explainer on phoneme→viseme mapping: https://runway.com/resources/ai-lip-sync |
| **Prompt pacing / tone words** | Weak bias on delivery speed, emotion, accent. | Tens of percent at most in the project's data; Veo guides agree only on "influences." No vendor publishes a seconds-per-word or words-per-minute parameter. |

**Bottom line for §2:** every shipping control except audio-input operates at the granularity of
*clip, shot, or endpoint*. None operates at the granularity of *word*. That is not a missing
feature the project overlooked; it is the current product boundary, and the earlier research pass
was right.

### 3. Triple devil's advocate on the reroll method

Each round below first steelmans the strongest opposing case, then attacks it. Strawmanning any
round would be easy and would be dishonest: rerolling *does* work for many generative tasks, and
the burden is to show why this task is different.

#### Round 1 — Attacks "reroll the same prompt until a take lands in band"

**Steelman (the best case for rerolling).** Generative models are stochastic samplers. Every
reroll is a fresh draw from a distribution over durations; if that distribution has *any* mass
inside 0.80–1.25, then repeated sampling *must* eventually hit it, and the expected wait is
1/p for per-trial success probability p (geometric distribution, standard result):
https://stats.libretexts.org/Bookshelves/Introductory_Statistics/Introduction_to_Statistics_4e_(Diez_et_al.)/04%3A_Distributions_of_Random_Variables/4.02%3A_Geometric_Distribution
This is how photographers shoot bursts, how studios do multiple takes, and how every "generate
until you like one" workflow in image/video generation actually functions. The project itself
presumably got *some* lines into band this way, or the method would never have been adopted.
Rerolling is also free of new setup, new tools, and new skills — the cheapest possible strategy
in the short run.

**Attack 1 — Variance is not control.** A sampler's variance is not a steering wheel. Rerolling
does not move the distribution's centre; it only explores its tails. If the centre is ~0.50 and
the band starts at 0.80, every accepted take is a tail event, and the *next* line's takes come
from the same centre again — there is no learning, no convergence, and no "warming up." The
project's own pattern is the signature of this: held grey ratios 0.63–0.73 (upper tail) fell to
0.40–0.55 on the next attempt. That fall is not evidence the model "got worse"; it is what
independent draws do. The geometric distribution is *memoryless*: "If you've already failed m
times, the probability of waiting at least n more is the same as if you had just started":
https://www.analyzemath.com/probabilities/geometric-probabilities-examples.html
Past failures buy nothing. Past successes predict nothing.

**Attack 2 — The cost per accepted take explodes as p falls, and p here is the product of
several filters, not one.** The band is only one filter. A take must also be in band *and*
intelligible *and* not frozen during words *and* visually usable. The mission reports frozen
pictures on fresh restages — so effective p = P(in band) × P(usable | in band) < P(in band).
Illustrative geometric costs (arithmetic, not measured p — the mission gives no hook-specific n):

| Assumed p (in-band + usable) | Expected takes to first accept (1/p) | P(no accept in 20 takes) = (1−p)^20 |
|---|---|---|
| 0.20 | 5 | 0.01 |
| 0.10 | 10 | 0.12 |
| 0.05 | 20 | 0.36 |
| 0.02 | 50 | 0.67 |
| 0.00 (band outside distribution support) | ∞ — never | 1.00 |

If the hook's true p were 0.10, 20 fruitless rerolls would be mildly unlucky (12%); if p is
0.02, 20 failures are the *expected* outcome (67%). The project cannot distinguish p = 0.02 from
p = 0 without a logged, hook-specific trial count — and that missing log is itself a finding
(see "Could not verify"). What *can* be said: a method whose cost is 1/p, with p unknown and
possibly zero, has no budgetable stopping point. "Keep rerolling" is not a plan; it is an
open-ended liability, and each reroll also *destroys* the previous best take unless takes are
archived — which is exactly how 0.63–0.73 became 0.40–0.55.

**Attack 3 — Selection effects corrupt every conclusion drawn from accepted takes.**
(a) *Survivorship / cherry-picking:* keeping only in-band takes and discarding the rest makes the
method look effective in retrospect ("we got one eventually") while hiding the denominator.
Selection bias of exactly this cherry-picking form is textbook:
https://www.giskard.ai/knowledge/where-do-biases-in-ml-come-from-4-n-selection
(b) *Regression to the mean:* generative models are documented to regress toward the mean and
shrink output variance relative to real-world distributions:
https://arxiv.org/html/2503.01033v1
A take that was unusually slow (0.73) is, on re-measurement with a fresh draw, expected to move
*toward* the centre (~0.5), not to stay slow or get slower. The observed fall is therefore
predicted by statistics alone, without any story about the model degrading.
(c) *Multiple comparisons across lines:* with 70+ takes across many lines, *some* line will land
in band by chance. That success does not transfer to the hook, whose prior is different (a
4-word sustained chorus hook is not a typical spoken line).

**Round 1 verdict:** rerolling is rational only when p is known to be non-trivial (say ≥0.10)
and takes are archived so the best-so-far is never lost. Neither condition holds for the hook
on the evidence given.

#### Round 2 — Attacks the defence of Round 1 ("but prompt variation genuinely controls timing")

**Steelman (the strongest defence).** Prompt variation is not the same as rerolling: changing the
prompt changes the *distribution*, not just the draw. Text conditioning in DiTs is real —
cross-attention does move outputs — and the project itself found pacing words move delivery
"directionally." Vendor guidance corroborates directionality: Veo guides say tone words
influence pacing; Seedance 2.5's integer-second timestamps demonstrably restructure *shots*;
Kling's shot grammar demonstrably sets shot lengths. If one prompt variant shifted the mean
from 0.50 to 0.75, the band tail would become thick and rerolling *within that variant* would
converge quickly. Dismissing all prompt variation because the first dozen variants failed would
be premature — the right variant may simply not have been tried (e.g. a different tool with
timestamped shots, a one-word-per-shot split, or a staging that forces a held note). Moreover,
the project's in-band takes elsewhere are, on this view, evidence that the distribution *does*
overlap the band for at least some lines — so the hook may just need its own variant.

**Attack 1 — Directional ≠ sufficient, and the gap is measured.** The defence needs a shift of
+45% to +150% (0.55→0.80 at minimum, 0.40→1.00 at maximum). The observed shift is "tens of
percent at most." Those two numbers are not in the same regime, and no source found here claims
a prompt adjective can double sung duration. The defence also has to explain the *chant* result:
if delivery-mode wording were a genuine control dimension, chant wording should have moved the
hook toward syllabic, short-note delivery; instead it was ignored. That is direct evidence that,
in this tool, the delivery-mode dimension is either unweighted or absent — the model defaults to
its sustained-singing prior (§1). A control that works for "brisk vs unhurried" but not for
"chant vs sing" is not a general timing control; it is a weak prosody nudge.

**Attack 2 — Every in-band take is equally consistent with "lucky draw from a fixed
distribution."** This is the round's central test, and the project as described cannot pass it,
because it lacks the one design that could: *a logged A/B*. To show genuine control one needs,
per prompt variant, n draws, mean ratio, and variance — and then a variant whose *mean* (not
whose best draw) is significantly higher. A single in-band draw proves only that the tail reaches
the band; it does not prove the mean moved. With 70+ takes spread across many lines, variants,
and stagings, single successes are *expected* under the null hypothesis of "no control, wide
variance." The defence's evidence (some lines landed) is therefore exactly what the null
predicts. Until per-variant distributions are logged, "prompt variation controls timing" is an
unfalsified hypothesis, not a finding — and the burden of proof is on the control claim, because
the null already explains all the data, including the fall from 0.63–0.73 to 0.40–0.55.

**Attack 3 — Prompt variation confounds timing with everything else.** Fresh restaging changed
staging, motion, and framing *as well as* pacing words, and produced frozen pictures. If a
restaged prompt ever landed in band, one could not attribute it to the pacing word rather than
to the new staging, camera, or luck — and the frozen-picture cost shows the variation itself
degrades other quality dimensions. Genuine control would be *isolable* (change one token, hold
the rest, shift the mean); what the project reports is *entangled* variation with a quality tax.

**Round 2 verdict:** prompt variation is a real but weak and unquantified influence. It has not
been shown — by the project or by any vendor source found here — to shift a stuck sung line's
distribution by the 1.5–2.5× needed. Treating a lucky in-band draw as proof of control is the
selection error Round 1 warns about, repeated at the level of prompt variants.

#### Round 3 — Attacks the acceptance band itself and the no-warp rule

**Steelman (the strongest defence of the band + no-warp rule).** The band exists for a reason:
the clips must assemble against a song with a fixed tempo and backing track. A take at 0.40×
placed against that track is not "a bit fast" — it finishes the line in less than half the time,
leaving silence, a frozen hold, or a visible desync for the rest of the slot. And the no-warp
rule is not snobbery: time-stretching *does* degrade audio. Phase-vocoder stretching introduces
"metallic ringing," "robotic" and "echoey" artefacts from phase blurring:
https://dev.to/orca_forge/the-problem-of-robotic-voice-when-changing-speech-speed-from-phase-vocoder-to-wsola-4f5i
WSOLA, the time-domain alternative, is strong for monophonic speech but "when multiple
periodicities are mixed, the similarity search can get lost, leading to rhythmic fluctuations
or 'doubling' effects," and "at extreme stretch ratios, artifacts increase regardless of the
method." A 2.5× stretch is an extreme ratio by any standard. If the generated audio *is* the
final soundtrack, warping a 0.40 take to 1.00 would produce a audibly smeared, slow-motion vocal
— arguably worse than a fast take, and certainly worse than a re-recorded vocal. On this view
the band is not the bottleneck; the model's prior is, and relaxing the band just moves the
failure from timing into audio quality.

**Attack 1 — The band may be fighting the model's natural sung-sustain prior, and the prior
may be right about singing.** As §1 notes, singing elongates vowels by design; a chorus hook
built on sustained notes *should* have a different seconds-per-word than speech. If the band
0.80–1.25 was calibrated from speech-like delivery, or from the song's *notated* duration
without allowing for the performative sustain the model (and real singers) add, then the band
is measuring the wrong thing for hooks specifically. Note the asymmetry in the band itself:
0.80 allows only −20% fast but 1.25 allows +25% slow — yet every observed hook failure is on
the *fast* side (0.40–0.73). A band centred on the model's natural distribution for *this line
type* would look different. This attack is partial, however: it cannot rescue the hook, because
even a band widened to 0.60–1.25 would still exclude 0.40–0.55 takes, and widening it to 0.40
would break assembly against a fixed-tempo track (the steelman above). The honest conclusion is
narrower: *the band is defensible for assembly, but it should be re-derived per line type
(hook vs verse) from the song's actual performed timing, not assumed uniform* — and the mission
does not state how the "true line duration" was measured, so that re-derivation cannot be
checked here.

**Attack 2 — The no-warp rule, applied uniformly, destroyed the best available material.**
This is the strongest attack in Round 3, and it is arithmetic, not taste. The discarded grey
takes (0.63–0.73) need only 1.10–1.27× to reach the band floor and 1.37–1.59× to reach true
duration. Modern stretchers' documented sweet spot is 0.75–1.5× (Signalsmith Stretch, MIT
implementation, "Best MIT-licensed option; 0.75×–1.5× time"):
https://www.practicesession.app/blog/signalsmith-stretch-deep-dive/
and the industry-standard Elastique engine (used by Ableton, Cubase, FL Studio, Reaper, Pro
Tools, per the same comparison) is built for exactly this moderate range. In other words, the
grey takes were warpable *within the range professionals routinely use*, while the rerolled
replacements (0.40–0.55) need 1.45–2.50× — outside or at the edge of that range. A blanket
no-warp rule treats a 1.2× correction and a 2.5× correction as equally forbidden, which they
are not. Moreover, *stretching the whole clip (audio + video together) preserves lip sync by
construction* — both streams slow by the same factor; the cost is slower body motion, not
desync. Stretching *audio alone* is what desyncs lips, and that is a different operation that
the no-warp rule conflates with whole-clip retiming. If the final soundtrack is the original
song (unknown — see below), then lip-sync repaint (§4) plus a modest whole-clip retime is a
coherent pipeline; if the generated audio is the soundtrack, a 1.2× whole-clip stretch is still
far less damaging than discarding the take for a 0.40 replacement.

**Attack 3 — The band + no-warp combination creates a perverse stopping rule.**
Under band-only acceptance with no warp, the rational stopping rule is "keep the best take seen
so far." Under "reroll until in band, discard the rest," the rule is "keep sampling until a tail
event, destroying intermediate value." The project did the second. The fix is not necessarily to
abolish the band — it is to *archive best-so-far, cap rerolls per line (e.g. a pre-registered
budget), and allow a documented warp budget* (say ≤1.5× whole-clip, with a listen/view test)
for takes that are close. That preserves the band's assembly function while removing the
open-ended cost.

**Round 3 verdict:** the band is broadly defensible *as an assembly constraint* if the final
track is tempo-fixed, but the no-warp rule as a blanket ban is not: it is the bottleneck for the
grey takes, though not a rescue for the 0.40 hook takes, where even warping fails on quality
grounds. The bottleneck is therefore *joint*: a too-narrow recovery path (no warp, no archive)
combined with a model prior too far from the band. Fixing only the band, or only the warp rule,
does not fix the hook — the hook needs a different input modality (§4).

### 4. Concrete alternatives, ranked

Ranking criterion: does it make timing an *input* (generation-time control) rather than a
*hope* (post-hoc selection)? Within that, cost/quality/setup and text-only vs audio/GPU
compatibility are shown. "Shipping" means a product, API, or public open-source repo a user can
call today; "research demo" means a paper/HF Space without a production guarantee. Prices are
deliberately *not* asserted where sources disagree or are aggregator-reported — see "Could not
verify."

| Rank | Method | (a) Generation vs post | (b) Cost / quality / setup | (c) Text-only tool? Audio / GPU? | Shipping vs research |
|---|---|---|---|---|---|
| **1 — most promising** | **Audio-driven portrait/avatar from a true-tempo vocal** (OmniHuman 2, Wan2.2-S2V, Kling Avatar) | **Generation-time.** Timing is in the audio input; output length follows audio. | Setup: one portrait + one vocal track at true tempo (isolated stem, re-sung to click, or clean TTS/sung synthesis — the vocal's provenance is the project's decision, not asserted here). Quality: full performance (lips, expression, gesture) synthesised to the track; portrait framing, not full staged choreography — a real creative constraint if the video needs wide shots/dance. | **Needs audio input — does NOT work with the current text-only tool.** Hosted versions need no local GPU; open Wan2.2-S2V needs GPU (14B model class) or a hosted ComfyUI/workflow service. | **Shipping.** OmniHuman 2 via BytePlus/Scenario: "one image… audio track… video lasts as long as the audio," 4 s–5 min in one listing, 4–300 s in another (see discrepancy note below). Wan2.2-S2V: Apache-2.0 open model, "video length follows the input audio unless the user limits the number of generated clips," singing listed as a use case. Kling Avatar: shipping cloud API, "video length follows your audio." |
| 2 | **Lip-sync repaint of a good-motion take** (MuseTalk, LatentSync, Kling Lip Sync, HeyGen/Sync, Vidu) | **Post (repaint), but timing is supplied as audio.** You keep a take with good motion/staging and repaint only mouth/lower face to the true-tempo vocal. | Setup: needs a good-motion source clip + true-tempo audio of matching length; hosted APIs remove GPU setup, self-hosted MuseTalk needs a modest GPU (reported ~4 GB laptop GPU / 30 fps+ on V100 class in its docs) and LatentSync 1.6 needs ~18 GB VRAM. Quality: MuseTalk 256×256 face region (softness, jitter, identity detail loss — mustache/lip colour); LatentSync 512×512 sharper but slower; both fail on profile/occluded mouths and multi-speaker frames without extra handling; a face-restore pass (GFPGAN/CodeFormer) is a common extra step. | **Needs audio + existing video; no text-only path.** GPU only if self-hosted. | **Shipping** as open-source repos + hosted APIs (MuseTalk, LatentSync) and cloud tools (Kling, HeyGen). Not a timing fix on its own: if audio and video lengths mismatch, vendors warn of drift — repaint fixes lip *shape*, not song *fit*. Best used *with* Rank 1 audio or with a grey take whose length is already close. |
| 3 | **Split the long/sustained line across shots** (one word or word-pair per shot, cut on word boundaries) | **Generation-time (prompt/shot structure) + assembly.** Each sub-unit is shorter, so each sub-unit's natural duration is closer to its sub-target, and joins can hide sustain. | Setup: low — same text-only tool, plus an editor. Quality: cuts every word can feel choppy and break a held-note performance; works best when intercut with cutaways (see Rank 4) and when the hook's words are genuinely separable (a melismatic held note across words is *not* separable — splitting it breaks the note). | **Works with text-only tools.** No audio/GPU needed. | **Shipping** as an editing technique, not a model feature. Its success still depends on sampling sub-units — it improves the odds (more, smaller targets) but does not create a timing input. |
| 4 | **Multi-shot assembly from shorter clips** (Seedance 2.5 timestamped shots; Kling shot grammar; Veo extension; editor assembly with cutaways) | **Generation-time (shot timing) + assembly.** Timestamped shots give 1-second shot control; cutaways hide difficult syllables. | Setup: medium if switching tools (Seedance 2.5 prompt grammar, timestamps, references); low if staying in an editor. Quality: shot-level control only — a word inside a 3 s shot is still unscheduled; assembly advice in the wild is explicit: "spend lip-sync effort only where the viewer is likely to study the mouth" and use non-singing shots for the rest. | **Works with text-only tools that support shot timing** (Seedance 2.5; Kling shot grammar). No audio/GPU for the shot structure itself. | **Shipping** (Seedance 2.5 timestamps, Kling multi-shot). Useful as a *complement* to Rank 1/2, not a substitute: it structures the video, it does not time the words. |
| 5 | **Moderate whole-clip time-stretch in post** (Elastique/Rubber Band/Signalsmith-class stretcher; DAW or ffmpeg-class tooling) | **Post.** Retime audio+video together so sync is preserved. | Setup: lowest — existing takes, standard DAW tools. Quality: defensible at 1.10–1.50× (grey takes); degrading at 1.82–2.50× (hook takes) with metallic/warble/slow-motion artefacts. **Do not** stretch audio alone if lips must stay synced. | **Works with the current text-only tool's output.** No GPU; no new generation. | **Shipping** (DAW-standard algorithms). This is the correct rescue for the *discarded grey takes* and the wrong rescue for the 0.40 hook takes — the distinction matters more than the technique's reputation. |
| 6 (fallback, not ranked above) | **Performance transfer: film yourself/an actor singing at true tempo, transfer to character** (Runway Act-Two) | **Generation-time (performance input).** Timing inherited from the performer. | Setup: highest for this project (performance filming, character reference). Quality: expressive and tempo-exact if the performance is good; hands/full-body can blur. | **Needs a performance video, not text alone.** Hosted; no local GPU stated. | **Shipping** as a Runway tool, but it changes the production (a shoot) rather than fixing the prompt workflow. Consider only if Rank 1's portrait framing is unacceptable and a staged performance is required. |

**Discrepancy to note, not resolve by guessing:** OmniHuman 2 length limits are reported as
4 s–5 min in one listing (https://www.scenario.com/models/omnihuman-2) and 4–300 s in two others
(https://spicyapi.ai/models/omnihuman-2-0 , https://aivideos.eu/blog/omnihuman-v2-talking-avatar-guide).
For 10 s hook clips the discrepancy is immaterial; for a full-song single take it would matter and
must be re-checked against the vendor at purchase time. Similarly, Kling Lip Sync's web cap
(60 s) vs API cap (video 2–10 s, audio 2–60 s) is an asymmetry reported by a survey, not a vendor
page, and should be confirmed before building a pipeline on it:
https://invideo.io/blog/ai-lipsync-models/

**What is research-only (do not build the project on it today):** Talker-T2AV joint
autoregressive diffusion (paper, https://arxiv.org/html/2604.23586), daVinci-MagiHuman
single-stream joint generation (secondary report, https://toknow.ai/posts/davinci-magihuman-single-stream-audio-video-generation/index.pdf),
and the duration-predictor talking-face paper (https://arxiv.org/html/2306.16003v2). They are
evidence about *where the field is going* (explicit duration modelling), not tools with a
supported production path for this song.

**Recommended pipeline (concrete, in order):**

1. **Stop rerolling the hook.** Archive the best grey takes (0.63–0.73) — they are the fallback,
   not failures — and cap any further text-only attempts per line at a pre-registered budget
   (e.g. 5 draws) with best-so-far retained.
2. **Obtain the hook vocal at true tempo** (original isolated stem if rights allow, otherwise a
   re-sung take to the song's click/track). This is the timing input the text tool never had.
3. **Generate the hook with Rank 1** (audio-driven portrait/avatar) from a still of the
   performer/character, using that vocal. Verify: output length ≈ vocal length, lips track the
   vocal, no frozen frames during words. If portrait framing is unacceptable for this shot, use
   Rank 2: repaint the best-motion text-only take with the same vocal, accepting the
   256/512-region softness and checking profile/occlusion.
4. **Assemble with Ranks 3–4:** split only where words are separable, intercut cutaways/B-roll
   for instrumental or difficult passages, and use Rank 5 (≤1.5× whole-clip stretch) only to
   rescue grey takes — never as the hook's primary fix.
5. **Re-derive the band per line type** before judging the new takes: hook (sustained) vs verse
   (syllabic) should not share an unexamined single band if the song's performed timing differs.

## Verdict: can rerolling ever converge for the stuck hook lines?

**In theory, yes — if p > 0. In practice, no, not on a budget anyone should approve.**
The distinction is not pedantry: it is the difference between "keep going and you will get there"
and "keep going and your expected cost is 1/p with p unknown, possibly zero, and every failed
draw teaches you nothing (memoryless)." The project's data — pacing shifts of tens of percent,
a 1.45–2.50× gap to the band, chant wording ignored, restages missing or freezing — is exactly
the signature of a distribution centred far below the band with a weak prompt lever. No vendor
source found here contradicts that signature; several corroborate the mechanism (no word-level
parameter, joint/cascaded audio inferred not scheduled, singing prior favouring sustain).

A narrow exception proves the rule: rerolling *could* converge for a line whose distribution
already overlaps the band substantially (p ≥ ~0.10, expected ≤10 takes, and best-so-far archived).
The hook, on the evidence given, is not that line. The correct inference from "several lines
landed" is not "the hook will land too" — it is "lines differ, and the hook's prior is stuck."

## Single most promising alternative method

**Audio-driven portrait/avatar generation from a true-tempo vocal (Rank 1 above).**
Reason it wins over lip-sync repaint: repaint presupposes a good-motion take *and* a matching-
length audio track, so it inherits the text tool's timing problem for the source clip; audio-
driven generation removes the text tool from the timing path entirely — the vocal *is* the
clock, the video length follows it, and lip motion is conditioned on its phonemes frame by frame.
Reason it wins over shot-splitting / timestamping: those control shots, not words. Reason it
wins over warping: it needs no 2.5× stretch. Its real cost is creative, not technical: the shot
becomes a portrait performance rather than a freely staged scene, and the project must supply a
legitimate true-tempo vocal. If that framing cost is unacceptable, the fallback is Rank 2 +
Rank 4 (repaint the best staged take, hide the rest with cutaways) — but that fallback should be
chosen knowingly as a compromise, not as an equivalent timing control.

## Could not verify / Open questions

- **Hook-specific trial count (n), per-variant means/variances, and the true line durations.**
  Without these, p for the hook cannot be bounded, and "p = 0" vs "p = 0.02" cannot be
  distinguished. The verdict above rests on the *gap vs prompt-shift* argument, which does not
  need n — but a precise expected-cost figure does, and is not asserted.
- **The project's tool identity, architecture (joint vs dubbed), and whether audio reaches the
  video model.** Unknown per the mission; no source identified it. If it is dubbed (V2A-style),
  the chant result is fully explained and even stronger conclusions about prompt impotence follow;
  if joint, the same conclusion follows more weakly. Either way the recommendation (supply audio)
  is unchanged.
- **Whether the generated audio is the final soundtrack or will be replaced by the original
  song.** This decides whether lip sync matters at all (if replaced, only visual mouth plausibility
  matters) and whether whole-clip stretch is safe (if generated audio is final, stretching it is
  audible; if replaced, only the picture is stretched). The mission does not state this.
- **How "true line duration" was measured** (notated tempo, performed vocal, or editor's slot).
  This decides whether Round 3's band critique (sustain vs speech calibration) applies.
- **Current prices, availability, and exact length caps** for Veo 3.1, Kling, OmniHuman, and
  hosted lip-sync APIs. Sources disagree or are aggregator-reported (notably OmniHuman 4–300 s
  vs 4 s–5 min, and Veo 3.1 preview deprecation reports). Re-check against the vendor at
  purchase time; no price is quoted in this report for that reason.
- **Whether any shipping tool added a phoneme/word timing parameter after the sources' check
  dates (mostly Aug–Oct 2026).** The claim "none found" is time-bounded to this research date.
- No page encountered in this research instructed the researcher to do anything outside the
  mission; no such instruction was followed. (No prompt-injection incident to disclose.)

## Sources

All URLs copied verbatim from search results / pages opened 2026-11-03. "Index" = found via
search snippet; "text-fetch" = page text fetched via browser_open. No source was verified in a
live vendor console.

- Joint audio-video / timing must be inferred: https://arxiv.org/html/2604.23586 (index)
- DeepMind V2A, diffusion audio from video+prompt, transcript-conditioning mismatch (primary, text-fetch): https://deepmind.google/blog/generating-audio-for-video/
- Vendor lip-sync/dialogue survey, three routes, Veo/Sora lip sync not published, Kling shot grammar (text-fetch): https://prompt-architects.com/blog/310-dialogue-and-lip-sync-in-ai-video
- Veo 3.1 native audio, tone influences pacing, speech vs clip length (index): https://www.bottlerocketcontent.com/veo-3-1s-native-audio-explained-what-it-does-and-why-it-changes-the-workflow/
- Veo 3 dialogue/short-line guidance (index): https://www.veo3ai.io/blog/veo-3-text-to-speech-voiceover-guide-2026
- Veo 3 audio guide, single-speaker vs multi-speaker success claims (index, secondary): https://eastondev.com/blog/en/posts/ai/20251207-veo3-audio-generation-guide/
- Veo 3.1 modes, first/last frame, extension, 8 s (index): https://picir.ai/m/veo/veo-3-1
- Veo 3.1 API modes, deprecation note (index, aggregator — re-check): https://www.aifreeapi.com/en/posts/veo-3-1-modes-tutorial
- Veo 3.1 image-to-video, durations 4/6/8, audio flag (index): https://docs.magnific.com/api-reference/image-to-video/veo-3-1/overview
- Seedance 2.5 timestamps, 4–30 s (index): https://ofox.ai/blog/how-to-use-seedance-2-5-prompts-timestamps-cost-2026/
- Seedance 2.5 prompt guide, shot timestamps (index): https://fuser.studio/articles/seedance-2-5-prompt-guide
- Seedance 2.5 guide, timed beats (index): https://omniakey.com/blog/seedance-2-5-prompt-guide
- Seedance 2.0 precise-timing warning (index): https://www.prompt-architects.com/blog/216-how-to-prompt-seedance-2-0
- DiT / text-conditioning limits, Microsoft Research (index): https://www.microsoft.com/en-us/research/publication/beyond-text-conditioning-a-systematic-study-of-mllm-dit-fusion-for-video-generation/
- DiT technical description, cross-attention conditioning (index): https://deepwiki.com/bytedance/BindWeave/5.1-diffusion-transformer-(dit)
- Duration-predictor research, phoneme durations via forced alignment (index): https://arxiv.org/html/2306.16003v2
- MuseTalk repo description, 256×256, 30 fps+ V100, limitations (index): https://huggingface.co/kevinwang676/MuseTalk1.5
- MuseTalk review, inpainting vs diffusion, setup costs (index): https://aireiter.com/blog/musetalk-lipsync-review-cost-vs-paid-apis
- LatentSync 1.6, 512×512, ~18 GB VRAM (index): https://news.creeta.com/en/open-source-lip-sync-models-2026/
- Wan2.2-S2V, length follows audio, singing (index): https://www.therundown.ai/tools/wan2-2
- OmniHuman 2, length = audio, singing (index): https://www.scenario.com/models/omnihuman-2
- OmniHuman 2 tests, 720p/24 fps, 4–300 s (index): https://spicyapi.ai/models/omnihuman-2-0
- OmniHuman v2 guide, 4–60 s Studio (index): https://aivideos.eu/blog/omnihuman-v2-talking-avatar-guide
- Kling lip-sync/avatar survey, length asymmetries (index): https://invideo.io/blog/ai-lipsync-models/
- Kling lip-sync guide, avatar length follows audio (index): https://www.kling4.co/blog/kling-lip-sync-guide-2026
- Runway lip-sync explainer, phoneme→viseme (index): https://runway.com/resources/ai-lip-sync
- Runway Act-One, visual performance not audio analysis (index, secondary): https://artificial-intelligence-wiki.com/best-ai-tools/ai-image-and-video-generators/runway-act-one-lip-sync-guide/
- Singing vs speaking, vowel elongation (index): https://dynamicmusicroom.com/singing-voice-vs-speaking-voice/
- Lip-sync failures, sustained notes/vibrato (index): https://creatide.ai/blog/ai-lip-sync-not-working-7-fixes-for-natural-results
- Singing lip-sync difficulty, melisma (index): https://freebeat.ai/articles/8-best-ai-music-video-generators-with-lip-sync-in-2026
- Multi-shot assembly, cutaways hide difficult lyrics (index): https://www.domoai.app/blog/long-ai-lip-sync-music-video-workflow
- Geometric distribution, E=1/p, memoryless (index): https://stats.libretexts.org/Bookshelves/Introductory_Statistics/Introduction_to_Statistics_4e_(Diez_et_al.)/04%3A_Distributions_of_Random_Variables/4.02%3A_Geometric_Distribution
- Geometric memoryless property (index): https://www.analyzemath.com/probabilities/geometric-probabilities-examples.html
- Generative AI regression toward the mean / variance shrinkage (index): https://arxiv.org/html/2503.01033v1
- Selection bias, cherry-picking (index): https://www.giskard.ai/knowledge/where-do-biases-in-ml-come-from-4-n-selection
- Time-stretch artefacts, phase vocoder vs WSOLA, extreme ratios (index): https://dev.to/orca_forge/the-problem-of-robotic-voice-when-changing-speech-speed-from-phase-vocoder-to-wsola-4f5i
- Time-stretch sweet spot 0.75–1.5×, Elastique in DAWs (index): https://www.practicesession.app/blog/signalsmith-stretch-deep-dive/
- Joint generation research demo, daVinci-MagiHuman (index, secondary): https://toknow.ai/posts/davinci-magihuman-single-stream-audio-video-generation/index.pdf
