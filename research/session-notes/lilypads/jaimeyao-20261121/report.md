# Lilypad study — Jaime Yao, "A Proper Introduction" (Flick, Summer 2026)

Studied 2026-11-21 (daily rotation, FORCE-JUMP new branch hop 1 — chain cap reached at Alan Xiao).
Sources read in full: Flick film-generator page (https://flick.art/tools/ai-film-generator),
Flick 3D-blocking guide (https://flick.art/blog/how-to-make-ai-movies), Flick transition guide
(https://flick.art/blog/ai-transition-video), Flick drama guide
(https://flick.art/blog/guides/how-to-make-an-ai-drama-short-film), and the Our Culture profile
of Jaime Jiaming Yao (2026-10-08). social.search returned no posts for Yao — no social leg exists
to claim; the study rests on Flick's published canvas counts and the profile.

## Who

Jaime Jiaming Yao — Los Angeles designer + AI filmmaker; Creative Technologist at StandardVision
(large-format public installations: Long Beach Airport, LA Public Library) and Creative Partner at
Flick.art. His stated focus is exactly where AI film breaks: character consistency, visual
continuity, narrative coherence. He does not prompt from ready-mades — each film is built on a
complete visual design framework (character concepts, three-view references, storyboards,
composition and colour standards) used to direct and evaluate what the image/video/audio models
produce, then carried through editing, sound placement and final assembly (Our Culture).
Other Flick films: The Herder (Cinequest Official Selection), Ulysses (Best Supporting Character,
2026 MIT Global AI Film Hack; made solo in ~8 days, 432 generation jobs, most of the time spent
choosing between takes), In 'twixt Vows, Embedding Valley, In Our Time, The Little Fox's Dream.

## The film in numbers (Flick canvas counts, Oct 19 2026 breakdowns)

- "A Proper Introduction": 5:45 short; 897 images + 217 video clips generated (32 min of video);
  top models Nano Banana Pro (images) + Kling O3 Pro (156 of 217 clips).
- 194 generations per finished minute — the highest of the 9 broken-down Flick films (median 84;
  the still-minimal To My Grandma runs 21). Flick's own gloss: "every shot was sketched first and
  then edited many times."
- 253 of the 897 generated images take a SKETCH of the shot as their composition reference.
- Shots were blocked in Blender first, then each blocking redrawn as a sketch — about 70 sketches
  in all. Reason, in the guide's words: Blender screenshots "came out looking synthetic," so the
  film went through sketches first. (Same habit in Ulysses: 158 of 349 image prompts started from
  a sketch.)
- The knight's character sheet was used in 167 generations — more than any other image in the
  film. A cardboard box got its own reference sheet, "with every side and notes on size and
  material" — props get sheets too.
- Prompt habits (kept prompts): 191 of 206 open with the camera (handheld or locked), then
  describe the action one line at a time; 163 of 206 ask for no background music (173 of all 217
  prompts include "No background music" — the score is added in the edit).

## The one verbatim prompt published

> Handheld camera style. / The little knight walks toward the castle. / The camera stays in
> place and does not follow. / He gradually moves farther away from the camera. / no background
> music.

Five short lines: camera first, one action, the camera's refusal named, the subject's one move,
the music negative last. The brevity is the point — the composition was already decided by the
sketch the image was generated from, so the prompt only has to say what moves.

## The wider method (from the 3D-blocking guide, built on Yao's tutorial)

- Beats before anything: The Herder was written as 11 timed beats in one canvas note, most beats
  naming the shots they need — the note doubles as the shot list.
- One look, reused word for word: The Herder's miniature/tilt-shift look is described in 196 of
  254 video prompts; picked partly because small AI inconsistencies get lost in the blur.
- Cheat-sheet rule: "replace vague style words with visible instructions" — name the texture,
  light and palette you want to see instead of writing "cinematic."
- Prompt first, block only on failure: Yao always tries prompting first; he took one In 'twixt
  Vows shot to 3D Stage only because it needed the camera to turn exactly 90 degrees. Blocking is
  the escalation, not the default — every video miss costs ~344–550 credits, a still costs 9–32.
- Each reference gets ONE job: images control look (faces, costumes, set, light); the blocking
  clip controls only camera path, timing and where everyone stands.
- First/last-frame joining: 44 of The Herder's clips were given a first and a last frame and the
  model filled the motion between; The Little Fox's Dream pulled 20 frames from finished clips so
  the next shot starts where the last one ended.
- Staged transformation (transition guide): in A Proper Introduction a drawing loosens into dust
  first, then "gradually transforms into several highly realistic miniature trees" — the change
  has steps the eye can follow, never a single pop.

## Took (mechanics only)

1. **SKETCH-FIRST COMPOSITION** — decide framing/blocking in a drawn sketch before any plate or
   generation. A sketch carries composition while carrying NO identity, palette or texture to
   drift — it is the one reference type that cannot contaminate the look. Priced: ~70 sketches
   carried a 5:45 film; 253 image generations consumed them. (Today's theme.)
2. **BLOCK IN 3D, REDRAW IN 2D** — when a shot needs exact positions, block it in a 3D tool,
   then redraw the blocking as a sketch before generating: the redraw strips the synthetic 3D
   look while keeping the geometry. The sketch is a lossy filter applied on purpose.
3. **THE SHEET BUDGET FOLLOWS REUSE** — the most-reused image in the film is the lead's sheet
   (167 uses); even a cardboard box earns a sheet when it recurs. Sheet effort is priced by
   expected citation count, not by whether the thing is a person.
4. **CAMERA FIRST, ONE LINE PER ACTION** — 191/206 prompts open with the camera state, then one
   action per line. When composition is pre-decided, the prompt shrinks to camera + moves.
5. **PROMPT FIRST, BLOCK ON FAILURE** — blocking/3D is an escalation for the shots prompts keep
   missing (exact camera paths, exact positions), not a per-shot tax. Name the failure that
   triggers it in advance (e.g. "camera must turn exactly 90°").
6. **ONE JOB PER REFERENCE, STATED** — look references vs motion references are different
   objects with different authority; the prompt says which controls what (corroborates Owen
   Doerr's one-job-per-reference, now with a motion-reference class added).
7. **TRANSFORMATION IN STAGES** — a change written as loosening → particles → new form gives
   the eye steps to follow; a one-word morph pops. Stage count is a prompt decision.
8. **GENERATIONS-PER-MINUTE IS A DESIGN CHOICE** — 194/min (sketch-maximal, edit-heavy) vs
   21/min (narration over few stills) are both finished, festival-screened films. The ratio is
   chosen at plan stage by how much composition certainty the film needs, not discovered in
   production.

## Adjudicated OUT / not adopted

- Flick as a platform, its 3D Stage, and Kling O3 Pro as tools (the sketch/block discipline
  transfers; WuBu's storyboard + still-chain gate is the home form).
- Blender as a required step (the redraw-as-sketch filter transfers to any blocking source —
  a posed still, a stage diagram, a hand layout).
- Generated dialogue/voice routes in Yao's other films (standing law: the user's Suno track is
  sole master audio; WuBu mutes clip audio).
- The 194-generations-per-minute spend as a default (it is this film's chosen ratio for a
  miniature-knight fable, not a house target).

## Honest scope

Film not watched; exactly one A Proper Introduction video prompt was published verbatim — the
rest is known through Flick's canvas counts (kept vs total distinguished where Flick does) and
the guides' method summaries. No social accounts or posts for Yao were found by social.search;
none claimed. The Our Culture profile is a profile piece, read as positioning + framework
description, not as measured practice — every measured claim above is Flick's canvas data.

## Banked form idea (today's theme: sketch-first composition)

**THE VEIL** — blind draw "veil" (secrets.choice from a BAN_LIST-filtered pool; 0 whole-word
occurrences in BAN_LIST.md, not previously banked). One veil — gauze, curtain, hanging cloth —
hangs in the foreground of the SKETCH for every 10s beat, drawn first so every plate inherits
its position; the world changes behind it, and the cut hides in the moment the veil swings
across the lens or is drawn aside. The veil is the composition's fixed foreground layer: the
sketch decides it once, the takes only decide what it reveals. Test as a still-chain pair
(sketch → plate → plate) before volley use.

## Hop banked (hop 2 — category cross)

**Simay Ezer Pekcan — "Happy Souls Alive" (Flick Residency, Summer 2026)** — category cross:
sketch-first 2D composition → 3D-blocked camera/animatic discipline. Evidenced in today's
sources: 365 generations on canvas; a 3D animatic used to time an orbit shot before any render
("Getting it right could take countless rerolls" — orbit duration/direction/distance set in the
3D Stage timeline and previewed first); the match-cut on a head turn planned as "2 shots, 1 hard
match-cut"; "The 3D video is only for camera movement" is her formulation of the one-job rule.
Chain: Jaime Yao (forced jump, hop 1) → Simay Ezer Pekcan (hop 2); hop 3 next, then forced jump.
