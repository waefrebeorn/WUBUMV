# Lilypad study — Simay Ezer Pekcan, "Happy Souls Alive" (Flick, Summer 2026)

Studied 2026-11-22 (daily rotation, hop 2 from Jaime Yao — category cross: sketch-first 2D
composition → 3D-blocked camera/animatic discipline).
Sources read in full: Flick 3D-blocking guide (https://flick.art/blog/how-to-make-ai-movies,
§4.2 + §4.4 carry this film), Flick animation-styles guide
(https://flick.art/blog/animation-styles-for-ai, style 1 + the 8-step "How Happy Souls Alive
found its style" walkthrough), Flick transition guide
(https://flick.art/blog/ai-transition-video), the director's own "Behind Happy Souls Alive"
essay (https://flick.art/blog/behind-happy-souls-alive, published 2026-09-01), the drama
guide's canvas counts (https://flick.art/blog/guides/how-to-make-an-ai-drama-short-film),
the Shaike creator profile (https://shaike.ai/shaiker/simay-ezer-pekcan/), and the Flick
YouTube tutorial record for her second film ("Making AI Animation with a Traditional
Animator's Mindset" — Tomris and the Ferret, https://www.youtube.com/watch?v=zakFNEOPq0M,
description + chapters read; video not watched). social.search returned no usable posts for
Pekcan — no social leg is claimed; the study rests on Flick's published canvas readings and
her own essay. Her X handle, per the Flick tutorial credit, is @cmyaiworld.

## Who

Simay Ezer Pekcan — California-based AI filmmaker, animation director and visual
storyteller; 5+ years across traditional animation, motion design and filmmaking; films
with international festival recognition; selected for the Flick Filmmaker Residency, where
she developed original AI animated films (Shaike). Stated aim: push AI animation "beyond
technical experimentation and toward more intentional, emotionally engaging storytelling."
Happy Souls Alive won best AI film at the New York Focus Independent Film Festival 2026
(per the styles guide, in her own words). Her background is the point of this node: she is
a traditional animator first — the pipeline below is the classical animation pipeline
(style lock → sheets → storyboard/blocking → animatic) with generation slotted into it,
not a prompt-first workflow.

## The film in numbers (Flick canvas counts)

- "Happy Souls Alive": 4:58 fable; 365 generations on canvas (drama guide) — 73 per
  finished minute, below the 9-film median of 84 and far below Yao's sketch-maximal 194.
- Models on canvas: Seedance 2.0 (video), Nano Banana Pro + Nano Banana 2 (images),
  Eleven v3 (voice) — drama guide film card.
- Production took "around four to five weeks from start to finish" (her essay), script
  completed before any final images.
- Story: a 1790s small town (Grimm-inflected) where three travelers return with ordinary
  objects claimed as proof of worth from a witch; the town brings strange objects to the
  Tailor to be sewn into garments that prove their worth; the more convincing the garment,
  the more visible the person — while the Tailor, who makes everyone visible, fades into
  the background. Foundation: the Turkish saying "The tailor cannot sew their own tear."

## How the style was found (styles guide, 8 steps — the worked shot)

1. **Start from references, not a prompt.** She wanted "a handmade, slightly dark story
   book feeling"; 3D styles "looked too smooth and commercial," so she explored 2D. She
   gave Claude her references + the story and asked it to describe the brush work, shapes,
   shading and texture, then turn that into ONE reusable style prompt.
2. **Test the style with motion in mind.** Midjourney is her pick for testing stylized
   looks. She DROPPED versions whose dense wall textures might drift once animated
   (a busy cracked wall is the published dropped test) and kept "visible dry brush
   strokes, simplified shapes, and minimal facial detail" — faces kept low on detail so
   they hold steady in motion.
3. **Keep a mood board AND the text.** Approved images went into a Midjourney mood board,
   used for every new character and place; the text description was saved too and reused
   at the beginning of video prompts — a longer style block opens 18 of them. Her
   Midjourney style prompt itself is one short line; the mood board does the rest.
   The locked style line (Seedance 2.0): "Hand-painted 2D animated film. Painterly gouache
   texture with visible dry-brush strokes, flattened painterly perspective, warm
   folk-illustration character design. … Muted, earthy color palettes locked per
   location. …" — with "no jitter, no exaggerated performance" ruled out. The cartoon
   guide records the same habit as an all-caps opener: prompts open with
   "HAND-PAINTED 2D CINEMATIC ANIMATION".
4. **Make character sheets in the style.** From the tailor design she asked ChatGPT for
   front, side and back views — "Create front, side and back views of this character.
   Keep the face, hairstyle and costume identical." The tailor's sheet then became the
   style reference for the next character (sheets cascade: each approved sheet anchors
   the next design).
5. **Give hard details their own reference.** A customer's garment has an arrow through
   it, which the video model couldn't place from text. She made a separate prop image of
   the garment with the arrow in place (saved on canvas as "arrow-jacket"), fixed it as
   a still, then told the model the clothing comes from the prop image and the face from
   the character sheet.
6. **Block the shot in 3D.** In 3D Stage she placed simple cubes and a figure to match a
   layout she liked, used that view as the composition reference, and recorded an orbit
   move around the character, setting its duration, direction and distance.
7. **Generate, telling each reference its job.** In Seedance she added the character
   reference, the first frame and the 3D camera move. The painted image controls design,
   costume, lighting and style; the 3D video controls only the camera path — "one smooth
   clockwise orbit, keeping a steady speed and the same distance from the characters for
   the full 10 seconds."
8. **Hide the cuts.** Pillars in the set pass in front of the camera, so she cuts between
   generated clips at those moments and the orbit reads as one continuous move.

## The 3D animatic discipline (3D-blocking guide §4.2 + §4.4)

- **Animatic before render.** A 3D animatic = the blocking takes cut together at their
  real length before the final pictures exist, so camera moves and timing are checked
  together. Of the orbit in this film's shot she says: "Getting it right could take
  countless rerolls" — the animatic is what makes the rerolls free.
- **Time each move on the timeline.** Every camera and character gets a track on the 3D
  Stage timeline; each move is a segment with its own duration or speed. Press Rehearse
  to play the scene from the camera's view and adjust until the move lands with the
  action. She set her orbit's duration, direction and distance this way and previewed it
  a few times before recording. (Alternative on the canvas card: draw the camera move
  while the scene plays — the move keeps the speed you drew it at, pauses included.)
- **Record every camera, cut the takes together.** Record captures all cameras, each
  during its own segment; the takes land on the canvas; Add to Timeline assembles the
  animatic — the scene's length and cuts, checked before any video is generated.
- **One job per camera per shot, one action per beat** (Flick docs' warning attached to
  her section): a combined move is hard to match with a generated clip.
- **"The 3D video is only for camera movement."** Her formulation of the one-job rule
  (§4.4's stated rule): images control the look — faces, costumes, set, light; the
  blocking clip controls only camera path, timing and where everyone stands.
- **The Extract-Frame route (her variant of the first frame).** She used Extract Frame on
  her 3D take, replaced the stand-ins with her characters to make a PAINTED first frame,
  then gave Seedance that frame + the character sheet + the 3D move. The frame guides
  the opening; the recording guides the motion. (Contrast Yao: he redraws 3D blocking as
  a sketch to strip the synthetic look; she paints INTO the extracted frame — the frame
  is finished art, not a composition sketch.)

## Transitions (transition guide — two of the eight corpus examples are hers)

- **Match cut on a gesture:** "2 shots, 1 hard match-cut on the head turn" — one gesture
  starts in a window and ends in a forest that was not there a moment ago. The guide's
  prompt rule generalises it: name the cut (shot count + where it falls), say what lines
  up, keep the change in the world, say where the move lands.
- **Match cut on a drawing:** "equations become a star map" — the ink on the page carries
  the eye from a notebook out to the night sky.
- Both are ONE prompt carrying two shots and the shape they share — the transition is
  generated inside the clip, not blended in the editor.

## Production notes from her own essay (Behind "Happy Souls Alive")

- **Reference library before images.** Script first; then a visual reference library in
  Flickpedia, organised by colour and mood, before any final images. A film poster was
  made early — not needed for the film, but it locked the visual tone (whimsical, dark,
  slightly unsettling).
- **Style locked early, stated as law:** "defining the style clearly from the beginning
  makes a huge difference. The stronger and more consistent the references are, the
  easier it becomes to guide different generation tools toward the same visual world."
- **Environments as production design, not backgrounds.** Spaces must fit the period AND
  say what the script never explains — colour, architecture, lighting, objects, and the
  amount of empty space around a character all carry scene meaning.
- **Directing stance: intention fixed, route flexible.** "The intention of the scene
  still needs to be clear… What can stay flexible is how I arrive there." Unexpected
  generations are auditioned, not auto-rejected: "AI became useful to me not because it
  made those decisions for me, but because it sometimes gave me unexpected possibilities
  to choose from." Her per-scene checklist: Does this scene move the story forward? What
  is its purpose? Am I revealing something new? What should the audience feel? Can the
  framing/composition/visual language say what dialogue cannot? And after: "After this
  moment, has something changed?"
- **Crowds — the hardest part, solved by subtraction.** Seedance kept replicating the
  Tailor (fed her reference) throughout crowds, or generating near-copies of her — fatal
  when the story needs her visually separate. She spent more time on strong reference
  frames, placement control, and simplifying shots before video. The fix that stuck:
  townspeople as SILHOUETTES rather than defined individuals — first a technical
  solution, then the film's visual language (the crowd as one collective gaze/pressure,
  not individuals). A model failure mode (reference bleed into crowds) was converted
  into a designed look.
- **Colour kept coherent in-tool:** quick colour adjustments inside Flick's editor while
  working made cross-shot consistency easier to hold.

## The second film (Tomris and the Ferret — tutorial record)

Her Flick YouTube tutorial walks a comedy chase on an Orient Express-style night train,
"combining the traditional animation pipeline with AI": finding the idea and intent;
building the world and locking the style with REAL-LIFE references; designing characters
that read clearly from far away; storyboarding and blocking shots in 3D Stage; matching
the right references to generate each shot in Seedance. Stated practical tips: character
sheets + continuity; "a quick sketch storyboard saves time and credits"; and how to stop
the AI from filling gaps with generic guesses. (Chapters: Idea 1:50 / Build the World
3:16 / Characters 4:37 / Storyboard and Blocking 6:11.) The poster/art-deco guides add
that Tomris's props — a gold pocket watch, a wanted poster, the characters — were each
designed as references before the shots.

## Took (mechanics only)

1. **REHEARSE THE CAMERA, DON'T REROLL IT** — a camera move with a duration, direction
   and distance is TIMED in an animatic before any render: each move is a timeline
   segment, previewed from the camera's view and adjusted until it lands with the
   action. The orbit that "could take countless rerolls" costs zero credits to fix in
   rehearsal. For WuBu: the 10s beat's camera path is a rehearsed, measured object
   (duration/direction/distance/speed in the brief), not a hope in the prompt.
2. **THE 3D VIDEO IS ONLY FOR CAMERA MOVEMENT** — the one-job rule stated as a single
   sentence and enforced by construction: the painted frame carries design, costume,
   lighting and style; the blocking clip carries ONLY camera path, timing and
   positions. Third independent statement of one-job-per-reference (after Doerr and
   Yao), now with the motion reference's job narrowed to camera alone.
3. **EXTRACT-FRAME, THEN PAINT THE FIRST FRAME** — pull a frame from the rehearsed 3D
   take, replace the stand-ins with the real characters IN that frame, and hand the
   video model [painted first frame + character sheet + 3D move]. The first frame is
   finished art whose composition is guaranteed by the blocking — the start-frame
   method that inherits the animatic's geometry exactly.
4. **TEST THE STYLE WITH MOTION IN MIND** — style tests are culled by ANIMATABILITY,
   not beauty: dense textures (the busy cracked wall) are dropped because they will
   drift once animated; simplified shapes, visible dry-brush strokes and minimal facial
   detail survive. A style gate that asks "will this hold in motion?" before the look
   is locked — the still that wins the beauty contest can be the take that fails.
5. **THE MOOD BOARD DOES THE REST** — the style is carried by TWO objects together: a
   one-line text prompt + a Midjourney mood board consulted for every new character
   and place, with the longer style block pasted at the head of video prompts (18 of
   them). Text alone under-specifies; board alone can't be pasted into a video prompt;
   the pair is the lock. Palettes are locked PER LOCATION inside the style line.
6. **HIDE THE CUT IN AN OCCLUSION ON THE MOVE** — design the set so something (pillars)
   passes in front of the camera during a continuous move, and cut between clips at
   the occlusion: the orbit reads as one take across separately generated spans. The
   seam is a planned set element + a planned camera phase, not an edit trick.
7. **THE MATCH CUT IS ONE PROMPT, TWO SHOTS, ONE SHARED SHAPE** — "2 shots, 1 hard
   match-cut on the head turn"; "equations become a star map." Shot count + cut point +
   the shared shape/gesture named in the prompt; the model generates the join.
8. **WHEN THE MODEL BLEEDS THE LEAD INTO THE CROWD, DEMOTE THE CROWD** — reference
   bleed is answered by redesigning the crowd as silhouettes: the failure mode becomes
   the visual language (crowd = one pressure, not individuals). A subtraction fix that
   strengthens the story beat it serves — priced against spending the budget fighting
   the bleed take by take.
9. **SHEETS CASCADE** — the approved lead's sheet becomes the style reference for the
   next character's sheet; hard props get their own still (arrow-jacket) with placement
   settled in the still, so the video prompt only cites sources ("clothing from the
   prop image, face from the sheet").

## Adjudicated OUT / not adopted

- Flick / 3D Stage / Seedance 2.0 as tools (the animatic discipline transfers: WuBu's
  home form is a timed storyboard/animatic pass + a brief that carries the rehearsed
  camera numbers; Muse's video tool takes no motion-reference clip, so the rehearsal
  output enters as prompt numbers + the painted first frame, not as a clip).
- Eleven v3 generated voice on her canvas (standing law: the user's Suno track is sole
  master audio; WuBu mutes clip audio).
- Claude-as-style-describer as a dependency (the move transfers — derive the style line
  from reference images by describing brush/shapes/shading/texture — the describer is
  whoever is directing).
- The 73-generations-per-minute figure as a target (it is this film's ratio for a
  hand-painted fable, not a house number).

## Honest scope

Films not watched (Happy Souls Alive, Tomris and the Ferret); no full video prompt of
hers was published verbatim — the style block is quoted with Flick's own ellipses, the
orbit prompt line and the two match-cut lines are quoted whole, and the rest is known
through Flick's canvas counts and step summaries (archived/discarded takes included in
the 365). Her essay is a director's statement, read as intent + process description;
every measured claim above is Flick's canvas data. social.search found no Pekcan posts;
her @cmyaiworld handle is known only from the Flick tutorial credit and was not read.

## Banked form idea (today's theme: camera rehearsal — the timed orbit + the occlusion-hidden cut)

**THE DOME** — blind draw "dome" (secrets.choice from a BAN_LIST-filtered pool; 0
whole-word occurrences in BAN_LIST.md, not previously banked). One dome — glass,
painted, ribbed — encloses every 10s beat's world. Under it the camera runs ONE
rehearsed orbit per beat at the animatic's fixed duration, direction and distance; the
world changes beat to beat, the dome and the orbit do not. The cut hides at the moment
a dome rib/pillar crosses the lens mid-orbit, so the next world is already turning
under the same dome and the orbit reads as one continuous move across worlds. The
dome is the set element that makes Simay's two moves one device: the rehearsal fixes
the orbit, the ribs schedule the cuts. Test as an animatic + still-chain pair (two
worlds, one orbit, one rib-crossing seam) before volley use.

## Hop banked (hop 3 — CHAIN CAP REACHED, next run must FORCE-JUMP)

**Walter Mauro — "Duro" (Flick Residency, Summer 2026)** — https://flick.art/blog/animation-styles-for-ai
Hop 3 from Simay Ezer Pekcan (category cross: hand-painted gouache fable + 3D-animatic
camera discipline → cel-shaded characters over painted backgrounds + the continuous
camera-move join). Evidenced in today's sources: Duro is style 2 of the animation-styles
guide (cel-shaded characters over painted gouache/watercolor backgrounds, animated on
twos at 12 fps with visible line boil; Seedance 2.5) and supplies the transition guide's
camera-move example — "Shot 1 transitions into Shot 2 as one continuous camera move, not
a hard cut," joining a kitchen to a face at the window in one generation, with its
transformation rule "must feel like hand-drawn magical animation, not a digital morph."
Use: the opposite seam philosophy to Pekcan's occlusion-hidden cut — NO cut at all, the
camera itself carries the join — plus the on-twos/line-boil motion texture as a look
decision. Not in SOURCES.md or LILYPAD_ROTATION.md as a studied/banked node before today
(the only "Walter" in the rotation is Walter Woodman of shy kids, a different person);
not a BAN_LIST endpoint. Chain: Jaime Yao (forced jump, hop 1) → Simay Ezer Pekcan
(hop 2) → Walter Mauro (hop 3) — **CHAIN CAP REACHED; the run after Mauro must
FORCE-JUMP to a new branch.**
