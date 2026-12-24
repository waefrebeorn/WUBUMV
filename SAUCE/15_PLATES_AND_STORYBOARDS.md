# 15 Plates and storyboards from lyrics

The lyrics are the script. This file is how a song becomes plates
(storyboard drawings), then scenes, without inventing a plot on top
of it. The worked numbers are MV-38 "Glue Your Shit Smooth On"
(187.2s). The method works for any song.

## 1. Intake — measure the audio, never trust the sheet

1. **Duration** from the audio file itself (ffprobe), not the upload name.
2. **BPM measured from the audio.** A BPM stated in a prompt may be
   wrong. MV-38 measured ~117 BPM (spectral-flux onset envelope +
   autocorrelation, 60–200 BPM). Beat = 60/BPM seconds; bar (4/4) =
   4 beats. MV-38: beat 0.513s, bar 2.05s. Plan every cut and gag hit
   in bars, from this number.
3. **Loud and quiet sections.** Measure RMS loudness in 2s/5s windows
   over the whole track. The loud peaks show where the choruses are
   before you read a word (MV-38 peak 140–160s = final chorus). If
   your section map disagrees with the loudness map, the section map
   is wrong.
4. **Section map** from lyric structure: intro / verse / call / chorus /
   verse / call / chorus / breakdown / final chorus / outro. Count
   bars per section (MV-38 ≈ 93 bars total). A scene stays inside one
   section. It crosses into the next section only if crossing is
   itself the gag.
5. **Word timing: the audio decides, never the lyric sheet.** Standing
   hybrid (tools/lyrics): faster-whisper large-v3-turbo backbone, int8,
   pinned "en", condition_on_previous_text=False, beam 1, **no VAD**
   (speech VAD deletes sung phrases as silence — on a chant, that
   deletes the words you need).
   no_repeat_ngram suppression OFF on hooks or it deletes real repeats.
   Word starts measured on a separated vocal stem run 0.3–1.1s earlier
   than on the full mix, on lines where the lead sits under the hook.
   If you cannot get word timing, estimate section timings from the
   structure and loudness windows and FLAG them as estimated. Never
   present an estimate as a measurement.
6. **State the joke before storyboarding.** Say plainly what the joke
   is. MV-38: coal-mine songs are about blowing your head off; this
   one flips it — the wig blows off, he calmly glues it back, every
   chorus. A death gag turned into a hair gag. If you cannot state
   the joke in one plain sentence, you do not understand the song
   yet. Storyboard nothing until you can.

## 2. Turn each lyric line into a visible action

Build the table before any scene list. One row per lyric line:

| line (exact words) | visible meaning that second | who | prop/set |
|---|---|---|---|

Rules:
- **If a line plays, its meaning is visible that second.** No shots
  that mean nothing, no invented deep plot, no fancy wording over
  lyrics that already say what happens.
- Literal first: "pressed the tube to the forehead" = tube pressed to
  forehead, on those words. "Fries in the bag" = fries, on a tray, in
  frame. "Pack and depart" = bags being packed.
- Dirty double meanings stay in the words, not the picture: "spread
  cheeks, coal inside" = coal-cart doors spread wide, coal inside.
  Show the noun (the cart), never the filth. Nobody loses dignity
  on screen.
- A repeated line gets the same action, bigger each time (tube →
  bigger tube → ceremonial tube → mine sign). Same gag, growing
  size. The growth is the comedy.
- A line with nothing to show gets a reaction, not an invented
  event: a head shake on "it is not over", the court turning toward
  the mine door.
- Three lines can be three beats in one shot (MV-38 intro: bell tolls
  = mines calling / head shake = not over / apply = glue smooth on).

## 3. How many events, and where

- **Something interesting every 3 seconds.** Total events needed ≈
  duration / 3. MV-38: 187/3 ≈ 62 events.
- **1.5–2.5 events per 8s scene**, in this shape: (1) the action the
  lyric names, (2) someone reacts to the gag, (3) a closing beat to
  camera (a grin, a head shake — the "button"). One event per scene
  is boring; four is a mess nobody can follow.
- **Pack the first 3 seconds:** hook, gag, and the star's face, all
  at once. MV-38: bell smash, wig blows off, catch mid-air, glue
  back, grin at camera. Viewers judge the whole video by this take.
- **Beginning / middle / end.** The gags ride on the lyric lines.
  Beginning sets up what he wants (he is being dismissed and will
  not leave), middle spreads and grows (the court starts applying
  glue too), end pays off where the lyric is headed (the mine).
- **A crash-out (losing it, panicking, throwing things) is assigned
  to one character, not spread around.** It belongs to the guest:
  WigPig crashes out throwing tubes; the star calmly catches one and
  applies it. The star staying calm is the joke. If everyone crashes
  out, nobody is funny.
- Count events per scene in the storyboard table. If the average is
  under 1.5, the board is not done. Add reactions and closing beats,
  not new plot.

## 4. Stick-figure plate construction

Why plates exist: image generation drifts on faces. It does not
drift on empty sets and stick figures. So split the jobs: the plate
shows where everyone stands and what they do, the reference sheets
show who they are, and the video model combines the two.

A plate is: **photoreal background set + simple black stick figure(s)
drawn over it showing the action.** No face, no costume, no likeness
risk. Construction rules:

1. **Background first, empty.** One location, light direction fixed,
   the visible light sources (lamps, windows) placed. The plate fixes
   the place so every scene in that room matches.
2. **The stick figure is a direction diagram, not a character.** The
   pose must read at thumbnail size: arm up catching, seated pressing
   a tube to his forehead, head shaking no. If the pose needs a
   caption to explain it, redraw it bigger.
3. **One visible event per plate.** Subject, one event, camera, and
   the constraints. Two events means two plates.
4. **State the camera in the plate prompt**: shot size, height, side,
   movement, and where it ends. Use real camera facts. Focal length:
   24 for environment, 35 natural, 50 like the eye, 85 portrait, 135
   compressed. Say where the light comes from and which way shadows
   fall; never just write "cinematic lighting". The camera moves for
   a reason, or it does not move.
5. **Guests are stick figures too**, max 2 per scene, each with one
   stated job (dismiss him, hand him the lantern, crash out). Guests
   react; the star acts.
6. **No text in plates.** Signs, counters, and captions are added
   later in post or code, never asked of the generator. If a
   reference panel contains text, it is there for composition only —
   the prompt says to ignore its text.
7. **Plate prompt template (paste-ready):**

   > 16:9 storyboard direction plate: [location, photorealistic set,
   > light source and direction]. [Stick figure position and pose,
   > one action]. [Second stick figure + its one job, if any].
   > Stick figures are drawn direction lines only, no face detail.
   > Camera: [shot size, height, movement]. No text.

8. **Sheets as references, plates as first frames** (prompt-craft §2). A sheet attached
   as a reference guides identity across a shot. A plate used as the
   first frame fixes pose, set, light, and camera, and the model
   continues from it. Do not send a grid sheet where a first frame is
   expected — the grid layout shows up in the result.

## 5. The eight plate types that cover a song

Generate these first. Check each one fresh against the boards. Only
then generate video.

- **P1 Hook plate** — the gag mid-air in the first 3 seconds. This is
  the take viewers judge the video by.
- **P2 Panel plate** — the main chorus image (MV-38: tube to forehead,
  looking up at it, pleased). Chorus shots match this composition.
- **P3 Unison plate** — the whole group doing the gag with straight
  faces (the ballroom applying glue in unison). Everyone moving
  together counts as one event.
- **P4 Portrait plate** — ancestors in paintings doing the gag inside
  their frames. One shot, used on the breakdown chant.
- **P5 Destination plate** — where the lyric is headed (mine entrance,
  full dress, lantern). This is the place the final chorus happens.
- **P6 Damage plate** — the gag at its worst, still calm (soot-black
  wig fished out of the coal cart, glued on anyway). The peak of the
  escalation.
- **P7 Guest plate** — the guest alone with the gag (applying glue in
  a mirror, horrified). The gag has spread to him; he carries the
  crash-out here.
- **P8 Outro plate** — the guest calm at last, applying glue. The
  final frame matches the first frame's composition, so the video
  loops: it is not over, literally.

## 6. Singing slots vs action slots

Two kinds of take. Never mix them in one prompt.

**SINGING slot** — assign when the line must be seen performed:
- Medium close-up, face large, mouth unobstructed, facing camera.
  Wide shots are cutaways, never singing takes: you can only see lip
  sync in a medium or close shot.
- Exact line quoted **twice** (once early, once near end). No line
  in prompt = no singing; quoted speech is performed verbatim.
- Always spell out the mouth movement: "clear open mouth shapes on
  every syllable, visible jaw drop, lips forming distinct shapes, no
  still mouth." Never use these words; they still the mouth: whisper,
  mumble, hushed, softly, under breath.
- Word budget: 2.5 words per second, so an 8s clip holds 8–15 words.
  A line that does not fit splits across two takes. Never cram it in
  and never speed it up.
- Other action (pointing, walking, handling props) goes BEFORE the
  first word or AFTER the last word, never on top of the singing.
  Every extra action steals from the mouth.
- Write the ending: "His lips close the moment the line ends."
  For non-singers write "mouth remains closed" — that exact form
  works; "with mouth closed" does not. One singer per prompt.
  Call-and-response is two takes.
- Frame 0 is already mid-performance: mouth open on the first word,
  expression already on his face. Write emotion as what the face does
  (brows up, grin held, jaw set) plus 1–3 physical signs timed to
  musical events. Mood adjectives alone ("happy", "intense") do
  nothing.

**ACTION slot** — assign when the lyric names a deed:
- Stick plate + likeness refs. Mouth remains closed throughout.
- One visible event, a reaction to the gag, a closing beat to camera.
- **Ends facing camera.** Measured on MV-38 scene 1: the face drifts
  mid-action (wig off) and the likeness comes back on the final
  camera-facing frame. That end frame is where likeness holds, so
  plan it. Do not hope for it.
- Instrumental sections are action slots: the character still lives
  (smiles, breathes, sways) and the mouth rests. Random lip movement
  over an instrumental fails, same as a still mouth over a lyric.

**Which slot gets which:** chorus hook lines sing, in the panel-plate
close-up. Verse lines that tell the story act: the deed happens on the
words. Calls are choir/reaction action. The breakdown chant is unison
or portrait action. The final chorus alternates sing/act fastest —
the most events land where the music is loudest.

## 7. Scene count and cut points

- Scenes ≈ duration / 8s. MV-38: 187/8 ≈ 24 slots (20 core + 4 gag
  inserts). Each scene ≤8s, face <40% of frame in action, large in
  singing close-ups.
- Distribute by section bars, not evenly: hook 1, intro 2, verses 3
  each, calls 1 each, choruses 3/2/2, breakdown 1, outro 1 (MV-38
  shape; scale to the song's sections).
- **Cuts on bar lines, gag hits on downbeats.** With bar = 2.05s, an
  8s scene is ~4 bars; plan the button to land on the last downbeat
  so the cut itself is on the music.
- Generate in batches of at most 6 scenes, hook scene first — its
  stills feed later scenes. References per scene: identity sheet +
  one composition + max 2 guests. Give every reference one stated
  job:
  "[Image1] only for his face. [Image2] only for pose. [Image3] only
  for costume and light. [Image4] only for composition. Preserve
  identity throughout. Likeness in image, likeness 101."
- **The person is never described in text.** Identity lives in the
  attached images only; prompt text carries action, camera, set, and
  light. No real name in prompts — the name itself triggers
  refusals.

## 8. Repair cuts

- Cut singing → action → singing. Each covers the other's weak part:
  a singing take with a weak middle is covered by cutting to the
  action on the deed line; an action take whose face drifts mid-way
  sits between camera-facing singing frames where likeness holds.
- More scenes and more cuts beat longer takes. Splitting a slot
  gives two camera-facing end frames and a cut point on a bar line.
- Blocked or refused scene: split the prompt apart to find the
  trigger — characters separately, staging without the action,
  action without hype words. Plain verbs and one character alone get
  through where hype words and big crowd staging refuse. If it still
  refuses, cover the slot with a varied cut (flipped, re-graded) of a
  take that landed, flag it honestly, and ship the whole video. A
  hole is worse than a cover. A cover you do not flag is a lie.
- Face drifted: find which input failed and restage. Never generate
  the same prompt again and hope.

## 9. Worked full-song example (MV-38, 24 slots)

| slot | section | type | plate | events |
|---|---|---|---|---|
| 1 | hook 0–6s | action | P1 wig catch | bell, catch, glue, grin |
| 2–3 | intro | action | dismissal, tube produced | decree, bags, apply |
| 4–6 | verse 1 | sing/act/sing | profile apply, chair | line, head shake, sit |
| 7 | call | action | choir, conducts with tube | bell, echo, button |
| 8–10 | chorus 1 | sing | P2 panel | apply x2, wig puff, glue back |
| 11–13 | verse 2 | act/sing/act | fries tray, P7 mirror | bribe refused, guest applies |
| 14 | call | action | ballroom doors | turn, oversized tube enters |
| 15–16 | chorus 2 | action | P3 unison, P4 portraits | synchrony, ancestors |
| 17 | breakdown | action | P4 chant rhythm | apply on chant beats |
| 18–19 | final chorus | sing/act | P5 mine, P6 soot wig | destination, damage, calm |
| 20–23 | final/outro | act/sing | coal face, P8 | payoff, guest calm |
| 24 | outro | action | P8 = slot 1 frame | loop |

(Exact slot timings from section bars; verify against word timing
before firing. Estimated timings stay flagged estimated.)

## 10. Plate and storyboard QC vs boards

Put the plate or take beside the reference boards and compare them
fresh. Any one failure kills it:
- Likeness: face shape, eye spacing, nose width, facial-hair shape,
  wig/hair outline, age shift, smoothing into a generic handsome
  guy. It is the man from the boards or the take fails. Close is
  not good enough.
- Plate: the pose reads at thumbnail size; one event only; camera as
  stated; no text; the stick figure is clearly a diagram, not a
  character.
- Storyboard: every lyric line has a row and a visible meaning;
  events average ≥1.5 per scene; the first 3s are packed; beginning,
  middle, and end are present; the crash-out belongs to the guest
  and the star stays calm; the one-sentence retell works ("fancy man
  glues his head and won't leave").
- Singing: mouth open on the words, lips close at the line's end,
  non-singers' mouths closed, no other action stacked on the
  singing.
- Assembly: cuts on bar lines, gag hits on downbeats, covers flagged,
  whole video delivered at once. When the whole video was ordered,
  never deliver it plate by plate, stopping to ask each time.

## 11. Paste-ready templates

**Action scene (plate + likeness):**
> Use the likeness in image exactly: same man, same face, same
> costume as the reference images, likeness 101, do not redesign.
> Follow the stick-figure direction plate for staging and action
> only. [One visible event]. Mouth remains closed. Ends facing
> camera, [button]. Photorealistic, no text, calm, no crash out.

**Singing scene:**
> Use the likeness in image exactly, likeness 101. Medium close-up,
> face large in frame, mouth unobstructed, [set, light source].
> From 0.0 to [X] seconds he sings clearly and articulately, mouth
> opening and closing on the words '[exact line]', clear open mouth
> shapes on every syllable, visible jaw drop, no still mouth.
> His lips close the moment the line ends. [Business after last
> word]. He sings the words '[exact line]' — nobody else sings.
> No text, no logos, no extra limbs, no morphing.

**Storyboard row (one per scene, fill before firing):**
> slot | section/bars | type sing/act | lyric line | visible action |
> gag reaction | button | plate | binds | events count
