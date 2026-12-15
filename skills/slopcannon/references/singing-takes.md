# Singing takes — making the character actually perform

A take where the character stands, walks or points while the song plays is not a music
video, and no edit or warp rescues it. The failure is in the prompt, before generation.

## The payload prompt (fixed order)

1. **Framing in the first sentence**: face large in frame, mouth unobstructed, facing
   camera, head and shoulders moving with the line. State framing as **exclusion** —
   framing adjectives ("medium close-up", "50mm") are measurably ignored on this backend.
   Exclude the **legs**, never the **hands**: "waist-up, his hands visible in the shot, legs
   out of frame" keeps the face large and still leaves him able to grip a mic, gesture and
   shift his weight. A "head and chest only, no legs, no shoes" clause reads as a floating
   torso: no hands means no microphone, and a figure with nothing left to do but open its
   mouth comes back as a ventriloquist dummy — one static pose, mouth flapping, whole take.
   Never write "head movement restrained" or "holds still": restraint vocabulary
   suppresses the performance itself.
2. **The performance window with the lyric quoted at least twice** — once in the timed
   window, once in the dialogue tag:
   `"From 0.0 to 4.2 seconds he sings clearly and articulately, mouth opening and closing
   on the words 'exact lyric line'."` + `"<NAME> (S1), a warm mid-range male voice, sings:
   <d>[English] exact lyric line.</d>"` followed by "His lips close the moment the line
   ends." The `<d>...</d>` tag is the sync mechanism, not decoration: without it the model
   has nothing to say and a prose "he sings" returns a closed mouth however detailed the
   rest is — the top measured failure. Quote the line in the tag verbatim from the sheet.
3. **Articulation clause, always**: "clear open mouth shapes on every syllable, visible jaw
   drop, lips forming distinct shapes, no still mouth." Never "whisper / mumble / hushed /
   softly" — those instruct the mouth to barely move.
4. **Three layers, always** — mouth, body, face. Mouth on the words (above); **body on the
   beat**: shoulders swaying with the line, weight shifting foot to foot, the free hand
   opening and closing on the accent, chest rising on the breath, knees flexing; **face alive
   between phrases**: brows lifting, a slow blink, a half smile before the next word. Add two
   physical tells pinned to the words — "eyes close on the held note", "jaw tightens on the
   last word". Mouth alone is a ventriloquist dummy and body alone is a dancer mouthing
   nothing; both are the same rejection.
4. **Mouth state for every second**, sung and silent: **one continuous sung state for the
   whole slot**, ending "his lips settle closed after the last word". Never write a settle,
   exit or second beat into a 5 s vehicle — no "then", no "stays at the mic, mouth remains
   closed, swaying to the beat": the whole clip is the performance window, and the settle
   eats the seconds the mouth needed. A written-out silent tail belongs only in a slot
   longer than the line.
5. **Frame 0 is mid-performance** — state that he is already singing on the first frame, or
   the take opens with a standing beat and the first line plays on a closed mouth.
6. **Give the singer a microphone** with his hand on it. Empty hands wander into pointing
   and walking, and the model performs the business instead of the line. Stage it at chest
   height, clear of the lips: a mic held over the mouth makes the take unjudgeable even when
   it is singing perfectly, and no gate can pass a mouth nobody can see.
7. **Business goes before the first word or after the last**, never on the vocal window.
   A loud described event on the line steals the mouth.
8. **The look block, every vehicle, plate builds included** — the house style string (flat
   2D hand-drawn TV anime, clean ink outlines, flat colour fills, one hard shadow tone,
   painted background). Omit it and the model reverts to photorealism: a text-only plate
   built without a look block comes back photoreal, the plate is then photoreal, and every
   take cut from it inherits the wrong art style while still passing "on-model, mouth
   closed". Reassert the look in the singing vehicle too — a plate carries the style, it
   does not enforce it.
9. Duration + aspect in words, then the anti-text/anti-artifact footer.

Word budget: **~8 words per 5 s slot** as measured on this backend (2.5 words/second is the
ceiling, not the target). An over-budget line comes back truncated or half-performed —
split the slot rather than cram the line.

## Tag grammar — mine a verified corpus before writing identity prose

Identity written as prose drifts; attribute tags in a vocabulary that survived tens of
thousands of renders hold. Before authoring an identity block, mine a rendered prompt
catalogue for the working words and use them verbatim:

- Skin: `dark-skinned male` exists and works; `brown skin` does not exist in the vocabulary.
- Hair: state tags, never prose — `black hair, short hair`, plus `curly hair` for texture.
  `bald` is a deliberate facet on ~0.1% of catalogue characters; haired is the default state
  in every medium, so a head with no hair statement is a head the model invents.
- Shirt: `white shirt, collared shirt`. There is no button tag; the collar is the tell.
- Trousers: `green pants`, not "green trousers".
- Mustache usually travels with `beard`; a mustache-only character must exclude beard in the
  footer or the model supplies it.
- Build: `fat man` / `plump` for the heavy build; `bara`/`muscular male` is a different body.

Style is likewise a separate, verified asset in such catalogues (e.g. a named style block:
flat 2D, thick contours, large simple white eyes, limited cel shadow). Paste the verified
block as the look block instead of paraphrasing a style. Eyeballing lengths is not a
substitute: count the tags in the corpus before writing yours.

## Framing holds identity, and landscapes break it

Write every setting as a backdrop **close behind him** ("a hallway of closed doors close
behind him"), never a place he stands *in* ("an empty street at dusk, long shadows"). A
landscape setting pulls a wide shot; the face drops under ~20% of frame height and drift
returns with it — the canon head grows hair, the face reads younger, and the mouth stops
opening. The same prompt body with a backdrop clause stays on-model. Wide is never a
singing slot: there is no lip sync to read at that scale.

## Bans that decide the take (measured, see references/loremotion.md)

- **No stillness vocabulary.** "steady camera", "locked-off", "static", "holds still",
  "completely still" suppress the performance: the take can speak the line in its own audio
  with a nearly shut mouth. Write head and shoulders moving with the line and a camera on a
  slow drift instead.
- **Streets go photoreal in text-only fires.** A street/golden-hour setting returns live
  action even with the style block first (measured), while interiors return flat 2D. Shoot
  streets image-conditioned on the approved plate; reserve text-only fires for rooms.
- **No appearance description in an image-conditioned prompt.** The plate already carries
  the face, wardrobe, room and light. Re-describing them invites a re-render — it is the
  mechanism behind "the character changed", and it wastes the conditioning you paid for.
  Full identity block belongs in text-only fires only.
- **A singing slot binds a mouth-CLOSED, face-forward plate.** Cut the plate from an
  approved take at a frame where the mouth is shut; an open-mouth reference tends to freeze
  half-open, and the prompt is what should open the mouth.
- **One line per take, one singer, no second beat.** A 5 s slot has no room for a
  before-and-after: any "then" splits the window and the mouth loses.
- **Vary the camera behaviour per take, not per production.** The same "camera drifting
  slowly to the left" written into every vehicle makes a volley of forty takes read as one
  shot, however different the lines are. Pick one named behaviour per take from a fixed set
  — push in waist-to-face, track sideways, low angle tilting up, pull back to reveal the
  room, handheld sway, arc around him — keyed off the take name so the choice is stable and
  auditable.
- **The backend also takes the documented bracket form, and it reads more accurately than
  prose:** `[Push in]`, `[Pull out]`, `[Truck left/right]`, `[Pan left/right]`,
  `[Pedestal up/down]`, `[Tilt up/down]`, `[Zoom in/out]`, `[Shake]`, `[Tracking shot]`,
  `[Static shot]`. Up to three may be combined inside one bracket (`[Push in,Truck left]`)
  and moves may be sequenced (`... [Push in], then ... [Pull out]`). Put the command at the
  head of the prompt and keep the matching prose sentence next to it; never `[Static shot]`
  on a singing take — it is a stillness instruction in costume.

## Headwear and wardrobe drift — the identity checks nobody writes down

- **A location prompt invites a hat.** "In a garage", "in a brick alley", "in a church hall"
  returned the character in a dark flat cap — hair completely covered — on four of six
  settings, while the mustache, shirt and build were perfect. Hair-invisible reads to the
  user as the wrong character, so count it as off-model. The footer must say it outright:
  `no hat, no cap, no headwear, no sunglasses ... his hair is visible at all times`.
- **Wardrobe drifts with the setting even when the face holds.** The same volley returned a
  salmon polo and a collarless cream tee against a spec of a white button-up. Grade shirt
  **colour and construction**, not just "a shirt is present", and keep one wardrobe for a
  cut: mixing tees with button-ups reads as a costume change mid-song.
- **Image conditioning pins the room as well as the person.** A street-plate volley returned
  the same street corner in nine of twelve sampled frames of the finished cut — on-model and
  monotonous. Variety across a long song comes from text-only fires that carry the full
  identity block plus one setting each, not from more takes on the same plate; and every
  text-only setting fire is checked for hat, shirt and hair before it enters the ledger.

## Verify the mouth, then believe it

- Sample every singing take at **2 s / 5 s / 8 s** (for a 5 s take: 1.0 / 2.5 / 4.2 s). A
  take that performs only in its first two seconds is a 2-second take wearing a 5-second
  coat — plan its slot at that offset.
- **Master gate: sample the assembled master at slot_start + 0.3 s for every singing
  slot and read the mouth** (the slot, not the raw lyric timestamp — FA onsets can
  precede the cut when groups overlap, landing the sample in the previous slot's tail).
  Count open / closed / no-face across the slot, not on one frame: a single sample can
  catch a bilabial closure ("be", "gone") on a performing take, so confirm any flagged
  onset with sequence sampling across the slot (0.25 s steps; open on vowels =
  performing) before calling it a mouth-lie. A cut to a closed mouth or to the back of a
  head under a sung line is a **mouth-lie cut** — a hard fail, not a disclosed flaw. A
  production whose audit reads 1 open against 26 lies is a screensaver and has to be
  rebuilt, not polished.
- Do not fake this measurement. A 5-point face detector built for photographs does not
  find a stylised cartoon face (it returns 9-pixel false positives), and frame-difference
  in a mouth box is explicitly invalid as an openness proxy. If you cannot measure openness,
  say so and use the eye check on sampled frames.
- ASR the take's own audio against the sheet: a mouth moving on the wrong words fails too.
  Decode the take to a mono 16 kHz float array yourself (stdlib `wave` + numpy), feed
  that array to ASR, and require the sheet line back. Tiny models mishear word endings
  ("tried"→"try") often enough to false-trip a lyric gate and their word times are too
  coarse for warp anchors: use tiny only as a screen, gate with base, re-check any
  borderline ratio with a larger model before rejecting a take, and re-ASR accepted
  singing takes (base, beam 5) for the final anchor word times. Feeding the decoded
  array bypasses bundled-decoder breakage entirely.
- **Run `scripts/validate_plan.py <plan> <takes_dir> --end <song_seconds>` before every
  build.** It fails any take file used twice and any slot whose pieces do not span it:
  one distinct take per shot is a planning constraint to satisfy *before* firing (generate
  enough distinct takes), never a reuse discovered at assembly.
- **Grade every take and keep a ledger**: A sings the whole take, B opens late, C one short
  burst, F never opens or is off-model. Record the real usable window with the grade, and
  let the planner read that file — an F never enters a plan, a C only fills a slot that
  starts inside its burst.

## The identity pack outranks the wording

- **A prop in the pose bank beats the prompt.** When the performance bank was fired with a product gag (holding a tube, a jar, a card), every later take returns that prop in hand even though the new vehicle never names it — the conditioning frames show it, so the model reproduces it, and a cut built from those takes repeats one pose through the whole song. Name the replacement prop explicitly in the first sentence ("he grips a microphone in one hand at chest height") AND remove the gag plates from the castable pool; the prompt alone changes the take but not the bank. Check a new take's frame for the old prop before it enters the plan.
- **Singing and identity fail independently.** A take can sing the whole line and come back
  with the wrong grooming, or hold the model perfectly and never open its mouth. Both are
  fails, and neither predicts the other — a volley where every take sang can still come back
  half off-model. Grade both axes on every take.
- **Text-only is not a guarantee, it is a much better bet.** It restored an on-model
  character where conditioning had drifted all production, but across a volley it still
  returned hair on roughly a third of fires while singing well. When that happens the next
  test is image-conditioning on the *approved on-model* still — conditioning repairs drift,
  so long as the still no longer contradicts the block.
- **The conditioning still wins every argument with the prompt.** If the written canon says
  bald and the pack carries curly hair, every take comes back with hair and reads as drift —
  the prompt was never the bug.
- So **verify the pack against the canon by eye before the first fire**, and fix the pack,
  not the adjectives. Re-wording an identity block against a contradicting still reproduces
  the same take.
- **Verify each plate at the frame that becomes frame 1**, not the take it came from. Sample
  0.3 / 1.5 / 2.8 / 4.4 s of the source take and demand one frame that passes **all** the
  tests — art style, on-model, mouth closed — plus head-and-chest framing. Style is a plate
  gate in its own right: a frame can be bald with the mouth shut and still come from a
  photoreal render, and it will drag the whole downstream set with it. A grade-A take can
  contain no usable plate frame, a tail frame often carries the drift that appeared late in
  the take, and one bad plate fails every take that draws it. When no frame passes, build
  the plate (text-only, mouth-closed vehicle for that room, look block in) instead of cutting
  a compromise.
- Grooming a still to match the canon rarely works: cropping hair out of frame slices the
  skull and leaves curls at the edge, and inpainting the hair out tends to match the
  background and mask the whole frame. Do not ship either.
- **Text-only generation rebuilds the pack.** Firing with no reference image and the full
  identity block returned an on-model character (correct grooming, mustache, wardrobe,
  mouth open on the word) on the first try, where image-conditioned takes had drifted for
  the whole production. When the pack is off-model, change the input class — text-only for
  singing takes — and take the approved frame from that take as the new pack.
- **Then go straight back to plate conditioning.** Text-only is a one-shot pack rebuild, not
  a production class. The moment an on-model frame exists, the volley resumes as i2v from
  that plate: every take fired text-only after the pack was fixed throws away the anchor and
  buys the same drift back at the same rate.

## Prove the input class before blaming the model

- **Log the mode, the ref URL and the ref hash on every take, and read them back from the
  server.** A runner that stamps a fixed `input_class` on every entry, or records
  `inputs: []` regardless, destroys the only variable that explains the result: identity
  drift on a text-only take is expected, and the same drift on an i2v take means the pack is
  wrong.
- After submit, `GET /api/jobs/{id}` and confirm `mode` and `ref_image_url` on the job record
  itself. No echoed ref means the take is text-only whatever the script intended.
- **The i2v reference must be a still IMAGE.** Handing the lane a staged `.mp4` as `ref`
  returns `400 Bad Request` on every retry — the loop burns its whole allowance looking like
  an outage. Point `ref` at the staged PNG (`_stage_<plate>_<lens>.png`), never the take file
  the plate was cut from.
- **A mouth in frame can be articulating a voice that is not yours.** Prompted takes invent
  their own audio and their lips follow it; when the cut still reads unsynced after every
  payload and in-point fix, the remaining routes are audio-driven mouth repaint or a lane
  that takes the song as input — see `references/timing-likeness-transport.md` §8 before
  promising sync you cannot deliver.
- **Read the references before re-deriving them.** This file,
  `references/identity-across-shots.md` and the repo's `video-api-lab/IMAGE_REF_PLAYBOOK.md`
  already carry the mic trap, the landscape rule, the text-only hair rate and "words alone do
  not anchor a character". When a session finds itself discovering one of those mid-volley,
  stop firing and follow the reference instead of writing the finding up as new.

## Freeze tails are a material property

- Free-tier 5 s takes commonly freeze for the back half: measured static spans of 2.4–3.4 s
  in a 5.28 s clip, and the master inherited dozens of freeze events.
- Measure every take (`freezedetect=n=0.003:d=0.25`), store the spans per take, and choose
  in-points by **moving coverage**, not by file duration. Size a slot to the take's usable
  span; a window that fits the file but sits in a frozen stretch ships still frames.

## When the take does not sing — the ladder

- One axis per re-fire: (1) strengthen the payload — line quoted twice, timed window,
  articulation clause; (2) strip the competition — business off the vocal window, singer +
  mic, camera named as its own channel — a slow push-in with duration (never "steady", "locked-off" or "static": stillness words freeze the body into a mouth-flap take); (3) tighten framing by exclusion; (4) **change the input class** — text-only instead
  of conditioned; (5) restage the line; (6) retire the slot to a cutaway or visual form and
  let the song and subtitles carry it. Two denied rerolls retire the slot: never warp a take
  that never opens its mouth.

## A real name inside the lyric

A real person's name in a prompt is the measured refusal trigger, and a lyric can contain
one. Do not fire that line as a singing take — stage the word on a cutaway, a graphic or a
reaction. It still lands in the song and the subtitles; the mouth in frame is not singing it.
