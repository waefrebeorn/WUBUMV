# Lilypad study — @anabology — 2026-11-12

Node: first unchecked in `LILYPAD_ROTATION.md`. FORCED JUMP, new branch,
hop 1 (chain cap reached at @nu_vogue_art; not a follow-graph hop).
The full agentic MV recipe for "Escape Velocity" on aimv.gg
(published 2026-09-25).

Method: aimv.gg recipe page
(https://aimv.gg/v/anabology--suno-song-12-hour-opus-5-5-run-with-a,
crawled 2026-11-12 14:44 UTC) + the full claudia.gallery write-up
(https://claudia.gallery/record/escape-velocity/readme/, same crawl)
+ web search + social.search (IG/FB/Threads). No follow, like, reply,
or login anywhere. The X post itself could not be fetched (x.com
blocked by policy for this run); the aimv.gg page links it as its
source.

## Who

- **@anabology**, https://x.com/anabology — AI music-video maker
  working in Claude Code with a logged, ranked design library of their
  own taste. "Escape Velocity" is a 5:06 lyric music video: a techwear
  fashion show where each "Look N" is a Silicon Valley meme, walked by
  an AI model who is also a fashion model. A split-flap board counts
  down "18 MONTHS TO ESCAPE THE PERMANENT UNDERCLASS" until it flips
  to "THERE IS NO UNDERCLASS" and the catwalk lifts off.
- The spark: @donaldjewkes's "I'm Upping My P(doom)", a riso
  anime-idol Claude video made from a single long Claude prompt that
  remade @other__reality's earlier Opus 5.5 video of the same song.
  anabology shared that prompt and asked for their own version in
  their own taste — "more aligned with teh taste i have logged and
  ranked and expressed in this [design library] project".
- The design library is anabology's design workshop: logged and ranked
  taste (which images and layouts they like, measured), style guides,
  and a video pipeline Claude built and extended during this project.
- Social corroboration: the video circulates as reposts beyond X —
  Facebook reel 2026-09-27 (Mark Hogan) and Instagram reel
  2026-10-12, both showing the Looks 01–11 fashion-show structure,
  HUD overlays ("18 MONTHS TO ESCAPE THE PERMANENT UNDERCLASS",
  "ESCAPE VELOCITY 11.2 KM/S", "AGI ERA", "WE'RE SO BACK!"), and the
  consistent lead look (black bob, white puff-sleeve cropped shirt,
  black harness, short black skirt, knee-high boots).

## Stack (only what sources state)

- **Song: Suno v6** — custom lyrics, style and exclude fields;
  anabology picked the take by ear. 5:06 at 131.5 → 133.9 BPM
  (accelerating; the style prompt asked 128 BPM).
- **Director/production team: Claude Opus 5.5 in Claude Code**
  (1M context) — research, lyrics, storyboard, prompts, the edit,
  every frame of motion design. Haiku 4.5 handled web search;
  Fable 5.1 the first 25 minutes. ~50 messages from the director.
- **Beat map: htdemucs + wav2vec2 on a home RTX 3090 Ti** — stems
  split, beat map, a start and end time for every word. "The grid
  every later step sits on."
- **Plates: Midjourney v8.2** (`--raw --hd`, anabology's personal
  profile, web app) — 188 prompts, 636 images, 130 plates used.
- **Motion: Seedance 2.5 via OpenRouter** — 47 clips + 30 continuation
  clips, 91 submissions, 421 s at 720p, ≈ $93. Each clip conditioned
  on its Midjourney plate **and** the exact slice of the song, "so
  she lip-syncs the real vocal".
- **Motion design + edit: custom JavaScript engine in headless
  Chromium** — canvas + a WebGL print pass. "Every frame is a pure
  function of time." Draws 2.5D depth parallax, kinetic lyrics on
  each word's time, and all the explaining graphics.
- **GPU box (RTX 3090 Ti) also ran:** depth maps for 2.5D, object and
  face tracking (Grounding DINO), LatentSync as a lip-sync fallback,
  exemplar-based video colourization.
- **Render: FFmpeg** — 7,354 frames at 1920×1080 in ~63 minutes on a
  4-core machine, CRF 16 master.
- **Cost:** ~19 h wall clock to the v2 master (the post says 12 h);
  about a third of a $200 Claude subscription + ~$90 Seedance;
  ≈ $626 of Claude at API list prices; 1.4B tokens, 96% of them
  cache re-reads. By model: Opus 5.5 $607, Haiku 4.5 $14,
  Fable 5.1 $5. By stage: animation $301 (48%), main session $185
  (30%), storyboard $95 (15%), research + lyrics $44 (7%).

## Key recipe steps (aimv.gg / claudia.gallery, verbatim numbers)

1. **Research.** Agents gathered San Francisco tech history; a
   separate verifier agent fact-checked every item.
2. **Lyrics.** Four lyric writers took different angles (density,
   tension, hook, fashion); judges scored them, a merger combined
   them, a critic went over it. 31 agents, $44.
3. **Song.** Suno v6 take picked by ear: "lets do this one … we can
   stretch it and do the full 5 minutes. might as well!"
4. **Beat map.** htdemucs stems + wav2vec2 word alignment — the
   grid every later step sits on.
5. **Idea / her.** Her look lived in a **written canon** held in the
   prompt text, because reference images drifted: black blunt
   jaw-length bob, one clay-orange streak, an eight-pointed clay
   spark hair clip, a headset microphone, a white cropped
   puff-sleeve shirt, a black pleated coated-nylon skirt with a
   harness belt and a garment tag, knee boots.
6. **Storyboard.** Three director agents boarded independently
   (fashion film, meme density, narrative); judges scored them; a
   head director merged a **141-shot board across 9 chapters**
   ($95). Every shot carries its lyric, a type mode (subtitle,
   coverline, masthead or strobe), its plate prompt, its camera,
   and whether it gets a Seedance clip. anabology approved the
   storyboard PDF ("looks good, i approve") and added notes: two
   clips must never start from the same frame; repetitive 2.5D
   panels become pure motion design.
7. **Stills.** 188 Midjourney prompts in 15 batches; 159 ran to
   completion, four images each (636 images). Every prompt is a
   concrete scene, usually with a declared empty area for type,
   and ends in the same style terms — palette/light ("blue-black
   and steel blue, one small red status lamp as the only warm
   light"), grain ("fine silver grain"), finish ("cinematic 35mm
   film still"), always "no text, no letters, no logos". First
   batch was a casting call: three hair directions (platinum,
   black, clay-orange), each as a turnaround, a data-hall catwalk
   shot and a face sheet. The black bob won: the silhouette reads
   at thumbnail size, the clay colour stays a small accent.
8. **Seedance, with the song inside the prompt.** Each clip gets
   the plate as @Image1 and the exact vocal window as @Audio1,
   quoting the words sung in that window: "@Image1 sings @Audio1.
   She lip-syncs to @Audio1 exactly, every word in time: '…'".
9. **Lip sync, measured.** anabology spotted the key fact: "its
   perfectly synced while in seedance, but the audio changes when
   it desyncs." Seedance copies the reference audio into its own
   soundtrack, and the mouth follows that soundtrack. So a script
   compares the clip's soundtrack with the real vocal to find the
   point where it drifts; the edit cuts on the last eighth note
   before it, and a continuation clip starting from that frame
   covers the rest. **About 86% of sung seconds were verified in
   sync**, with LatentSync as the fallback.
10. **Motion design.** One animator agent per chapter wrote that
    chapter's code; an art-director agent rendered it and reviewed
    real frames; fixers applied the fixes. 40 runs, 3,145 tool
    calls, $301. On screen: every word on its aligned time; the
    split-flap countdown; look cards set as model cards and
    garment tags; computer-vision boxes tracked to her; 2.5D
    parallax from depth maps; graphics that explain each joke.
    anabology's bar: "motion graphics and motion design, not just
    animated lyrics but things that fit the words being said …
    almost explaining the words with visuals."
11. **v1 to v2.** anabology on v1: "way too.. gray … loses the
    Midjourney magic." The print pass became a colour halftone.
    Seedance clips made from monochrome start frames had come back
    grey; they were recoloured with exemplar-based video
    colourization (Deep Exemplar, CVPR 2019), using each shot's own
    Midjourney image as the colour exemplar. The lesson: keep
    generation inputs in colour, and apply the look in post.

## Took (mechanics only)

1. **The word grid as the contract.** Demucs stems + wav2vec2 word
   times, then *everything* is placed on that grid — storyboard,
   plates, clips, kinetic type. This is the third independent build
   of the same architecture (anabology → Carpio's text-files MV →
   AutoMV in loop 1), and it corroborates WuBu's own direction:
   the snapper's measured word times are the timeline, and the
   swing-keyframe method sits on them. The portable part is the
   grid discipline, not the GPU.
2. **Measured lip-sync, cut on drift.** Compare the clip's returned
   soundtrack against the real vocal; cut on the last eighth note
   before drift; continue from that frame. WuBu's analogue: take
   word times measured against song word times (the take's mouth
   against the song's word), and the "cut before drift" is a
   measurement, not a model — the same family as Carpio's
   jaw-open-during-quiet measurement. A drift threshold with a
   cut rule beats eyeballing sync.
3. **Identity lives in the prompt text, not in reference images.**
   GPT-image identity passes drifted from the Midjourney look;
   face sheets over-conditioned (a close-up-sized head on a distant
   figure). What worked: the written canon in every prompt, plus an
   explicit descriptor ("a young Caucasian American woman with pale
   skin and light freckles") — without it, Midjourney drifted her
   ethnicity shot to shot. Directly relevant to WuBu's
   reference-stack / continuity method: the canon text is the
   carry, and the reference stack is the check, not the driver.
4. **The casting call as a batch.** Three hair directions ×
   turnaround + catwalk shot + face sheet, picked by thumbnail
   readability ("the silhouette reads at thumbnail size"). WuBu
   analogue: the reference-stack stills before a volley — cast the
   look once, on stills, before any motion is spent.
5. **The through-line device (today's theme — see below).** A
   code-drawn split-flap countdown runs the whole 5:06 and flips
   its message at the climax. The device is the spine; the looks
   are the variable. Same family as MV-12's era logo, but it
   *moves* and it *ends* — it has a flip.
6. **Explaining graphics, not just animated lyrics.** The code
   layer's job is to explain the words with visuals (look cards as
   model cards, garment tags, CV boxes tracked to her, graphics
   for each joke). Generated footage is the plate; the meaning is
   drawn in code, so it's exact and on the beat. This is the
   code-rendered graphics family in its most literal form — and
   the closest outside corroboration of WuBu's kinetic-.ass layer
   as an assembly layer, not a generation layer.
7. **Type mode is a per-shot decision.** Every shot carries a type
   mode: subtitle, coverline, masthead, or strobe. Kinetic type
   is not one house style — the mode is chosen per shot, the way
   WuBu chooses kinds per slot. Four named modes is a usable
   vocabulary for the visual-forms repo.
8. **Keep generation inputs in colour; apply the look in post.**
   Grey-in → grey-out is a generator property, not a grade; the
   rescue was exemplar colourization from the shot's own plate
   (see the Kevin Bacon hop). For WuBu: desaturated or grey takes
   are recolourable from their reference stills — a take is not
   dead for being grey.
9. **Two clips never start from the same frame.** A storyboard-level
   anti-repetition rule, the per-shot form of WuBu's no-reuse law.
   Worth writing into volley QC as a check, not just a rule.
10. **Judges + merger as the coordination pattern.** Three
    directors, three judges, a head director merges (storyboard);
    four writers, judges, a merger, a critic (lyrics). The pattern
    — parallel agents, scored, merged by a head — is the same shape
    as WuBu's volley + QC gates, and the storyboard approval gate
    (a PDF the human approves before any generation is spent) is
    the cost gate WuBu's stills-first gate already plays.

## Adjudicated OUT / not adopted

- **Opus 5.5 / Claude Code agent run ($626 at API prices, 1.4B
  tokens, 96% cache re-reads) — not adopted.** The architecture
  is the portable part; the spend is not blade-feasible. Note the
  cost shape for the record: animation was 48% of tokens, and
  almost everything was cache re-reads — long-context agent runs
  pay rent on their own history.
- **Seedance 2.5 with audio in the loop — not adopted as a
  technique.** Muse's video tool takes no audio file, word
  timings, or lip-sync parameter; quoting the sung words + the
  audio reference is a Seedance affordance WuBu cannot use. The
  drift *measurement* is portable; the audio conditioning is not.
- **Midjourney plates / personal profile — not adopted as tools.**
  WuBu's image generation is its own tool. The plate discipline
  is portable: one style family, declared empty area for type,
  "no text, no letters, no logos" on every prompt.
- **LatentSync fallback — not adopted.** Model-bound; the
  measurement (86% of sung seconds verified in sync) is the
  portable part.
- **141 shots / 5:06 scale — noted, not adopted.** 141 shots over
  306 s is ~1 shot per 2.2 s — far denser than WuBu's 10-second
  beats. Density is a reference, not a target; WuBu's cut density
  follows measured loudness (SoundBoost's corroborated rule).
- **CRF 16 master — noted, not adopted.** House stays CRF 18.
- **RTX 3090 Ti GPU box (htdemucs, wav2vec2, Grounding DINO,
  LatentSync) — not adopted as hardware.** The blade has no GPU;
  the C11 SLERM equivalents (c11_mir, snapper, CASA) are the
  route already in progress.
- **"Her mouth stays closed, face expressionless"** (first Seedance
  prompt) — a deadpan-look device for a spoken-word verse, not a
  WuBu rule; WuBu's deadpan is UNC's character, not a prompt
  default.

## Honest scope

- The X post itself could not be fetched this run (x.com blocked by
  policy for the fetch tool); the aimv.gg recipe page and the full
  claudia.gallery write-up are the primary sources, both crawled
  2026-11-12 14:44 UTC, and they agree on every number quoted
  here. No post IDs are claimed from X.
- The video itself was not watched by this agent; the two social
  reposts (FB 2026-09-27, IG 2026-10-12) were read as text
  summaries only. No prompt text beyond the three prompts the
  recipe page publishes (Suno style, first Midjourney still, first
  Seedance shot) was visible.
- The full prompt files (prompts-midjourney.md, prompts-seedance.md,
  prompts-suno.md) and all 636 Midjourney images live in the
  claudia.gallery record folder; they were not individually read.
- Cost figures are anabology's own accounting (API list prices for
  Claude; subscription for the actual run).

## Kevin Bacon chain (guardrails applied)

- Solo-first: @anabology studied alone before any hop.
- **Hop 2 from @anabology — CATEGORY CROSS (creator → CV research /
  tooling): Deep Exemplar-based video colorization (Zhang et al.,
  CVPR 2019).** It is the tool inside step 11 of the recipe: the
  grey Seedance clips were recoloured from their own Midjourney
  plates. First end-to-end network for exemplar-based video
  colorization — a correspondence subnet aligns the reference
  image to each frame in deep-feature space (warped colour +
  confidence map), a colorization subnet predicts the frame's
  colour from that plus the last colorized frame, recurrent, with
  perceptual + contextual + smoothness + adversarial + temporal
  consistency losses. arXiv:1906.09909, pp. 8052–8061.
  Novelty+usability: not in SOURCES.md or LILYPAD_ROTATION.md
  (grep-verified 2026-11-12), not in BAN_LIST.md; usable as the
  recolour-rescue for grey/desaturated takes from their reference
  stills, and as the classical shape behind any C11 colour-prop
  work (correspondence + propagation is the same two-step shape
  as the snapper's grid + warp). Full notes:
  notes/deep-exemplar-hop.md. Chain now: pixhell → … (cap) →
  anabology (forced jump, hop 1) → Deep Exemplar (hop 2). Next run
  is hop 3, then forced jump.
- BAN_LIST checked (ideas/BAN_LIST.md): it bans station story
  nodes, not creator handles or CV papers; neither @anabology nor
  Deep Exemplar appears in it, nor in SOURCES.md /
  LILYPAD_ROTATION.md before this run (grep-verified) — no
  endpoint recycling.
- Rejected hop candidates: @zealcaiden / @eudaemonea (aimv.gg "Up
  next" — same category, creator → creator, and hop 2 must cross
  category); obie/slopcore (already in SOURCES.md #66 — recycling);
  @donaldjewkes / @other__reality (same category, and the spark,
  not a cross); Grounding DINO (in the stack but a general
  detector, less distinctive as a node than the colourization
  rescue, which the recipe actually depended on).
- Blind random input: **"sailboat"** (Python SystemRandom draw from
  a generic noun list, filtered whole-word against BAN_LIST text
  and the five used draws cradle/satellite/harbor/river/feather
  plus "vessel" — pool 126 after filtering). Load-bearing in the
  banked form idea below.

## Banked form idea — THE SAILBOAT (blind draw: "sailboat")

A single sailboat carries the song across the water. In each
10-second beat the boat is in a new sea — calm, storm, neon harbour,
open ocean — and the cut hides in the boat crossing the frame edge or
passing behind a wave: the boat is the continuity object, the same
family as MV-13's tablet and MV-14's CLIP, but it *travels*, so the
world changes by the boat arriving somewhere new rather than by a cut.
The singer never steers it; it just sails through, and each time it
crosses the horizon the world behind it is a new one. Test as a
still-chain pair (sailboat mid-frame in sea A → sailboat mid-frame in
sea B, same position/scale) before any volley use. Sibling of THE
VESSEL (the song carried) and THE RIVER (the song flowing) — the
sailboat is the song *travelling*.

## Creative-idea theme this run

**The through-line device** (today's visual angle; previous runs:
cradle shot, satellite orbit, harbor / locked-off escalation,
stem-split slots, Vogue pose-as-cut). One liftable idea noted for the
MV visual-forms repo: the split-flap countdown as a code-drawn spine
— a board/counter that ticks through the whole song and flips its
message at the climax; the cut hides in the flap flip, and the device
gives every 10s beat a place to land. See mechanics 5 and 6. The
device is the through-line; the looks are the variable.

## Follow-ups

- **The Sloppies winners** (announced Nov 9, 8 PM ET, per the
  @pixhell report) — still NOT found via general web search; no
  winner list surfaced. The Sloptoberfest entries page
  (sloptoberfest.slop.cc/entries) remains the lilypad farm; a
  parent live-browser pass over the entries/winners page is the
  way to harvest it.
- **Parent live-browser pass (optional):** open the claudia.gallery
  record folder and read prompts-seedance.md — the continuation-clip
  prompts are the closest outside text to WuBu's own vehicle
  prompts, and the drift-cut rule deserves a read in full.
- **Method note:** x.com text fetch is now policy-blocked for this
  run (not just login-gated). The aimv.gg recipe page + the
  claudia.gallery write-up carried the whole study; budget the
  recipe-DB / write-up leg first for creator nodes with a
  published recipe, and treat the X leg as corroboration only.
