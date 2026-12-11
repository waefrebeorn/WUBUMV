# Lilypad study — Neural Frames — 2026-11-15

Node: first unchecked in `LILYPAD_ROTATION.md`. FORCE-JUMP, new
branch hop 1 (chain cap reached at Chen et al. 2023; not a
citation/follow hop; category cross: CV research → MV tooling).

Method: Neural Frames product page (https://www.neuralframes.com/product,
crawled 2026-11-15 14:43 UTC) read in full + Help Center
"Getting to know the Frame-by-Frame editor" (2025-08-15) and
"What do all the Settings do?" (2025-02-13) read in full +
rareconnections.io worked tutorial "How to Make an AI Music
Video Using Neural Frames" (updated 2026-10-09) and its Suno
guide read in full + Enkio independent review (facts checked
against Neural Frames' own pricing/homepage 2026-09-20) +
social.search (Instagram tutorial by @dom.capuano.music,
2025-03-27). Research only; no login, follow, purchase, or
render anywhere.

## What it is

- **Neural Frames** — https://www.neuralframes.com — browser
  platform, Berlin, founded end of 2022, bootstrapped (CEO
  Dr. Nicolai Klemke, per aimusicpreneur review 2026-11-02).
  Vendor claims 100,000+ artists / 2M+ videos — vendor's own
  figures, not independently verified (Enkio).
- It is NOT a model: it runs third-party models (site lists
  Kling, Seedance, Runway, Stable Diffusion; the Nov 2026
  Autopilot picker listed 8: Seedance 1.5 Pro / Pro Fast /
  2 / 2.5, Kling 3.0 Pro / 4.0, MiniMax H3 Max, Gemini Omni
  Flash 1.1). Quality, availability and credit cost therefore
  shift when those models change — the platform's durable
  contribution is the *editor and the audio analysis*, not
  the pixels.

## The three modes

1. **Autopilot** — song → video in four stages: Music (upload
   MP3/WAV/FLAC) → Track (trim, fix auto-transcribed lyrics,
   16:9 or 9:16, up to 3 characters in the tutorial / up to 5
   consistent characters in Oct–Nov 2026 comparisons, concept
   + visual style, beat-hit strength) → Storyboard (AI scenes
   + starting keyframe images approved BEFORE credits are
   spent on motion; model picked per project) → Video (review
   clips, per-clip Lip Sync switch + Cut/Blend choice, chat
   editor for fixes, download 1080p / 4K upscale on higher
   tiers). Three techniques: **Classic Video** (scenes flow
   with the music), **Lyric Showcase**, **Vocal Video**
   (a character sings, automatic lip sync). Templates include
   Lipsync Pro, Emotional Singing, Lyric Video, Analog
   Memory, Anime Dreamcut, Outlaw Biker POV, Loop Video,
   Lofi Scapes. Full song in ~10–15 min; tracks to ~10–15 min.
2. **Frame-by-Frame Editor** ("the video synthesizer") —
   DAW-like timeline, Stable Diffusion img2img feedback loop:
   each generated frame is fed back in to make the next.
   Abstract / trippy / audio-reactive work, frame-level
   control, export frames or sequences.
3. **Text-to-Video Editor** — timeline of clips on the
   third-party text-to-video models, with transitions,
   stem integration and 4K upscaling (Ninja/Nirvana).

## The signature: 8-stem modulation mapping

- On upload the track is split into **8 stems** — tutorial
  list: kick, snare, hi-hats, toms, drums, bass, vocals,
  everything else (site copy generalises: drums, bass,
  vocals, synths, etc.). Stem extraction is on every paid
  plan.
- A **modulation** is one mapping: pick ONE stem, point it at
  ONE visual parameter. Documented targets: the generation
  **strength** (how much the network changes per frame), or
  camera **zoom / pan / rotation**. Site copy extends the
  claim: "make colors pulse with the bass, transitions
  follow the drums, effects respond to vocals" / "map any
  audio parameter to any visual effect."
- Without stems, the fallback is an **Oscillator**: a pulse
  at a set frequency or locked to the song's BPM.
- Worked example from the social leg (mechanics only):
  @dom.capuano.music's tutorial (IG reel
  https://www.instagram.com/reel/DHsLJwECYZP/, 2025-03-27)
  prompts a claustrophobic dystopian 2100 city, picks a first
  frame, uploads "Thriller Vibe", isolates the **bass** stem
  and maps its amplitude to **Strength** — motion intensity
  pulses with the bass. One stem, one parameter, one scene:
  that restraint is the craft, not the full 8×N matrix.

## Prompt timeline = a start/end-frame chain by another name

- Prompt Timeline: double-click adds a prompt clip; drag to
  move, stretch to resize duration; Position/Duration can be
  set numerically in Prompt Settings. Each clip carries its
  own prompt, model, camera settings, and can take a new
  starting image.
- Between two clips sits a **grey transition element**: it
  blends the settings of one clip into the next (Help Center:
  "will create smooth transitions between the settings of
  two clips"). In the older FAQ editor the same shape is
  explicit: video blocks + automatically inserted
  **interpolation blocks** performing frame interpolation
  between two video frames.
- First frame is a first-class object: generated from a text
  prompt (4 renders to choose from, iterate) or supplied;
  "Pimp My Prompt" expands it via GPT-4. Autopilot generalises
  this: a starting keyframe per clip, approved on the
  storyboard before motion is paid for.
- **Render-cursor footgun (documented twice):** rendering
  starts wherever the timeline cursor sits; render from the
  wrong cursor and existing frames are overwritten and lost.
  The cursor is a destructive write head, not a playhead.

## Frame-by-Frame parameter craft (Help Center, mechanics)

- **Strength** — how much the network adds per frame. Small =
  temporally cohesive but degrades/refines less over time;
  large = frames change more. The flicker guide adds the
  trade: at strength ~0.6 the feedback loop deforms the
  image; low flicker demands strength 0.8–1.0.
- **Flicker** — how different successive noise patterns are.
  100% = a wholly new pattern every frame (maximum flicker);
  20% = a new pattern every 5 frames, interpolation between.
- **Smooth** — number of smoothing frames between AI outputs;
  higher = smoother + faster, >10 blurs.
- **Echo** — Edge echo forces the network to keep the edges
  of the *warped* (camera-moved) frame, which is what makes
  camera motion survive high strength (without it, high
  strength ignores the warp → jitter); Tile echo is the
  second echo family. Working combo in their guide:
  Strength 1, Edge Echo 0.8, Flicker 11% for camera motion.
- **Zoom** is % per frame (+ in / − out; high values warned
  against); **Pan** H/V; **Rotation** upward/left/right/
  clockwise. Motion presets sit atop the sliders for
  beginners; per-clip settings, saved to a prompt library.

## Lyrics / kinetic type

- Autopilot extracts lyrics + tempo + key automatically;
  the user corrects misheard lines (AI vocals mumble —
  their Suno guide says fix against your written lyrics,
  and split long lines in two: shorter lines lock to timing
  better).
- **Lyric Showcase renders the words INTO the generated
  scenes** (a line glowing inside a smoky glass pillar,
  etched into a surface, carved/painted/glowing in-world),
  each clip's image prompt carrying the line sung in it —
  not captions over footage, and explicitly **no word-by-word
  karaoke highlighting**. Trade-off stated by the platform
  itself: generated text sometimes comes out wonky and
  needs a re-roll.
- The product page separately lists "built-in lyric video
  capabilities with custom captions" for Autopilot, so
  captions exist as the other mode — the in-scene mode is
  the distinctive one.

## Looping

- No loop-closure engine is documented for the main editors:
  no frame-0 == frame-last guarantee, no seam measurement.
- Looping lives at the edges: a **Loop Video template** in
  Autopilot (aimed at 3–8 s Spotify Canvas / Suno song-art
  loops; Spotify's own guidance quoted in the Suno guide:
  Canvas loops work best without singing/speaking because a
  short loop cannot sync lyrics), Short-Form Studio seamless-
  loop templates for verticals (side-line.com, Oct 2026),
  and a separate free Canvas maker that merely reframes/
  trims supplied media (gentle zoom on a still; no new
  motion invented). A "loop with reversed clip" boomerang is
  described in third-party Canvas guides — treat as
  unverified for the main generator.
- Honest read: their blend transitions make *internal* seams
  soft; the *loop* seam (end → start) is left to template
  choice and short duration, exactly the gap MV-21's verdict
  exposed on our side (composition rhyme ≠ loop identity).

## Pricing / limits (for the record, Sept–Nov 2026 sources)

- Knight $39/mo ($26 yearly): 2,400 credits, 7 models, 1080p,
  stems, no 4K. Ninja $99 ($66): 7,200 credits, 10 models,
  4K. Nirvana $299 ($199): 24,000 credits, priority 4K.
  Credits burn per generated second and vary sharply by
  model (~372 credits/min Seedance 1.5 Pro to ~1,116/min
  Kling 3.0 Pro in one Nov 2026 test); free trial ≈ 20 s of
  frame-by-frame. 25 fps export; ~10 min ceiling (Enkio) /
  ~15 min Autopilot (side-line).
- Independent consensus on the weakness: **no robust lip
  sync for a visible singing vocalist** in the frame-by-frame
  lineage (Enkio, Sep 2026) — though Autopilot added a
  dedicated per-clip lip-sync model on 2026-09-16 at no extra
  credits (aimusicpreneur), so this is a moving target;
  character consistency is a *trainable* custom model
  (upload 1–10 photos / reference images, invoke with the
  trained keyword), not a built-in identity engine.

## Took (mechanics only)

1. **One stem → one parameter, named in the brief.** The
   transferable unit is not "audio-reactive" as a vibe but a
   *mapping table* written before firing: e.g. kick →
   zoom-pulse, vocal → generation strength, hi-hat →
   rotation, bass → Strength (Capuano's worked example).
   For WuBu this is a volley-brief vocabulary AND a post
   vocabulary: the same table can drive ffmpeg zoom/grade
   pulses from our own stem curves, locked to the measured
   grid — no platform needed. This is THE RIVER productized
   one level finer: not one stem per *beat-world*, one stem
   per *parameter*.
2. **The seam is a designed region with a duration.** Their
   grey transition / interpolation block has a length you
   can stretch — the blend is budgeted time, not an instant.
   WuBu's discipline is the cut on the beat; the shared
   lesson is to *name the seam's span and job in the plan*
   (blend region vs hard cut vs frame-chain), never leave it
   as an accident between two clips.
3. **Keyframe-first as the credit gate, again.** Autopilot's
   storyboard approves a starting image per clip before any
   motion spend — third independent corroboration of
   storyboard-first (SoundBoost entry 36, anabology's
   human-approved storyboard PDF). Their addition: the cost
   is *shown before generation* per model — price the take
   before firing it, in the plan.
4. **Feedback-loop parameter trade-offs are prompt craft.**
   Strength/flicker/echo are one coupled system: high
   strength erases camera warp unless Edge Echo pins the
   warped edges; ~0.6 strength deforms in the loop. Portable
   form for any img2img-style chaining (incl. our last-frame
   → first-frame chains): *the stronger the per-step change,
   the more explicitly the carried structure must be pinned*
   — edges/identity/state need a named carrier, or drift is
   the default.
5. **Oscillator fallback = BPM-locked modulation with no
   stems.** When a span has no usable stem split, a pulse
   locked to the measured BPM still gives stem-less
   reactivity — usable in post today (zoom/grade pulse on
   the beat grid) for instrumental spans.
6. **In-scene lyric rendering is a different instrument
   than captions — with a known price.** Words as world
   objects (glowing, etched, carved) vs WuBu's post kinetic
   type: theirs is generated, so text accuracy is a re-roll
   lottery and there is no per-word highlight. WuBu's law
   (no generated text; type in post) stands — but the *look*
   is liftable in post: type composited to appear etched/
   glowing on a scene surface, timed per line, is a Lyric
   Showcase homage without the lottery.
7. **Split the line to lock the timing.** Their Suno-guide
   advice (split long lyric lines in two before generation;
   shorter lines time better) is the same shape as our
   per-word grid discipline at line scale — a cheap intake
   rule for any lyric-carrying slot.
8. **The render cursor is a write head — protect finished
   spans.** Their overwrite footgun is the platform form of
   our MV-17 lesson (one assembly pass owns joined.mp4):
   any render/re-render must name its start point and what
   it may overwrite; finished sections are read-only until
   deliberately re-opened.

## Adjudicated OUT / not adopted

- **Neural Frames itself as a generator** — WuBu builds with
  Muse's video tool + Slopcannon; the mapping vocabulary,
  seam budgeting and keyframe gate transfer, the platform
  and its credit model do not.
- **In-scene generated lyric text** — out by standing law
  (no generated text on screen; type is a post layer). The
  look transfers, the generation does not.
- **Trainable character models as identity** — WuBu's
  identity lives in the prompt canon + reference stack
  (anabology lesson); a per-platform trained keyword is not
  portable and not adopted.
- **25 fps / vertical-first exports** — house stays 16:9
  only, one master, CRF 18, ≤50 MB chat copy.
- **Loop Video template as a loop method** — a 3–8 s short
  loop with no identity closure does not meet the MV-21
  loop standard (end frame == beginning frame in subject
  identity/pose/state).

## Honest scope

- No account was created, nothing was rendered, no video was
  watched frame-by-frame; the Frame-by-Frame editor's feel
  is known only from its Help Center text + the tutorial
  walkthroughs. Model lists and prices are Sept–Nov 2026
  third-party snapshots of a fast-moving picker — the
  architecture (stems, modulation, prompt timeline) is the
  stable part, the model names are not.
- The Dom Capuano hop below rests on one social-search
  summary of one reel; his wider workflow is the next run's
  study, not claimed here.

## Kevin Bacon chain (guardrails applied)

- Solo-first: Neural Frames studied alone before any hop.
- Chain: Neural Frames (FORCE-JUMP, new branch hop 1) →
  hop 2 must cross category. Banked: **@dom.capuano.music
  (Dom Capuano)** — Instagram creator/producer whose
  2025-03-27 tutorial reel is a worked Neural Frames
  session (bass stem → Strength). Category cross:
  MV tooling/platform → creator. Full notes:
  notes/dom-capuano-hop.md.
- Novelty+usability: grep-verified 2026-11-15 — "Capuano"
  appears in neither SOURCES.md, LILYPAD_ROTATION.md, nor
  BAN_LIST.md. Usable as: the practitioner version of
  today's mapping table — how a working producer chooses
  ONE stem→parameter pair per scene in practice.
- BAN_LIST checked: it bans station story nodes/settings,
  not MV creators/tooling; neither this node nor the hop
  appears in it.
- Rejected hop candidates: Kaiber / Freebeat / Rotor
  (same category — audio-reactive MV tooling; hop 2 must
  cross category, and they would spend the hop re-proving
  today's node); Mario Novembre "Papaya" (a Neural Frames
  visualizer example named in one roundup — too thin to
  bank a study on).
- Blind random input: **"anchor"** (Python `secrets.choice`
  from a generic noun pool filtered against BAN_LIST text
  and the used draws cradle / satellite / harbor / river /
  feather / sailboat / vessel / compass / ember / sun /
  ladder). First draw accepted. Load-bearing in the banked
  form idea below.

## Banked form idea — THE ANCHOR (blind draw: "anchor")

One object is dropped as an anchor in the first beat — a
ship's anchor, a tent peg, a mooring post, a dropped plumb
line — and it stays at the SAME screen position in every
following 10 s beat while everything else is free to be
stem-driven: kick pulses the zoom, vocal swells the world,
hi-hats rotate the sky. The anchor never moves in frame;
the cut hides in the moment a stem peak slams it (the bass
hit that drives it into the ground of the new world). The
audience's eye has one fixed point to hold while the worlds
change around it — the modulation table made visible: many
parameters move, one thing is anchored. At the bridge the
anchor is hauled up (the one beat it moves) = the section
change; the outro drops it again on the first frame's exact
spot, which is also the loop point if the piece loops.
Test as a still-chain pair (same anchor, same screen
coordinates, two worlds, one stem-peak slam between them)
before any volley use. Sibling of THE LADDER (climbed
progress) and THE SUN (palette exemplar) — the anchor is
the *position* exemplar: continuity you can point at.

## Creative-idea theme this run

**Modulation mapping — one stem, one parameter** (today's
visual angle; previous runs: block linkage / state hand-over,
colour as the continuity object, through-line device, Vogue
pose-as-cut, stem-split slots, harbor / locked-off escalation,
satellite orbit, cradle shot). One liftable idea noted for
the MV visual-forms repo: write a **modulation table into
every MV scene plan** — a per-song grid (rows = sections,
columns = kick / vocal / bass / hats / full mix) naming the
ONE visual parameter each stem drives in that section
(zoom pulse, grade hue, generation strength in the brief,
rotation, cut density), with an oscillator row (BPM-locked
pulse) for spans with no stem split. The table is brief-able
to a volley vehicle and executable in post from measured
stem curves; THE ANCHOR above is its visible form — the
parameter that is deliberately NOT modulated.

## Follow-ups

- Next run studies the hop-2 node (@dom.capuano.music,
  category cross to creator). Hop 3 after that, then a
  forced jump.
- The older queued branches (@slopAMPapp, @rearden_primus,
  @aidoga_lab, @MeanOrangeCat, @AibeginnerR8, the series
  lilypads, the Sloppies winners, the continual-research
  queue) remain available.
- A modulation-table pilot could be scoped against the next
  new MV build (not an old-MV rework — catalogue closed):
  pick one section, write its stem→parameter row, and
  compare eye-pass vs the same section briefed without one.
