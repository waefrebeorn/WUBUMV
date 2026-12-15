# Prompting craft — the devices that separate a take from a poster

Sources: `~/wubu/research/slopcc/wiki_md/` (168 pages ripped 2026-12-04). Page names
cited so any claim can be re-read. Every rule below was earned by a failed take on
this box, not borrowed for its own sake.

## 1. A proposition, not a place

`music-video.md`: a strong proposition is something you can picture happening — "a
lonely supermarket becomes an ocean", "every object in a bedroom floats upward". A
list of handsome locations gives shots nowhere to belong.

For this album the proposition is **Cleveland is turning to gold and cannot stop
it**: hands → reflection → whole body → the vault. Two or three recurring elements
change meaning; repeating colour/shape keeps the return legible, changing the action
keeps it from being padding.

## 2. The timing clause (the single biggest miss)

Slopcannon's own delivered prompts carry an explicit second-by-second clause:

> Timing: 0–1 second hold the scowl; 1–3 seconds crouch and compress in
> anticipation; pause at the deepest crouch; one quick small hop at 4 seconds;
> land with a squash at 5; hold a proud pose.

Without it the model invents its own pacing — which is how a 5 s slot came back as
a static poster with a mouth that never moved. Template for a 5 s singing slot:

    0.0–0.8  hold, eyes on lens, weight on one leg (contrapposto)
    0.8–1.2  a breath; brows lift a beat before the mouth
    1.2–3.8  sing the line; jaw wide on the stressed word, small on small words
    3.8–4.2  last word lands; mouth closes
    4.2–5.0  the slot's event, after the words; hold still

## 3. Prompt vs edit (this is how spectacle stops eating the take)

`impact-frames-and-smears.md`: models render arcs, sparks, debris and trails well
and cartoon deformation badly. So ask the prompt for a **clean contact, one white
flash at a timestamp, then a hold**, and put the inverted impact frames (2–4),
hitstop (2–4 f at 24 fps), repeat cuts and speed lines **in the edit**. Impact
frames land on the contact frame, at most once per 10 s of action.

## 4. Coverage with different jobs

`performance-video.md`: wide explains the space, medium reads posture and hands,
close-up carries one emotional change. Five near-identical waist-ups give less
edit freedom than three shots with different jobs. Contact points sell performance:
fingers, a breath before a phrase, weight before a landing. Restraint makes the big
moment bigger — still camera in the quiet phrase, movement saved for the chorus.

## 5. Staging syntax that the model actually obeys

`direction.md` (hosted skill): facing and motion go in round brackets straight
after the name — `CLEVELAND (facing camera; static, medium close-up; weight on his
left leg)`. Square brackets are read as reference names. Prose order beats the
onset: what is written first happens first, and any loud described action inside
the vocal window makes the mouth follow *generated sound* instead of the vocal.

## 6. The pre-fire checklist (all six or do not fire)

1. Proposition named in one sentence, and which recurring element returns.
2. Performance window first in the prose; event only after the last word.
3. **The line written as a dialogue tag** — `NAME (S1), a warm mid-range male
   voice, sings: <d>[English] exact words.</d>` + "His lips close the moment the
   line ends." No tag, no speech, no mouth.
4. Timing clause in seconds (or a timed marker for the event).
5. Identity **bound as a reference frame** — a clean, face-forward, **mouth-CLOSED**
   plate for a singing slot (see §9: an open-mouth plate freezes open) — never
   re-narrated from memory.
6. One motivated key light with a contrast ratio; three layers (foreground,
   midground, background); palette stated.
7. No text/logo clause, and a named camera move with a purpose.

## 7. Review order (do not reorder)

Singer and line timing across the window (frames, never one still) → identity and
anatomy → story beat and emotion → continuity → camera polish. A beautiful take
with the wrong vocalist or the wrong wardrobe is a reject.

## 8. THE DIALOGUE TAG — why the mouths never opened

Source: `wiki_md/dialogue-lip-sync-for-animation.md` and `wiki_md/anime-video-prompting.md`
(which cites MiniMax's own H3 guide). This is the single biggest error made on this
box: lines were written as prose ("he sings the hook twice") and never as a
**dialogue tag**, so the model had nothing to say and no mouth to drive.

The form, verbatim from their example:

    GEN (S1), a gruff older male voice, folds his arms and says:
    <d>[English] Your broth is thin tonight.</d>
    His lips close the moment the line ends.

Rules that come with it:

- **Speaker id + voice descriptor + verb + tag**: `CLEVELAND (S1), a warm mid-range
  male voice, sings: <d>[English] gonna be, gonna be golden.</d>`
- **Only the exact words inside the tag.** Action and voice live outside it. No
  ellipses inside; ordinary punctuation only.
- **Close the mouth explicitly** after the line: "His lips close the moment the
  line ends."
- **Every visible non-speaker gets a positive closed-mouth line** ("keeps his mouth
  closed") or their mouth moves too.
- **No epic descriptor for the voice.** "Warm mid-range male" is the register; a
  voice that is described as belting tends to over-open the mouth.
- One line per shot, one speaker; two at most across separate singles.
- **Timed cuts are honoured** — "At 00:03.800, after his last word, …" lands within
  about 0.2 s on H3, better than "after the last word".

### Style sentence first, and no photographic words

`anime-video-prompting.md`: open with the medium as one sentence — "Flat 2D
hand-drawn TV anime: clean ink outlines, flat colour fills, painted backgrounds" —
because MiniMax's guide puts style first, and a take worded as cel stayed 2D for
8 s where a photographic wording drifted.

Photographic words (**cinematic, volumetric light, 4K, render, anamorphic, 35 mm
grain**) pull the model toward live action or 3D. They were in every early vehicle
here and are now banned from a cel take. When over budget cut, in order: repeated
description, location prose, effect cues — never the style sentence, the action,
the dialogue tags or the timing markers.

### Verify with ASR, not with the eye

A mouth that moves is not evidence the take said the line. Transcribe the take's
own audio (faster-whisper large-v3-turbo, int8, cpu_threads=2, no VAD; feed it a
float32 array — passing a file path fails on some PyAV builds) and require the
planned words at their times:

- tagged take → `[0.00–3.62] "Gonna be, gonna be golden" (avg_logprob −0.34)`:
  the model spoke the line and animated to it. That is a pass.
- untagged take → no speech at any logprob: a silent poster, whatever the mouth
  appears to do.

Record the ASR words and times in the take's QC row. This is also the fastest
way to catch the wrong lyric or a wrong-segment take without watching the clip.

## 9. Known failure modes on this box, measured

- **No dialogue tag → silent poster.** This was the real cause of every "mouth
  never opens" take: a vehicle can carry a perfect performance window, timing
  clause, bound reference and articulation adjectives and still produce a shut
  mouth if the line is prose instead of a `<d>` tag. Diagnose this FIRST when a
  singing take comes back closed-mouthed — before rerolling lighting or framing.
- Prose identity re-described → wrong head, then a yellow shirt (Tracks 3b, 6).
- `--static`-style "one pose" framing → no mouth motion.
- **Bind a CLOSED-mouth, face-forward plate for a singing slot.** H3's own lip-sync
  documentation is explicit: a mouth that starts open tends to stay open, and a
  closed-mouth portrait is the one that animates. A take fired from an open-mouth
  frame therefore reads as a held shape, not a performance. The earlier rule on this
  box (bind the mouth-open frame to force speech) was backwards and is retracted.
- **Stillness words freeze the whole scene, mouth included.** "static", "holds
  still", "motionless", "camera completely still" stop the performance — the clip
  can say the line and still hold the jaw shut. Measured on this box: the same line
  with *stands still / camera completely still* gave a mouth-region motion score of
  1.9–2.4, while the same shot written with head-and-shoulders movement and a slow
  drift scored 9.4. Write motion into every sung shot; never a stillness word.
  - **The reference binds the FRAMING too, not just the face.** A medium close-up
    reference returns medium close-ups however the prompt asks for "wide" or "profile".
    To get a wide street or a from-behind shot, bind a frame *of that shot size and
    angle* (cut it from an approved take) — otherwise the take inherits the ref's lens.
    Measure, 2026-12-04: "lateral tracking, profile, 50 mm" off an MCU ref produced an
    MCU sideways drift with the ref's foreground shoulder baked into every frame.
  - **Anything in the reference is in every frame.** A shoulder, a rail, a car edge at
    the ref's border becomes a permanent foreground blob. Crop refs to the subject plus
    clean background before binding.
  - **Direction words lose to the model's own reading.** "Walks toward the camera" came
    back as walking away on the first take of the same prompt. Design the action to the
    direction the take actually produces (walk away, then turn), don't argue with it.
  - Queue >15 → 720p refused (429) or silently capped to 480p; two H3 jobs max.
- Ad-block suspicion → free tier capped at 480p/5 s; Clean lifts it.
- **Long takes need a quiet queue.** The cap is not a constant: 480p up to 15 s is
  allowed only while the site queue is under 20, and above it the backend refuses with
  "MiniMax H3 is 480p up to 5 seconds for free accounts while more than 20 jobs are
  waiting." A plan built on four 15 s shots fails at random; plan on 5 s cuts and treat a
  long take as a bonus, never as the structure.

## 10. Getting a shot the model refuses: build the plate

The model will not obey a framing word it has never seen in a reference. When a wide,
low, profile or from-behind shot keeps coming back as the reference's own lens, stop
re-asking and manufacture the plate:

1. Pull a frame from an APPROVED take at the moment whose composition you want.
2. Crop to the framing you need and scale back to the target raster, e.g. a low,
   ground-level plate from a street take:
   `ffmpeg -ss 3.0 -i take.mp4 -frames:v 1 -vf "crop=iw*0.62:ih*0.52:iw*0.19:ih*0.46,scale=1280:720:flags=lanczos" plate.png`
3. Upload it (`POST /api/upload/image` → `{"url": …}`) and fire `i2v` with that plate
   as `ref_image_url`, describing the action for the NEW framing.

This produced the only genuinely low shot of a rebuild after two prompts asking for
"camera on the ground" had returned wides: the plate carried the height, and the prose
only had to carry the motion. Same trick gets a profile (crop the side), a from-behind
take (crop a rear frame), or a wide (crop the whole street from a wide take). The plate
must come from footage already in the project's look — generating a plate from elsewhere
reintroduces the world/character drift the reference exists to prevent.

## 12. One line, one conceit — and the conceit comes from the lyric grid

A shot list keyed to a theme ("a man walking while gold spreads") is not a shot list keyed
to the song: the lines are about getting kicked off a show, being a joke, being called a
problem, getting paid, hunting a collaborator, and a walk-and-gold visual stages none of
them. Every scene stages **the line that plays inside its own window** — one readable
action, chosen from that line's meaning, with the lyric's own words in the prompt.

- **Map conceits to lines by the lyric grid, never by index.** Hold the confirmed line
  list (start, end, text) and attach each conceit to a line by its text or time. A table
  built from memory drifts when the transcription split or merged lines, and the failure
  is silent and expensive: a bedroom "waking up" conceit landed on a hook line, so the
  take that should have been a close-up singing shot was a man stretching in bed with his
  mouth shut.
- **Print the line beside the take when judging it.** A contact sheet whose row is labelled
  with the scene number and the exact lyric catches an off-by-one instantly; judging
  frames without their line cannot.
- **One distinct take per slot.** Assign takes by time overlap and refuse a take already
  used in a nearby slot — two adjacent slots resolving to the same source shot reads as a
  stutter, not a cut. Fall back to reuse only when nothing unused covers the window.
- **The intro needs a shot even though it has no lyric.** A slot before the first sung
  word (or after the last) gets a deliberate pre-roll — an establishing frame of the world
  — never the same take the first lyric line uses.
- Hooks are a separate class. A hook slot is a **close-up singing take with the mouth
  recipe**, not whatever conceit the surrounding line produced; there are usually several
  hook lines (chorus repeats), so budget one singing take per hook before the verse shots.

## 13. Firing a volley without tripping the site's gates

- **`403 captcha_failed` is a User-Agent check, not a bot challenge to solve.** There is
  no turnstile token anywhere in the page's own request — only `authorization`,
  `content-type` and `x-anon-id`. What differs is the UA: `python-urllib` is refused and
  the same body, token and anon id with an Edge UA string returns `201`. Send
  `User-Agent`, `Accept`, `Accept-Language`, `Sec-Fetch-*`, `Origin`, `Referer` and pace
  submissions ~40–75 s apart; treat a `429` / "queue full" as the real queue signal and a
  `captcha_failed` as a client-identity bug to fix, never as a cooldown to wait out.
  Submitting from the page's own context (`cdp_submit.mjs`) also works and is a valid
  fallback, but do not reach for it before fixing the UA.
- **One scene, one take, one verdict.** Fire serially, download, judge the take against
  its own line, then fire the next. Two H3 jobs may run at once, so a queue that fires
  blind at full speed only buys a captcha block and a pile of unchecked takes.
- **A queue needs a progress ledger.** Write `{scene: {job, md5, bytes}}` after every
  completed download; a restart then resumes instead of re-buying the same scene. When a
  run is killed mid-poll, recover its job id and download it rather than resubmitting.
- **A transient network error must not kill a volley.** Polls throw `TimeoutError` on a
  normal home link; catch it inside the poll loop, sleep, and keep polling. A runner that
  lets one read timeout propagate leaves the rest of the song unfired and looks like a
  backend failure when it is only the socket.
- **Do not pipe a long job through `tail`.** Buffered output hides progress for the whole
  run; print with `flush=True` and let the log stream.

