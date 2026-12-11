# Lilypad study — Adrien Bodson, "Battery Boy" (Flick Residency, Summer 2026)

Studied 2026-11-27 (daily rotation, hop 2 from Katrin Ann Orbeta — category cross:
flat pastel 2D cartoon → stylised Pixar-calibre 3D toy world).

Sources read in full: Flick animation-styles guide, style 5
(https://flick.art/blog/animation-styles-for-ai), Flick drama guide
(https://flick.art/blog/guides/how-to-make-an-ai-drama-short-film — Battery Boy film
card + the corpus counts), Flick title-sequence guide
(https://flick.art/blog/title-sequence — both Battery Boy title designs), OnShow
festival page (https://onshow.com/film/battery-boy-f2e725dd), AI-ARTS gallery page
(https://ai-arts.org/galleries/ai-arts/battery-boy). Three further Flick pages were
checked for Battery Boy material and carry none (ai-film-generator, seedance-prompts,
ai-animal-video-generator — the house cat appears only in the drama guide's one-line
synopsis). social.search returned no attributable Bodson posts (top results were
unrelated accounts) — no social leg is claimed. The film itself was not watched;
two platform promo summaries of a clip (Lorely / Netmovia, via search excerpts)
are used only for the bedroom scene's shape, flagged as excerpt-level.

## Who / the film in numbers

Adrien Bodson — Montréal-based director, writer and producer, 20+ years in
independent cinema; founder of AI Studios (AiStudios.ca), co-founder of Orange
Films Studios (AI-ARTS bio). Written, directed and edited by Bodson.

- "Battery Boy": a discarded / worn toy robot, down to 1% battery, crawls across a
  bedroom floor, past the house cat, to reach the charger (drama guide one-liner).
  The festival synopsis widens it: as the boy's world moves on, the robot faces a
  dwindling battery and the fear of being forgotten — friendship, holding on, the
  spark of reconnection; "finding value beyond usefulness" (AI-ARTS).
- Runtime as published differs by source: 3:11 (Flick drama guide table) vs
  3 min 14 sec (OnShow) — both recorded, neither resolved.
- **Canvas economics — the node's headline anomaly: 23 generations in Flick, plus
  403 uploads.** The drama guide states Battery Boy and The Miracle were "built
  mostly from uploaded footage, so left out of the median" (median residency film:
  ~131 generations total; per-minute rates are not computed for these two). So the
  Flick canvas is NOT where this film was made — the footage arrived as uploads
  (403 of them) and the canvas holds the assembly/selection layer plus 23 native
  generations. What the uploads are (externally generated clips, stills, edits)
  is not stated on any page read — not claimed.
- Models credited on the film card: Seedance 2.5 (video) + Eleven Music (music).
  See the sound section for why that pairing matters.

## The prompt architecture (two verbatim blocks, styles guide)

Against Orbeta's pole (look fixed on the sheet, prompt collapses to one line),
Bodson carries the look in TWO repeated text blocks — and neither is a palette or
a sheet citation:

1. **The first line is a sound contract, repeated in almost every prompt.**
   "Cinematic Pixar-caliber animated short, no music, native SFX only." The styles
   guide: the film "opens almost every video prompt with the same first line", and
   its "Rule out" gloss is simply: a score — the opening line asks for sound
   effects only. Position is the discipline: the sound law is FIRST, before style,
   before action, so it cannot be crowded out by a long scene description (the
   forget-proofing function Doerr's GLOBAL SETTINGS header performed, here
   compressed to one line because it is the only header this film needs).
2. **The style block is a physics-and-legibility spec, not a look description.**
   Verbatim (Seedance 2.5): "Use premium theatrical stylized 3D animation:
   appealing rounded forms, sophisticated lighting, detailed skin and hair,
   tactile fabrics, weathered metal, physically convincing toy motion, natural
   cloth and hair dynamics, restrained squash-and-stretch, cinematic depth of
   field, smooth motion blur, elegant composition, and exceptionally readable
   faces." The guide's own analysis names the two load-bearing phrases:
   "physically convincing toy motion" sets HOW THINGS MOVE; "exceptionally
   readable faces" keeps emotion clear. The rest of the block is materials
   (tactile fabrics, weathered metal) and film-camera behaviour (depth of field,
   motion blur) — i.e. in a 3D toy world the style words are mostly MOTION and
   FACE claims, because surfaces are what 3D models already do well and physics
   + expression are what they do badly. Contrast the flat pole: Orbeta's style
   words are palette/outline claims, because in flat 2D colour and line are what
   drift. **The style block names whatever the medium is worst at.**
3. **Where the look actually lives is unresolved — deliberately recorded.** The
   styles guide gives both blocks as prompt text; no character sheet, turnaround
   or reference citation for Battery Boy appears in any page read, and with only
   23 in-Flick generations the consistency work may sit inside the uploaded
   footage rather than in this canvas at all. No sheet claim is made.

## Motion and camera craft

- **Restrained squash-and-stretch as a stated limit.** The physics vocabulary is
  a bounded claim — toy motion that is "physically convincing", squash-and-stretch
  explicitly "restrained". In a toy world, exaggeration is priced: the robot must
  read as a heavy, worn, low-battery object, so its motion budget is weight and
  friction, not elasticity. (Promo-excerpt corroboration, excerpt-level only: the
  robot crawls / rides across the floor; the boy runs, picks it up, holds it
  close — the human moves freely, the toy moves at toy speed.)
- **Film-camera depth of field + smooth motion blur** are part of the style block
  itself — the opposite of Mauro's "no lens vocabulary" law for painted 2D. In
  3D, lens behaviour is a realism cue; in 2D it is a contamination. Lens words
  belong to the medium that has a lens.
- **The plot is a single locomotion line.** One character, one floor, one goal
  (the charger), one obstacle-class (distance + the cat + 1% left). The whole
  film's motion design is a crawl at diminishing power — speed itself is the
  stakes meter, readable in any frame: the BODY IS THE LEDGER in its purest
  residency form (battery % as a material state, not a caption).

## Titles (title-sequence guide — two designs, one film)

- **Opening title in the world, lit by the world:** "The title sits inside the
  bedroom where the story happens, in gold letters that share the warm light of
  the room." The words are not overlaid on the film's world; they are lit BY it.
- **End title as outcome picture:** the end title "shows how the story turned
  out, with the `tiny brass robot` riding across the floor beneath the name" —
  the credit shot re-states the ending in one moving image (robot mobile again,
  riding — in the guide's image caption, on a robot vacuum, the cat asleep
  behind it). Title design as a before/after pair: opening = the room's light,
  ending = the robot moving under its own power again.
- For WuBu this is evidence about title PLACEMENT only: generated text stays out
  by standing law — our titles/lyrics are set in post. The transferable part is
  the pairing discipline (opening title takes the world's light; end title
  re-pictures the outcome), executable in post with a grade-matched overlay.

## Sound and dialogue

- **Generation layer: SFX only, by first-line contract** ("no music, native SFX
  only", almost every prompt). **Film layer: music exists anyway** — the drama
  guide credits Eleven Music on the film card. The two facts together are the
  discipline: music is authored at the FILM level, never inside a clip prompt,
  so clips arrive as clean SFX stems and the score is one decision made once.
  That is exactly WuBu's separation (clip audio muted / Suno track is master) —
  with the difference that his score is generated music, adjudicated out below;
  the SEPARATION is what transfers, not the source.
- No dialogue prompts for Battery Boy are published in any page read — none
  claimed. (Promo excerpts carry a boy's spoken lines — "I'll fix this. I
  promise." — excerpt-level, not a canvas prompt.)

## Took (mechanics only)

1. **THE FIRST LINE IS THE SOUND CONTRACT** — one line, first position, in
   almost every prompt: medium claim + no music + native SFX only. A discipline
   that must survive every prompt belongs at the TOP of every prompt, in the
   shortest form that states it — header discipline (Doerr) compressed to a
   single line when only one law needs carrying.
2. **STYLE WORDS NAME WHAT THE MEDIUM IS WORST AT** — in 3D: motion physics
   ("physically convincing toy motion") and face legibility ("exceptionally
   readable faces"); in flat 2D (Orbeta): palette and outline. Write the style
   block against the medium's known failure, not as a generic quality claim
   ("premium", "cinematic" alone do no work — here they ride on top of the two
   load-bearing phrases, they do not replace them).
3. **RESTRAINT IS A PHYSICS WORD** — "restrained squash-and-stretch": when a
   character's state IS low energy, the animation principle itself is capped in
   the prompt. Exaggeration level is a per-character state variable, stated,
   not a house constant.
4. **UPLOAD-HEAVY CANVAS = GENERATION COUNT IS NOT PRODUCTION COUNT** — 23
   generations + 403 uploads, excluded from the residency median for exactly
   that reason. A film can be ASSEMBLED in a tool it was not GENERATED in;
   counting a canvas's generations prices only the native layer. (For WuBu:
   our ledger's take counts price the volley layer the same way — assembly,
   post and recolour work sit outside them and must be logged as their own
   layer, or a build looks cheaper than it was.)
5. **ONE LOCOMOTION LINE, SPEED AS THE STAKES METER** — crawl to the charger
   at 1%: one character, one goal object, diminishing speed. Any frame shows
   how much is left. An MV beat can run the same device: a travelling object
   whose speed/energy visibly drains or charges across the song's sections,
   the section change read off its body, never off a caption.
6. **TITLE PAIRING: OPENING TAKES THE WORLD'S LIGHT, ENDING RE-PICTURES THE
   OUTCOME** — the two title designs are a before/after pair (lit room →
   robot riding under the name). Post-executable: grade the title overlay to
   the shot's light; make the end card a moving outcome picture, not a logo.
7. **LENS WORDS BELONG TO THE MEDIUM THAT HAS A LENS** — depth of field +
   motion blur are style in 3D and contamination in painted 2D (Mauro's ban).
   Camera vocabulary is medium-scoped, never house-wide.

## Adjudicated OUT / not adopted

Flick / Seedance 2.5 as tools (the first-line contract and physics-word
disciplines transfer; the platform does not); Eleven Music and all generated
score (standing law — the user's Suno track is the sole master audio; the
generation/film sound SEPARATION is banked, the music source is not);
generated in-scene title lettering (titles and lyric text are set in post —
the pairing/grading discipline transfers only); "Pixar-caliber" as a style
claim for WuBu work (a third-party studio's name as a quality token — the
two load-bearing phrases underneath it, toy motion + readable faces, are
the portable part and need no brand name).

## Honest scope

social.search found no attributable Bodson accounts/posts — none claimed.
The film was not watched. Only two verbatim prompt blocks for Battery Boy are
published across the five pages read in full; the rest is Flick's canvas counts
(23 generations / 403 uploads / 3:11) and guide summaries, the festival
synopsis, and two excerpt-level promo summaries for one bedroom scene. Runtime
differs between Flick (3:11) and OnShow (3:14) — recorded as published.
Robot description differs by source (rusty/weathered orange in promo excerpts,
"tiny brass robot" in the title guide's own wording) — recorded as published,
not harmonised. No character sheet or reference citation for this film appears
in any source read — none invented.

## Banked form idea (today's theme: mascot physics — toy motion + a draining meter)

**THE TOP** — blind draw "top" (spinning top; Python SystemRandom, generic noun
list filtered against the full BAN_LIST text + all prior draws; clean). One
spinning top — same toy, same colours — is launched at the start of every 10s
beat's world and never stops inside the beat: its WOBBLE is the beat's stakes
meter (Bodson's battery, made visible as physics — a fresh spin runs true and
fast, a dying spin wobbles wide and slow, and every viewer reads how much is
left off the body, no caption). The seam is the relaunch: a hand flicks the top
back up to speed in the next world at the exact frame its wobble peaks — the
cut hides in the fastest blur of the new spin. Chorus: the top is spun on a
charger-like disc and runs perfectly true for the only time; outro: it falls,
rolls on its rim across the floor (the robot's crawl, as a toy), and stops
against the goal object. Siblings: THE PENDULUM (period as clock) / THE SHOE
(object as scale) — the top is the object whose ENERGY is the plot. Test as a
still-chain pair before volley use.

## Hop banked (hop 3 — CHAIN CAP, after this node FORCE-JUMP)

M.E. Owens — "One More Day" (Flick Residency, Summer 2026) —
https://flick.art/blog/guides/how-to-make-an-ai-drama-short-film. Category
cross: stylised 3D toy world + upload-heavy assembly → photoreal drama built
in-canvas (183 generations) around a coma, Death, and one face's turn.
Evidenced in today's drama guide: an expression sheet for Vivi (six faces)
called by name in shot prompts ("@Vivi Lovell Character Sheet"); the turn
played as an extreme close-up — one face, one emotional change ("Hope floods
Vivi's face"), one line, voice taken from a reference clip; a 15-second
single-take family car scene with dialogue written as screenplay lines and a
last line that is pure intention ("everything is perfect, for a moment").
Use: the close-up turn as a shot discipline, expression-sheet citation at
183-generation scale, and the one-take dialogue scene against Bodson's
one-locomotion-line film. Not in SOURCES.md or LILYPAD_ROTATION.md; not a
BAN_LIST endpoint. Chain: Katrin Ann Orbeta (forced jump, hop 1) → Adrien
Bodson (hop 2) → M.E. Owens (hop 3) — CHAIN CAP REACHED; after Owens,
FORCE-JUMP to a new branch.
