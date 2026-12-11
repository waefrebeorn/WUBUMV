# Lilypad study — Walter Mauro, "Duro" (Flick Residency, Summer 2026)

Studied 2026-11-23 (daily rotation, hop 3 from Simay Ezer Pekcan — category cross:
hand-painted gouache fable + 3D-animatic camera discipline → cel-shaded characters over
painted backgrounds + the continuous camera-move join). **Chain cap reached on this
chain (Jaime Yao → Simay Pekcan → Walter Mauro) — the next node is a FORCE-JUMP.**

Sources read in full: Flick animation-styles guide
(https://flick.art/blog/animation-styles-for-ai, style 2), Flick transition guide
(https://flick.art/blog/ai-transition-video), Flick cartoon generator page
(https://flick.art/tools/ai-cartoon-generator), Flick drama guide
(https://flick.art/blog/guides/how-to-make-an-ai-drama-short-film, film card + counts
table), Flick cel-shading page (https://flick.art/blog/cel-shading — four Duro prompts
verbatim, incl. the full Style Prefix prompt), Flick animal page
(https://flick.art/blog/ai-animal-video-generator — one Duro prompt verbatim + canvas
counts), Flick title-sequence guide (https://flick.art/blog/title-sequence), Flick
character-voice page (https://flick.art/tools/ai-character-voice-generator — one Duro
prompt verbatim), Flick trailer page (https://flick.art/tools/ai-trailer-generator —
one Duro prompt verbatim). social.search returned no posts for Mauro — no social leg
is claimed; the study rests on Flick's published canvas readings, which quote his
prompts verbatim. The film itself was not watched.

## Who / the film in numbers

Walter Mauro — director of "Duro" (Flick Residency, Summer 2026). No bio or social
accounts were retrievable; everything below is the film's canvas, read by Flick.

- "Duro": 9:14 hand-painted 2D animation — Dúró, an eight-year-old girl: her home, her
  mother's kitchen, and an immersion in the river of Oxum. Two worlds are coded by
  lighting system (see below): the physical world Àiyé and the spiritual world
  Ìrònà/Òrun, where her double Enikeji lives.
- **94 generations on canvas — 10 per finished minute**, the lowest rate of any
  Residency drama film in the guide's table (median film: 131 generations total;
  Yao's A Proper Introduction ran 194/min). The economy comes from LONG multi-shot
  generations: single prompts carry 3–4 shots over 15s, 16s, 22s and even a 30s
  four-shot sequence, instead of one generation per shot.
- Models on canvas: Seedance 2.5 (video), MiniMax H3 (video), GPT Image 2 (images).
- The rabbit COELHO appears in 17 of the film's 84 counted clips, cited as a character
  reference in all 17 (animal page canvas count, 2026-10-28).

## The prompt architecture (seven verbatim prompts across five Flick pages)

Every published Duro prompt has the same skeleton — this is the node's core find:

1. **Style Prefix** (a family, not one frozen string). Core tokens are constant —
   hand-drawn 2D, cel-shaded character over a highly detailed painted background,
   "animated on twos at 12 frames per second", every frame independently hand-redrawn
   with "visible line jitter and boil", "choppy stepped motion cadence", and the
   negative tail (no 3D render, no puppet morphing, no CGI smoothness, no motion
   blur, no lens/depth-of-field, no photoreal rendering) — while the LIGHTING clause
   swaps per scene: "natural daylight lighting, warm and soft" for the real world,
   "dramatic directional lighting with strong contrast" for action/spirit beats.
   The cartoon guide generalises the habit: Duro and Happy Souls Alive "open every
   video prompt with the same style words, so shots made days apart still match."
2. **Named references, one job each, with a fixed verbal descriptor.** DÚRÓ @Image1 —
   "exact 1-to-1 face, cornrows with golden beads fixed to scalp, white cotton dress,
   golden fish pendant" (the descriptor is repeated word-for-word in every prompt).
   ENIKEJI/DUPLO @Image2 — identical face to Dúró, white facial paint dots, blue
   patterned dress, glowing solid yellow eyes — paired with the constraint that
   DÚRÓ's eyes stay fully normal (the twin is defined by difference-from-lead).
   Environments are named references too: FLORESTA (forest), CASA (house), VILA
   (settlement), JARDIM (garden); BORBOLETAS (butterflies) is an ELEMENT reference;
   and two prompts cite a POSE reference for one shot and a COMPOSITION reference
   for another (@image_c12969 pose Shot 1 / @image_c12968 composition Shot 3) —
   pose and composition as separate one-job references, extending Yao's sketch and
   Pekcan's blocking into per-shot slots.
3. **World code stated inside the style prompt.** The full Style Prefix prompt
   defines both worlds' light: Àiyé = warm dappled light drawn as hard-edged shapes
   through leaves, earthy palette; Ìrònà/Òrun = diffuse silvery-blue light with NO
   cast shadows, golden particles drawn as small light shapes. The grade switch is
   the world switch (same family as Doerr's palette-as-world-code, here carried by
   shadow behaviour, not hex).
4. **Camera translated into rostrum language.** "Camera acts as a rostrum over the
   artwork — slow push-in on a held face, pan across the painted background,
   vertical tilt down through the canopy; one motivated move per shot, never
   handheld, never a lens move." The style's own ban on lens vocabulary forces the
   camera to be described as movement over flat art.
5. **Nothing holds fully still.** A standing micro-motion clause: "soft blinks on
   twos, chest breathing, loose strands drifting, foliage stirring, particles in
   constant motion" — even a held close-up carries a named list of small motions.
   Paired deformation rule for the drift-prone feature: cornrows render as ONE
   bundled shape at all times, a single motion smear at peak speed, only the beaded
   tips swing free, pattern fixed to the scalp at rest.
6. **Shots with timed durations + an explicit cut grammar.** Shots are listed with
   sizes, angles and per-shot seconds (e.g. 5s/6s/5s/6s), joined by written
   "HARD CUT to Shot 2" lines — and then the CONSTRAINTS block RESTATES the grammar
   as a countable law: "three shots, two hard cuts, not one continuous take" /
   "four shots, three hard cuts, not one continuous take". The inverse is also
   written when wanted (transition guide): "Shot 1 transitions into Shot 2 as one
   continuous camera move, not a hard cut."
7. **CONSTRAINTS block + forced duration footer.** Every verbatim prompt ends with
   a CONSTRAINTS block (reference fidelity 1-to-1; off-center framing only, no
   centered symmetry; no modern elements — plastic, wristwatch, printed logos
   named; avoid jitter / bent limbs / identity drift / temporal flicker / chaotic
   composition; no text, no watermark; "No music. Only SFX" + the shot's SFX list)
   and a duration footer of the form: "duration: 15s (three shots, force explicit
   duration, do not leave automatic)" — also 10s, 16s ("three shots: 5s, 5s, 6s")
   and 22s ("four shots: 5s, 6s, 5s, 6s"). Duration is a prompt field, never a
   default.
8. **Exceptions are named, scoped and shot-local.** The barrier close-up carries a
   "DIRECTOR'S NOTE — lens optics exception for Shot 1 only" (sharp focus + a tiny
   reflection of the rabbit in her eyes — the one place lens language is allowed),
   and the Style Prefix bans liquid/melting surfaces "except where a shot
   explicitly names an exception, and never on Dúró's own body". A rule is loosened
   only by a written exception that names its shot and its limit.

## Motion craft

- **On-twos as a look decision, held under action.** The stepped 12 fps cadence and
  line boil are asked for in EVERY prompt, including a full action shot (a girl
  chasing/catching a rabbit) — the cartoon guide notes the negatives (CGI
  smoothness, motion blur) are what let "the choppy, drawn feel survive a full
  action shot". Motion texture is specified like palette: cadence + redraw +
  what is ruled out.
- **Impact frame + follow-through, named in the prompt.** The branch-spin shot: a
  burst of fully animated motion, then "lands on a single high-contrast impact
  frame: her body fully turned, branch raised, wide open laughing expression, held
  for a beat. Then follow-through settles — the dress hem keeps swaying and drops
  after her body has already stopped" (cel-shading page). Classic animation
  principles (anticipation/impact/follow-through — the flxrnc stack's vocabulary)
  written as shot directions.
- **The continuous camera-move join (the transition find).** The transition guide
  picked 8 transitions from 4,324 canvas clips; Duro supplies the camera-move kind:
  kitchen → a face at the window in ONE generation, the room and the woman staying
  with you throughout — the opposite seam philosophy to Pekcan's occlusion-hidden
  cut: no cut at all, the camera carries the join. His transformation wording in
  the same guide: the change "must feel like hand-drawn magical animation, not a
  digital morph" — a transition is kept inside the world's material terms.
- **Off-center as default law.** "Off-center framing throughout / mandatory" and
  "no centered symmetry" recur in nearly every prompt; the Style Prefix allows
  centered symmetrical framing "only when explicitly called for".

## Sound and dialogue

- Soundtrack discipline matches the residency pattern: "No music. Only SFX", with
  the SFX named per shot (branch whoosh, giggle at the impact frame, bare feet in
  dust; on the mother's shout: rustling leaves, "distant birds falling silent",
  tense ambient hush — the silence of the birds is itself a written sound event).
- **Instruction channel ≠ performed channel, story-language edition:** prompts are
  written in English, but dialogue is quoted in Portuguese with "Audio language:
  Portuguese" declared in the constraints — the mother shouts "DÚRÓ, TÁ INDO PARA
  ONDE?!" with delivery directed in the action text (urgent, frightened, searching
  — "not calm" restated in constraints). Extends Xiao's bilingual split: here the
  performed language is the story's own language, not a second working language.
  (For WuBu this is evidence about prompt structure only — clip audio is muted and
  the Suno track is master; no dialogue route is adopted.)

## Titles (one mechanism, adjudicated)

Duro's titles are LETTERS IN THE WORLD: patches of sunlight on the forest floor
gather into the title; a credit sits under pool water as "glowing text painted in
soft golden light", the ripples bending the words and then "breaking the
letterforms apart into scattered golden shimmer" — the letters are made of a
scene material, arrive by gathering, and leave by the world breaking them.
**Adjudicated for WuBu:** generated text is OUT by standing law — the mechanism is
lifted in POST only (kinetic_ass / overlay layer: letterforms as light-patches or
under a distortion pass, gathered and scattered on the beat), never as a
generation ask.

## Took (mechanics only)

1. **THE STYLE PREFIX IS A FAMILY** — lock the core tokens (medium, cadence,
   redraw, negative tail) verbatim in every prompt; let ONE clause (lighting)
   vary per world/scene. A frozen single string cannot carry two worlds; a
   varying-everything string cannot hold a film. Mauro's split — constant core,
   one named variable clause — is the portable shape (extends Doerr's header and
   Pekcan's style block).
2. **RESTATE THE CUT GRAMMAR IN THE CONSTRAINTS** — shot count, cut count and
   cut type are written twice: once as the shot list, once as a countable law
   ("three shots, two hard cuts, not one continuous take"). A model that drifts
   into one drifting take has broken a stated number, not a vibe. Pairs with the
   forced explicit duration footer: duration is a field, never a default.
3. **NO CUT IS ALSO A SEAM DECISION** — the continuous camera-move join: when two
   framings must feel like one place, write the join as one generation with the
   move named and the landing named; keep any transformation in the world's
   material terms ("hand-drawn magical", not "digital morph").
4. **MOTION TEXTURE IS A SPEC, NOT A HOPE** — cadence (on twos / 12 fps), redraw
   (line jitter and boil), and the negatives that protect them (no CGI smoothness,
   no motion blur, no puppet morphing) travel together in the style prefix. For
   WuBu: a per-film motion-texture clause belongs in the brief beside palette.
5. **NOTHING HOLDS FULLY STILL + THE BUNDLED-SHAPE RULE** — name the micro-motions
   a held shot still carries (blinks, breathing, drifting strands), and give any
   drift-prone feature a deformation rule (hair as one bundled shape, one smear
   at peak speed, only the tips free). Stillness and hair are both specified,
   not left to the model.
6. **POSE AND COMPOSITION ARE SEPARATE REFERENCE JOBS** — a pose reference for
   one shot and a composition reference for another, cited by filename beside the
   character/environment references. One job per reference, extended to body
   position and framing as distinct slots.
7. **EXCEPTIONS ARE WRITTEN, SHOT-SCOPED, AND LIMITED** — a "director's note"
   loosens a global ban for one shot only and says where it stops ("never on
   Dúró's own body"). The exception ledger lives inside the prompt, so a later
   shot cannot inherit a loosening by drift.
8. **IMPACT FRAME + FOLLOW-THROUGH AS SHOT DIRECTIONS** — a fast action lands on
   one held high-contrast frame, then secondary motion settles after the body
   stops. Names the beat a cut or a hold can be timed to in the edit.
9. **GENERATIONS-PER-MINUTE IS A DESIGN CHOICE, INVERTED** — 10/min via long
   multi-shot generations vs Yao's 194/min via sketch-maximal stills: the canvas
   economy is chosen by prompt granularity. (For WuBu the volley cap stands; the
   liftable part is the accounting — know which granularity a build is spending.)

## Adjudicated OUT / not adopted

- Flick / Seedance 2.5 / MiniMax H3 / GPT Image 2 as tools (the prompt
  architecture transfers; Muse's video tool takes no audio and no reference
  stack of this size — the skeleton enters the brief as text discipline).
- Generated dialogue in any language (standing law: clip audio muted, Suno track
  is sole master audio).
- Generated title letterforms (standing no-generated-text law; the
  letters-in-the-world mechanism is post-only, see above).
- The 30s four-shot single generation as a volley shape (house beats are ~10s;
  the multi-shot prompt + restated cut grammar transfers at beat scale).

## Honest scope

social.search found no Mauro accounts or posts; no X/Instagram handle is claimed.
The film was not watched. Everything above rests on eight Flick pages read in
full, seven of which quote his prompts verbatim (the style line in the styles
guide carries Flick's own ellipses; the cel-shading page's Style Prefix prompt is
quoted at length). Canvas counts are Flick's (drama guide table read 2026-10-17;
animal page counted 2026-10-28: 84 clips there vs 94 generations in the drama
guide — different counters, both reported as published).

## Banked form idea (today's theme: the continuous camera-move join + on-twos motion texture)

**THE PENDULUM** — one pendulum swings across the top of every 10s beat's world,
on twos, its swing never interrupted: at each swing's extreme the camera rides the
pendulum's arc INTO the next world (one continuous move, no cut), and the world
changes while the swing is at its widest — the pendulum's period is the beat's
clock, its apex the seam. Blind draw "pendulum" via Python SystemRandom from a
generic noun list filtered against the full BAN_LIST text and all prior draws
(clean pool of 8) — not previously banked. Test as a still-chain pair (two worlds,
one swing arc) before volley use.

## Hop banked (FORCE-JUMP — chain cap reached)

Katrin Ann Orbeta — "Mila & Sasa" (Flick Residency, Summer 2026): flat pastel
cartoon with selective outlines, a design sheet + expression sheet per character,
and per-character voice clips reused across shots. New branch, hop 1. See
LILYPAD_ROTATION.md and SOURCES.md #105.
