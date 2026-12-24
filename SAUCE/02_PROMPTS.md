# 02 Prompts — expert construction (paste-ready)

A prompt is built in a fixed order, every time. The model has no memory
of the last prompt, the song, or the plan, so every prompt stands alone:
who is carried by the images, what happens, whose mouth moves in which
second, where the camera is, where the light comes from, and how it
ends. Do not improvise the order. Order is part of the instruction —
the model follows the order of the sentences as much as the words.

Three kinds of take, never mixed in one prompt:

- **Singing take** — one person sings one quoted line, face large.
- **Action take** — a deed happens, mouths closed, ends facing camera.
- **Plate** — a still direction drawing (set + stick figures, no face)
  that an action take then follows. See 15 §4–§5.

## 1. Likeness law: identity in the image, never in words

Put identity in the images, never in words. Do not describe the person.
Do not add a backstory paragraph. Do not name a generic type: "goatee
guy" gives you a stranger, and the take is dead. Do not put a real
name, a character name, or a song title in prompt text — a name in the
text is a refusal trigger and adds nothing the images do not carry.
In prompt text people are only "the man", "the woman", "the guest",
"the second guest". Names live in the storyboard, the credits, and
the file names — never in the prompt.

Open every prompt that carries a person with this, word for word:

> Use the likeness in image exactly: same man, same face, same costume
> as the reference images, likeness 101, do not redesign, do not
> beautify, do not change age.

(Change "same man" to "same woman" / "same person" to match the
sheets. Change nothing else.) The rest of the prompt covers action,
camera, set, and light only — nothing about who the person is.

### Binds: one job per reference, stated in the prompt

Attach: identity sheets + one composition + max 2 guests. Then give
every attached image exactly one named job, in attach order:

> [Image1] only for his face. [Image2] only for pose. [Image3] only
> for costume and light. [Image4] only for composition, ignore its
> text. Preserve identity throughout.

Rules that make binds work:

1. **One job each.** An image asked to carry face + pose + set carries
   none of them well. If you need a second job, attach a second image.
2. **Say what to ignore.** A composition panel with text, a plate with
   stick figures, a sheet with a grid: name the part to ignore
   ("ignore its text", "staging only, no stick figure in the take").
   Unstated parts leak into the result.
3. **Face bind first, composition last.** The first binds set who;
   the last bind sets where. Never let a composition image outrank a
   face sheet.
4. **Guests get their own binds**, one job each, after the star's:
   "[Image5] only for the guest's face. [Image6] only for the guest's
   costume." A guest with no bind becomes a second copy of the star.
5. **Sheets are references, plates are first frames.** A sheet guides
   identity across the shot. A plate used as the first frame fixes
   pose, set, light, and camera. Do not send a grid sheet where a
   first frame is expected — the grid layout shows up in the result.
6. Use the real sheets from the site the user pointed at; never
   generate substitutes. The credit travels with the character.
7. Keep the face under 40% of the frame in action takes; large in
   singing takes, where the mouth must be read. Takes 8s or less.

## 2. Exact construction order — singing take

Build in this order. Do not move a step.

1. **Likeness opener** (above, verbatim).
2. **Binds**, one job per image, face first, composition last.
3. **Framing**: shot size, focal length, camera height/distance/side,
   mouth unobstructed, facing camera. Medium close-up or tighter —
   wide shots are cutaways, never singing takes.
4. **Set and light**: place in one plain phrase, light source named
   with position and direction, shadow side stated. One grade phrase,
   the same words in every prompt of the piece (see §6).
5. **Performance window with the line quoted the first time**:
   "From 0.0 to 3.2 seconds he sings clearly and articulately, mouth
   opening and closing on the words '<exact line>'."
   Whole or half seconds only. The window is the measured word timing
   from the audio, not a guess from the lyric sheet.
6. **Articulation clause, verbatim, every singing prompt**:
   "Clear open mouth shapes on every syllable, visible jaw drop, lips
   forming distinct shapes, no still mouth."
7. **Mouth state for every other person**, immediately after the
   window (see §4): "The guest's mouth remains closed and still for
   the entire line." Repeat it near the end if a guest shares frame.
8. **Action outside the window only**: hands, props, entrances,
   camera moves go before the first word or after the last word,
   never on top of the singing. Every extra action steals from the
   mouth. A loud described event (a crash, a splash, a shout) on the
   vocal window makes the mouth follow that sound instead of the
   lyric. Steady or locked-off camera while he sings.
9. **End state**: "His lips close the moment the line ends." Then a
   held pose facing camera, so the cut has a clean frame to land on.
10. **The line quoted the second time**, near the end, with who owns
    it: "He sings the words '<exact line>' — nobody else sings."
11. **Ban list** (§7), last, unchanged.

Why twice: no line in the prompt means no singing; a line quoted once
early gets forgotten by the end of the prompt. Once early sets the
mouth, once near the end holds it. Quote the exact words, including
every repeat inside the line ("including the word ___ in the middle
and the second time saying ___" for a line that must be complete).

**The one exception — a name-hook line.** If the line itself carries
a proper name as its hook, the name appears in the prompt once in
total, not twice. A proper-name hook quoted in two lines of one
prompt is a measured refusal trigger. Quote the full line once
(step 5), and at step 10 restate ownership without re-quoting the
name: "He sings that line alone — nobody else sings." If the song
hits the name hook again, that hit is a separate take or a reaction
cutaway; the audio carries it, the prompt does not repeat it.

**Word budget**: words ≤ 2.5 × vocal-window seconds (the seconds actually sung, not take duration; an 8s clip with business margins typically holds 8–15 words because its window is ~3–6s). A line that does not fit splits across two takes. Never cram
it in, never ask for it faster. Frame 0 is already mid-performance:
mouth open on the first word, expression already on the face — write
emotion as what the face does (brows up, grin held, jaw set) plus
1–3 physical signs timed to the music. Mood words alone ("happy",
"intense") do nothing.

## 3. Exact construction order — action take

1. **Likeness opener** (verbatim, §1).
2. **Binds**, one job per image. The plate's job is stated plainly:
   "[Image4] only for staging and composition — follow the plate
   staging only, no stick figure in the take."
3. **Framing and camera**: shot size, focal length, height, distance,
   side, and where the camera ends. The camera moves for a stated
   reason or does not move.
4. **Set and light**: same set words and same grade phrase as every
   other prompt in the room, light source and shadow side named.
5. **One visible event**, plain verbs, in the order it happens:
   "The wig blows off. He catches it with his right hand. He presses
   the tube to his forehead. He puts the wig back on." One event per
   take; two events means two takes or a cut between them.
6. **Mouth state for every person** (§4): "His mouth remains closed
   throughout. The guest's mouth remains closed throughout."
   Instrumental seconds are written out, not skipped — random lip
   movement over an instrumental fails the same as a still mouth
   over a lyric.
7. **Reaction and button**: someone reacts to the gag, then a closing
   beat to camera (a grin, a head shake). 1.5–2.5 events per scene
   counting lyric action + reaction + button; the button is not a
   second plot event.
8. **End facing camera.** Measured: the face drifts mid-action and
   the likeness comes back on the final camera-facing frame. Plan
   that end frame; do not hope for it. Cut singing → action →
   singing to repair weak takes — each covers the other's weak part.
9. **Ban list** (§7), last, unchanged.

Guests react; the star acts. A crash-out (losing it, throwing
things) belongs to one guest, never the star, and only when it lands
the joke. The star staying calm is usually the joke.

## 4. Mouth states: every person, every second

Before firing, write the mouth timeline for the take. Every person
visible in any second has a stated mouth state for that second.
Silence is written out, never left blank — a blank second is where
the model invents singing.

| second | star | guest 1 | guest 2 |
|---|---|---|---|
| 0.0–0.5 | mouth open on first word | remains closed | remains closed |
| 0.5–3.2 | sings '<line>', jaw drops on syllables | remains closed, watches him | remains closed |
| 3.2–4.0 | lips close the moment the line ends, grin held | remains closed, shakes head | remains closed |

Then check the prompt says all of it, in words, in order. The table
is the plan; the prompt sentences are the delivery. If a row has no
sentence, add the sentence or cut the person from the frame.

**Closed-mouth forms are a closed set.** Write silent mouths only as:
"mouth remains closed", "mouth remains closed and still", "mouths
stay closed", "closed-mouth", "remains silent", "stays vocally silent". "With mouth
closed" is not a recognized form — do not use it. After every sung
line write the closure: "His lips close the moment the line ends."
Lines end with ordinary punctuation, no ellipses.

**One singer per prompt.** Never ask one prompt to hand the line to
another person mid-clip; call-and-response is two takes (see 11).
Keep a non-singer slightly behind or in softer focus, and restate
their closed mouth twice — once after the window, once near the end.
An off-screen voice is written as off-screen, with every on-screen
mouth closed during it: "From 1.0 to 2.5 seconds an off-screen voice
calls out; his mouth stays closed during it."

**Words that still the mouth — banned from singing prompts:**
whisper, mumble, hushed, softly, under breath, quiet, gentle singing.
Use instead: clearly, articulately, open, visible jaw movement.

## 5. Storyboard: follow the lyrics exactly

The lyrics are the script, and they set the timing. If a line plays,
show what it means in that same second. Invent no plot on top of it.
Find the joke the lyric is making and stage the harmless version of
it on screen (the song says his head blows off; show his wig blowing
off). Dirty double meanings stay in the words, not the picture: show
the noun, never the filth. Nobody loses dignity on screen.

Measure duration, BPM, and energy from the audio file. A stated BPM
is only a claim. Cut on lyric sections and bar lines; gag hits land
on downbeats. Pack the first 3 seconds (hook + gag + likeness). An
event every ~3s, 1.5–2.5 events per scene. Beginning, middle, end.
If you cannot retell it in one sentence, rewrite it. Count scenes,
cuts, and events before you generate. Full method: 15.

## 6. Real-camera 7 rules — applied, not listed

Every prompt, singing or action, carries all seven as facts in the
sentences, not as the words "cinematic" or "8K":

1. **Name the light source**: what it is, where it sits, which way
   shadows fall. "Afternoon window light from camera-left, right side
   of his face in soft shadow." Never just "cinematic lighting".
2. **Give a focal length**: 24 environment, 35 natural, 50 eye,
   85 portrait, 135 compressed. Singing takes live at 50–85mm;
   wide cutaways at 24–35mm.
3. **State the camera position**: height, distance, side.
   "Camera at chest height, 1.5m away, slightly to his right."
4. **Ask for real human detail**: visible pores, stray hairs,
   blinking, clothing creases that move with him. "No plastic skin."
5. **Describe physical movement in body order**: gaze moves before
   the head turns, fingers wrap before they lift, cloth and hair lag
   behind the body, feet plant before weight shifts.
6. **Every camera move needs a reason** stated in the prompt:
   "camera pushes in slowly as he sits, to land on the grin."
   Slight natural handheld is fine. No mechanical orbit. While he
   sings: steady or locked-off, unless the move is after the line.
7. **One grade across all shots**, written in the same words every
   time: "warm grade, low saturation, soft contrast, same grade as
   every other shot." Do not write "8K" or "ultra detailed" — that
   buys a plastic face at higher resolution.

Worked prompts with all seven in place: 11 (every AFTER), 10.

## 7. Ban lists

**Close every prompt with this, unchanged:**

> No text, no logos, no watermark, no extra limbs, no morphing, face
> unchanged from the reference images.

Add per take, as needed, from this set only: "no stick figure in the
take" (plate binds), "nobody else sings" (singing), "no crash out"
(star in an action take), "no other people in frame" (solo staging).

**Banned from prompt text entirely:**

- Real names, character names, song titles, brand names (name-hooks).
- A description of the person: face, hair, age, build, "handsome",
  any generic type. The images carry who; words carry what.
- Mouth-stilling words in singing prompts: whisper, mumble, hushed,
  softly, under breath (§4).
- Intensifiers and escalation words: erupts, burst open, explodes,
  full stride, screaming, insane, chaotic, epic, "TWICE… louder…
  BIGGER", stacked exclamation marks, ALL-CAPS hype. These are
  measured refusal triggers and they stage nothing. Plain verbs
  stage the same beat: catches, presses, puts back, sits, shakes
  his head, throws one tube, stands up.
- Maximal staging: cheering crowds with phones raised, a hero stride
  through a parting crowd. Restage solo or with max 2 guests and let
  the edit carry the size.
- Injury language where impact language does the job, and any
  consequence shown in the frames that can sit in the edit instead:
  cut before contact.
- "Cinematic", "8K", "ultra detailed", "masterpiece" — no camera
  facts, no light facts, plastic skin.

## 8. Refusal-safe writing and the refusal rewrite

Write refusal-safe from the start: plain verbs, one singer, max 2
guests, no names, no intensifiers, the harmless version of the gag,
consequence in the cut. Most refusals are then avoided, not fixed.

When a prompt is refused anyway:

1. Do not re-fire it unchanged, and do not re-fire what the tool
   told you not to retry.
2. Split it in half once to find the trigger: staging without the
   action, action without the guests, guests one at a time. Write
   down which half refused.
3. Rewrite the refusing half in plain verbs: remove names first,
   then intensifiers, then crowd staging, then any injury wording.
   Keep the likeness opener, binds, mouth states, and ban list
   exactly as they were — they are not the trigger.
4. If it still refuses, cover the slot with a wordless shot (a
   reaction, a wide cutaway, a varied cut of a take that landed),
   flag the cover honestly, and ship the whole video. A hole is
   worse than a cover; a cover you do not flag is a lie.
5. Log it: which prompt, which half, what word or staging, what
   landed instead. The next prompt starts from that note.

Full before/after of a refusal rewrite: 11, last pair. Decision
tree: 12.

## 9. Jump cuts and blandness (full teach: 33)

Never plan two same-framing takes adjacent — sing, coverage
(reaction/insert/wide), sing. Change shot size or angle by a real
amount (~30° or a full size step); a 10% reframe is the jump-cut
setup. Cut on action: outgoing ends mid-motion, incoming starts
mid-motion same direction. State eyeline, screen direction, and
identical light side in both prompts. Timing problems are
time-morph problems (25), never a cut, fade, or freeze.

Bland = no specific event. One visible event per scene, named in
one sentence, and the event is the lyric playing that second.
Dense first 3s, event every ~3s, camera move with a stated reason
or locked off, repeats escalate. Devil's-advocate check per scene:
what could only happen in this song, what changes first-to-last
frame, could a muted viewer retell it, would it survive as the
thumbnail. Lint every plan before generating:
`python3 tools/c11/lint_prompt.py --strict PLAN.md`.
