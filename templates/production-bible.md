> Read first: SAUCE/02, 11, 15, 17, 18, 24, 25, 26, 27. Real person? Likeness comes from
> reference images only — never describe them, never name them in a prompt.
> Invented character? Canon text is allowed and must be marked as such.
> Action follows the lyrics. Something happens every ~3 seconds. Singing
> takes and action takes are made separately and cut together.

# Production bible — <song title>

Fill in every section before generating anything. This file is the one
source of truth for the production; if a prompt disagrees with it, the
prompt is wrong.

## Song facts (measured, never claimed)
<Duration from the audio file. BPM measured from the audio — a stated BPM
is only a claim. Beat = 60/BPM s; bar (4/4) = 4 beats. Sections with
timestamps from lyric structure checked against loudness windows; word
timing from the audio, never the lyric sheet. Estimated timings flagged
estimated. The joke, in one plain sentence: <...>. If you cannot state
it, storyboard nothing yet.>

## Look — the real-camera 7, locked once
One style block, locked. No competing adjectives. Fill all seven; a
prompt that leaves one blank re-rolls it per take.

1. Light source: <which source, position, direction, where shadows fall.
   Never just "cinematic lighting".>
2. Focal length per shot size: <24 environment, 35 natural, 50 eye,
   85 portrait, 135 compressed — state which shot gets which.>
3. Camera position habit: <height, distance, side.>
4. Human detail: pores, stray hair, blinking, clothing creases. No
   plastic skin.
5. Physical movement: gaze moves before the head, fingers wrap before
   they lift, cloth lags behind the body.
6. Camera moves: every move has a reason; slight handheld is fine; no
   mechanical orbit.
7. One grade across all shots: <grade>. Never write "8K".

Palette: <...>. Grain: <...>. Aspect stated in every prompt in words
(e.g. "16:9 landscape") — unstated aspect adopts the input images'.

## Cast
<Per character: link to their identity-canon file and its track (A real
person, likeness-in-image / B invented, marked canon text), what never
changes, wardrobe per world, and the scene they first appear in. They
never appear before that scene — in earlier scenes, write the spot
EMPTY. Guests react; the star acts. Max 2 guests per scene. A crash-out
belongs to one guest, never the star, and only when it lands the joke.>

## Who sings what — and every mouth that does not
<Fixed map, never changes: LEAD=S1, FRIEND=S2. One singer per prompt;
call-and-response is two takes. For every scene, name who sings and who
keeps their mouth closed.>

Mouth states are a closed set of forms — use only these:
"mouth remains closed", "mouth remains closed and still",
"mouths stay closed", "closed-mouth",
"remains silent", "stays vocally silent". ("With mouth closed" does not
bind.) After every sung line: "His lips close the moment the line ends."
Off-screen line: "From X to Y an off-screen voice speaks; [NAME]'s mouth
stays closed during it." Instrumental span: "mouth remains closed and
still throughout." Silence seconds are written out, never skipped.

## Prompt construction order (every take, fixed)
1. Likeness opening + binds, one job per reference (Track A:
   "Use the likeness in image exactly: same man, same face, same
   costume as the reference images, likeness 101, do not redesign, do
   not beautify, do not change age. [Image1] only for face. [Image2]
   only for pose. [Image3] only for costume and light. [Image4] only
   for composition, ignore its text. Preserve identity throughout.") — or marked
   canon paragraph verbatim (Track B). Framing in the same breath:
   medium close-up or tighter for singing, mouth unobstructed, facing
   camera; wide shots are cutaways, never singing takes.
2. Performance window: exact line quoted TWICE, once early, once near
   the end, with times. Budget 2.5 words/sec; a line that does not fit
   splits across two takes, never crammed.
   — or, for an action take: the one visible event, following the stick
   plate, mouth remains closed, ends facing camera.
3. Silent-mouth sentence for every other visible character.
4. Articulation clause, always: "Clear open mouth shapes on every
   syllable, visible jaw drop, lips forming distinct shapes, no still
   mouth."
5. Business (pointing, walking, props, camera move) BEFORE the first
   word or AFTER the last — never stacked on the vocal window. Loud
   described events likewise.
6. Real-camera facts for this shot (light source, focal length, camera
   position, movement, the one grade).
7. End state: lips close, stable end pose, action takes end facing
   camera.
8. Duration + aspect sentence, then the ban/footer stack, verbatim.

Frame 0 is already mid-performance. Emotion is written as what the face
does (brows, jaw, eyes) plus 1–3 physical tells timed to musical events
— never a mood adjective alone.

## Stick plates
<Which of P1–P8 this production needs (hook, panel, unison, portrait,
destination, damage, guest, outro — SAUCE/15 §5), and the plate list.
Plate = photoreal set + stick-figure staging, no likeness, no text, one
visible event, camera stated. Sheets are references; plates are first
frames — never send a grid sheet where a first frame is expected.>

## What must stay consistent
<Props, locations (cap the scenes per location), gaze and travel
directions, and every state change the story allows — written down.
Blocking restated every scene, never inherited. Concrete space in feet,
not vague distance words.>

## Ban lists
- Every scene: no text, no watermark, no logos, no extra limbs, no
  morphing, face unchanged from reference. <Motifs, accent colors,
  lookalikes. Cast limit per scene, written into the prompt: "the only
  named character in this scene is X.">
- Mouth-stilling words, never in a singing prompt: whisper, mumble,
  hushed, softly, under breath. Use: clear, open, articulated, visible
  jaw movement.
- Hype and refusal bait: "8K", "masterpiece", "cinematic" alone,
  "chaotic energy", intensifiers ("erupts", "burst open", "TWICE…
  louder… BIGGER"), stacked superlatives, maximal crowd staging.
  Plain verbs land: catches, presses, puts back, sits, turns, hands.
  Energy is tells and behaviour, never superlatives.
- Freeze/horror trigger words ("stop cold", "freeze") and un-timed
  speech words ("he does not sing"): write the concrete physical hold
  instead ("lips pressed together", "mouth remains closed").

## Shape of the video
<Beginning image. First 3 seconds packed: hook + gag + likeness. First
cut by 2.5 seconds. An event every ~3s, 1.5–2.5 events per scene.
Climax: the strongest shot, on the biggest musical moment. Final image
that changes how the first one reads. Energy per section. Each chorus
bigger than the last — say how. Lead's face on screen no more than half
the runtime (under ~40% where sync insurance matters).>

## Sync and assembly (locked before firing, run after takes land)
Singing slots only through the singing gate (SAUCE/24: lips/SINGING
slots, known song span, contact sheet viewed). Sync is per syllable
(SAUCE/25): canonical song-words, word list eyeballed, one anchor per
syllable, syllable speed 25–300% and gap speed 25–200% or the render
refuses. Dead time is time-morphed only — never jump-cut, faded,
ghosted, or frozen; syllable onsets never move to make a gap fit.
A refused render (.REFUSED.mp4) is inspection only. Mouth verification
that reads INCONCLUSIVE, or whose lag is not near 0, is reported as
inconclusive — never as measured lip-sync; eye/ear decides
(SAUCE/25/26/27). Plan singing takes whose duration approximates
their song span; a 10s take against a ~5s span mostly refuses.

## Before / after (look block)
BEFORE (fails — hype words, no camera facts): "cinematic close-up, 8K,
ultra detailed, dramatic mood"
AFTER: "85mm, medium close-up, shallow depth of field, camera at chest
height 1.5m to his right, slight natural handheld shake, afternoon
window light from left, warm grade, low saturation, soft contrast, same
grade as every other shot. Visible pores, stray hairs, clothing creases
move with him. No plastic skin."
Why: it states the real-camera facts a camera could actually have.
"8K ultra detailed" gives a plastic face at higher resolution, and
"dramatic mood" directs nothing a face can do.
