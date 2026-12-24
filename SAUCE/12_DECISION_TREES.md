# 12 Decision trees for local agents

Find your situation. Follow the steps in order.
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
4. Keep singing takes and action takes separate. Singing take: exact
   line quoted twice, mouth movement spelled out, lips close at the
   end. Action take: stick-figure plate plus reference images, mouth
   closed, ends facing camera. Cutting between the two fixes weak
   parts of each.
5. Scene count = duration divided by 8 seconds. Something happens
   every 3 seconds. Pack the first 3 seconds. Give it a beginning,
   middle, and end. End on the opening shot again if the hook repeats.
6. Generate in batches of 6 scenes or fewer, hook scene first. If a
   prompt is refused, split it in half and test each half to find the
   word or staging that triggered the refusal; write down what you
   found. If it still refuses, cover the slot with a shot that has no
   singing. Never just generate the same prompt again and hope —
   find which input failed and change that.
7. Assemble the whole video, deliver it playable, and say plainly
   which scenes were blocked and what covered them.
## Take comes back wrong
- Face changes mid-action but is right at the end: this is normal.
  Cut on the end frame, shorten the action, or cut away to a singing
  shot in the middle.
- Mouth stays still while the lyric plays: the line was not quoted,
  or too much other action was stacked on top of the singing. Rewrite
  it in the standard form (see 11) and generate again.
- Face looks like a generic stranger: the prompt described the
  person in words, or the references were attached without stated
  jobs. Remove the description. Attach each reference with one stated
  job ("[Image1] only for his face").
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
