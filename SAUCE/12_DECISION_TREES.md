# 12 Decision trees for local agents

Find your situation. Follow the steps in order.

## Singing-fix card (check in this order, fix one thing)
| Symptom | First check | Fix |
|---|---|---|
| Mouth still over lyric | Line quoted twice? Timed vocal window? Articulation clause verbatim? Business on the window? Mouth-stilling word? | Restore the missing piece (02 §2); move business off-window; refire |
| Guest mouths along | Closed-mouth sentence present twice, closed-set form (02 §4)? Guest bind row exists? | Add both sentences + bind row; guest half-step back, softer focus |
| Wrong words sung | Take ASR vs canonical SONG_WORDS (root, else work/analysis/) | Wrong line = reject/refire; label spelling fixes disclosed, timings untouched |
| Sync refuses (BAD-*) | Speeds outside 25–300% syllable / 25–200% gap, alignment <80%, discarded sub-span | Pick a take nearer span duration; verify sub-span discard; never ship .REFUSED.mp4 |
| Dead time in take | Gap/breath span | Time-morph only (25 §4b) — never cut, fade, ghost, freeze |
| Scene 1 singing not gated | Kind marked SINGING/lips/SINGER? | Gate includes scene 1 by kind (24); intro/cover excluded by kind |
## New song arrives
1. Measure the audio first: duration, BPM, loud and quiet sections.
   A BPM stated in a prompt or filename may be wrong. Trust the audio.
2. Do the lyrics say what happens? Then show exactly that, at the
   second the line plays. Example: the line says he glues the wig on,
   so the shot shows him gluing the wig on. Do not invent a different
   plot or dress the action up in fancy words.
3. Are there reference sheets for the star? Attach them; the images
   carry the likeness. No sheets, and likeness matters: stop and ask
   the operator. Never generate a substitute for a reference the
   operator pointed you at — pull the real sheet.
4. Keep singing takes and action takes separate, and build each in
   the exact order in 02 (§2 singing, §3 action): likeness opener
   verbatim, binds one job per image (face first, composition
   last), framing, set and light, then the take itself. Singing
   take: exact line quoted twice (a name-hook line: the name once
   in total), articulation clause verbatim — "Clear open mouth
   shapes on every syllable, visible jaw drop, lips forming
   distinct shapes, no still mouth" — lips close at the end,
   action only before the first word or after the last. Action
   take: stick-figure plate plus reference images, plate bound as
   "staging only, no stick figure in the take", mouth closed,
   ends facing camera. Both: mouth state written for every person
   in every second, real-camera facts stated (light source, focal
   length, camera position, human detail, movement in body order,
   camera move with a reason, one grade), ban list last. Cutting
   between singing and action fixes weak parts of each. Check the
   finished prompt against 03 pre-flight and the pairs in 11
   before firing.
5. Scene count = duration divided by 8 seconds. Something happens
   every 3 seconds. Pack the first 3 seconds. Give it a beginning,
   middle, and end. End on the opening shot again if the hook repeats.
6. Generate in batches of 6 scenes or fewer, hook scene first. If a
   prompt is refused, follow the refusal tree below. Never just
   generate the same prompt again and hope — find which input
   failed and change that.
7. Assemble the whole video, deliver it playable, and say plainly
   which scenes were blocked and what covered them.
## Prompt is refused
1. Do not re-fire the same text. Do not retry what the tool told
   you not to retry.
2. Rewrite in this order, keeping the likeness opener, binds,
   mouth states, and ban list unchanged: remove any name first
   (a proper-name hook quoted twice is a measured trigger — the
   name goes in once in total, or not at all), then intensifiers
   (erupts, burst open, full stride, screaming, louder and
   louder), then crowd / maximal staging (restage solo or max 2
   guests), then injury wording (impact words, consequence in the
   cut, not the frames). Plain verbs stage the same beat: walks,
   stops, catches, presses, puts back. Worked pair: 11, pair 10.
3. Still refused: split the prompt in half once — staging without
   the action, action without the guests, guests one at a time —
   to find the trigger. Write down which half refused.
4. Still refused: cover the slot wordless (reaction, wide cutaway,
   varied cut of a take that landed), flag the cover, ship the
   whole video. Log prompt, trigger, and what landed instead.
## Take comes back wrong
- Face changes mid-action but is right at the end: this is normal.
  Cut on the end frame, shorten the action, or cut away to a singing
  shot in the middle.
- Mouth stays still while the lyric plays: check the prompt in
  order — line quoted twice (name-hook exception aside)? Timed
  window present, whole/half seconds? Articulation clause verbatim,
  not reworded? Action or a loud event stacked on the window? A
  mouth-stilling word in the text (whisper, mumble, hushed,
  softly)? Face large, mouth unobstructed, 50–85mm? Fix the one
  that failed, rewrite in the standard form (02 §2, 11 pair 2),
  generate again. Do not change five things at once; you will not
  learn which one mattered.
- A guest mouth moves during the star's line (or the star mouths
  along during a guest's): the closed-mouth sentence was missing,
  stated once, or written in an unrecognized form. Use only
  the closed set (02 §4): "mouth remains closed" / "mouth remains
  closed and still" / "mouths stay closed" / "remains silent" /
  "stays vocally silent", state it after the
  window and again near the end, put the non-singer half a step
  behind in softer focus. One singer per prompt; call-and-response
  is two takes (11, pair 8).
- Everyone chants at different times in a group shot: that slot
  was never a singing slot. Restage as unison action on the beat,
  mouths closed, chant carried by the audio (11, pair 7). Wide
  shots are cutaways, never singing takes (11, pair 9).
- Face looks like a generic stranger: the prompt described the
  person in words, a name was in the text, or the references were
  attached without stated jobs. Remove the description and the
  name. Open with the likeness sentence verbatim and attach each
  reference with one stated job ("[Image1] only for his face"),
  face first, composition last, ignore-parts named (02 §1).
- Boring: ask four questions. Can you name what happens in each
  scene? Can you see what the character wants and what it costs him?
  Is the score or counter on screen? Can you retell it in one
  sentence? Any "no" means rewrite before generating more.
## Operator gives a name/link
- Repo name: check GitHub before guessing what it is. Link: open it,
  study how the thing was made, not its view counts, and add what you
  learned to the synthesis. Site with real reference sheets: pull the
  real sheets and keep the maker's credit with them.
## Money, rights, or identity question
- Stop and ask the operator. Those are his calls. Everything else:
  decide, build, verify, report. Do not ask permission for routine work.
## Blocked by a tool
- Say what blocked you, cover the slot with another shot, deliver the
  whole thing, and flag the cover. Do not retry what the tool told
  you not to retry. Do not claim a result you did not get.
