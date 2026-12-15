# Lyric-first shot planning, refire policy, and one frame grid

Three rules that decide whether a cut is a music video or a slideshow. Each came from a
rejection, and each fixes a different stage.

## 1. Stage the lyric, not the motif

A cohesive camera plan over ONE action is necessary and not sufficient. If the action is
chosen from the title word or from a favourite motif, twenty well-framed shots still say
nothing the song says.

Procedure, in order:

1. Transcribe the delivered track to a word grid; write the lawful lyric lines in song
   order. Sheet is **text** authority, ASR is **time** authority.
2. For EVERY line write one literal staging that shows THAT line:
   - "Given the boot" → a boot kicks a stack of scripts off a table; he watches them fall.
   - "I was a joke, I was alone" → bare stage, one folding chair, a stand mic, empty
     seats, one spotlight, he laughs once with no joy.
   - "I lived two shows" → two old TVs facing each other on a sidewalk, both static, he
     stands between them.
   - "Couldn't find my own place" → hallway of identical doors; he opens one, it is empty,
     he closes it.
   - "Called a problem man" → a neighbour bangs the wall; he puts a finger to his own lips.
   - "Put these rumors in the past" → newspapers into a fire, gold sparks rising.
   Draw the staging from an object or action named in the line. Never an abstract mood,
   never the previous shot with a new lens.
3. One motif may recur only as the through-line, and the LINE decides when it enters:
   gold appears once the chorus says golden. Gold before the word is decoration.
4. Check every delivered take against its own line ("does this frame show that line?") as
   well as against the character. A shot list that passes the cohesion gate but fails the
   line gate is rewritten from the lyric, not re-cut.

Order of work: lyric lines → staging per line → camera per staging → prompts → takes →
line check → cut. Planning the camera before the staging is how a video ends up with
beautiful shots of the wrong thing.

## 2. Refire policy (from the official SLOPCANNON CLI)

- **Check before the cut.** Every delivered take is checked against its scene's own text
  — main event seen whole, no character turning into another, right place and props — as
  well as against the cast references.
- **A flag stops the assembly.** Do not cut around a flagged take and do not quietly
  approve it; show the defect with the frame it appears on.
- **A refire is one scene**, ledgered `_r1`, then `_r2`, with the original kept. Never
  overwrite or delete the take you are replacing.
- **The cut names the chosen take per scene**, so an accepted take and a reroll can sit in
  the same film.
- **Never mass-refire a volley** because one scene missed, and never blind-refire: after
  two failed attempts the staging is rewritten from scratch rather than fired a third time
  with the same vehicle.
- **Only a delivered take is rerolled.** A submission that failed is retried; one that is
  still running is polled.

## 3. One absolute frame grid

Scene boundaries map onto a single output-frame timeline:

```
frame_i   = round(t_i * fps)          # one index per boundary, global
frames_i  = frame_i+1 - frame_i       # the scene's own count is a difference
```

Never compute a scene's frame count as `round((end - start) * fps)` per scene — the
rounding errors accumulate and the master ends frames short or long of the track. Verify
before encoding: `sum(frames) == round(duration_s * fps)`. Arbitrary millisecond
boundaries then carry only the unavoidable half-frame quantization, once.
