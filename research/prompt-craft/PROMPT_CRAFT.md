# Prompt Craft — the workflow skillset for the local Cannon

Gathered 2026-12-14 from the scene's published making-ofs
and craft guides (sources at the end). Written as
**workflows, not models**: model names appear only as
current instances of a job. When a model is superseded, the
job stays and the instance changes. This is the prompting
layer of the Home Cannon — how to make the images, the
panels, the motion, and the sync, on local tools.

Companion docs: `research/home-slopcannon/CHARACTER_SHEETS_AND_PLATES.md`,
`THE_SINGING_TAKE_GUIDE.md`, the video-api-mastery skill
(measured behavior of the hosted tools), SLOPVAULT (who to cast).

## 0. The stack in one page

1. **Measure the song first.** Beat grid, downbeats, word
   timings (forced alignment on the vocal stem). Every later
   decision hangs off this grid. The audio is the authority;
   nothing time-stretches the song.
2. **Lock identity in text.** One canon paragraph, pasted
   verbatim into every image prompt. Two lengths (close /
   wide). Constants vs variables written down.
3. **Make plates, not frames.** Batch stills per look/world;
   check every plate before it feeds a video; fix the source
   plate, never the clip.
4. **Panels carry continuity.** Character sheet (face panels
   + outfit panels), location sheet, storyboard sheet. Each
   reference gets one named job in the prompt.
5. **Motion prompts say only what moves.** Invariants block,
   one subject verb, one camera vector, pacing terms. Never
   re-describe the person the first frame already defines.
6. **Sync is a pipeline, not a hope.** Quote sung words when
   the model can't hear; place takes by visible lips; warp
   with DTW when the take drifts; cut on downbeats; face on
   screen under ~40% of runtime.
7. **Variance is a dial you log.** Seed, denoise band, CFG,
   weights — locked stack, one variable per run, manifest
   with every asset. Discard drifters without sentiment.

## 1. Identity lock — coherence starts as text

The strongest published proof is Claudia: three films, three
worlds, a dozen outfits, one person — no character
reference, no trained model, no face swap. Her identity is a
paragraph of text written into every prompt, plus checking
habits. The rules that made it work, generalized:

- **Canon paragraph, verbatim, every prompt.** Never
  paraphrase. The paragraph carries: age as a number, bone
  structure, skin, hair architecture, the one accent (color +
  placement), the signature prop. Example shape: "a
  28-year-old [ethnicity] woman with a grown-up angular
  face, defined cheekbones and a strong jawline, pale skin
  and light freckles, a glossy black blunt jaw-length bob
  with heavy straight bangs and one clay-orange streak
  through the bangs, a small flat clay-orange eight-pointed
  star hair clip, a thin headset microphone at her cheek."
- **Two lengths.** Full text for close/medium; short text
  for full-length/wide. Full text in a wide shot makes the
  model crop to the face whatever the framing says. Far
  away, face doesn't matter — silhouette and accent do.
- **Pin what drifts.** Ethnicity pinned because unpinned it
  changed shot to shot (twelve plates re-rolled). Age pinned
  as a number + adult bone structure; never write "young" —
  it pulls toward teenage. Whatever your character's drift
  axis is, name it and pin it.
- **Constants vs variables table.** Head never changes;
  clothes always can. Write the table before production:
  hair/accent/prop/face = constant; wardrobe, light, grade,
  set, even material (glass, chrome, porcelain) = variable.
  Recognizability lives in 3–4 constants that read at
  thumbnail size.
- **Casting call before commitment.** Three directions, each
  as turnaround + catwalk shot + expression sheet. Pick the
  silhouette that reads smallest. Then freeze.
- **Distance set.** Same look, plain studio, close-up to
  wide: shows how much face survives at each scale and which
  text length each framing needs.
- **What failed, recorded:** identity passes redrawing each
  plate drifted and refused poses; face sheets as image
  prompts imported their multi-head layout, and a single
  face over-conditioned (close-up head on a distant figure).
  Image reference was right exactly once: a colossal
  sculpture of her face, weighted 0.75 close / 0.4 wide.
  Lesson: text carries identity; image refs are for objects
  that must match exactly, weighted by distance.
- **Plate checklist before anything is built on it:** accent
  count/placement, signature prop, adult face, natural
  anatomy at 100%, no text/letters/logos (type is drawn in
  code), palette discipline (no stray accent color), not a
  near-duplicate of a used plate.
- **Fix the source, not the frame.** Re-roll (the other
  images in the batch are a free variant pool), or edit the
  plate with an image-edit model listing what must stay
  ("keep her face, hair, streak, clip and the light
  exactly"), then re-make everything derived from it. Never
  paint by hand; never patch clip frames. Crowds: make the
  set with the lead alone, add others by edit model — extra
  limbs double faces in one pass, and a broken body in a
  video model only gets worse.

## 2. Panels — sheets that carry continuity

Three sheet types, three jobs. A sheet is a contract: every
panel has one job, and the prompt names each reference's job
(**cite-with-purpose**: the model does not know what
[Image3] is for; it inherits whatever signal the prompt
assigns).

- **Character sheet.** Five panels: front, three-quarter,
  profile, full body, large close-up — one face, one outfit,
  one hairstyle. Refined layout: 16:9 canvas, four vertical
  panels; first two carry the face (straight-on close-up,
  true 90° profile at same scale), last two carry the outfit
  (front/back, **cropped at the neck** so the head is out of
  frame — the collar is the topmost thing visible). Neutral
  grey background (~#b0b0b0) in every panel, soft even light.
  Face panels and outfit panels must not compete: a head in
  an outfit panel is a second identity claim.
- **Location sheet.** Same discipline for the place: the
  room from the angles the shots need, light direction
  fixed, key practicals placed. Lock the face, lock the
  place, then roll camera.
- **Storyboard sheet.** One image, 8 panels (2×4, black
  borders), rendered once, then animated as a single fluid
  clip in reference mode — character/outfit/room/lighting
  consistency across a multi-action shot, one sheet carrying
  all of it. The 6-element storyboard prompt: (1) structure
  ("storyboard sheet of 8 panels arranged 2×4, 4:3 frame
  each, black borders, white between"), (2) protagonist (same
  fictional character: age, body, hair, skin, wardrobe
  traits), (3) setting (one location, window light
  direction, key objects, the wall behind), (4) story (3–4
  lines of arc, NOT step-by-step — the model fills panels),
  (5) movement (each panel advances the action; name them),
  (6) visual continuity (palette, lens, grade). Numbered
  tags + title + one caption sentence per panel help the
  video model read order. Treat the sheet as loose guidance
  for one fluid take, not eight cuts.
- **Reference budget discipline.** Multi-reference modes
  (instance: 9 images / 3 videos / 3 audios) reward
  assignment, not volume: "[Image1]–[Image4] only for her
  face, hairline, eye shape, expressions. [Image5] for the
  blue jacket wardrobe. [Image6]–[Image9] environment and
  lighting. Preserve identity throughout." Motion transfer:
  "Keep the body timing, rhythm, and camera movement of
  [Video1], but replace the dancer with the character from
  [Image1]."
- **Sheets as references, plates as first frames.** Two
  different mechanisms: a sheet attached as reference guides
  identity across a shot; a plate as first frame anchors
  pose/set/light/camera and the model continues from it.
  Know which one a given model actually honors (measured,
  per model — see video-api-mastery), and don't send a sheet
  where a first frame is expected: the grid layout leaks in.

## 3. Image workflows — t2i, img2img, edit, adapters

Four method families, trading effort against durability:
fixed text (above), reference adapters, editing models,
trained LoRA. Local stack, in ladder order:

- **Text-to-image plates.** Canon paragraph + wardrobe text
  + action/place. Batch per look so plates share a light.
  Generate more than needed; selection is the craft.
- **Image-to-image = schedule dial.** Denoise strength is
  where in the noise schedule you start; it controls how
  much of the source survives. Bands: 0.15–0.29 micro-retouch
  (85–95% retained); **0.30–0.45 layout held, light/color/
  material edited (65–80%)**; 0.45–0.65 style transfer
  (45–65%); 0.65–0.85 composition rebuild, identity at risk;
  0.85+ near-t2i. **0.4 is the refinement value.** Rules:
  steps × denoise ≥ ~8 actual steps or the result is muddy;
  CFG steers toward prompt but cannot restore structure the
  schedule erased; normalize source to final dimensions
  first. **Iterate at 0.4**: three passes with a refining
  prompt steer gradually and controllably, where one big
  prompt gambles. Probe with a ladder (0.25 / 0.50 / 0.75,
  same seed) and pick the smallest sufficient departure.
  Before the prompt, write the preserve contract: what must
  not change, the one change wanted, the output shape. One
  primary change per pass.
- **Edit models** (instance: Kontext-class, Qwen-Image-Edit,
  GPT Image): instruction edits that keep the subject —
  plate corrections, crowd additions, wardrobe swaps. No
  strength slider, so preservation is written into the
  prompt: list invariants first, then the single change.
  Drift accumulates over successive edits; re-anchor to the
  canon plate instead of chaining edits of edits.
- **Reference adapters (local, no training).** IP-Adapter
  (style+content, weight 0.6–0.8; FaceID variant weight
  0.7–1.0, variation noise 0.0–0.3 — noise 0.0 for maximum
  consistency); InstantID (single face, SDXL; CFG 4–5 to
  avoid burning); PuLID (face lock on FLUX-class, insert ID
  early for stylized work); InstantCharacter (strongest
  no-training adapter in 2026 evaluations, Apache 2.0);
  native multi-reference conditioning (FLUX.2-class, up to
  10 refs) where available. Same reference + same weight +
  same settings every shot; change only pose/scene in the
  prompt; face-detail pass per output for consistent quality.
  Licence check before commercial use: FaceID/InstantID
  weights are non-commercial research; Kontext-dev likewise.
- **Character LoRA** is the gold standard for a long-running
  cast member: ~30 approved keyframes, 1,500–3,000 steps,
  rank 16–32. Train only after the canon text and plates are
  frozen — a LoRA of a drifting character locks the drift.
  Stack LoRA (≤0.6) + adapter for stylized scenes.
- **Lock stack manifest.** Seed alone is not a
  reproducibility contract: model version/hash, sampler,
  scheduler, steps, CFG, resolution, prompt weights, denoise
  — record all of it with every asset. Change one variable
  per run or comparisons mean nothing.

## 4. Motion prompts — say what moves, nothing else

Once the first frame or references define the person, the
prompt's job flips: describe temporal change, never static
appearance. Re-specifying physical features makes the model
blend keyframe pixels with generic training weights — a
hybrid face morphing toward a stock figure.

- **Operational structure:** (1) static invariants block —
  what must not transform ("keep identity, face, hair with
  one clay-orange streak, star clip, mic and wardrobe
  exactly as in @Image1 throughout; only one Claudia
  appears; natural anatomy, five fingers, normal eyes");
  (2) one primary subject action, biomechanically plausible
  from the source pose, quantified ("subtle 15-degree head
  turn to screen-left, maintaining eye level" beats "walks
  dynamically"); (3) secondary dynamics kept subordinate
  (wind, rain, background life); (4) pacing terms — concrete
  velocity language, not adverbs of excitement.
- **Six-part cinematic prompt** when the model takes prose:
  shot size → camera behavior → subject + one clear verb →
  environment → light (source, direction, temperature) →
  look (lens, depth of field, grain, ratio). One camera
  instruction per shot. Separate camera vector from subject
  motion explicitly, or the model confuses them: "slow
  push-in dolly forward along the central axis, shallow
  depth of field, static subject holding eye contact" /
  "smooth lateral tracking left to right, 35mm perspective,
  background parallax, subject centered" / "conservative
  orbital arc at eye level, 45-degree sweep, locked focal
  plane."
- **Delegate change to the camera.** Lower motion strength
  (conservative scale for human subjects) and let camera
  movement carry the visual change — optical physics and
  parallax are what models calculate well; anatomical
  deformation is where melting lives. Negative tokens:
  morphing, distorted anatomy, warped fingers, flickering
  light, extra limbs, jump cut, watermark.
- **Chain clips.** Each new clip starts from the last frame
  of the previous when continuity matters; the cut reads
  motivated instead of assembled. But never start two clips
  from the same frame — vary the plate. Trim the first and
  last few frames of every clip; morphing and drift live at
  the edges.
- **Check against the sheet, discard drifters.** Four
  checks per take: face shape/features, hairline/hairstyle,
  outfit/colors, build/proportions — plus the character's
  own constants (streak side, clip, prop). Known slip modes
  to hunt: accent lost on some looks, printed fabric in the
  wrong color, wardrobe quietly changed mid-clip. Identity
  anchor weakens over clip length: short takes, more of them.

## 5. Timing, warping, sync — when the model can't hear

Our standing condition: hosted generator takes no audio
input; local models vary. The linkage that works regardless:

- **Quote the sung words.** A model that never hears the
  song still shapes mouths to quoted text: write the exact
  line in quotes in the prompt, then place the take on the
  song by her visible lips. Favor moving medium shots,
  profiles and cutaways; few short singing close-ups.
- **Take length ≤ ~8 seconds** for singing; isolate the
  clean vocal, cut the song into phrase takes, start each
  from a close-up plate. Check closures frame by frame:
  lips must close on every b, m, p in the visible edit.
- **Face budget:** singer's face on screen under ~40% of
  runtime. Cutaways are not filler; they are the sync
  insurance that hides small misses.
- **Drift is measurable, so warp, don't nudge.** Generated
  singing drifts: 25–170 ms measured on one model, lines
  sung 10–16% slower on another. One offset cannot fix a
  time-varying error. Apply **dynamic time warping** between
  the take's own soundtrack and its intended song window;
  map song time to take time along that path; recheck lips
  against the intended vocal. Silent takes: align on visible
  consonant closures instead. Speed-ramp the gaps between
  phrases, never the phrases themselves.
- **Beat grid is the edit's skeleton.** Build the beat map
  before trimming visuals; major cuts on downbeats, snare
  backbeats, or syllable boundaries; verify the map at head,
  middle, tail. Sample-accurate setup: 48 kHz project (2,000
  samples per frame at 24 fps), resample 44.1 kHz stems
  before editing, constant frame rate conversions up front,
  audio stretch locked at 100% while time-remapping visuals.
- **Local audio-conditioned route** (instance: LTX-class
  joint AV models): freeze the isolated vocal as a latent —
  encode with the audio VAE, zero noise mask on the audio
  latent, concatenate with the image-to-video latent, sample
  — the model generates video around a vocal it cannot
  change. This is the local answer to "no audio in": give
  the model the audio as a fixed condition, not a request.
- **Repair before retake.** A lip-sync repair pass
  (instance: sync-class models; locally LatentSync/MuseTalk
  family) fixes closure failures cheaper than a re-roll —
  then recheck the visible edit, because repair can move a
  closure to just before/after the letter.
- **Lyrics and type in code, always.** Word-synced karaoke
  typography, titles, counters: rendered deterministically
  from the alignment, never generated. The model corrupts
  text; code lands every word on its frame. (Our forced
  alignment is the clock: ~100 ms mean error, p95 ±380 ms —
  good enough for word pops, checked against closures for
  mouth work.)

## 6. Variance control — the dials, logged

- **Seed discipline:** fixed seed for attributable
  comparisons and batch consistency; new seed to explore.
  Batch variant pools are free — the unchosen images of a
  job are tomorrow's plates.
- **One variable per run** when diagnosing; separated probes
  (denoise ladder, weight ladder) instead of vibes.
- **Weights are identity claims:** reference weight up =
  likeness up, freedom down; image-prompt weight by distance
  (0.75 close / 0.4 wide in the sculpture case). Adapter
  noise 0.0 = maximum consistency, raise only for variation
  you intend.
- **CFG** 4–7 as batch default; 8+ only for controlled
  contrast tests. High CFG with identity adapters burns.
- **Discard rate is a budget line.** Twelve plates re-rolled
  for one drift axis is normal craft, not failure. Plan
  batches assuming selection, and never build downstream
  work on an unchecked plate — errors compound through every
  derived clip.

## 7. How the linkage chains (the whole machine)

Song grid (alignment + beats) → canon paragraph + constants
table → casting/distance set → plate batches per look →
plate checklist → character/location/storyboard sheets →
first-frame or reference-mode motion (invariants + one verb
+ one camera vector) → closure check → DTW warp to song
window → downbeat edit with cutaway face budget → code
graphics (lyrics, counters, type) → manifest log of every
lock-stack. Each stage's output is the next stage's
contract; a failure is fixed at the earliest stage that
owns it (plate, not clip; prompt text, not paint; warp path,
not offset).

## Sources (checked 2026-12-14)

- Claudia consistency wiki + character page + BLISS making-of
  (claudiagallery.vip, claudia.media, claudia.family) — canon
  text, two lengths, constants table, plate fixes, first-frame
  motion prompt.
- bricaud.github.io slopcore essay — genre workflow, six steps.
- Pure Wave Productions character-consistency guide — five-panel
  sheet, write the scene not the person, last-frame chaining.
- AI Video Field Guide (ai-video-guide.vercel.app) — cite-with-
  purpose references, 8-panel storyboard method, 6-element prompt.
- WunderNode character-sheet workflow — panel jobs, neck-crop
  outfit panels, grey discipline.
- asktenured lip-sync playbook — DTW warp, drift measurements,
  quoted-words method, frozen-vocal-latent LTX workflow.
- AI Creator U lip-sync method — ≤8s takes, closure checks,
  40% face budget. aimusicvideogenerators sync guide — beat
  maps, sample-accurate setup.
- ComfyUI character-gen / face-id skills (GitHub) + anima
  identity-preservation guide — adapter ladder, weights, LoRA
  parameters, licence flags.
- Img2img denoise guides (artaimis, sameralqaisi, koox, Forge)
  — bands, 0.4 refinement, steps×denoise rule, lock stack,
  preserve contract.
- Yiha / Domer motion-prompt guides — invariants architecture,
  camera vectors, six-part cinematic prompt, edge trimming.
