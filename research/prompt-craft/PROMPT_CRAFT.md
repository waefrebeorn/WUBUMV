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
Prompt law: `SAUCE/02_PROMPTS.md`, `SAUCE/11_BEFORE_AFTER.md`,
`SAUCE/15_PLATES_AND_STORYBOARDS.md`; fill-in shapes in `templates/`.

**Identity law that governs §1 below.** Two tracks. A real person is
never described in prompt text and never named in a prompt:
likeness-in-image only, opened with "Use the likeness in image exactly:
same man, same face, same costume as the reference images, likeness 101,
do not redesign, do not beautify, do not change age.", every reference
given one named job, right three attached (identity sheets + one
composition + max 2 guests), real sheets only, credit travels. Canon
text — §1's whole method — is for invented characters, and is marked
`INVENTED CHARACTER — canon text:` wherever it is pasted. Claudia (§1)
is an invented character; her paragraph is the model for Track B, not a
licence to describe a real person in words.

## 0. The stack in one page

1. **Measure the song first.** Beat grid, downbeats, word
   timings (forced alignment on the vocal stem). Every later
   decision hangs off this grid. The audio is the authority;
   nothing time-stretches the song.
2. **Lock identity by track.** Real person: likeness-in-image,
   one job per reference, never described, never named.
   Invented character: one marked canon paragraph, pasted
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

## 1. Identity lock — invented characters: coherence starts as text

The strongest published proof is Claudia: three films, three
worlds, a dozen outfits, one person — no character
reference, no trained model, no face swap. Her identity is a
paragraph of text written into every prompt, plus checking
habits. The rules that made it work, generalized:

- **Canon paragraph, verbatim, every prompt** (invented characters only, marked `INVENTED CHARACTER — canon text:`; a real person gets likeness-in-image and one-job binds instead — see the identity law above). Never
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
  Lesson, scoped: for an invented character, text carries
  identity and image refs are for objects that must match
  exactly, weighted by distance. For a real person the lesson
  inverts — images carry identity, text carries action,
  camera, set, and light only.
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

- **Construction order is fixed; do not reorder.** (1) Identity
  opening + framing (Track A likeness opening and one-job binds;
  Track B marked canon paragraph; medium close-up or tighter for
  singing, mouth unobstructed — wide shots are cutaways, never
  singing takes). (2) Performance window with the exact line quoted
  twice, or the plate action: one visible event, mouth remains
  closed, ends facing camera. (3) Silent mouths for everyone else,
  closed-set forms only ("mouth remains closed", "mouths stay
  closed", "closed-mouth", "remains silent", "stays vocally
  silent"; "with mouth closed" does not bind), plus "His lips close
  the moment the line ends." (4) Articulation clause: "Clear open
  mouth shapes on every syllable, visible jaw drop, lips forming
  distinct shapes, no still mouth." (5) Business before the first
  word or after the last, never on the vocal window. (6)
  Real-camera facts (next bullet). (7) End state. (8) Duration +
  aspect in words. (9) Ban stack. Prose order outranks timestamps;
  frame 0 is already mid-performance.
- **Real-camera 7, stated as facts.** (1) Light source: position,
  direction, shadow — never just "cinematic lighting". (2) Focal
  length: 24 environment, 35 natural, 50 eye, 85 portrait, 135
  compressed. (3) Camera position: height, distance, side. (4)
  Real human detail: pores, stray hair, blinking, clothing creases;
  no plastic skin. (5) Physical movement: gaze before head, fingers
  wrap before they lift, cloth lags behind the body. (6) Every
  camera move has a reason; slight handheld is fine; no mechanical
  orbit. (7) One grade across all shots; never write "8K".
- **Stick plates stage action.** Photoreal set + black stick
  figure(s) showing the pose; no face, no costume, no likeness, no
  text in the plate; one visible event; camera stated. Submit the
  plate for staging and action only (no stick figure in the take)
  plus the likeness references. Guests are stick figures too, max
  2, one stated job each; guests react, the star acts; a crash-out
  belongs to a guest, never the star. Action takes end facing
  camera, where likeness returns. Plate shape: "16:9 storyboard
  direction plate: [location, photorealistic set, light source and
  direction]. [Stick figure position and pose, one action]. [Second
  stick figure + its one job, if any]. Stick figures are drawn
  direction lines only, no face detail. Camera: [shot size, focal
  length, height, movement]. No text." (Method and plate types
  P1–P8: SAUCE/15 §§4–5.)
- **Ban lists and plain verbs.** Mouth-stilling words never appear
  in singing prompts: whisper, mumble, hushed, softly, under
  breath. Hype refuses or is ignored: "8K", "masterpiece", bare
  "cinematic", "chaotic energy", intensifiers ("erupts", "burst
  open", "TWICE… louder… BIGGER"), stacked superlatives, maximal
  crowd staging. Emotion labels ("furious", "dramatic mood") direct
  nothing — write tells: brows, jaw, eyes, 1–3 physical signs timed
  to musical events. Footer stack on every prompt: no text, no
  watermark, no logos, no extra limbs, no morphing, face unchanged
  from reference. Plain verbs land: catches, presses, puts back,
  sits, turns, hands, grins.
- **Before / after (motion prompt).** BEFORE: "He does funny stuff
  with a wig in a palace, chaotic energy!!! cinematic 8K." AFTER:
  stick plate + likeness refs — "Use the likeness in image exactly,
  likeness 101, do not redesign. [Image1] only for face. [Image2]
  only for costume and light. Follow the stick-figure direction
  plate for staging and action only. Wig blows off, he catches it
  mid-air, presses tube to forehead, puts wig back on, ends facing
  camera grinning. Mouth remains closed. 35mm, window light from
  camera-left, camera at chest height, slight handheld, one warm
  grade. Calm, no crash out. No text, no morphing." Why: "funny
  stuff" is not an action a model can do; the plate shows the deed,
  plain verbs carry it, and the camera clause states facts instead
  of hype. More pairs: SAUCE/11.

## 5. Timing, warping, sync — when the model can't hear

Our standing condition: hosted generator takes no audio
input; local models vary. The linkage that works regardless:

- **Quote the sung words — twice.** A model that never hears
  the song still shapes mouths to quoted text: write the exact
  line in quotes in the prompt, once early inside a timed
  performance window ("From 0.0 to [X] seconds he sings clearly
  and articulately, mouth opening and closing on the words
  '[exact line]'") and once near the end ("He sings the words
  '[exact line]' — nobody else sings"), then place the take on
  the song by her visible lips. No line in the prompt, no
  singing. Always add the articulation clause — "clear open
  mouth shapes on every syllable, visible jaw drop, lips forming
  distinct shapes, no still mouth" — and the closure, "His lips
  close the moment the line ends." Everyone else: "mouth remains
  closed" (closed-set forms only; §4). One singer per prompt;
  call-and-response is two takes. Budget 2.5 words/sec; business
  goes before the first word or after the last, never on the
  vocal window. Never whisper, mumble, hushed, softly, under
  breath. Favor moving medium shots, profiles and cutaways; few
  short singing close-ups. Full craft: `THE_SINGING_TAKE_GUIDE.md`.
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

## 8. Taste — the harness dynamic (how to BE a better Slopcannon)

Technique keeps a face. Taste is why anyone watches. A
music-video harness is a prompting engine with taste given
to it in advance, and the taste lives in specific prompt
surfaces. These are the surfaces, from the best published
evidence (Donald's brief, the Claudia making-ofs, the
official Slopcannon skill and Director's Wiki):

- **The spirit paragraph.** Donald Jewkes's one prompt
  (~1,700 words, 3.9M views) is mostly taste steering, and
  Neel Nanda's skill keeps its spirit verbatim, pasted into
  every creative subagent's brief. Steal the structure:
  "think and feel very deeply about what is the best way to
  visually represent all of the lyrics on screen. You do not
  need to anchor to the current style... push the aesthetics
  in any direction you want and consider what is part of the
  modern zeitgeist... I don't want you to produce something
  that is GPT slop. Instead, I'd be more impressed if you
  come up with a coherent style that works well with the
  image gen models available." Taste instruction = permission
  to invent + a coherence demand + a named enemy.
- **Negative taste is sharper than positive taste.** "I
  wouldn't fit too heavily to Pixar. I think it's kind of
  slop." One named anti-reference steers harder than ten
  adjectives. Every harness needs its anti-list: no Pixar
  gloss, no "8K masterpiece" tokens, no generic stock
  beauty, no literal lyric illustration when a metaphor is
  available. The style block locks lens, light source,
  palette, grain, camera move — and bans the slop tokens.
- **Hook first, hook fast.** "We need a very strong,
  compelling visual hook that gets people excited and
  appreciates the work really quickly." The first scene is
  reviewed alone before anything else generates (official
  skill: generate scene 1 only, review identity/motion/mouth
  timing, then volley). Taste is sequenced: prove the look
  on one scene, then spend.
- **Think like a regular music video.** Donald again:
  inserts done independently that don't have the characters
  in them; characters doing something else entirely; straight
  assets inserted in an internet-brutalism style. The
  performance/insert/cutaway ratio is a taste decision made
  in the scene plan, not discovered in the edit. Face budget
  (under ~40%) is the same decision wearing a sync hat.
- **The production bible is where taste is stored.** Per the
  official skill: visual language, identity lock per
  character, who sings what (fixed singer-to-speaker map),
  continuity anchors, **forbidden drift** (text, logos,
  motifs), beginning, climax, final image. Each scene gets
  its own **story job** and restates the identity locks
  inside it. Scene boundaries between phrases, 5–15 s, never
  cut through a word; fast 1–3 s cuts are shots inside a
  scene. Exact local onset cueing for visible singing
  ("At 00:02.180, LEAD (S1) sings, [English]Exact lyric") and
  explicit mouth-closed assignments for everyone else.
- **Lyric-to-image representation is the core taste act.**
  For each line: literal, metaphor, counterpoint, or insert?
  SAUCE law sets the floor: the lyrics are the script, and if a
  line plays, its meaning is visible that second — literal
  first, the joke staged in its harmless version, innuendo kept
  in the words not the picture. Metaphor, counterpoint, or
  insert earns its place only when its visible meaning still
  lands on that lyric, that second; it is never a licence to
  skip the line or invent plot on top of it. Research banks feed this (BLISS: six research agents
  built meme banks graded by how fast they land, a pun map,
  sound banks) — taste at scale is a graded bank of options
  plus a director picking. Grade references by landing speed.
- **Energy follows song structure.** Scene plan against the
  song: verse restraint, chorus release, bridge world-change,
  final image that re-reads the first. The Producer plans a
  complete story against the song before any generation;
  our harness does the same on the beat grid.
- **Reference discipline is taste.** One reusable pool of
  named references, max ~3 per scene; stateful variants
  (dirtier costume, later-story appearance) instead of new
  characters. Change one variable per cut — angle or
  distance or lighting, never all three; that is where faces
  drift and where taste leaks.
- **Selection is the last taste surface.** Discard rate,
  plate checklist, closure check, drift check. A harness
  with taste throws away more than it keeps and can say why
  in one line per reject.
- **Zeitgeist check.** "Consider what is part of the modern
  zeitgeist... what would perform well on Twitter as far as
  an aesthetic." Before locking a look: what is the current
  visual language of the feed, and are we quoting it,
  answering it, or ignoring it on purpose? All three are
  valid; drifting into last year's default is not.

Our taste dynamic, assembled: spirit paragraph + anti-list
in every creative brief; production bible with forbidden
drift and final image; per-scene story jobs on the beat
grid; lyric representation chosen per line from a graded
bank; hook scene proven before the volley; one variable per
cut; selection with named reasons. That is the prompting
harness. The models underneath are replaceable.

## Sources — audited 2026-12-14

Kept sources are primary making-ofs, official docs, dated
2026 practitioner guides, or real repos. SEO content-farm
guides found in the first sweep (yiha.ai, domer.io,
artaimis.com, koox.ai, aicreatoru.com,
aimusicvideogenerators.com) were dropped as citations;
claims that only they carried were either corroborated by
a kept source or removed.

- Claudia consistency wiki + character page + BLISS making-of
  (claudiagallery.vip, claudia.media, claudia.family; films
  Sep–Nov 2026) — PRIMARY. Canon text, two lengths, constants
  table, plate fixes, first-frame motion prompt.
- Donald Jewkes's full brief (Sep 23 2026, via aimv.gg recipe
  + prompts.fractalaccelerator.com) — PRIMARY. Taste steering.
- Neel Nanda, making-research-music-videos skill (GitHub,
  Oct 2026) — spirit paragraph practice, brief template.
- Official Slopcannon skill (slop.cc/.well-known/skills) +
  Director's Wiki shot-list page (updated Sep 30 2026) +
  slop.cc FAQ — PRIMARY. Production bible, story jobs, onset
  cueing, scene grammar.
- bricaud.github.io slopcore essay (Oct 25 2026) — genre
  workflow analysis.
- Pure Wave Productions consistency guide (Dec 2026, studio
  blog) — five-panel sheet, last-frame chaining. Practitioner,
  SEO-shaped; claims cross-checked against Claudia wiki.
- AI Video Field Guide (ai-video-guide.vercel.app, undated;
  marks tested vs documented) — cite-with-purpose, storyboard
  method. Used only where it marks its own evidence.
- WunderNode character-sheet workflow (Oct 23 2026, product
  blog) — panel jobs, neck-crop outfit panels.
- asktenured lip-sync playbook (Nov 2026) — DTW warp, drift
  measurements, quoted-words method, frozen-vocal latent.
- ComfyUI character-gen / face-id skills (GitHub repos) +
  anima identity-preservation guide (May 2026 evaluation) —
  adapter ladder, weights, LoRA parameters, licence flags.
- sameralqaisi.me img2img guide + Stable Diffusion Forge docs
  — denoise bands, 0.4 refinement, steps×denoise rule.
- pipes.pink SlopCannon/Flow guides (vendor, undated) —
  identity string length, style block, one-variable rule.
  Treated as practitioner claims, not authority.
- In-house distills (research/lilypads/distill-20261204/):
  BFL FLUX.2 prompting guide, Veo 3.1 prompting guide,
  Seedance 2.5 character consistency — vendor-guide distills
  already in the corpus.
