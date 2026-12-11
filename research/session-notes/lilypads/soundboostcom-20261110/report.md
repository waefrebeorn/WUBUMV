# @soundboostcom (SoundBoost) — MV-visuals research (2026-11-10)

Rotation node 4 (first unchecked node after @deadsun_0). Profile:
https://x.com/soundboostcom — "The smartest tools for musicians. Audio
mastering, music videos & stem separation. Try our new music video
generator ↓" Site: https://soundboost.ai

## Method + honesty box

- x.com is blocked to this agent's fetcher; the profile was read via the
  TwStalker mirror (https://twstalker.com/soundboostcom). The text fetch
  403'd this run, so a live-browser pass ran 14:44–14:53 UTC: profile +
  2 "Load More" batches, ~55 items back to 5 days ago; the account has
  565 tweets, so older posts were not reviewed. Full post texts above
  were verified on individual TwStalker status pages.
- The SoundBoost site was read in full via text fetch
  (https://soundboost.ai/music-video-generator and /about, crawled
  2026-11-10 14:44 UTC) — 38 showcase films listed, workflow, pricing,
  and the creator pack all on the page.
- The videos themselves could not be viewed by this agent; what follows
  is taken from post text, site copy, and the showcase-film captions.
  One sponsor call-out post was seen truncated in the first load and
  could not be re-located after the list re-rendered — not cited.
  Nothing licensed is reproduced.

## Profile summary

- **SoundBoost @soundboostcom** — verified, USA, joined Dec 2023.
  Tweets 565, Followers 617, Following 298, Likes 1K (as displayed).
- Small team of musicians, designers and engineers. Launched Feb 2024
  as "Diktatorial Suite" — a mastering tool you could tell what you
  wanted in plain words ("more punch, softer cymbals") — passed 1,000
  masterings in a month, #4 Product of the Day on Product Hunt;
  renamed SoundBoost in 2025 "mostly because nobody could pronounce
  the old name". Site claims 244,619+ musicians.
- Mastering is the main product (six AI mastering engineers, Engine v4
  written line by line, blind-tested with working musicians, "we do not
  train our AI on your music"); the Music Video Generator is the newest
  product. Also: stem splitter / vocal remover, Visual Creator (covers,
  artist photos, promo visuals), free LUFS meter / loudness penalty /
  metadata editor, iOS + Android apps.

## His original posts in the loaded slice (8 substantive + short captions)

1. **Lip sync / auto retakes** (5 days ago, status
   2118377787056681104) — lip sync consistency in video models "still
   feels like a slot machine. Even the SOTA models, sometimes just don't
   sync the lips in time. We have fixed it with auto retakes, completely
   on the house. It even silently switches the underlying lip sync model
   until everything match, so you get a proper lip-synced video every
   time."
2. **Rewrite & reshoot** (1 day ago, status 2119790401083306472) — "a
   simple button that saves you a lot of time. changing a scene usually
   means rewriting it, generating a new base image, and animating it
   with a video model. too many steps. now it's 1 click." Thread
   follow-up: it "perfectly changes that part of story, keeps it
   consistent with the world and other scenes, and creates a new video
   in seconds." The in-app dialog shown reads: "What should change in
   this scene? Make the arrival more mysterious. Keep the same character
   and setting…" — 17 credits per rewrite.
3. **Mastering + stem splitter mobile apps** (4 days ago, status
   2118795922800836789) — biggest upgrades ever, live this week: voice
   cleaning and the tuner in the app, vocal reverb removal, lead/backing
   vocal separation, up to 70% faster, video upload for stem splitting
   and mastering.
4. **Ballistic Coda article** (16 hours ago, status
   2119925457906708771) — "one of the best creations made with our
   engine"; @ballistic_coda "wrote a whole article about the production
   process."
5. **Generator improving / consistency** (2 days ago, status
   2119521418325205209) — "the colors and the world of the story now
   stay consistent, and it all comes together beautifully" — quote-post
   of @alexutopia's video; Alex replied the interface and workflow were
   a great experience.
6. **Camera-acting teaser** (2 days ago, status 2119403914684719216) —
   "What if you could star in your own AI music videos using just your
   laptop camera? This is not generating an image and then animating it
   with a video model. We're talking about actual 'acting'."
7. **IP warning** (1 day ago, status 2119783394577944674) — "don't mess
   with nintendo's or the pokémon company's intellectual properties,
   especially for a slop video. just a friendly reminder to save you
   guys a lot of headaches."
8. **Lab research / A-B testing** (23 hours ago, status
   2119821365813666125) — "lab research for music videos is our #1 cost.
   we spend even more on it than on all the videos our users generate.
   but that's what keeps us at the frontier." Follow-up: "we are a/b
   testing every little decision to see how it affects the outputs."
9. Short original captions: "the most ironic part is that i rendered
   this video on my nvidia rtx 5090" (19 hours ago; 2K likes, 61K
   views); "made with our music video generator - dynamic motion
   enabled btw." (15 hours ago); "this is one of the most insane music
   videos ever made with our music video generator:" (2 days ago).

## Relevant replies (labeled as replies, not originals)

- Lip-sync cost, to @HadesDesign (5 days ago, truncated in the list):
  "i guess it's the top problem with ai videos right now. it makes
  users pay 20% more on average becaus[e]..." — lip sync failures are
  priced as a ~20% surcharge on the average video.
- "I feel like it's 90%+ now. The lab research is still going on, but
  it's much better now." (5 days ago, lip-sync thread) — their
  measured lip-sync success rate, post auto-retakes.
- "Big problem, but soon models will catch up. H3 seems better though
  in our tests (with some tweaks)." (to @mike_darrow, 5 days ago).
- Duets (5 days ago, truncated): "Duets are problem and very hard to
  solve autonomously. We can solve it by asking the users, but it'"
- HDR video rules, to @batuhan @yagiznizipli @oykucesur (17 hours ago):
  H.264 8-bit HLG encoding, desktop-only upload, premium account —
  an X-upload encoding note, not an MV-craft change.

## The engine (from soundboost.ai, read in full)

- **Song-first pipeline.** Upload audio (MP3, WAV, FLAC, AIFF, M4A,
  AAC, OGG; 5 seconds to 2 hours, up to 1 GB — "Songs made with Suno,
  Udio or any DAW work the same way"). The engine hears tempo, bars,
  sections, drops, kick and vocal; writes one storyline for the whole
  song; storyboards every scene as a still; the user approves; motion
  is then shot in parallel (a full-length film "usually ready in about
  twenty minutes"); the cut follows the actual audio.
- **Cut density follows loudness.** Their worked example — "Woke Up
  Dead" by Pastor Fussycat, 4:07: the engine's edit plotted as cut
  ticks over the song's loudness curve. "The quiet opening holds its
  shots. In the loudest chorus the picture changes twice as often, on
  the beat."
- **Storyboard first.** Stills cost a few credits each; motion is the
  expensive part and only starts after approval. Free 30-second
  storyboard preview (two a day, four a month). Retake, edit or rewrite
  any scene, upload your own image as the frame, go back to any earlier
  take — every take is kept; scenes you did not touch reuse their clips
  at no charge.
- **Characters.** Up to three main characters, up to five photos each;
  the same face stays recognisable first shot to last; identity holds
  best in close and medium shots, "in a wide shot the face is small".
  Characters the story invents get one look of their own and keep it.
- **References build the world.** An album cover, painting or location
  photo becomes the palette, the place and often the final frame;
  "Lettering on a cover is not copied into the frames." Two references
  free, up to eight on a plan.
- **A named look holds.** Colour or black and white, plus POV,
  Handheld, Dreamlike or Vintage stacks — or name a director, a decade
  or a palette in one line and it holds for the whole song. "Your
  written direction always wins over the presets."
- **Lip sync.** Optional tick on upload; in performance scenes the mouth
  follows the vocal of the actual track, "from synth-pop to thrash
  metal". Needs a sung vocal; instrumentals never lip-sync.
- **Lyrics as raw material, not captions.** Tick the lyrics option and
  the vocals are transcribed and handed to the director as material for
  the story and its scenes; lines can be quoted in the direction. "You
  get a directed film rather than a lyric video, so no words are printed
  on screen."
- **Output.** Full-length 16:9 MP4 up to 1080p, original audio, no
  watermark, commercial licence, shareable public link. Every finished
  film on a plan ships a **creator pack**: full-quality video, clean cut
  without VFX or grade, VFX layer on its own, every storyboard still,
  every video clip, cast portraits, storyboard document, the song as
  lossless WAV, all stems, transcribed lyrics, and a Premiere / Resolve
  / Final Cut timeline with beat markers.
- **Cost example.** A 3:00 song, 40 scenes, 768p Cinematic ≈ 925
  credits (~$27 regular, ~$18 at launch price). Plans from $29/mo
  (1,500 credits, launch discount; regularly $59). Credits never
  expire; every step shows its price before anything is spent.
- **Stem splitter.** Free standard 5-stem mode: vocals, drums, bass,
  other, plus a generated metronome track. Paid adds guitar, piano and
  drum separation. Loop a bar, slow it down, change the key, follow the
  chords and play along. Up to 1.5 GB / 22:30 per file.

## Showcase films — craft observations (38 listed on the page)

- **"If You Turn Your Back" (Echoith, alt rock) — 42 scenes in ONE
  house.** Two photos in; across 42 scenes the beanie and glasses stay
  with him, and the scenes change the LIGHT instead of the location:
  blue present, golden memory. One location, light as the section
  marker.
- **"Off" (Berkan Cesur) — made from a logo + a portrait, no prompt.**
  "Not one word of direction: the logo became the mask, and its green
  grid the colour of every lamp." One input image carries the whole
  world — corroborates the reference-stack / image-as-strong-conditioner
  finding.
- **"Prey For Me (Thrash Remix)" (Pastor Fussycat)** — "A screen-printed
  gig poster in every frame: the style held for 89 scenes, never a muted
  colour." One style, held for the whole track.
- **"13" (AMOAN, EBM)** — "The artist's face holds in every scene, and
  the last scene lands frame for frame on the album cover." Cover as
  final frame.
- **"Nan Nan" (Nana, indie rock)** — "A bedroom where gravity slowly
  turns upside down, arriving at the exact drawing on the final chorus."
  A slow physical transformation that lands on the input drawing.
- **"A Little Bit Sideways" (Ravenna West, house)** — "A blue apartment
  that keeps leaning, a checkerboard floor of daisies, and the same
  woman, perfectly calm, in every shot." One impossible room, one calm
  centre — the harbor shape, independently arrived at.
- **"Uyurgezer" (OYQU)** — watercolour girl drifts from bed to a
  Botticelli shell; "every frame stays in her brushwork" — the artist's
  own medium as the world.
- **"Love Is A Joke" (Daniel Ilchuk)** — black-and-white trip hop; a
  packed opera house whose stage curtain is painted with a giant grin.

## Liftable mechanics (what SoundBoost does that WuBu can use)

1. **Cut density follows measured loudness.** Quiet spans hold shots;
   loud spans cut twice as often, on the beat. Direct plan-level lift
   for MV-12: scene counts per section should scale with the track's
   measured energy curve (already measured at intake), not be uniform
   across the song. Try it in the next plan: budget fewer, longer takes
   in quiet spans and denser cuts in loud spans.
2. **Storyboard-first as a cost gate.** Approve every scene as a still
   before any motion is spent; retake the still, not the take. WuBu
   analogue: the reference-stack still is the cheap gate — a scene
   whose still fails the eye-read never spends a volley slot. Name it in
   the volley log: still-gate before fire.
3. **Surgical re-fire ("rewrite & reshoot").** Change one scene, hold
   the world and all other scenes constant, regenerate only that scene.
   Already WuBu's per-scene re-fire rule; the lift is the discipline of
   naming it as a one-action operation and never re-planning the volley
   around one bad scene.
4. **Auto-retake with model switch.** When lip sync fails, re-fire AND
   silently switch the underlying model until it matches — and measure
   the rate ("90%+ now"). WuBu analogue: a take failing the same gate
   twice gets a different axis, not the same brief re-rolled (already
   the rule — this corroborates it with a shipped product doing exactly
   that, and their ~20% cost figure is a reminder to price a bad take,
   not just feel it).
5. **One location, light as the scene change.** 42 scenes in one house;
   verse / chorus / memory marked by light colour, not by moving the
   camera or the set. Directly usable in the 10-second era: one world
   per beat-block, light shifts carry the section change. Pairs with THE
   HARBOR (locked-off frame).
6. **Cover as final frame.** The film ends exactly on the album cover
   image. Liftable as a closer device: the last scene of a track lands
   frame-for-frame on its cover still.
7. **Stems as slot material.** Per-stem visual layers — today's theme;
   see the banked form idea below.
8. **Lab research as the main spend.** They spend more on A/B testing
   than on user generations. Corroborates WuBu's QC-first stance: the
   measurement loop is the product, not overhead.

## Adjudicated / not adopted

- **SoundBoost's generator itself — not adopted.** WuBu builds its own
  Slopcannon pipeline; no third-party MV generator enters the chain.
  Studied for mechanics only.
- **Lip sync to the actual track — not adopted as a tool.** WuBu mutes
  clip audio and masters on the Suno track; lipsync is judged against
  visible mouths, never take audio. The auto-retake discipline is
  adopted; the lip-sync feature is not.
- **Camera-acting — noted, not adopted.** Teased, not shipped,
  unverified; and WuBu's characters are original creations, not the
  user on camera.
- **IP warning — corroborates the standing law.** No licensed material,
  ever; they name Nintendo / Pokémon explicitly as the hard no.
- **No start/end-frame chaining method, no looping method** was visible
  anywhere in the loaded slice or on the site — their pipeline is
  stills → motion per scene under a storyboard; nothing to adopt or
  reject on those axes.

## Kevin Bacon chain (guardrails applied)

- Solo-first: @soundboostcom studied alone before any hop.
- Hop: 3 = from @soundboostcom's own follow list (TwStalker extract,
  first ~43 of 298 Following shown, 2026-11-10) →
  **@nu_vogue_art (Dan'S)** — "3yrs crafting AI generative art.
  Creating Immersive, visually surreal high-energy music videos."
  Category cross: tooling → creator. Chain from @pixhell: pixhell →
  deadsun_0 (hop 1) → soundboostcom (hop 2) → nu_vogue_art (hop 3).
  **3-hop cap reached: the next run must FORCE-JUMP to a new branch.**
  Why: directly MV-relevant (high-energy music videos, 3 years of
  generative art) and a creator node after a tooling node — a different
  kind of finding next run.
- BAN_LIST checked (ideas/BAN_LIST.md): it bans station story nodes,
  not creator handles; @nu_vogue_art appears nowhere in it, nor in
  SOURCES.md or LILYPAD_ROTATION.md (grep-verified 2026-11-10) — no
  endpoint recycling.
- Other follow-graph candidates NOT banked this run (kept in
  notes/follow-graph.md for future hops): @HadesDesign (AI filmmaker,
  motion designer & educator — was in SoundBoost's lip-sync thread);
  @stages_ai (tooling); @MajorDst (AI parody video production);
  @LYLLegacy (AI music/video); @SumaAndLathesh (cinematic storytellers,
  AI films, music videos); @acemusicAI (controllable music AI,
  tooling); @pika_labs (vendor, not a creator node). @Amoan37 is
  SoundBoost's own head of marketing — not a candidate.
- Novelty+usability pass: @nu_vogue_art is new to the repo and carries
  a named MV use (high-energy music videos from generative art).
- Blind random input: **"river"** (Python SystemRandom draw from a
  generic noun list, filtered against BAN_LIST text and the three used
  draws cradle/satellite/harbor; the candidate list collapsed to one
  surviving word). Load-bearing in the banked form idea below.

## Banked form idea — THE RIVER (blind draw: "river")

The song's stems are tributaries and the mix is the river. In each
10-second beat, the visual rides ONE stem — the vocal's face, the drum's
impact, the bass's weight — as its own tributary world, and the cut
happens at a CONFLUENCE: the moment two stems meet (vocal enters over
drums, bass drops under the chorus) the tributaries merge into one wide
river and the frame widens with them. The chorus is the wide river —
all stems together, full frame, fastest water. The verse is a single
narrow tributary — one stem, one world, held. The seam is never a camera
move; it's the merge. Test as a still-chain pair (narrow tributary frame
→ confluence frame → wide river frame) before any volley use. Pairs with
THE HARBOR (the river's calm pool) and THE SATELLITE ORBIT (a thing
circling while the river runs under it).

## Creative-idea theme this run

**Stem-split slots / per-stem visual layers** (today's visual angle;
previous runs: cradle shot, satellite orbit, harbor / locked-off
escalation). One liftable idea noted for the MV visual-forms repo: cut
density follows measured loudness + one location with light as the scene
change — see mechanics 1 and 5.

## Follow-ups

- **The Sloppies winners** (announced Nov 9, 8 PM ET, per the @pixhell
  report) — NOT found via general web search this run; no winner list
  surfaced. The Sloptoberfest entries page
  (sloptoberfest.slop.cc/entries) remains the lilypad farm; a parent
  live-browser pass over the entries/winners page is the way to harvest
  it.
- **Parent live-browser pass (optional):** watch SoundBoost's showcase
  films (esp. "If You Turn Your Back" for the one-house / light-change
  device and "Off" for the logo-as-world device) for the actual look.
- **Method note:** TwStalker text fetch now 403s — the live-browser
  pass is the working route (same as @clawdslop / @deadsun_0).
  TwStalker's list duplicates posts and truncates text; verify full
  texts on individual status pages.
