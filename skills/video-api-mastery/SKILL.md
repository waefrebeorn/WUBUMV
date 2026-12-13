# Video API Mastery — what WuBu's generator actually does, measured

Built 2026-11-06 from the video-api lab battery: 2 generated reference
images + 3 generated videos, every claim frame-probed (colour-probe
pixel fractions + pixel MAE against the refs; cross-image controls
≈ 111 MAE). Evidence of record:
`~/workspace/wubutv-network/musicvideo/video-api-lab/VIDEO_API_AUDIT.md`,
`IMAGE_REF_PLAYBOOK.md`, `TEST_LOG.md` (same dir; harness `measure.py`
kept alongside). Where this skill and a lab file disagree, the lab
file wins — it is the measurement, this is the distillation.

This skill governs HOW the generator behaves. It does not govern what
ships: sync, QC gates, edit rules, and hard stops live in the
Slopcannon skill (`~/workspace/custom-skills/slopcannon/SKILL.md`),
which is governing wherever the two overlap.

## When to use

- Before any `media.generate_video` / `media.generate_image` call that
  carries an image entry, a duration or aspect requirement, or more
  than one image.
- When planning character consistency across takes or scenes.
- When someone (a plan, a worker, a past note) claims the generator
  "animates the image", "starts exactly on this frame", "chains from
  the last take", or "will be silent" — check the claim here first.
- Pair with Slopcannon stage 4 (Fire) for singing vehicles; pair with
  the visual-mv-forms skill when the slot is not a singing take.

## The one law of image refs

> **An image input is a strong conditioner, not a frame source.**
> The output is always a fresh generation. Composition, character
> design, props, and style carry over measurably (pixel MAE 43–52
> against the conditioning ref vs ≈111 cross-control), but no output
> frame is ever pixel-identical to a ref (MAE never near 0), and
> exact hues can drift. Plan for "same scene, re-rendered"; verify
> every take with the usual QC gates; never promise frame-exactness.

## Measured capability table

All rows measured 2026-11-06 unless marked as tool-contract facts.

| Capability | Measured behavior | Evidence |
|---|---|---|
| Inputs | Ordered list of `{kind: text}` and `{kind: image}` entries (image = local still-image path); optional `name`, `output_dir`, `resume_from_snapshot_id`. Interleaving text/image is expressive and carries meaning. | Tool contract; audit §1; V-01/V-03 orderings |
| Numeric parameters | **None.** No duration, aspect, fps, or seed fields exist. Duration and aspect are steered in prompt text — and work (below). | Audit §1, §4 |
| Audio input | **Does not exist.** No audio entry kind, no audio file parameter, no word-timing or lip-sync parameter. | Audit §1 |
| Video input | **Not supported** (no video-to-video). | Audit §1 |
| Duration | "exactly 5 seconds" in text → **5.000 s** exactly. No duration text → **10.000 s** default. Only 5 s and 10 s are measured points. | V-01; V-02/V-03 |
| Aspect | Text beats image: "vertical 9:16 portrait" over a 3:2 landscape ref → **720×1280**. No aspect text + no image → **1280×720 (16:9)** default. No aspect text + images attached → output **adopts the images' aspect** (3:2 → 1152×768). All outputs 24 fps h264. | V-01; V-02; V-03 |
| Output audio | Always synthesized AAC, always present. Quoted speech is synthesized verbatim (V-01: the exact line, whisper p=0.994). With NO audio instruction the outcome is a lottery: invented spoken line + louder bed (V-02, mean −19.8 dB) vs near-quiet ambient (V-03, mean −32.4 dB). Never silence by default; never predictable. | Audit §5 |
| Volume limits | At most **6 videos per user message**, including videos made by handed-off agents; the cap is a batching limit, never an interaction gate (Slopcannon stage 4). ~10 s is the default clip length, not a ceiling on what text can request — but only 5 s/10 s are measured. | Tool contract; audit §4 |
| Failures in battery | None: 5/5 calls (2 images, 3 videos) succeeded first try, no refusals, no retries. Prompt lengths were short (45–80 words of video text) — long-prompt behavior is **untested**. | Audit §7 |

## What the vendors publish (2026-11-22 fold — tool-mastery wave)

Source: `~/workspace/research_notes/tool-research-20261122/01_tool_mastery.md`
(14 findings; vendor docs, practitioner tests, one peer-reviewed
paper). Our generator's underlying model is unnamed, so only
CROSS-VENDOR CONSENSUS imports as rules; single-vendor claims are
marked as such and stay hypotheses until measured on our tool.

CONSENSUS (imported as rules):
- **Vendor prompting guides are mutually contradictory** (M Studio's
  side-by-side compilation of the official guides: Kling wants a
  dedicated negative field, Runway Gen-4 supports no negative
  phrasing at all, Veo wants an audio line that does nothing
  elsewhere). Any prompting tip found online is vendor-scoped until
  measured here. This is the meta-rule for everything below.
- **Frames and reference images are mutually exclusive** on Veo 3.1,
  Kling v3 and Seedance (documented identically by three vendors'
  gateway references): when frame images are set, reference images
  are dropped or ignored. Our tool has no role fields, but any
  future 3+ image call must first prove every image is actually
  read — our doctrine never mixes more than 2 images, so exposure
  is limited.
- **The consistency unit is 3–4 SEPARATE angle images per
  character, frontal first** (Kling Elements: one frontal + up to
  3–4 more; Vinc's cross-vendor synthesis: three is the common
  ceiling, Kling allows four). NOT equivalent to a composite panel
  sheet on any vendor's account. **CORRECTION (2026-11-27,
  learn-deeply): the panel-sheet vs separate-angles A/B this
  bullet used to queue is SUPERSEDED by the literature verdict —
  do not wait for the measurement. Separate angle images REPLACE
  composite panel sheets as the default identity reference: 3–4
  separate images per character, frontal first, each carrying one
  job. Composite panel sheets are retained as QC reference —
  a sheet you check a cast against, not the image you condition
  with — EXCEPT in the three cases where a sheet stays a
  PRIMARY reference (REFINEMENT, brainrot-prompting 2026-11-27,
  S6 — Luma, InVideo, GenMagic, Razi): (a) the tool accepts
  effectively ONE identity image, so the sheet is the only way
  to carry several angles through a single slot; (b) the sheet
  is that model's TESTED input class — the input shape its
  consistency was actually measured on; (c) cast RELATIVE
  SCALE and style unity must be baked into one image, because
  separate files cannot carry how large one character stands
  next to another. Outside those three cases the
  separate-angles default holds. Wherever a sheet IS fed,
  sheet discipline applies: ≤6–8 views, identical lighting,
  neutral expressions, no text or labels on the sheet, and
  the ORIGINAL PHOTO fed alongside it (Slopcannon, S2) — a
  sheet re-renders the person, and conditioning on the
  re-render alone compounds drift. The mechanism is documented (Higgsfield's sheet
  discipline): multiple faces on one sheet confuse the model's
  lock and the hero drifts scene by scene; where a panel must be
  fed at all, exactly one face stays on it (Slopcannon carries
  the sheet face rule). This reverses the msg-864 panel-sheet
  practice as the default; panels already built stay in service
  as QC reference and likeness sheets under the face rule, and
  as primary references inside the three S6 cases above.**
- **Describe motion, not the image** (Runway, Seedance, Kling
  converge): restating what the conditioning image already shows
  costs motion. Tension with our identity-restatement habit is
  real and unresolved — the compressed-vs-full vehicle test is
  the arbiter (Slopcannon governs vehicle shape meanwhile).
- **Vendor "first frame" language overstates exactness.**
  Partner docs promise a clip "starts exactly on your picture";
  our measured law (conditioner, not frame source — MAE 43, never
  pixel-identical, lock dissolving by ~0.75 s) is the correct one.
  Discount "exactly" and "fixes" in vendor prose accordingly.
  Corollary (Luma, documented): chained extension is lossy — each
  hop inherits a single frame and drift accumulates; assume
  multi-hop chains compound drift until measured.
- **Durations quantize to small vendor sets everywhere** (Veo
  4/6/8 s; Kling 5/10 s pre-v3; Hailuo 6/10 s; Runway 5/10 s;
  Seedance 2–12 s). Our measured {5, 10} fits the pattern; every
  other duration is unmapped — probe 7/8/12 s before planning on
  them.
- **Seeds are best-effort even where they exist** (OpenAI:
  determinism "not guaranteed"; Sarvam measured no variation
  reduction). Our tool has no seed field: never design an A/B
  that assumes a reroll holds the sampler fixed — every
  comparison here is a fresh draw, and one-call differences are
  anecdotes until replicated. Reproducibility = saved refs +
  snapshot resume only.

SINGLE-VENDOR / SINGLE-SOURCE (marked, not rules):
- **I2V motion suppression, measured** (Choi et al., KAIST, CVPR —
  one peer-reviewed paired test): image-conditioned generation is
  more static than text-only; Wan 2.1 dynamic degree dropped
  18.6% vs T2V at equal quality, because high-frequency detail in
  the conditioning image locks the sampling trajectory early.
  Low-pass filtering the input raised dynamic degree monotonically.
  For our tool this is the model-side explanation of the
  first-frame lock dissolving and of static-take failures — and it
  names a candidate reroll axis we have not measured: soften the
  ref (downscale/upscale or light blur) when a take comes back
  too static. Test queued; not yet house law.
- **Requirement load, not word count, kills adherence**
  (PixVerse's tested guide; Kling's documented budgets: T2V
  60–100 words, I2V 15–40 words of motion/camera only). First
  sentence carries the most control. The 15–25-word optimum
  figure circulating in practitioner guides is folklore-grade.
  LENGTH BUDGETS + TAIL-LOSS (brainrot-prompting 2026-11-27,
  S16 — Segmind, Dawnwood, Sora 2 guide): the budgets converge
  across vendors — Kling T2V 60–100 words, I2V 20–40 words of
  motion only; Seedance's sweet spot is 2–3 sentences; ≤7
  beats per generation. And the tail of a long vehicle is
  where adherence dies first: the key line or the hit is
  NEVER placed on the last beat — if the payload matters, it
  sits mid-vehicle with beats to spare after it.
- **In-prose negation is the weakest exclusion mechanism**
  (Prompt Architects' support matrix; Runway: negative phrasing
  "not supported and may produce unpredictable or even opposite
  results"; Google: the word *people* in "no people" can be read
  as an inclusion). Our prohibition footer is in-prose negation —
  load-bearing by OUR measurement (MV-14 G2), contested by
  theirs. The three-arm footer A/B in the source report settles
  it; until then the footer stands (Slopcannon governs).
- **Negatives are PER-MODEL — there is no portable negative
  list** (brainrot-prompting 2026-11-27, S23 — AI Photo
  Generator, God of Prompt, aipromptgeneer). SDXL has a real
  negative field (keep it short and targeted); FLUX.2 supports
  NO negative prompts at all — exclusions ride as a short plain
  "no …" inside the positive text; Midjourney takes `--no`.
  The standing trap: NEVER copy a photoreal negative list into
  a 3D-genre prompt — the standard photoreal list negatives
  the genre's own positives ("3d render, cgi", "plastic skin",
  "oversaturated", "cartoon"), so the exclusion block quietly
  bans the look the vehicle is asking for.
- **Hosted pipelines commonly rewrite your prompt** before
  generation (Veo `enhancePrompt` default-on, MiniMax
  `prompt_optimizer`, Wan `prompt_extend`) and a rewriter can
  invent storyboard-contradicting details. Our contract shows no
  toggle; quoted speech arriving verbatim (V-01, p=0.994) is
  evidence against aggressive rewriting on the speech path only.
- **Per-image ROLE sentences are a documented pattern** (MiniMax
  H3: "Image 1: mood; Image 2: character"; Kling/Runway use
  @tokens; Veo is the counterexample — no per-image syntax).
  Our interleaved entries can carry role sentences today at zero
  cost. **ADOPTED as the portable import (2026-11-27,
  learn-deeply): our tool has no role fields and no @tokens, so
  the role sentence IS our role system — Slopcannon's vehicle
  template now requires one role sentence per image entry, one
  job per image, logged in take telemetry. Still unmeasured here;
  the angles A/B it was originally queued with is superseded
  (see the panel-sheet correction above), so the role-sentence
  measurement stands on its own.**
- **Role sentences carry NEGATIVE boundaries, and the binding
  never changes mid-production** (brainrot-prompting
  2026-11-27, S7 — Elser, Segmind). A role sentence states not
  only the image's job but what must NOT transfer from it:
  "@Image2 defines the environment; do not transfer its
  character." And the sameness rule: the same image keeps the
  same role, the same slot order, and the same wording across
  an entire production — re-binding a familiar image to a new
  job in a later vehicle is a drift source, not a convenience.
- **Dialogue syntax is surface-specific even within one model
  family** (Veo: colon-after-speaker on Vertex, quoted lines on
  the Gemini API). Our quoted speech synthesized verbatim — a
  fingerprint of what our wrapper is not. Production stakes are
  low: generated audio is dropped in assembly regardless.
- **Kling image API quirk** (single vendor, documented): its
  `negative_prompt` silently does nothing in image-to-image mode.
  Whether our image tool shares that shape is untested — every
  exclusion written into a ref-conditioned image call may be
  inert; exclusions are proven only in text-only image calls
  until the A/B lands.

CONFIRMED, NO ACTION (web agrees with our bank): unstated aspect
follows the input images (Seedance "adaptive", MiniMax same);
no flagship model takes audio input — ours is industry-normal;
identity carries strongest, fine details (freckles, logos) drift;
prompt simplicity + one-variable iteration (Runway) matches our
one-axis-per-reroll law.

REFUSAL SURFACES (brainrot-prompting 2026-11-27, S26 — OVERT,
NeurIPS 2025; Scenario's published permissiveness testing):
- **A refusal rate is a property of the SURFACE, never of the
  model.** OVERT measured DALL·E 3 refusing 51.7% of benign
  prompts on the web surface vs 18.5% through the API — and
  88.0% vs 7.5% in the privacy category. Never generalize a
  rate measured on one surface (or one wrapper) to another;
  our own telemetry is surface-specific to this tool by
  construction, which is why it outranks every published rate.
- **Permissiveness ranking, for future routing only** (our
  generator is fixed; this is context, not a route): Gemini
  strictest on brands/characters; GPT Image strict on real
  people; Recraft most lenient for copyright characters and
  real people; Flux 2 lighter. On the video side, MiniMax H3
  is the published fallback when Kling V3 blocks, and Seedance
  2.5 reads more permissive than Kling V3 for playful /
  stylized material.

## Image-ref doctrine

### What carries, in strength order
1. **Character identity carries strongest.** Species, colour, ears,
   scarf, chest light, signature prop persisted across a complete
   scene change (room → pier) in V-03 — and even *overrode drift in
   the second ref* (the image model had given RefB disc ears; the
   video came back with cat ears, leaning on the stronger/first ref).
2. **Composition and layout** carry when output aspect matches ref
   aspect: V-03 frame 0 was a near-replica of RefA (MAE 43.17; colour
   probes within ~2 points on every channel).
3. **Prop singularity** comes from the image, not the words: text-only
   V-02 multiplied "one giant key" into key-rings and a small key;
   image-conditioned takes kept exactly one.
4. **Exact hue does NOT reliably carry.** RefA's magenta walls
   (26.28% probe) came back purple in V-01 (magenta probe 0.11%,
   purple bucket 13.2%). Identity and layout held; colour values
   drifted. Never QC-pass or QC-fail a take on hue alone without
   checking whether the drift class is this one.
5. **Text alone cannot reproduce a reference scene.** The same words
   with no image produced a different, busier room and a different
   cat face (V-02). Words describe a concept; an image pins a design.

### The recipes (full versions: IMAGE_REF_PLAYBOOK.md §i–vi)
- **First-frame lock:** framing text → image → action text. Lands a
  near-replica open **only if the ref is at the target aspect**; a
  conflicting aspect demand forces a recomposition (V-01: MAE 82.51,
  zoomed, re-posed). The lock holds ~0.5 s before motion/transformation
  begins (V-03 probes: signature intact at 0.5 s, dissolving by
  0.75 s) — a hook frame and a clean cut point, not a held tableau.
- **Image-in-image motion (2026-11-24, measured in production —
  MV-30/31/32 fix waves, MV-33):** once a good still exists, keep
  it as the image and prompt the motion as image-in-image —
  "make this image move" plus the direction of motion, short,
  positive-only, no negative phrasing. The rejected alternative
  is the panning photo: a still treated as a backdrop to pan
  across reads as a photograph, not a shot. The still is the
  scene; the words only say how it comes alive. Corollary law
  (Slopcannon governs the gate): stills are INPUT only, never
  output footage — a still never ships as a take.
- **Character anchor:** the character's clearest full-design image
  goes **first**; still restate the invariant traits in every text
  entry. One strong anchor image early beats trait lists. Default
  anchor SET (2026-11-27, learn-deeply): 3–4 separate angle images
  per character — frontal first, then profile, back/detail — not
  a composite panel sheet; panels are QC reference only outside
  the three primary-reference cases (see the panel-sheet
  correction + S6 refinement under vendor consensus).
- **Face scale + drift repair (brainrot-prompting 2026-11-27,
  S17 — PixMind, Luma, InVideo):** for identity-critical shots,
  the face is ≥20% of frame height — below that, no reference
  discipline holds the identity, whatever the vehicle says.
  And drift is repaired in the MASTER ASSET SET, never by
  chaining off the latest variant: a drifted take is a dead
  end, not a new anchor. This composes with last-frame
  chaining rather than contradicting it — the chain carries
  the WORLD from take to take, while identity always
  re-anchors to the master set (chaining is also the
  published fix for continuity — Razi, WaveSpeed — which is
  exactly the house STRONG REFERENCE rule, confirmed).
- **Two-image journey:** interleave framing text → image 1 →
  transition text naming image 2 → image 2 → arrival text. Measured
  shape: **start-anchor → ~0.5 s morph at 0.5–1.0 s → an invented
  middle scene in neither ref → ~9 of 10 s in the second image's
  world**, landing on a recomposed version of image 2 (MAE 51.85 —
  the end anchor is the *least* exact in the chain). Use for
  location-change / transformation / travel bridges. NOT a storyboard
  of equal beats and NOT a crossfade: for timed panels, generate one
  clip per panel and cut in assembly.
- **End-frame / target-frame:** the target picture goes **last**,
  introduced by destination language ("ends at the second image").
  Expect a recomposed landing (the lighthouse gained a house; the cat
  re-centred). If the exact frame must appear verbatim, lay the still
  in during editing — the generator will not reproduce it.
- **Generate-the-ref-first pipeline (the standard WuBu route):**
  (1) design the ref for measurability — bold shapes, one signature
  prop, distinctive palette — via `media.generate_image` into the
  project dir; log md5 + snapshot_id. (2) **Read the ref back before
  using it** — RefB itself arrived with drifted ears; a bad ref
  poisons every downstream take. Re-generate or accept-and-note.
  (3) Feed it to video ordered per the recipe above; text carries
  duration, aspect, action, any quoted speech. (4) Probe the output
  (ffprobe + frame 0/mid/late extraction + probe/MAE comparison)
  before the take enters a volley. (5) Mute generated audio in
  assembly — always (Slopcannon: generated audio is never a
  soundtrack or timing source).

### Always state aspect in text
For the one-16:9-master rule this is mandatory, not hygiene: an
unstated aspect **follows the attached images** (3:2 in V-03), and a
ref at the wrong aspect also degrades the first-frame lock. Generate
or choose refs at master aspect, and still write the aspect line on
every call.

### Anchor-still-per-character playbook (2026-09-26, still governing)
This doctrine is the measured confirmation of the consistency
playbook adopted 2026-09-26 (`~/workspace/wubutv-network/CONSISTENCY_RESEARCH.md`):
lock identity first with a reference image, then animate — extract a
canonical anchor still per character from an accepted piece and pass
it on every new generation, keep the full text description alongside
it, chain snapshots for direct sequels, and keep detail-tile QC. The
2026-09-26 A/B (text-only vs reference frame, same character, new
setting) found cross-clip identity clearly favored the image
reference; the 2026-11-06 lab measured *why and how much* (MAE 43–52
vs ≈111) and added the limits: recognizably the same character, never
pixel-identical; per-take face/prop QC remains necessary.

## Audio doctrine
- There is no way to supply audio, words, timings, or a lip-sync
  target to this generator. Anything claiming otherwise is wrong
  about this tool.
- Quoted speech in text IS synthesized verbatim (V-01) — and is still
  dropped in MV assembly, always. It is never a timing source.
- **Transliteration prompting (2026-11-24, measured in
  production — MV-33, MV-34):** sung lines in prompt text are
  written phonetically, as performed, not as spelled — the
  generator performs what it can pronounce, and orthography
  that fights the performance costs takes. A line refused in
  standard spelling landed when carried by transliteration
  only (MV-33); a transliterated hook ("Jensun's back") was
  performed back in true wording (MV-34). The true lyric sheet
  stays the sole QC/ASR/caption authority — transliteration
  lives only inside prompt text, and every fire's respelling
  is ledgered so its effect is measurable (Slopcannon governs).
- Unprompted audio is a lottery (invented dialogue vs near-silence
  under identical no-instruction conditions). Never plan a take
  around its generated audio, in either direction: do not count on
  speech, do not count on quiet.

## Failure modes (measured or directly implied)
- **Hue drift under conditioning** — magenta → purple while layout
  and identity held (V-01). Expect it; don't chase it with rerolls
  unless the hue itself is a gate (e.g. wordmark colour — Slopcannon
  QC governs).
- **Recomposition under aspect conflict** — demanding 9:16 against a
  3:2 ref rebuilt the scene (zoom, added tail, redrawn feet, smaller
  re-posed key). Match ref aspect to target aspect instead.
- **Prop multiplication in text-only mode** — "one giant key" became
  several (V-02). If a prop must be singular, condition with an image.
- **Invented speech / unpredictable levels** — see Audio doctrine.
- **End-anchor softness** — the destination frame is recomposed more
  than the start frame (MAE 51.85 vs 43.17). Cut on the landing in
  assembly rather than expecting a hold.
- **Ref poisoning** — drift generated INTO a ref (RefB's ears)
  propagates or gets silently "corrected" toward the stronger ref;
  either way, read refs back before use (pipeline step 2).

- **Photoreal-likeness conditioning refusals (MV-34, measured
  2026-11-24).** The compact recipe — approved stack still as
  first frame + description paragraph — went 0/6 refused at the
  output checkpoint on undisguised photoreal Huang stills,
  including an empty-office scene with no person in frame: the
  conditioning image itself is implicated, not scene content.
  The route that landed the build (10/10 KEEP) was
  **description-only T2V**: no conditioning image at all,
  identity carried by costume-shorthand text (the black leather
  jacket IS the silhouette). Conditioning route is therefore an
  empirical per-figure choice, pilot-tested on one fire — never
  assumed. On the description-only class the refusals move to
  the INPUT checkpoint and ride in the prompt TEXT: a
  proper-name hook quoted 2+ times in one vehicle, intensifier /
  escalation language ("erupts", "burst open", "TWICE… louder…
  BIGGER"), and maximal crowd staging (cheering crowds, phones
  raised, hero stride through a parting crowd) all refused;
  plain verbs, solo staging, and transliterated hook repeats
  landed. Full doctrine: Slopcannon, MV-34 AMENDMENT.

## UNTESTED — fenced, unproven, do not build workflow on these
Everything in this section is schema-plausible or externally
documented but **not measured on WuBu's tool**. A plan may name one
of these only as an experiment with a fallback, never as a load-bearing
step.

1. **`resume_from_snapshot_id` chaining — ONE HOP MEASURED
   (staleness fix, 2026-11-22 fold).** This row previously read
   UNTESTED; the Slopcannon skill records probe P1 (2026-11-13)
   as measured: one text entry on the prior snapshot continued
   the scene, frame-0 MAE 45.24 against the resumed ending,
   same base snapshot id with a new suffix. So one-hop resume
   carries scene/context at conditioner strength (consistent
   with the one law above — a continuation, never a frame
   source). What remains unproven is MULTI-HOP chaining:
   vendor documentation (Luma) says each hop inherits a single
   frame and drift accumulates, so assume compounding drift
   until a two-hop probe lands.
2. **Style-only transfer.** Style demonstrably carried along with
   everything else in V-01/V-03, but no test isolated style (a style
   exemplar of an *unrelated* subject). Conditioning appears to be
   whole-image, so expect subject leakage. One-call follow-up: attach
   an unrelated-subject style ref, write the new subject explicitly,
   probe for leakage (playbook §iii).
3. **More than 2 images in one call.** Untested entirely. The
   2-image behavior (front-loaded morph, destination-dominant) gives
   no license to extrapolate to 3+.
4. **Also untested** (audit §8): image-after-text vs image-before-text
   ordering for a *single* image (V-01 was image-first); long prompts;
   photoreal subjects; human identity refs; negative prompts; any
   duration other than 5 s / 10 s. Each is a one-call follow-up on the
   lab's probe harness.
5. **Quotes-vs-colon dialogue syntax and the subtitle-garble
   question (brainrot-prompting 2026-11-27, S12 — CapsAI / MIT
   Tech Review; Jesi Wicks).** Published evidence: Veo burns
   GARBLED SUBTITLES into up to ~40% of dialogue scenes, and
   Google's own guides conflict on the dialogue syntax (quotes
   on one surface, colon-no-quotes on another) — so the syntax
   choice may itself steer the garble. Our quoted speech
   arrives verbatim (V-01), but subtitle burn-in on dialogue
   takes has never been probed here. PROBE (one call): the
   same dialogue scene fired in quoted form and in colon form,
   read for burned-in text and garble. Until it lands:
   SUBTITLE-GARBLE is a named check on every dialogue take's
   QC read — a take with legible invented subtitle text is a
   reject class (Slopcannon G2 governs), and garble sightings
   are ledgered against the syntax the vehicle used.

## Published prompt corpus (registered 2026-11-27, brainrot-prompting fold)

Verbatim genre prompt sources, registered as MINING SOURCES
for future builds — raw material to steal craft from, NOT
rules: nothing here is house law until a fold or a measurement
promotes it. Registered, not downloaded; the corpus itself is
never copied into this skill. (Context: no named factory
publishes its own prompts — everything below is a vendor,
studio, or tutorial reconstruction.)

- **Frutti.ai Prompt Book 2026** —
  https://frutti.ai/ai-video-prompt-book-2026.pdf — 698 free
  prompts, 78 characters, 16 format packs. The largest single
  mining source; its house rule (one subject / one conflict /
  one action / one payoff in the last frame) is already folded
  into Slopcannon as BP-6.
- **KreatorFlow** —
  https://kreatorflow.ai/guides/ai-fruit-drama-video — three
  full Seedance fruit prompts with the @handle workflow;
  dialogue in {braces} with (tone) tags.
- **MakeViral** —
  https://www.makeviral.ai/templates/ai-fruit-story — complete
  published prompts (2,978 and 2,791 chars) including the
  verbatim safety closing block the genre runs: adults only,
  modest clothes, original characters, no brands / logos /
  readable text, "hugs only, no kisses".
- **Atlas Cloud** —
  https://www.atlascloud.ai/blog/tips/ai-fruit-drama — a full
  15s wedding-episode prompt plus API notes; source of the
  outfit-repeated-next-to-name rule (Slopcannon BP-7).
- **Dawnwood template** —
  https://dawnwood.ai/guides/seedance-2-0-prompt-guide/ — a
  vertical-drama studio's full Seedance production template
  plus its fix table (anti-clone line, expression-from-cut-
  direction, voice-stops-dead, silent-scene line — folded into
  Slopcannon BP-1/BP-2).
- **Rushilo workflow** —
  https://rushilo.com/blog/make-ai-animal-fruit-story-videos —
  a 9-step fruit-story production workflow with a worked
  character prompt: 4-angle sheet, character bible, 2–7-word
  lines, ~20 lines per 29s, ≤6s clips, behavioural prompts
  over camera jargon (r/aitubers creator).

## CINE STYLES FOLD (2026-11-27, msg 1274 — prompts / cinematic
styles / shooting deep research)

Source: `~/workspace/research_notes/prompts-cinematic-styles-shooting-20261127-2044/report.md`
(284 lines; official guides opened in full: Google Veo 3.1,
Kling, Runway Gen-4; fal Seedance/Kling 3.0 republications).
Our generator's model is unnamed, so — per the meta-rule above —
everything here is VENDOR-SCOPED porting knowledge: it governs
how a shot card is RENDERED when a vehicle is written in a
model's dialect, and it sharpens cross-vendor consensus. It does
not override anything measured on our tool.

- **Formula ORDER is the only documented weighting** (cine #1).
  The published formulas disagree on order, and order is what a
  model reads as priority: Veo 3.1 = [Cinematography] +
  [Subject] + [Action] + [Context] + [Style & Ambiance]
  (camera-first); Kling = subject + action + scene + camera +
  lighting + mood (subject-first); Seedance 2.0 = subject +
  action → camera → sound → transitions; Seedance 2.5 =
  [reference declaration] + [one-line summary] + [timeline] +
  [global tail]; Runway Gen-4 = motion ONLY over the input
  image, positive phrasing only. Porting a prompt between
  dialects without re-ordering is a named failure class.
- **Negatives diverge per model — video edition** (cine #3;
  extends S23, which covered image models). Runway: NO negative
  mechanism — rewrite the exclusion positively. Veo: the main
  prompt describes the absence scenically; the separate API
  negative field takes bare nouns only. Kling ≤2.6: a separate
  negative field works and is aimed at STABILITY, not content —
  the verbatim tested block (Artlist): "no camera drift, no
  handheld movement, no sudden zooms, no facial warping, no
  changing facial features, no flicker, no motion blur".
  Seedance 2.5: negatives reportedly bite only on subtitles /
  audio. Kling 3.0's negative-field behaviour is UNVERIFIED —
  no official guidance found; do not assume the ≤2.6 behaviour.
- **Dialogue grammar is model-specific** (cine #4; extends
  S11/S12). Veo: the line in quotes, with `SFX:` and
  `Ambient noise:` as separate labelled lines. Kling 3.0:
  `[Character: name, tone]: "line"`, the ACTION written before
  the line, and `Immediately,` as the turn separator between
  speakers. Our tool synthesizes quoted speech verbatim (V-01)
  — these grammars matter when a vehicle is deliberately
  written in a named dialect, and for reading foreign prompt
  corpora correctly.
- **Role statements, fullest published form** (Seedance 2.5
  role template; refines S7): a reference declaration can split
  the jobs by CHANNEL — "@Image 1 defines <subject>'s
  <appearance/clothing/material>. @Video 1 defines
  <motion/camera/pacing>. @Audio 1 defines <voice>." Our role
  sentences already do appearance; when a vehicle carries a
  motion or voice reference, name its channel job the same way.
- **Extension prompts name the constants BEFORE the new
  action** (cine #8): a continuation vehicle first restates
  what does not change (world, wardrobe, light, positions),
  then the new action. This is the prompt-text half of the
  STRONG REFERENCE rule; the image half is unchanged.
- **Hailuo bracket syntax — FENCED, reference only** (cine
  #14): `[Push in]`, `[Pan left, Pedestal up]` — up to 3
  simultaneous bracketed commands; sequential brackets =
  sequential moves. Documented ONLY for Hailuo 02 / 2.3 /
  Director, NOT H3, and not our tool. The one place syntax
  genuinely outperforms prose; do not port brackets into our
  vehicles.
- **Fabricated flags — REJECTED**: `--cfg`, `--camera` and
  similar parameter flags circulating in aggregator guides
  appear in NO official guide; never write them. Kling
  `(term:1.3)` weighting: SINGLE-SOURCE (Versely), absent from
  every official guide, contradicted by MinionArts — NOT
  adopted, do not use.
- **Multi-shot single generations — KNOWN, NOT ADOPTED**
  (cine #5): Seedance/Kling take `Shot 1:/Shot 2:` labels
  (Kling ≤6 shots) and Veo takes `[00:00-00:02]` timestamps.
  Our production shape stays one clip per shot (learn-deeply
  NOT-transplant list, 2026-11-27): the labels are recorded so
  foreign corpora read correctly, not as a route.
- **GAPS (honest, from the report)**: no published prompt
  guide or verbatim style block exists for NEWS BROADCAST or
  TELENOVELA looks — any block for those is inference, never
  present one as sourced. The soap-opera recipe in the report
  is synthesis from video breakdowns, not creators' prompts.

## Evidence pointers
- Full audit (claims + numbers): `video-api-lab/VIDEO_API_AUDIT.md`
- Recipes in full: `video-api-lab/IMAGE_REF_PLAYBOOK.md`
- Every call logged (prompts, md5s, snapshot IDs, frame md5s):
  `video-api-lab/TEST_LOG.md`
- Probe harness: `video-api-lab/measure.py`; refs/videos/frames kept
  in the lab dir.
- Index of everything: `~/workspace/wubutv-network/musicvideo/MONDO_INDEX.md`
