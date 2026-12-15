# Stage the line, not the vibe

A music video is a sequence of lyric beats, not a mood reel. The failure this rule
prevents: an entire cut where every shot is the same idea (the title word — gold,
rain, a city at dusk) and no shot stages what the words are actually saying. It reads
as unrelated clips even when every take is beautiful, correctly framed and on the beat.

## The rule

**Every sung line gets its own staging: one readable action that depicts that line.**
If the line names an event, show the event. If it names a state, show the state. The
title word or the hook is not a licence to repeat one motif for three minutes.

- One line → one scene → one action. Not "a man walks while X spreads" for 26 scenes.
- No gold, weather, colour or spectacle unless the line asks for it. Save the motif for
the lines that earn it, and escalate it there.
- A take is judged against ITS line, never against "does it look good".

## Procedure

1. **Get the real lyric timeline first.** Measure the delivered track (never a trailer
   cut), transcribe with word timestamps, and produce lines with `t0/t1`. No plan before
   this exists: the line's own span decides the scene length.
2. **Write the shot table** — one row per line: `# | window | line | what the shot shows`.
   Keep the concept to one sentence with a single action and, where useful, a prop:
   - *I was a joke, I was alone* → bare stage, one spotlight, folding chair, empty seats;
     he laughs once with no joy.
   - *Given the boot* → a boot kicks a stack of pages off a table; he watches them fall.
   - *I lived two shows, tried to play both sides* → two TVs facing each other, both
     static; he stands between them, looking from one to the other.
   - *Couldn't find my own place* → a hallway of identical doors; he opens one, it is
     empty, he closes it.
   - *Now that's how I'm getting paid* → counting a thin stack of bills at a kitchen table.
   - *We're goin' up, up, up* → he climbs a fire escape, low angle.
3. **Compose each prompt from the row**, adding only the production constants: style
   sentence first, staging brackets after the name, camera with a slow drift, and the
   no-text clause. The action comes from the row; nothing else is invented per shot.
4. **Fire serially and check each take against its own line** before the next batch:
   three frames at 25/55/85 % are enough to answer "is this the line?". A take that
   stages nothing is a refire with the miss named in the prompt — never a reroll of the
   same words.

## Failure signatures to check for

| signature | what it means | fix |
|---|---|---|
| every scene is the same subject doing the same thing | the motif was staged instead of the line | rewrite the shot table, one action per line |
| the action is visible but wrong | the concept was too abstract ("shining", "our moment") | pick a physical action that a camera can see happen |
| baked text on a prop (a magazine cover, a sign) | the model filled a described object with lettering | describe the object as blank ("blank typed pages") and re-state the no-text clause |
| a character does something unrelated to the lyric | the prompt drifted from the row | paste the row verbatim into the prompt and cut the rest |

## Where this sits with the other rules

- Line spans decide scene length, but the provider floor is 5 s: at 5 s minimum a 113 s
  track yields ~22 scenes, and a short line that cannot fill one becomes an internal shot
  inside a neighbouring scene rather than its own generation.
- Hook lines are the only ones that need a visible mouth; everything else is an off-mouth
  visual, so the mouth stays closed and the take cannot fail on sync.
- The shot table is the artefact the QC gate reads: each row's line is burned into the
  contact sheet, so a take is always judged against the words it was written for.
