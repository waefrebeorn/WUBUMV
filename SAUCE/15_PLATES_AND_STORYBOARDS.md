# 15 Plates and storyboards from lyrics — deep method

The lyrics are the script. This file is how a song becomes plates, then
scenes, without inventing plot on top of it. Worked numbers are MV-38
"Glue Your Shit Smooth On" (187.2s); the method is song-agnostic.

## 1. Lyric intake — measure, never trust the sheet

1. **Duration** from the audio file itself (ffprobe), not the upload name.
2. **BPM measured from audio.** Prompt BPM is a claim. MV-38 measured
   ~117 BPM (spectral-flux onset envelope + autocorrelation, 60–200 BPM).
   Beat = 60/BPM seconds; bar (4/4) = 4 beats. MV-38: beat 0.513s,
   bar 2.05s. Every cut and gag hit is planned in bars from this number.
3. **Energy windows.** RMS in 2s/5s windows over the whole track. Peaks
   locate choruses before you read a word (MV-38 peak 140–160s = final
   chorus). A section map that disagrees with the energy map is wrong.
4. **Section map** from lyric structure: intro / verse / call / chorus /
   verse / call / chorus / breakdown / final chorus / outro. Count bars
   per section (MV-38 ≈ 93 bars total). Sections are the storyboard's
   chapters; scenes live inside sections, never across a section seam
   unless the seam itself is the gag.
5. **Word timing: the audio decides, never the lyric sheet.** Standing
   hybrid (tools/lyrics): faster-whisper large-v3-turbo backbone, int8,
   pinned "en", condition_on_previous_text=False, beam 1, **no VAD**
   (speech VAD deletes sung phrases as silence — fatal on chant).
   no_repeat_ngram suppression OFF on hooks or it deletes real repeats.
   Stem onsets run 0.3–1.1s earlier than mix passes on lead-under-hook
   lines. If word timing is unavailable, estimate section timings from
   structure + energy windows and FLAG them estimated — never present
   an estimate as measured.
6. **Joke audit before storyboarding.** Say plainly what the community
   joke is. MV-38: coal-mine songs are about blowing your head off;
   this flips it — the wig blows off, he calmly glues it back, every
   chorus. Death gag into hair gag. If you cannot state the joke in
   one plain sentence, you do not understand the song yet; storyboard
   nothing.

## 2. Line-to-action translation table

Build the table before any scene list. One row per lyric line:

| line (exact words) | visible meaning that second | who | prop/set |
|---|---|---|---|

Rules:
- **If a line plays, its meaning is visible that second.** No nonsense
  shots, no esoteric plot, no fluffy wording over lyrics that already
  say what happens.
- Literal first: "pressed the tube to the forehead" = tube pressed to
  forehead, on those words. "Fries in the bag" = fries, on a tray, in
  frame. "Pack and depart" = bags being packed.
- Innuendo stays verbal, dignity intact: "spread cheeks, coal inside"
  = coal-cart doors spread wide, coal inside. The cart is literal;
  the joke stays in the lyric. Never illustrate the filth, illustrate
  the noun.
- Repeated line = repeated action with one escalation each time
  (tube → bigger tube → ceremonial tube → mine sign). Same gag,
  growing scale. Scale is comedy.
- A line with no visible meaning gets a reaction, not an invention:
  head shake on "it is not over", court turning toward the mine door.
- Three lines can be three beats in one shot (MV-38 intro: bell tolls
  = mines calling / head shake = not over / apply = glue smooth on).

## 3. Gag density math

- **Something interesting every 3 seconds.** Total events needed ≈
  duration / 3. MV-38: 187/3 ≈ 62 events.
- **1.5–2.5 events per 8s scene**, structured as: (1) lyric action,
  (2) gag reaction, (3) button to camera. A scene with one event is
  a screensaver; a scene with four is mush.
- **First 3 seconds dense:** hook + gag + likeness in one beat.
  MV-38: bell smash, wig blows off, catch mid-air, glue back, grin
  at camera. The opening take sets the video's ceiling.
- **Beginning / middle / end**, lyrics as the vehicle, gags ride the
  lines: beginning sets the want (dismissal), middle infects/escalates
  (court applying too), end pays off at the lyric's destination (mine).
- **Crash-out is a tool, assigned, not ambient.** It belongs to the
  guest (WigPig crashes out throwing tubes; star catches one, applies
  it). The star's calm is the joke; if everyone crashes out, nobody
  is funny.
- Count events per scene in the storyboard table. If the count column
  averages under 1.5, the board is not done — add reactions and
  buttons, not new plot.

## 4. Stick-figure plate construction

Why plates exist: image generation drifts on likeness; it does not
drift on empty sets and stick figures. So separate the jobs — plate
carries staging, reference sheets carry identity, video model merges.

A plate is: **photoreal background set + simple black stick figure(s)
drawn over it showing the action.** No face, no costume, no likeness
risk. Construction rules:

1. **Background first, empty.** One location, light direction fixed,
   key practicals placed (location-sheet discipline). The plate locks
   the place so every scene in that room matches.
2. **Stick figure = direction diagram.** Pose must read at thumbnail
   size: arm up catching, seated pressing tube to forehead, head
   shaking no. If the pose needs a caption, redraw it bigger.
3. **One visible event per plate.** Subject + one event + camera +
   constraints (Director's Wiki prompting rule). Two events = two
   plates.
4. **Camera stated in the plate prompt**: shot size, height, side,
   movement, endpoint. Real-camera rules apply (focal length: 24
   environment / 35 natural / 50 eye / 85 portrait / 135 compressed;
   light source position and shadow direction, never just "cinematic
   lighting"; camera move has a reason).
5. **Guests as stick figures too**, max 2 per scene, each with one
   named job (dismiss, hand lantern, crash out). Guests react; star acts.
6. **No text in plates.** Signs, counters, captions are rendered in
   post/code, never asked of the generator. Panel text in a reference
   is composition only — prompt says ignore its text.
7. **Plate prompt template (paste-ready):**

   > 16:9 storyboard direction plate: [location, photorealistic set,
   > light source and direction]. [Stick figure position and pose,
   > one action]. [Second stick figure + its one job, if any].
   > Stick figures are drawn direction lines only, no face detail.
   > Camera: [shot size, height, movement]. No text.

8. **Sheets as references, plates as first frames** (prompt-craft §2).
   A sheet attached as reference guides identity across a shot; a
   plate as first frame anchors pose/set/light/camera and the model
   continues from it. Do not send a grid sheet where a first frame is
   expected — the grid layout leaks in.

## 5. Plate types (the eight that cover a song)

Generate these first, approve cold against the boards, then fire video.

- **P1 Hook plate** — the gag mid-air in the first 3 seconds. Sets ceiling.
- **P2 Panel plate** — chorus key art composition (MV-38: tube to
  forehead, looking up at it, pleased). Chorus shots match it.
- **P3 Unison plate** — whole group doing the gag deadpan (ballroom
  applying in unison). Group synchrony reads as one event.
- **P4 Portrait plate** — ancestors/paintings doing the gag in frames.
  Lineage gag, one shot, breakdown chant.
- **P5 Destination plate** — where the lyric is going (mine entrance,
  full dress, lantern). Final chorus geography.
- **P6 Damage plate** — gag at its worst and still calm (soot-black
  wig fished from coal cart, glued on anyway). Escalation peak.
- **P7 Guest plate** — guest alone with the gag (mirror apply,
  horrified). Infection beat; guest carries crash-out here.
- **P8 Outro plate** — guest calm at last, applying; final frame
  matches first frame composition. Loop ending: it is not over,
  literally.

## 6. Singing vs action slot assignment

Two take types, never mixed in one prompt:

**SINGING slot** — assign when the line must be seen performed:
- Medium close-up, face large, mouth unobstructed, facing camera.
  Wide shots are cutaways, never singing takes — lip sync is only
  visible in medium/close.
- Exact line quoted **twice** (once early, once near end). No line
  in prompt = no singing; quoted speech is performed verbatim.
- Articulation clause always: "clear open mouth shapes on every
  syllable, visible jaw drop, lips forming distinct shapes, no still
  mouth." Banned: whisper, mumble, hushed, softly, under breath.
- Word budget 2.5 words/sec: 8s clip holds 8–15 words. Line does
  not fit = split across two takes, never crammed, never sped up.
- Business (pointing, walking, props) goes BEFORE first word or
  AFTER last word, never stacked on the vocal window. Every
  competing action is a tax on the mouth.
- Closure written: "His lips close the moment the line ends."
  Non-singers: "mouth remains closed" (closed set of forms only;
  "with mouth closed" does not bind). One singer per prompt;
  call-and-response is two takes.
- Frame 0 is mid-performance: mouth open on first word, tell already
  on face. Emotion as muscle recipe + 1–3 physical tells pinned to
  musical events, never mood adjectives alone.

**ACTION slot** — assign when the lyric names a deed:
- Stick plate + likeness refs. Mouth remains closed throughout.
- One visible event, gag reaction, button to camera.
- **Ends facing camera.** Measured MV-38 scene 1: face drifts
  mid-action (wig off), likeness returns on the camera-facing end
  frame. The end frame is the likeness anchor — plan it, don't hope.
- Instrumental/non-vocal spans are action slots: character still
  lives (smile, breathe, sway), mouth rests. Random lip movement
  over an instrumental fails like a still mouth over a lyric.

**Assignment heuristic:** chorus hook lines sing (panel plate close);
verse narrative lines act (deed on the words); calls are choir/
reaction action; breakdown chant is unison/portrait action; final
chorus alternates sing/act fastest — density peaks where energy peaks.

## 7. Scene count math and cut points

- Scenes ≈ duration / 8s. MV-38: 187/8 ≈ 24 slots (20 core + 4 gag
  inserts). Each scene ≤8s, face <40% of frame in action, large in
  singing close-ups.
- Distribute by section bars, not evenly: hook 1, intro 2, verses 3
  each, calls 1 each, choruses 3/2/2, breakdown 1, outro 1 (MV-38
  shape; scale to the song's sections).
- **Cuts on bar lines, gag hits on downbeats.** With bar = 2.05s, an
  8s scene is ~4 bars; plan the button to land on the last downbeat
  so the cut itself is on the music.
- Volleys of at most 6 scenes, hook scene first — its stills feed
  later chaining. Binds per scene: identity sheet + one composition
  + max 2 guests (right-three). Cite-with-purpose every reference:
  "[Image1] only for his face. [Image2] only for pose. [Image3] only
  for costume and light. [Image4] only for composition. Preserve
  identity throughout. Likeness in image, likeness 101."
- **The person is never described in text.** Identity lives in bound
  images only; prompt text carries action, camera, set, light. No
  real name in prompts (name-hook load triggers refusals).

## 8. Repair cuts

- Cut singing → action → singing: each repairs the other. A singing
  take with a weak middle is covered by the action cutaway on the
  deed line; an action take with mid-action face drift is bracketed
  by camera-facing singing frames where likeness holds.
- More scenes and more cuts beat longer takes: splitting a slot
  gives two end-anchor frames and a cut point on a bar line.
- Blocked/refused scene: bisect the prompt (characters separately,
  staging without action, action without intensifiers) to find the
  trigger; plain verbs and solo staging land where intensifiers and
  maximal crowd staging refuse. If it still refuses, cover the slot
  with a varied cut (flip/grade) of a landed take, flag it honestly,
  ship whole. A hole is worse than a cover; a silent cover is a lie.
- Drift = diagnose the input and restage. No reroll on hope.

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

Cold comparison, plate/take beside the reference boards, any one
failure kills it:
- Likeness: face shape, eye spacing, nose width, facial-hair shape,
  wig/hair silhouette, age shift, generic handsome-guy smoothing.
  The man from the boards or the take is dead — no approximation.
- Plate: pose reads at thumbnail size; one event only; camera as
  stated; no text; stick figure clearly a diagram, not a character.
- Storyboard: every lyric line has a row and a visible meaning;
  event count averages ≥1.5/scene; first 3s dense; beginning/
  middle/end present; crash-out assigned to guest, star calm;
  one-sentence retell works ("fancy man glues his head and won't
  leave").
- Singing: mouth open on words, lips close at line end, non-singers
  closed, no business on the vocal window.
- Assembly: cuts on bar lines, gag hits on downbeats, covers flagged,
  whole video delivered at once — never stop-start plate by plate
  when the whole video was ordered.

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
