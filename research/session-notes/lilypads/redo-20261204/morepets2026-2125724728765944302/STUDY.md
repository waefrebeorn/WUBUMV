# Study — @Morepets2026, "Keep a safe distance 😂😂😂" (the cat chopping wood)

REDO study, 2026-12-04. Post: https://x.com/Morepets2026/status/2125724728765944302
Posted 2026-11-25 22:54 UTC. This study stands on its own; it re-does an older
registry link to the current standard.

## The numbers

- Views 41,843 / likes 237 / bookmarks 40 / retweets 33 / replies 1 [PUBLISHED, FxTwitter]
- Account: @Morepets2026, 1,619 followers [PUBLISHED]
- Video: 18.13 s, 720×1278, 30 fps, H.264 + AAC [MEASURED, ffprobe]
- File: video.mp4 in this folder, md5 `52dcbc1690a38a5abfc00b4712e870b9`, 2,550,525 bytes [MEASURED]
- Audio track: loud and full (mean −18.1 dB, max −0.2 dB) — music and sound
  effects, no intelligible speech [MEASURED, ffmpeg volumedetect]

## What the video is

A wordless slapstick sketch acted by two upright white cats in a dirt
courtyard between brick walls. The bigger cat wears a black curly wig with
white sunglasses pushed up on its forehead and does the wood-chopping with a
small red axe. The smaller cat wears a black tracksuit with white stripes and
a black cap, and its job is to crouch at the end of the plank and hold the
wood still — with its paws and its head inside the swing of the axe. The post
text is the whole script: "Keep a safe distance 😂😂😂". The helper does not,
and the film is the price of that, paid in about eighteen seconds.

## How the premise is stated and priced

The premise is stated before the first frame, in the post text, and it is
stated as an instruction the character is about to disobey. A viewer who has
read three words of text already knows the only thing that can go wrong, so
every swing of the axe is a small countdown. Inside the video nothing is
explained: no title card, no captions, no dialogue. The price is also set in
the first two seconds by staging alone — the helper walks in, crouches down,
and puts both paws on the far end of the plank, head low, directly in line
with where the axe lands. From that moment the question is not what happens,
only how many swings it takes.

## Beat by beat (timings from 1 fps frame sampling, ±1 s)

- 0–2 s — One shot sets everything: chopper standing over a plank on the
  dirt, axe in paw; the helper enters from a doorway behind and takes his
  position.
- 2–5 s — The helper crouches and holds the plank down with both paws. The
  chopper raises the axe overhead with both paws and chops. Split pieces
  start to pile up on the ground beside the plank.
- 5–12 s — The loop: chop, chop, chop. The helper stays crouched in the
  strike zone holding the wood, flinching but not moving. The pile of split
  pieces grows with every swing. Each overhead swing passes close to the
  helper's paws and head.
- ~12–13 s — The helper finally stands up and backs away toward the wall.
- ~13–15 s — The chopper turns to face him, axe held out toward him. The
  helper cowers against the wall and slides down it.
- 15–18 s — The helper sits slumped on the ground against the wall. The
  chopper stands over him, gestures with a free paw like a scolding, then
  turns and walks off. The film ends on the loser, not the winner.

Flag on the mechanism: the frames do not show the axe, a flying piece of
wood, or anything else actually hitting the helper. He stands, retreats,
cowers, and ends up on the ground while the chopper points the axe at him.
Whether he was clipped by a swing, knocked back by the plank, or simply
collapsed from fright cannot be settled from the video as sampled — the
knockdown itself happens between readable frames. [INFERRED]

## What carries the count

The pile of split wood. It is the only number in the film: every successful
chop adds a piece to the pile, so the pile is both the work getting done and
the count of swings the helper has survived. Progress and danger are the
same object. The second meter is distance — the gap between the axe head and
the helper's paws, which the staging keeps at a few centimetres for ten
straight seconds.

## Speech

Effectively none. One Checkpoint-B ASR pass (distil-large-v3) over the full
track returned exactly one segment: "Hello!" at 7.76–9.16 s, word
probability 0.661. Nominal rate: 1 word in 18.13 s ≈ 3 wpm; real dialogue
rate: 0 wpm. See the cross-check below — that one word does not hold up.

## Caption cross-check and flags

- There are no burned-in captions anywhere in the video (checked across 18
  frames at 1 fps and the ~3 s grid). Nothing on screen supports the ASR's
  single "Hello!": at ~8 s the chopper is mid-chop with its mouth shut and
  the helper is crouched facing away. The word is most likely the recogniser
  mis-hearing a vocal sample in the music track or a sound effect. It is
  recorded here as an ASR artefact, not as a line of dialogue. [INFERRED]
- No other text appears in the video at all. The only words attached to the
  post are the post text itself.

## Things worth copying

1. Price the joke in the post text as an instruction the character disobeys.
   Three words of text turn a plain work scene into a countdown, because the
   audience spends the whole video waiting for the stated rule to be broken.
2. Let one growing pile be both the progress and the danger count. The split
   wood proves the work is real and counts the near-misses at the same time;
   no numbers or graphics are needed.
3. Make the victim a volunteer. The helper chooses his position, is free to
   leave, and stays through ten seconds of swings. The comedy is how long he
   stays, not the accident itself.
4. End on the loser being told off, not on the impact. The film never shows
   a clean hit; it ends with the helper slumped against a wall getting a
   scolding while the winner walks away. The aftermath is funnier and safer
   than the blow.
5. Keep one fixed camera and one location. The whole sketch plays in a
   single wide shot in one courtyard; the staging inside the frame does all
   the work.

## Claim classes and scope

- [PUBLISHED] Post text, date, view/like/bookmark counts, follower count —
  from the FxTwitter API record for this status.
- [MEASURED] Duration, dimensions, frame rate, file size and md5, audio
  levels, ASR output (asr_B.json in this folder), frame-by-frame content of
  grid.jpg and the dense frames.
- [INFERRED] The exact knockdown mechanism; that the ASR "Hello!" is a
  mis-hearing; the reading of the final gesture as a scolding.
- Scope limits: beats were read from frame sampling at 1 fps, so anything
  faster than a second (including the exact moment the helper goes down) is
  approximate. Who originally made this video cannot be verified from the
  post — the account's name and the factory look of the clip suggest a
  repost account rather than the maker, but that is not proven. [INFERRED]
  Audio was assessed by levels and one ASR pass only; I did not listen to
  the track directly, so the music's identity is unknown.
