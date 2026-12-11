# MV-19 — "Confused NPC" — how it was made

## 1. The song

"Confused NPC" is a Suno track the user delivered on 2026-11-13 in a batch of five new tracks; MV-19 was fourth in that batch's build order. It is a comic loop song about a man who walks into a room and immediately forgets why: "I walked into the room and immediately forgot why / Just standing here / Like a confused NPC." The verses narrate the same failure in detail — he opens the door with the thing in his head, takes three steps, and the thing goes dead; later he checks the fridge, the floor, the closet and the door, still finds nothing, and decides he might as well leave and try it again.

There is no Suno prompt file in the project folder; the record does not say what prompt produced the song. The user's lyric sheet is saved verbatim as lyrics.txt. The track runs 153.600 seconds. It arrived as a vertical Suno render (track.mp4, 824×1464), which was kept as reference only; the master was built 16:9 from the decoded track.mp3.

## 2. Intake and analysis

Intake was verified by file hashes (track.mp4 and track.mp3, both 153.600s). No tempo was supplied, so it was measured:

- Tempo: 104.17 BPM. The in-house beat tracker produced 269 beats with a median beat interval of 0.5760s; an independent spectral-flux autocorrelation peaked sharply at the same 0.576s lag. The tracker's own tempo head read 103.0 BPM; the median beat interval governed.
- Accent map: 585 accents picked from the flux (95 strongest, then 160/192/138 in descending tiers). The first strong accent lands at 0.16s — the track starts hot, so frame 0 of the master already had to be moving.
- Lyric timeline: speech recognition (faster-whisper large-v3-turbo, no voice-activity detection, chunked at 60s with 2s overlaps) produced 239 words, which were aligned to the sheet's line sequence to build a grid of 48 performed lines, all matched. The performance differs from the sheet in ways that mattered: the second "What did I want" in the first pre-chorus is chopped across the chorus downbeat; the bridge sings "I had it" once, not twice as the sheet has it; and the post-chorus "forgot why" occurs exactly twice (word-verified at 56.20s and 61.20s) — an overlapping third segment in the raw recognition was a decode echo, not a third singing. Where performance and sheet disagreed, the performance governed the count and timing and the sheet governed the text.
- Energy: the verses sit around −3 to −4.5 dB, the pre-choruses dip, the choruses rise — and the loudest span of the whole track is the outro (140–150s), not the final chorus. The staging followed that read: the third chorus is the multiplication peak, and the outro is staged as warm acceptance at full energy.
- Structure read: the song is built as a loop — intro question, verse, blank pre-chorus, the hook stated three times, sparse post-chorus echoes, a check-montage verse, pre-chorus, a bigger chorus, a fragmented bridge, final chorus, outro echoes, and a 4.34s instrumental tail. Every chorus restates the same failure, and the plan took that literally.

## 3. The plan

The visual idea is the song's own loop made visible. The design family recorded at intake was a loop/reset world: one small apartment, held for the whole video, that quietly resets around him — on each section turn he is back at the doorway and the furniture is back on its marks, and he runs the same entrance again, worse. Coloured tape X marks on the floor are the room's spawn points; his standing spot, centre-room, is one of them.

- Form: photoreal live-action sung performance, shot-on-35mm look. 36 scenes were planned, one per line or line pair, each a different staged event; four scenes split in two during production (see section 4), for 40 in the finished cut.
- Cast: two people, one singer. KIT — a man in his early thirties, curly dark hair, round glasses, light stubble, rust-orange crewneck over a white t-shirt, dark jeans — sings all 48 lines. JUN — a woman in her early thirties, black bob with a fringe, oversized teal sweatshirt — is the roommate: she appears as a witness in four scenes and never sings; her mouth stays closed in every shot. This is a staging decision, disclosed in the gate log: the track carries one performed vocal, and KIT is staged as its singer throughout.
- Reference stills: three, generated and read back by eye before use — KIT's identity still, JUN's identity still, and a wide shot of the flat that fixes the room's geography (beige couch frame left, coffee table, warm floor lamp frame right, kitchenette and white fridge back left, entry door back right, tape X marks on the floor). The wide flat still is used for two-shots and respawn scenes; the solo stills carry everything else.
- Events include: a full turn scanning the room that lands him stopped dead on the X; walking his own entry steps backward to the door; counting exactly three giant steps on his fingers; a staring contest with his own reflection in the dark TV; a head-drop "reboot" on each "brain went blank"; the respawn — a hard cut back to the doorway in the entry pose; a camera placed inside the fridge for "checked the fridge"; a closet that contains one outfit, his exact sweater and jeans on a hanger; a front door that opens onto the same entry view again; furniture visibly sliding back onto its tape marks around him; three identical copies of him singing the final chorus in unison; and a closing shot where JUN joins him on a second tape X, they clink mugs, and the camera pulls back through the doorway as the door closes.
- Recurring pieces escalate rather than repeat: the reflection (staring contest, then a twin idle in sync, then the reflection desyncing), JUN's wave (ignored in the second pre-chorus; in the bridge she folds his empty hands closed), the standing freeze (camera orbits him, then his body loops, then three bodies desync), and the respawn (respawn, spawn pop, populated room, despawn).
- Event discipline: only one event came from the shared event library (the Count-Off, for the three-steps line); every other event was invented for this video and checked against the two previous videos' event lists so nothing repeated. A hand-drawn "?" that pops above his head at each freeze — one in the first chorus, two in the second, one above every copy in the third, one shared above both heads in the outro — is a post-production graphic, never generated inside a clip.

## 4. How it was made

Generation route: one prompt ("vehicle") per scene, written against the reference stills, fired first as a pilot and then in volleys of six or fewer. Every take was checked by running speech recognition over the take's own audio and comparing the words against the scene's lines (the word-match check), by a motion measurement on its frames, and by a full-resolution eye check for generated text.

- Pilot (3 takes: the opening turn, the chorus respawn, the idle cycle). Two of the three failed and taught the build its main lessons. The respawn take, conditioned on the wide flat still, had JUN standing unplanned at the edge of frame — the flat still carries her, so solo scenes either stage her on purpose or use KIT's solo still. The idle-cycle take's movement was too subtle (a 66-frame near-identical run): "standing" prompts need the idle motion described amplified, whole-body.
- Full generation: 41 video fires plus 3 image fires for the reference stack, in 9 volleys including a pickup volley. No rate-limit errors and no generator refusals occurred in the whole build.
- The recurring production problem was repeated lines. When a scene's prompt asked for the same short line twice, the generator tended to sing it once. The build's answer was not re-rolling: four scenes split in two, each half fired as its own scene with its own event — the blind snap / the self-remote (he points the TV remote at himself and presses), the shrug statue / the second shrug, the twin idle / the desync, the dusk seat / the empty hands.
- The hardest scene was the final chorus's populated room (S31), which needed three copies of KIT already in the room. Four takes failed: the generator produced four copies plus a long-haired male figure wearing JUN's teal sweatshirt; then the same wrong figure again; then a take with an internal cut to a four-man lineup; then two copies plus the teal figure wearing KIT's head, all frozen. The fifth take — copies already present, marching in place in unison on KIT's solo still — landed. The staging was changed to match how the video's world already works: the extra copies arrive on the edit itself, the same hard-cut reset used everywhere else.
- Assembly: the kept takes were cut and speed-adjusted phrase by phrase ("conform") into 93 chunks totalling exactly 3,686 frames, joined, probed, and encoded in a single pass. A post layer drawn over the top carries the word-by-word captions, the "?" motif, and the `~ WuBu ~` mark — no text was generated inside any clip. Where a take's sung phrase started late, mouth-closed material from the take's own tail was borrowed to fill the head of the scene so the phrase could start exactly on its song position; no footage repeats within any scene.

## 5. QC and problems

- Gates on the finished master: audio agreement against the track 0.99927 overall, worst 10-second window 0.99872. A frame-by-frame stillness enumeration found no near-identical run longer than 3 frames anywhere in the master. Every shipped sung take scored at least 0.89 on the word-match check (one take sings "open" for "opened"); all others scored 1.0, including both lines of every two-line take.
- Rejected takes and why: the pilot respawn (JUN leaked in from the wide still); the pilot idle cycle (movement too subtle); the first hallway-confession take (he plants still for 85 frames mid-line — the re-fire with continuous lean/step motion fixed it); the first fridge-interview take (a milk carton carried a clearly readable "Milk" label, failing the no-generated-text check, and the take also planted — the re-fire used plain unlabelled packaging and continuous scanning, and passed clean); the first shrug statue (two shrugs merged into one held shrug); the respawn's chorus-2 counterpart failed twice (first the two-copy staging never appeared and JUN leaked in again; then he strode in and planted for the line's whole back half) before the third take's continuous arc landed; the despawn's first take (the exiting copies drifted too slowly).
- Speed extremes, disclosed in the gate log rather than hidden: two word-level chunks of the pocket pat-down scene run at 2.144× and 2.016× — the take performs the chopped line at half the song's tempo, and the speed-up reads as frantic pocket-hunting, which is the scene's event. At the other end, the wordless opening settle of the final scene runs at 0.414×, below the usual half-speed floor: the take sings from its first frame, and the alternatives were a moving mouth over an instrumental span or reusing footage. The slow settle is the intended read for the acceptance scene.
- One kept flaw, disclosed: in the despawn scene, a wall poster behind the centre copy carries the legible word "closet" — about 10 pixels tall at master scale, invisible in motion, readable on a paused full-resolution frame. The scene had already failed once on motion and the take is otherwise exact, so it shipped with the flaw on record. Smaller set-dressing marks (an illegible sweater-tag mark, fridge-note squiggles, magazine masthead fragments) are noted in the gate log the same way.
- Several kept takes are near-still by design — the staring contest, the idle cycle, the wide two-shots, the extreme close-up chorus of selves. Each ships with a slow push-in applied at conform, and the master's stillness enumeration confirms none of them leaves a frozen run in the finished video.

## 6. Versions and verdict

- House master: masters/mv19_confused_npc_16x9.mp4 (md5 42877939…), 81.0 MB, 3,686 frames, 153.600s, 1280×720 at 24fps, CRF 18, AAC audio from the track, faststart. There is no superseded master for MV-19 — the assembly was a single pass and the first encode is the shipped one.
- Chat copy: masters/mv19_confused_npc_chat.mp4 (md5 b56d551f…), 46.1 MB, a bitrate-capped encode of the house master with the audio copied.
- Delivery: the delivered flag records delivery on 2026-11-14. The project folder does not contain a user verdict on MV-19 — the progress note ends at "awaiting parent delivery," and no verdict is recorded after it.

## 7. Where it shipped

The project record shows the build completed and delivered on 2026-11-14. It also records a later piece of housekeeping: a cleanup on 2026-11-16 deleted the local take files, and on 2026-11-17 every one of the 52 ledgered takes (40 kept, 12 rejected) was downloaded back from the media CDN and hash-checked against the take ledger — all matched, so the full take set survives on the CDN even though the local copies were deleted. No platform postings are recorded in the folder, and no holds or exclusions are recorded for MV-19 — the record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

All paths are inside the project folder in the wubutv-network musicvideo tree (MV-19_confused-npc/):

- `lyrics.txt` — the user's lyric sheet, verbatim.
- `AUDIO_ANALYSIS.md` — the measured tempo, accent map, performed-vs-sheet differences, and energy arc.
- `LYRIC_TIMELINE.md` — the 48-line performed grid with timings and section boundaries.
- `SCENE_PLAN.md` — all 40 scenes: spans, lines, the named event for each, and which reference still each prompt used.
- `ASSET_BOARD.md` — the production bible: concept, cast locks, identity wording pasted into prompts, the look, the "?" motif, and the forbidden list.
- `REFERENCE_STACK.md` — the three reference stills and the eye-check they passed.
- `work/vehicles/` — the prompt files: PILOT.md, TEMPLATE.md, and VOLLEY1–7.md (the volley files carry the later scenes and re-fires).
- `TAKE_HISTORY.md` — every take's verdict with its word-match score, motion measurement, and the reason for each rejection.
- `VOLLEY_PROGRESS.md` — volley-by-volley coverage as the build ran.
- `CUTLIST.md` — the finished cut, chunk by chunk: source window, song position, and speed for all 93 conform chunks.
- `GATE_LOG.md` — the final gate results and every disclosure (warps, flagged takes, splits, the "closet" poster).
- `MUSIC_VIDEO_LEDGER.md` — the master table with hashes and specs.
- `MV19_PROGRESS.md` — the build diary from intake to completion.
- `MV19_DELIVERED.flag` — the delivery record.
- `work/CDN_TAKES_VERIFICATION_2026-11-17.md` — the take-by-take CDN hash verification.
- `work/analysis/` and `work/qc/` — the analysis and assembly scripts, per-take recognition results, and volley logs.
- `takes/` — generation receipts (JSON) for every fire; the take videos themselves live on the media CDN.
- `masters/` — the house master and the chat copy.
