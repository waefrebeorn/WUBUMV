# Hard rules for a music video that will not be rejected

These are the rules that cost the most to learn. They apply to every MV, before any
take is fired and before anything is called finished.

## Five checks that would have prevented the worst builds

1. **Look at the approved character sheet image with vision before authoring identity text.**
   The sheet is canon; a design note, docstring, filename or prompt constant is a claim to
   verify. A canon line saying "completely bald" outlived the approved sheet (thick curly
   black hair, button shirt, green trousers, gold rings) and every take conditioned on a bald
   plate was the wrong character while grading as "on model".
   **Turn the sheet into two files and reuse them every MV:** `MODEL_SPEC_<character>.md`,
   written from head / torso / full-figure crops (hair shape and hairline, facial hair, brows,
   eyes, nose, skin tone, every garment with colour and construction, jewellery, art style),
   and `ON_MODEL_QC.md`, the procedure — three frames per take, head-crop first, identity
   graded before performance on an A/B/C/F scale with the usable window recorded, taxonomy
   BALD / HAT / SHIRT / STYLE-3D / LIGHT-SKIN / MIC-MISSING / MOUTH-CLOSED. Judge frames at
   ≥430 px: a hairline vanishes at 260 px and a mic shadow reads as hair. Identity, motion
   and mouth are three separate axes — a take can sing perfectly and be the wrong man.
   `scripts/qc_sheet.py` does the mechanical part: `--frames 1.0,3.6 takes/*.mp4` tiles a
   per-take sheet, `--master <mp4> --count 12` samples the finished cut, and every frame
   prints mean/stddev with a FLAT flag so a runtime built from solid-colour cards announces
   itself in the same pass as the visual review (`python scripts/qc_sheet.py --help`).
2. **Never fill runtime with type cards, gradients or solid colour.** With thin footage,
   repeat performance shots with new framings and in-points and say plainly that footage is
   repeating; cards read to the user as "solid brown with subtitles" — i.e. no video.
3. **Watch the encoded deliverable yourself at ≥460 px and probe its bytes before describing
   it.** The chat ceiling is ~20 MB; land under ~18 MB or the relay refuses it and the reply
   that called it attached is a false delivery report.
4. **Capture the app's own network request before diagnosing any refusal** (below and in
   `references/loremotion-backend-transport.md`).
5. **Grade every take on identity, performance and motion together**, from frames you have
   looked at — grading mouth-openness alone is how a volley of ventriloquist dummies ships.
6. **A cold tile audit that fails the blandness budget is a can, not a
   ship-with-caveats, and crops do not cure it.** If the sampled master
   still reads as one framing / one room, quarantine every cut artifact
   (masters, previews, drafts) out of the project root in the same pass;
   when the user then says delete, purge the quarantine in that pass and
   confirm zero artifacts remain at the root. Reframing/cropping a
   one-framing bank does not create locations — the remedy is new
   generation in genuinely different framings/locations, gated before
   any reassembly.
**A disclosed flaw is a reject, never a ship.** "Disclosed" in the ledger does not
   soften a user-facing defect: wrong person/shirt on screen, mouth open when not
   singing, a warp interval outside the usable band, a frozen/pucker-locked stretch,
   or a third hand are all hard rejects. A build containing any of them is not
   deliverable whatever the notes say; quarantine the artifact and rebuild. The only
   exception that survives: a single garbled word (proper noun / final word) with
   every other word matching the sheet and the mouth articulating — log it, let
   karaoke carry the word, and never split this difference for a garbled phrase.
  Never for the slot's distinctive word: a garbled distinctive word rejects
  even when overlap passes (`references/canon-audit.md`).
7. **Identity is graded before performance, on head-crops ≥430px, and it outranks
   everything.** A take singing perfectly in the wrong shirt (white instead of the
   sheet's yellow), wrong skin, missing mustache, or the wrong person entirely is F
   and never enters a plan — including "only from behind" driver/passenger shots: if
   a second person who is not the cast character is visible at all, the shot is out,
   because the user judges the video and sees a stranger. People-free places are the
   only safe cover for non-singing spans. When a plate conditions the wrong man
   despite a correct prompt, quarantine the PLATE, not just the take — the plate
   outranks adjectives, so refire from a verified on-model frame and rename the bad
   plate so nothing conditions on it again.
8. **Resume chaining means chaining from the previous TAKE'S OWN frame.** Input for
   take N+1 is a good moving, mouth-open frame cut from accepted take N itself —
   never a lookalike plate from an older take (that yields a jump cut: same identity,
   new framing/pose). The prompt first describes that exact frame (framing, pose,
   hands, mic, background), locks camera/composition/light, says "hold this
   composition for the opening moment", then describes only what happens next.
   Re-anchor identity to the master sheet every 3–4 shots; never chain from an
   unapproved take. Verify the seam side-by-side before assembly: framing/pose/mic/
   background must continue — a gaze/mouth micro-pop masked by motion is acceptable,
   a framing jump means re-cut the plate.
9. **A slot may only use a take's MOVING spans.** Measure every take with
   freezedetect and store the moving spans in state beside the trims; anchors,
   heads and tails must sit inside moving spans, and a freeze run ≥0.5s inside a
   slot is a reject-or-trim. Beware the mouth-flap trap: "static camera, minimal
   movement" language returns a frozen torso with only the mouth cycling — name
   continuous purposeful motion instead (sway on the beat, head nods, gesture
   changes), give each chained link a pose/gesture change, and size slots to
   moving coverage, never file duration. A third hand or arm-through-body frame
   anywhere in the shipped span rejects that span (trim it out or refire).
10. **Pacing is a plan gate, not an audit footnote.** No shot under 2.0s except ≤2
    section-turn punctuation shots; median shot ≥4s target (hard floor 2.5s); cuts
    happen because the camera/action changes, at phrase/section turns — never one
    cut per lyric group. A cut every ~2s reads as a jittery slideshow no matter how
    clean each take is. Merge groups into performance phrases first (location/
    action continuity), then chain takes inside each phrase so the picture moves
    continuously through it. Study averages (~4.8s/shot, 25–50 shots per song)
    confirm the shape; the house law is stricter than the field's.

## Master audio

- The song is the delivered master file, and its **measured duration is the timeline**.
  Never build a cut from a trailer, a TikTok clip, a promo edit or any concatenation of
  clips — those are sections stitched in the wrong order and the cut will "skip around".
- Convert the delivered file once to 16 kHz mono WAV and keep it; measure tempo, beat
  period, phase and word timings from that file only.
- **Word times come from forced alignment of the sheet onto the audio, never from spreading
  each line's words evenly across the line's span.** Even spreading invents onsets — every
  word inside a line gets an identical duration — so cuts and karaoke highlights land on
  times nobody sings. Separate the vocal stem first and align on that; clamp the result
  monotonic. Method and ceilings: `references/sheet-timing-and-karaoke.md`.
- If the delivered audio is a different length than expected, stop and reconcile before
  design. A 45 s timeline for a 113 s song is not a style choice, it is a wrong file.
- **Never shorten the song to fit the footage, the scene count or a tidy slot grid.** The
  full track is the deliverable; when the timeline outruns the take budget, add pieces and
  reuse approved shots, never truncate the audio. A short cut reads as a rough cut of a
  finished song and is rejected outright.

## Cohesion — one action, few cuts

- One location, one recurring action, one direction of travel for the whole video. Every
  shot continues the previous action; no shot restarts the world.
- Cut count follows the song's sections, not the beat grid: at the free 5 s ceiling expect
  one shot per 5 s and nothing more. Dozens of decorative cuts read as "random montage".
- **Place cuts on measured lyric-line onsets, not on equal time divisions.** Slicing a
  112.85 s track into 26 equal 4.34 s slots lands cuts mid-phrase and reads arbitrary.
  Build boundaries from the line list: merge consecutive lines until the shot reaches
  ~3–4.5 s, cut at the next line's onset, and split any slot above the take ceiling into
  equal sub-slots carrying different takes. A two-minute song settles around 20–35 pieces;
  under ~2.5 s a shot is a flash, not a beat. **Placing a cut at every FA/lyric group
  onset is the same failure in miniature**: 99 scenes with median 1.88s was rejected as
  choppy random cutting even though every cut sat on a measured onset. Merge first,
  cut at turns, chain inside the phrase.
- Each shot must differ from the others in lens, height or framing — otherwise the video is
  the same picture repeated.
- **One subject in one montage/cutaway style appears exactly once in the whole video.**
  A mid-take cut to a lyric-useful cutaway is a legitimate salvage for a failing line only
  when the cut is smooth (matched pose/screen direction, no jitter or nausea), holds at
  least ~1.5s to read, and stages the words sounding. If that subject returns later, it
  needs a completely new shot style — repeating the same subject+style is the stale-
  montage failure, and reusing footage across slots is the jitter failure. Log each
  cutaway's subject+style in the plan so the one-time rule is auditable.
- Escalate a single visual idea (one material, one colour, one change of state). Never
  restart unrelated spectacle per scene.

## Stage direction in the prompt

- Every named subject carries facing and travel in round brackets after its name, and
  tracking shots name the camera's relationship to that travel. "Seen from behind, backs
  to camera" for follow shots; "backward-tracking camera" for a subject walking at a
  frontal lens. Without the phrase the model animates people walking backward.
- The reference image binds the **framing** as well as the face: a medium close-up plate
  only ever returns medium close-ups. To shoot wide, low or from behind, cut a plate of
  that size and angle out of an approved take and bind that.
- **Bind a plate that is already doing the action.** The plate carries the subject's state,
  not just their identity: a chest-up plate of a man standing keeps him standing however
  the prompt asks him to walk, and an open-mouth plate freezes the mouth open. Cut the plate
  from a take that already performs the beat — a walking frame for a walk, a closed-mouth
  frame for a song — then let the prompt direct it. Rerolling the wording without changing
  the plate reproduces the same miss.
- Anything visible in the plate is in every frame — crop shoulders, rails and car edges
  out before binding.
- **The approved character sheet image is the only canon. Look at it with your own eyes
  before the first fire.** Identity written in a design note, a docstring or a prompt
  constant is a claim, not a source — a canon line saying "completely bald" survived weeks
  after the approved sheet showed thick curly black hair, button shirt and gold rings, and
  every take conditioned on a bald plate was off-model while being graded "on model".
  Filenames lie too: a plate named `..._bald_APPROVED.png` is not approval, and a file you
  named `APPROVED` yourself is still just a file. Read the sheet, write the identity block
  from what you see (hair, shirt, trousers, jewellery), then confirm the plate shows that
  same person.
- **Check the conditioning pack against that sheet before the first fire.** The still
  outranks the prompt every time: a pack showing the wrong head returns the wrong head on
  every take and reads as drift, no matter how the identity block is worded. Fix the pack,
  not the adjectives, and rename or quarantine a bad plate so nothing conditions on it again.
  When the pack is off-model, fire **text-only** and take the approved frame from that take
  as the new pack — cropping or inpainting grooming off a still does not work.

## Vocal windows

- A sung line's window is its first word to its last. The singer is on screen, facing
  camera, no wider than a medium close-up, mouth clear.
- Put events, reveals and camera moves before the first word or after the last. Stacking an
  event on the line makes the model play the event instead of the lyric.
- Write the exact words in the dialogue tag plus the local onset; "sings to camera" is not
  a timing instruction and produces a closed mouth.
- **A singing prompt carries the payload, not a scene description.** Quote the lyric line at
  least twice, state the timed performance window, add the articulation clause (clear open
  mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still
  mouth), write the mouth's state for every second including the silent tail, open the take
  mid-performance on frame 0, and put a microphone in his hands. Business goes before the
  first word or after the last, never on the vocal window. Full anatomy:
  `references/singing-takes.md`.
- **A take's usable window is its SUNG span, not its file span.** Planning a fixed window
  off each take's start produced a cut where three of twelve sampled frames sat on a closed
  mouth under a caption: the window had wandered into a breath beat between phrases. Cut
  each take to the span that actually performs the line (open-mouth in, open-mouth out) and
  store that window in the ledger; a slot that starts in the breath is a mouth-lie even when
  the picture and identity are perfect.
- **Audit the finished master by sampling every lyric line onset (+0.3 s) and counting
  mouth state.** The count is the verdict: a build whose onsets are mostly closed mouths or
  backs of heads is a screensaver and gets rebuilt, not polished. Judge sealed-closed
  cells by phoneme before ordering refires: resample flagged cells at +0.12/+0.25/+0.40s —
  a sealed mouth at a bilabial onset (/m/, /b/, /p/) that opens by +0.12s is correct
  articulation, and a mouth sealed only after the final word (under the next visual slot)
  is the correct non-singing state; sealed persisting through vowels or into the next
  sung words is a mouth-lie. Count puckers (small round o) and parted teeth-grins as
  articulating, sealed lip line only as closed — define states identically in every audit pass.
- At plan level, flag every slot **LIP** or **VISUAL** before firing. A LIP slot's window
  must sit inside one singing take whose measured line span covers it; a caption line that
  plays over a closed mouth is a rejection even when the picture is right. VISUAL slots
  carry no mouth and may cut anywhere quiet. Slot grids built only from the duration cap
  put hooks on closed mouths — align the LIP slots to complete phrases first, then fill the
  gaps with VISUAL shots.
- Generated scene audio is discarded at assembly. The mouth is judged on the take's own
  audio by transcribing it: a take that returns the line is a usable mouth; a silent take
  or one that returns other words is not.

## Frozen frames

- Free-tier takes freeze for the back half — measured 2.4–3.4 s of static inside a 5.28 s
  clip. Measure every take (`freezedetect=n=0.003:d=0.25`), store the spans per take, and
  pick in-points by **moving coverage**, not by file duration; size each slot to the take's
  usable span. A master with freeze events fails the pacing gate however good the shots are.
- **"Static camera / minimal movement" prompt language manufactures mouth-flap takes:**
  the body freezes pixel-identical while only mouth/eyes cycle. Name continuous motion
  (sway on the beat, head nods, chest rises, gesture changes per phrase) and verify on
  the take sheet that the torso/head/hands actually move; a take whose body is a held
  cel is usable only inside its moving spans, and freeze runs ≥0.5s inside a slot are
  reject-or-trim, never shipped and noted.

## Never time-stretch
- The song is never stretched, peaked or nudged. Cut the picture to the song; trim a shot
  or cover the hold, never re-time the master.
- Warping the picture per word is allowed only when the take's words match the song's words and the compression stays inside the cap; otherwise shoot a take whose natural line length matches the song line. When the user sets an explicit outer speed bound (speed up to 3× fine, 4× too much; slow to 0.5× fine, 0.25× too much), that bound replaces the default cap: a take inside it whose only failing axis was pace is a warp/trim candidate, not a refire — re-grade the rejected inventory against the new band (script the folder, sort by span ratio) before firing anything new. Speed never rescues fabricated words or a non-articulating mouth.

### The repair is a warp, never a repaint

- **Masking or repainting a mouth is rejected on this channel.** A build that swapped the lower face and regenerated lips against the song's audio was refused outright; do not propose it again and do not spend a build on it. The sanctioned repair is retiming the take's own performance onto the song with `tools/c11_tsm` (M7 map), letting that tool's squeeze guard decide which lines can sync and which cut away to a cover. Mechanics, guard semantics and word-pairing rules: `references/timing-a-cut-to-the-song.md`.
- **An instrumental span carries no singing mouth.** Pre-vocal intro, breaks and outro are filled with non-singing material (mine exterior, pickaxe/brow-wipe, ore cart, piano, dust burst). A mouth moving where nothing is being sung reads as garbage, and the fix is material choice — not a trim, not a caption.
- **Do not solve sync by cutting faster.** Hold the takes that actually perform and merge same-take placements into long holds; a ~2 s median means one synced clip per lyric line was cut in, which the user reads as choppy regardless of how correct each cut is.

## Deliverable

- "Done" means an attachment the user can play, in the same message. A prose description of
  a finished file is not delivery.
- **Watch the file you are about to send, with your own eyes, before describing it.** Pull
  frames from the encoded deliverable at ≥460 px and look at them. Gates count shots and
  freeze events; they cannot see that sixty percent of the runtime is typography or that
  every shot is the same talking head. The user judges the video, so the last check before
  sending is a viewing, not a table of PASS lines.
- **One `MEDIA:` per reply when the payload is a video.** A reply carrying the mp4 and a
  contact-sheet PNG delivers only the image — the user reports "this is an image" and the
  video never arrives. Send the video alone; put any stills in a separate message or not
  at all. **On Telegram, send a plain absolute path as its own line in the reply text**
  (no `MEDIA:` tag, never in backticks or a code block — the gateway extracts plain paths
  and uploads them natively; a tagged or fenced path can arrive as bare text or crash the
  gateway). Confirm the send returned a success handle before claiming delivery.
- **The chat ceiling is 20 MB, measured — not 50.** Encode the delivery copy to land under
  ~18 MB and probe its byte size *before* writing a word about it. A 29 MB "preview" is
  refused by the relay, nothing arrives, and the reply that described it as attached is a
  false delivery report the user experiences as being shown nothing.
- **Budget the bitrate from the ceiling, not from habit:** for a 113 s song, 18 MB total is
  ~1,338 kbps, so ~1,140 kbps of video after a 194 kbps audio track. Check the arithmetic
  before choosing CRF.
- Confirm the encode by probing it (duration, frame count, size) before sending, and keep
  the full-quality master in `masters/` for the archive.
- **Assert the caption track spans the master before muxing.** A burned ASS built for one
  edit silently ends at its last line, so a caption file made for a 45 s cut leaves two
  thirds of a 112 s video unlyriced and the build reports success. Read the last
  `Dialogue:` end time, compare it to the master duration, and rebuild from the song's own
  timing file when they disagree. `kinetic_ass.py` wants `{word, start, end, line}` —
  convert the timing file's `{w, s, e}` shape rather than re-transcribing.

## Master gate — numbers, not impressions

- Spec: 1280×720, 24 fps, h264 **CRF 18**, AAC 48 kHz ~192 kbps, faststart; never MP3 audio
  inside an MP4.
- Probe: frame count exact to the plan, `start_time` 0 on both streams, video and audio
  durations equal within 2 ms, `freezedetect` **zero** events.
- **CRF-18 proof is a size differential**, not the encoder's own label: encode the same chain
  at CRF 23 and compare — 1.8–2.1× is the expected ratio. This ffmpeg writes `crf=23.0`
  into the x264 SEI string regardless of the requested rate, so the stamp proves nothing.
- Pacing law on the assembled cut: median shot ≥2.5 s, sub-1 s shots ≤5% and ≤8 total,
  sub-0.5 s shots zero, ≤15 segments in any 30 s window.
- Run it as a gate, not an eyeball: `musicvideo/tools/gate_master.py --master … --plan …
  --crf23 …` prints PASS/FAIL per check and exits non-zero on any failure. A build that
  fails any line is not deliverable, whatever it looks like.
- **A PASS is necessary, never sufficient.** The pacing law has no maximum-shot rule and it
  cannot see a repeated portrait: a 39 s type card passes median, sub-1 s and segments/30 s
  while being unwatchable. Cap shots (~5.5 s) in the planner, then look at one frame per
  shot as a contact sheet, and re-check any suspicious frame at ≥460 px before calling it a
  defect — a mic shadow reads as a hairline at 260 px.
- **A gate also shapes the prompt, and can hollow out what it does not measure.** A clause
  added to keep the face large enough for the identity check ("head and chest only, no legs,
  no shoes") removed the hands, the mic and the body, and produced a volley of static
  ventriloquist dummies that still passed every mouth check. Before hardening any vehicle
  around a measurable gate, re-read the craft rules for that shot type.
- Assembly mechanics that each cost a build — still clips rendered by duration instead of
  frame count, the two libass path messages, what actually clears `freezedetect`, coverage
  from framings — are in `references/master-assembly-gates.md`.

## Report only what you read back

- Every claim in a status message is a measurement, not a memory. Before writing "the queue
  is running", poll the process; before "cancelled", `GET` the job and require `404`; before
  "N of N passed", check that each verdict names a file that exists and that every scene has
  a verdict at all. An ambiguous API reply (`{}`, a bare `200`) is **not** confirmation.
- **Read the log's own words, and make them true.** A runner that prints
  `submitting (via page)` while calling the HTTP client produces a log that contradicts the
  code; that is how a correct fix gets reported as unverified and a wrong one gets reported
  as working. Keep the label generated from the path actually taken.
- **Count verdicts, not files.** A take landing on disk is not a scene passing QC: landed
  takes can sit unjudged while the summary counts them as done. Judge the newest takes in
  the same pass that reports them, or say plainly which of them are still uninspected.
- When a correction lands mid-report, state it as a correction (what was claimed, what is
  true, what changed) rather than quietly re-summarising — the user tracks the difference
  and a silent revision reads as a second lie.

## Use the repos before writing anything new

- WUBUMV already carries the tooling: `tools/tempo-energy/analyze_tempo_energy.py` for
  tempo, `tools/visual-forms/kinetic_ass.py` for kinetic captions, `tools/lyrics/` for the
  word grid method, and a per-project `work/assembly_build.py` for PCHIP assembly.
  Read and adapt those; a hand-rolled equivalent will be worse and will be rejected.
- Project record follows the repo layout: `MV_PREPRO_MV-<n>.md`, `LYRIC_TIMELINE.md`,
  `TAKE_HISTORY.md`, `REFERENCE_STACK.md`, `CUTLIST.md`, `GATE_LOG.md`, `takes/` named
  `mv<n>_s<scene>_t<take>.mp4`, `work/vehicles/<mv>_s<scene>_vehicle.txt`, `masters/`.
  Check the next free MV number against the network's musicvideo folder before naming.

## When the user rejects an artifact

- **"Delete it" means purge the artifact and every file derived from it, in one pass.**
  When the user calls a source file garbage, the deletion set is that file plus everything
  built on it — transcripts/timings made from it, plans, caption files, segment trees,
  masters, provenance records — not just the file they pointed at. Leaving derived work
  behind means the rejected thing resurfaces in the next build and the same argument
  repeats.
- **Salvage only what they name, and say what you kept.** If the instruction also says to
  reuse part of it ("use its videos for b-roll or whatever"), move those pieces somewhere
  purposeful, list them, and report the split explicitly: N files deleted, N moved, what
  the kept pieces actually contain. Say plainly when the kept material does not match the
  cast or format it was offered for, so the user can overrule with facts.
- **Check what you are deleting against its own measured properties, not its folder name.**
  Probe duration, resolution and stream list before deciding a file is disposable; a folder
  called `track_audio` held both the rejected excerpts and usable picture clips.

## The user's approval settles the frame

- Once the user looks at a take and says it is fine, that judgement is final: do not
  re-open identity, likeness or framing on approved frames, and do not spend the next turn
  arguing the wide-shot face is off-model. Spend the judgement on what still breaks the
  cut — staging misses, wrong line, missing action, bad delivery.
- A refire already in flight when approval lands is a spare, not a correction. Let it
  finish as an optional variant or cancel it; never rebuild an approved slot on your own
  read.

## Research before assuming

- Every blocker gets a lookup before a guess: provider docs for a syntax or limit, the
  repo for an existing tool, the skill library for prior art. Assumptions about a model's
  behaviour, a duration cap or an API field are the most expensive thing to be wrong about.
- **A refusal's wording is not its cause, and the first suspect is the URL.**
  `403 captcha_failed` covers a wrong host, a stale token, a dead reference URL and a missing
  cookie alike. Capture the app's own request over CDP (`Network.requestWillBeSent` while
  clicking its Generate button) and compare host **and** path with what you are calling;
  posting at the API host found in the bundle produced hours of "the account is rate-limited"
  while the site's same-origin endpoint was answering `429 ... (limit 2)` normally. Probe one
  axis at a time only after the host matches.
- **Verify a document exists at its URL before depending on it.** "Committed" can mean a
  local commit that never pushed; fetch the raw file (or list the directory) and check the
  bytes before quoting a playbook you have not actually read.
