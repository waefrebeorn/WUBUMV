# Lilypad study — Katrin Ann Orbeta, "Mila & Sasa" (Flick Residency, Summer 2026)

Studied 2026-11-24 (daily rotation, FORCE-JUMP, new branch hop 1 — chain cap reached
at Walter Mauro; category cross: cel-shaded painted 2D + multi-shot prompt architecture
→ flat pastel cartoon + per-character voice-clip discipline).

Sources read in full: Flick cartoon generator page
(https://flick.art/tools/ai-cartoon-generator), Flick animation-styles guide, style 3
(https://flick.art/blog/animation-styles-for-ai), Flick character-voice page
(https://flick.art/tools/ai-character-voice-generator), Flick cel-shading page
(https://flick.art/blog/cel-shading — the tart prompt + the freezer prompt verbatim),
Flick reference-to-video page (https://flick.art/tools/reference-to-video — the desert
walk-in prompt verbatim), Flick Seedance-prompts page
(https://flick.art/tools/seedance-prompts — the kitchen prompt verbatim), Flick
movie-poster page (https://flick.art/tools/ai-movie-poster-generator — both Mila & Sasa
restyle prompts verbatim). Plus the film's YouTube description (youtube.com/watch?v=Byqra6bCz_s).
social.search returned no posts — no social leg is claimed; the study rests on Flick's
published canvas readings, which quote her prompts verbatim. The film itself was not watched.

## Who / the film in numbers

Katrin Ann Orbeta — graphic designer, illustrator and animator (born Manila, raised in
Italy; founder / art director of Mash&Co, the preschool transmedia studio she runs with
producer Vincenzo Valerio Merenda — bio facts at search-excerpt level, not full reads).
Merenda produced "Mila & Sasa"; the pair had collaborated before (the 2011 short
"Understand").

- "Mila & Sasa": a short written and directed by Orbeta (YouTube handle @katorbeta3904
  per the film's YouTube description), produced by Merenda, supported by Flick as part
  of the Summer 2026 residency. Themes as stated: separation, family, and the search
  for meaning. A third-party aggregator (AI Film Flix) lists it at 3m 45s, released
  November 2026 — aggregator figure, not a Flick canvas count.
- Leads: MILA — blue-haired, red/orange-skinned woman in a yellow suit (sheet variants
  named in Italian on canvas: "Mila con Zaino Giapponese, Senza Ombre" — Mila with
  Japanese backpack, no shadows); SASA — small blue cat-suit / hooded character (sheet:
  "Sasa con Zaino Giallo e Pistola Laser" — yellow backpack and laser pistol). The
  story objects: the mother's old spaceship, crashed in a flat pastel desert, and a
  tart carrying a star-shaped spice.
- Models on canvas (per page credits): Nano Banana 2 (character sheets, poster
  restyles), Seedance 2.0 (video), MiniMax H3 (reference-to-video speaking shots),
  Eleven v3 (Text to Voice), Pruna Draft (one image-to-video credit).
- **19 Text to Voice lines** were generated for the film (character-voice page). No
  total generations count for the film was published in any page read — none claimed.

## The prompt architecture (five verbatim prompts across five Flick pages)

The node's core find is the INVERSE of Mauro's: where Duro carries its style in a
long prefix repeated in every prompt, Orbeta carries the style in the SHEET — so the
video prompt collapses.

1. **Palette and outline law fixed on the character sheet.** The sheet prompt
   (Nano Banana 2): "Flat 2D illustration style, no glossy or shiny effects, matte
   colors. Outlines only at joints and where different colors meet…" — with a
   "Tricolor blue yellow and red/orange palette" fixed on the sheet and the negative
   "no heavy interior outlines within same-color areas". The styles guide states the
   consequence outright: because the sheet fixes the palette, "the video prompt needs
   only one line".
2. **The one-line video prompt.** The kitchen shot (Seedance 2.0, in full): "Keep the
   flat 2D pastel cartoon style. Mila (blue-haired red-skinned woman in yellow) stirs
   her steaming pot. Sasa (small blue cat-suit character) enters the scene from
   behind, seen from the back / with his back to the camera as he walks in. The camera
   stays completely fixed and static, no zoom, no push in, no camera movement at all."
   Style keep-line + one action + one entrance + total camera lock, ~45 words. (In the
   long reference-heavy tart prompt the look line instead sits at the TAIL —
   "Hand-drawn 2D animation cozy retro-futuristic sci-fi, warm pastel palette, soft
   sepia linework, vintage children's book, gentle golden light…" — position varies,
   presence does not.)
3. **Two sheets per character, cited together.** Every speaking shot cites a DESIGN
   sheet and an EXPRESSION sheet per character ("Mila's appearance @Mila con Zaino
   Giapponese, Senza Ombre 100% and expressions @Mila - Espressioni del Viso";
   likewise Sasa). Expressions are pre-drawn assets with their own reference job —
   performance states are not left to adjectives.
4. **Relative size stated in words; prop scale as a percentage.** "Sasa is smaller
   than Mila" is a standing line in the tart prompt. The tart itself: "Tart looks
   like this @Mila con Crostata. Do not take this image background. The tart is 90%
   smaller." — the reference is scoped to the object only, its background explicitly
   excluded, and its scale given as a ratio against the reference, because a flat
   style has no perspective from which size could be read.
5. **Removal clauses instead of re-sheeting.** Sasa's sheet carries a laser pistol;
   the tart shot orders "Remove guns from Sasa. Remove any glow form the characters"
   [sic] and "No glow on their heads." A sheeted feature unwanted in one shot is
   subtracted by a named clause in that shot. (Her named variant sheets — backpack
   variants per character — show the other branch: a variant that recurs earns its
   own sheet; a one-shot absence is a clause. Contrast Xiao, where a variant is
   always a new named sheet.)
6. **Voices made first, one clip per character, two jobs per clip.** The 19 lines
   were generated with Text to Voice (Eleven v3) before the shots. "My Radar Apology"
   was made as a line, then attached to at least three shots — twice as Mila's VOICE
   (timbre reference under new words) and once as her spoken reply (the clip itself
   is the line). The tart shot cites "Mila's voice @My Radar Apology" and "Sasa's
   voice @Mother's Old Spaceship"; the voice page's step example cites Sasa's voice
   as @Company Rule Number One in another shot, likewise reused once as voice and
   once as spoken line. Every citation is backed by a verbal description in the same
   prompt: "Sasa's voice is deep, warm and human, never robotic. Mila has natural
   voice, never robotic", delivery directed in the action text ("happy for Mila with
   deep warm paternal male voice"), and "AUDIO: Natural dialogue, no overlap."
   Honest note: the tart prompt as published ends "No music. No sound." immediately
   after its dialogue/audio block — read as published; whether that tail means no
   music / no extra sound is not resolved by the page.
7. **Asset names in the working language.** Canvas assets are named in Italian
   (Paesaggio Desertico con Astronave — desert landscape with spaceship; Mila con
   Crostata — Mila with tart; Mamma e Bambina con Crostata) while the prompts around
   them are English — the bilingual split of Xiao's architecture appearing at the
   asset-name level instead of the heading level.

## Motion and camera craft

- **Flat style = locked camera + entrances.** The kitchen and desert prompts lock the
  camera absolutely ("completely fixed and static, no zoom, no push in, no camera
  movement at all" / "The whole scene will have a still camera. No zoom in and zoom
  out"). The cartoon page's gloss prices the rule: a slow zoom out and a breeze in
  her hair "are all the motion the shot needs, which keeps a flat style from
  wobbling" — the one slow zoom in the desert-sky shot is the exception that shows
  the default. Motion budget is spent on characters ENTERING: Sasa walks in from
  behind, back to camera; Mila walks into the empty desert.
- **Empty start frame, walk-in.** The reference-to-video desert prompt sets the empty
  desert-with-spaceship still as the start frame at 100%, cites Mila's sheet as
  appearance match, locks the camera, and gives one action: "Mila walks into the
  scene in a very tired state." Place first, entrance as the beat's single action,
  state (tired) carried in the walk, "No music."
- **One continuous scene as the other pole.** The freezer prompt (cel-shading page,
  citing "Mamma e Bambina con Crostata"): mother places the tart in the freezer, a
  two-exchange dialogue about freezing time, closing on "Use natural movements,
  subtle expressions, and accurate lip sync. Preserve the characters, background,
  colors, and illustrated 2D style. No cuts, camera movement, or deformation."

## Poster / restyle discipline (palette hierarchy)

Two Nano Banana 2 restyle prompts show the same palette thinking applied to stills:
(1) restyle ONLY the environment of a desert scene into a "screen-print / mid-century
travel-poster feel with visible color banding" — flat bold shapes, simplified geometry,
muted retro palette — while keeping composition/layout and the yellow-and-blue delivery
locker intact, "No text anywhere"; (2) simplify a scene's background to "an almost
duotone/bicolor palette… two or three very muted, desaturated, flat tones" so "Mila
and Sasa pop out vividly with their bold colors (yellow suit, blue hair, blue helmet,
red-orange skin)… The characters keep their vivid saturated colors unchanged", with
"soft semi-visible outlines". Figure/ground is a saturation decision: quiet the world,
never touch the leads.

## Sound and dialogue

- Soundtrack discipline matches the residency pattern at the short end: "No music."
  closes the walk-in prompt; the tart prompt's audio block specifies natural,
  non-overlapping dialogue and then the (ambiguous, see §6) "No music. No sound."
- **Instruction channel ≠ performed channel, asset-name edition:** direction in
  English, asset names in Italian, dialogue quoted in English in the prompts read.
  (For WuBu this is evidence about prompt structure only — clip audio is muted and
  the Suno track is master; no voice route is adopted.)

## Took (mechanics only)

1. **FIX THE PALETTE ON THE SHEET, SHRINK THE PROMPT** — style decisions migrate
   upstream into the reference (tricolor palette + selective-outline law on the
   sheet), and the video prompt collapses to a keep-line + action + camera lock.
   Prompt length is priced inversely by sheet completeness — the opposite pole from
   Mauro's per-prompt style family, and the two bound the design space: carry the
   look in the sheet, in the prefix, or split it deliberately, but know which.
2. **THE EXPRESSION SHEET IS A SEPARATE REFERENCE JOB** — expressions pre-drawn and
   cited beside the design sheet in every shot; a character's face states are assets
   with a citation count, not adjectives re-invented per prompt.
3. **RELATIVE SIZE IN WORDS, PROP SCALE AS A RATIO** — "Sasa is smaller than Mila";
   "the tart is 90% smaller" (than its reference). In a flat medium there is no
   perspective to measure from, so scale relations are stated as prose relations in
   every multi-character / prop prompt. Portable to any stylised build: name the
   size relation, don't hope the frame shows it.
4. **REMOVE IN-SHOT, DON'T RE-SHEET (for one-offs)** — a sheeted feature unwanted in
   a single shot is subtracted by a named clause ("Remove guns from Sasa"); a
   recurring variant earns its own named sheet (her backpack variants). The pair of
   rules together price variant management; Xiao's new-sheet-only rule is the
   expensive half of it.
5. **ONE VOICE CLIP, TWO JOBS, CITED BY NAME + DESCRIBED IN WORDS** — a canonical
   audio asset per character serves as (a) timbre reference under new lines and
   (b) the spoken line itself, cited by its exact @name in every shot and backed by
   a short verbal voice description ("deep, warm… never robotic") for when a line
   strays. The STRUCTURE transfers (one canonical named asset, one citation form,
   a verbal backup); generated voice itself is adjudicated out below.
6. **FLAT STYLE = LOCKED CAMERA + ENTRANCES** — in a flat medium the camera is the
   drift risk, so the motion budget moves to characters crossing and entering the
   frame; a camera move becomes a named exception, not a default.
7. **EMPTY START FRAME, WALK-IN** — the place is established empty as the start
   frame and the character enters it in a stated state; the entrance is the beat's
   one action and carries the emotion (tired) in the body, not in a line.
8. **QUIET THE WORLD, SATURATE THE LEADS** — palette hierarchy as a figure/ground
   device: background simplified to 2–3 muted flat tones, leads' vivid colours
   explicitly unchanged. Executable in post (grade the plate, protect the leads'
   hues) as well as in generation.
9. **SCOPE A REFERENCE IN WORDS** — "Do not take this image background": a
   reference's job statement includes what to EXCLUDE from it, not only what to take.

## Adjudicated OUT / not adopted

Flick / Nano Banana 2 / Seedance 2.0 / MiniMax H3 as tools (the sheet/palette/
citation disciplines transfer; the platform does not); Eleven v3 Text to Voice and
all generated-voice / lip-sync-to-generated-audio routes (standing law — the user's
Suno track is the sole master audio, clip audio is muted; the voice-clip discipline
is banked as prompt structure only); the poster prompts' generated-text risk is
already handled in her own text ("No text anywhere") and stays post-only for WuBu.

## Honest scope

social.search found no Orbeta accounts or posts — none claimed. The film was not
watched; the YouTube page yielded its description only. No total generation count
for the film appears in the seven Flick pages read — none invented. Bio facts
(Manila/Italy, Mash&Co) are search-excerpt level. Five prompts are quoted from
Flick's verbatim canvas readings; the rest is Flick's counts and step summaries.

## Banked form idea (today's theme: scale stated in words + the walk-in entrance)

**THE SHOE** — blind draw "shoe" (Python SystemRandom, generic noun list filtered
against the full BAN_LIST text + all prior draws; clean). One shoe — same design,
same colour — sits in every 10s beat's world, and every character's height is stated
in the brief in shoes ("the small one is two shoes tall"), because in a flat world
the repeated shoe IS the scale system. The seam is the step: a foot comes down into
the shoe in one world and lifts out of it in the next — the walk-in entrance made
into a transition, the shoe staying behind at the same screen size while the world
changes around it. At the chorus the shoe is finally worn and walked off-screen;
the outro opens on its empty print. Siblings: THE ANVIL (one struck object per
beat) / THE BUOY (one object that never sinks) — the shoe is the one object that
MEASURES. Test as a still-chain pair before volley use.

## Hop banked (hop 2, category cross)

Adrien Bodson — "Battery Boy" (Flick Residency, Summer 2026) —
https://flick.art/blog/animation-styles-for-ai (style 5). Category cross: flat
pastel 2D cartoon → stylised Pixar-calibre 3D. Evidenced in today's primary source:
rounded forms, tactile materials, restrained squash-and-stretch, film-camera depth
of field and motion blur; the film "opens almost every video prompt with the same
first line" — "Cinematic Pixar-caliber animated short, no music, native SFX only" —
and its style words are motion-physics and face-legibility claims ("physically
convincing toy motion", "exceptionally readable faces"), Seedance 2.5. Use: what a
3D toy world does to prompt architecture against Orbeta's flat pole — a first-line
sound contract, physics words as the style, and whether the look is carried by
prompt, sheet, or both. Not in SOURCES.md or LILYPAD_ROTATION.md; not a BAN_LIST
endpoint. Chain: Katrin Ann Orbeta (forced jump, hop 1) → Adrien Bodson (hop 2);
hop 3 next, then forced jump.
