# MV-20 — "Laundry Life" — how it was made

## 1. The song

"Laundry Life" is a Suno track the user delivered on 2026-11-13 in the same batch of five as MV-19. The project ledger notes it as the user's own Suno track, with the rights held by the user. It is a comic song about a job finished halfway: the laundry is washed, dried and clean — and then never put away. The hook is "The laundry is clean but it's still on the floor," with the singer "living out the basket / like a raccoon," digging through the pile for socks and pulling out shirts. A week later the basket is her dresser and the pants are clean but wrinkled, and she can already tell she is still not putting them away.

There is no Suno prompt file in the project folder; the record does not say what prompt produced the song. The user's lyric sheet is saved as lyrics.txt. The track runs 162.000 seconds. Unusually, the song opens with its chorus — the first sung line is the hook itself, at 0.00s.

## 2. Intake and analysis

Intake was verified by file hashes (track.mp4 and the decoded track.mp3, both 162.000s). The tempo was measured, not taken from any claim:

- Tempo: 87.21 BPM. The beat tracker produced 235 beats with a median interval of 0.6880s, and the spectral-flux autocorrelation peaked at the same 0.688s lag. A strong half-period subdivision peak at 0.352s would read as 170 BPM; the record settles it as a busy eighth-note surface over the 87.21 beat. The tracker's own tempo head read 86.5 BPM, consistent.
- Accent map: 689 flux peaks, tiered by strength, saved in the analysis folder.
- Lyric timeline: speech recognition (large-v3-turbo, full clip, no voice-activity detection) produced 288 words, built into a grid of 49 performed lines. One line needed rescue work: the full-clip recognition dropped the second hook of the opening chorus entirely, and it was recovered by re-recognising that slice of audio on its own.
- Performed versus sheet: the performance sings several repeated lines fewer times than the sheet writes them — the bridge sings "Still on the floor" once, not twice; the fourth chorus sings "Living out the basket" once, not twice; the outro sings "Still on the floor" once, plus a wordless "yeah" at 158.82s. The recognition also mishears words in places ("basketball" for basket, "all on the board" for the floor line); those were kept for timing only. The working rule, stated in the analysis: the sheet is the authority for the words, the grid is the authority for the timing.
- Energy: the verses sit around −4 dB, the bridge dips, and the loudest span of the track is the outro tail (150–160s) — the plan's final chorus and outro staging follows that build.

## 3. The plan

The visual idea is the laundry cycle as a way of life. One small apartment laundry-bedroom is held for the whole video — bed frame left, washer/dryer stack at the back, closet door, tall window, and centre floor a woven laundry basket and a growing pile of clean clothes. The room's grammar is the cycle: across the song's week the window light drifts from morning through dusk to night, the pile grows, migrates and is re-dumped — and on every chorus the room hard-resets to the dumped pile. Frame 0 is the dump itself, mid-air.

- Form: photoreal live-action sung performance. 30 scenes were planned, one per line or line pair, each a different staged event; four scenes split in two during production (see section 4), for 34 in the finished cut.
- Cast: one singer only. RAE — an adult woman of 32, dark curly hair in a messy top bun, mustard-yellow oversized t-shirt, grey sweatpants, bare feet, small silver hoop earrings — sings all 49 lines. There are no other people. The second performer is a prop: a small raccoon plush that sits on the pile and is used more in every return.
- Reference stills: two, generated and read back by eye before use — RAE's identity still, and a wide shot of the room that fixes its geography, including the basket, the pile and the plush.
- Events include: the dump — the basket overturned overhead at frame 0, clothes raining down while she sings the hook through the fall; a snow angel made in the pile; a head-first burrow into the basket, surfacing with a sock on one hand for the raccoon line; loading the washer armful by armful and slamming its door exactly on "nothing"; an endless chain of shirts pulled out while hunting for socks; wearing the empty basket upside-down as a crown for a full hook, deadpan; a catwalk strut in an outfit pulled from the pile; a spin with loose clothes orbiting off the pile; buried waist-deep in the pile, only head and arms free; a sleep mask pulled down raccoon-style over her eyes; one perfect fold, carried two steps and laid gently on top of the floor pile; and a closing shot where the camera retreats through the doorway and the door closes on the room.
- Recurring pieces escalate rather than repeat: the dump returns at double scale in the final chorus; the basket is in turn dug in, worn as a crown, rowed across the floor like a boat, hoisted on one shoulder in a parade, and used as a pillow; the raccoon goes from a sock gag, to the plush held up as a trophy, to the mask, to the plush riding the basket's rim, to the plush placed on top of the pile in the outro truce.
- Event discipline: no library events were used at all — every event was invented for this video and checked against the event lists of MV-18 and MV-19 so nothing repeated. One shelf event (appliance choreography) was deliberately avoided; the washer is staged as the slam load and the confession instead. The passing week is carried by window light and the pile's state, never by any readable calendar or text prop.

## 4. How it was made

Generation route: one prompt per scene, written against the two reference stills, fired in volleys of six. Every take was checked by running speech recognition over the take's own audio and comparing the words against the scene's lines, by a motion measurement on its frames, and by a full-sheet eye check for generated text and for the singer's identity.

- Full generation: 39 video fires plus 2 image fires for the reference stack, in 7 volleys. No rate-limit errors and no generator refusals.
- The build's standing problem was the same one MV-19 hit, harder: when a prompt asked for the same short line twice, the generator sang it once. It happened on every one of the four paired-line scenes (the mirror shrug, the accusation, the statue pile, the fold tease / door taunt family). The build's answer was the split-scene method carried over from MV-19, not re-rolling until the generator complied: each scene keeps the take's first line, and the second line is fired as its own scene with its own event — the double take at the mirror, the eruption out of the pile, the toss-back into the basket, the threshold sit in the closet doorway she pointedly does not enter. That is how 30 planned scenes became 34.
- One take exposed a blind spot in the word-match check itself: it passes on the presence of the right words and cannot see a missing repeat. The repeat-count failures were caught by reading the recognition spans, and the gap is recorded in the take history so the check is not trusted blindly again.
- The build had a genuine accident partway through: the build coordinator process died in a daemon restart at 12:10:55 EST on 2026-11-14, in the middle of the last volley. A recovery coordinator picked the build up from the files on disk — the last two scenes' takes had already been fired by the original coordinator and were sitting on disk, so they were quality-checked from there and no re-fires were needed. A second, parallel recovery attempt stood down under the parent's collision discipline rather than working on the same files.
- Assembly: kept takes were cut and speed-adjusted phrase by phrase into exactly 3,888 frames, joined, probed, and encoded in a single pass. A post layer carries the word-by-word captions and the `~ WuBu ~` mark; no text was generated inside any clip.

## 5. QC and problems

- Gates on the finished master: audio agreement against the track 0.99851 overall, worst 10-second window 0.99784. The stillness enumeration passed with a worst near-identical run of 0 frames — no frozen stretch anywhere in the 3,888 frames. Every shipped sung take scored at least 0.75 on the word-match check; most scored 1.0 (the exceptions: the slam load 0.929, the endless shirt 0.944, the raccoon return 0.857, and the statue-pile family at 0.75, whose lower scores are the repeat-count story in section 4).
- One hand-check override, logged: the wordless closing scene's recognition reported a single word, "Goodbye," at a point where the frame shows a closed door and nobody on screen. It was judged a recognition hallucination — the same class the wordless-slot rule exists for — and the take shipped as the motion tail it was staged to be.
- The confession scene (the bridge, sung kneeling at the washer at night) fought the motion check twice. The first take staged perfectly but measured near-static at thumbnail scale (an 83-frame near-identical run) because the night scene is dark; the re-fire, prompted for more movement, measured worse (204 frames) — the sheet shows real pose and head motion, but below what the small-frame metric can see in a dark scene. The build shipped the first take with a slow push-in applied; the finished master's own enumeration shows no frozen run survives. The gate log discloses the whole fight rather than papering over it.
- The outro's first take also failed the motion check (a 62-frame near-static run through the held "like") and was replaced by a second take that passed; the failed take stays in the ledger as a spare.
- Hard squeezes, disclosed: several short repeated-line slots where the generator performed slowly had to be compressed hard to fit the song — the raccoon dig's second basket line at 3.040×, the statue pile at 2.547×, the basket boat at 2.490×, the confession's held "I" at 2.415×, the slam load's second line at 2.390×, the outro's first line at 2.307×. Nothing was slowed past the half-speed floor; the slowest chunk anywhere is 0.505×.
- One onset imperfection, disclosed and not re-cut: on the final chorus's last hook, the first clearly open mouth lands 0.31s after the line's start, because the take transitions from folding to singing across the onset. The full line is sung on screen; re-cutting would have trimmed the first word. The other three hook onsets were eye-checked on the master and land open or in motion.
- Smaller conform decisions on record: one take repeats its final word after a complete performance — only the first performance is used, with its sustain tail borrowed for the gap; the raccoon-return take sings its line twice, and each performance is used at its own song position, never moved; one take's trailing "Hmm" after the line falls outside the used window and never enters the cut.

## 6. Versions and verdict

- House master: masters/mv20_laundry_life_16x9.mp4 (md5 1d59b572…), 98.8 MB, 3,888 frames, 162.000s, 1280×720 at 24fps, CRF 18, AAC audio from the track, faststart. No superseded master exists for MV-20; the assembly was a single pass.
- Chat copy: masters/mv20_laundry_life_chat.mp4 (md5 ae016a44…), 48.4 MB, a bitrate-capped encode of the house master with the audio copied.
- Delivery: the delivered flag records that the parent delivered MV-20 to the user in the main chat on 2026-11-14, and that it was awaiting the user's verdict. No verdict is recorded in the project folder.

## 7. Where it shipped

The project record shows delivery to the user in the main chat on 2026-11-14. As with MV-19, a cleanup on 2026-11-16 deleted the local take files; the follow-up verification on 2026-11-17 downloaded the takes back from the media CDN and hash-checked them against the take ledger (the one take still on local disk, the outro's second take, also verifies). No platform postings are recorded in the folder, and no holds or exclusions are recorded for MV-20 — the record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

All paths are inside the project folder in the wubutv-network musicvideo tree (MV-20_laundry-life/):

- `lyrics.txt` — the user's lyric sheet.
- `AUDIO_ANALYSIS.md` — the measured tempo and subdivision question, the rescued chorus line, performed-vs-sheet differences, and the energy read.
- `LYRIC_TIMELINE.md` — the 49-line performed grid with timings and section boundaries.
- `SCENE_PLAN.md` — all 30 planned scenes (34 as built): spans, lines, the named event for each, and which reference still each prompt used; plus the event-ledger check and staging notes.
- `REFERENCE_STACK.md` — the two reference stills and the eye-check they passed.
- `work/vehicles/` — the prompt files: TEMPLATE.md and VOLLEY1–6.md.
- `TAKE_HISTORY.md` — every take by volley, with word-match score, frame-gate result, verdict, and notes — including the split decisions and the word-match check's blind spot.
- `VOLLEY_PROGRESS.md` — the completion summary and gate headline numbers.
- `CUTLIST.md` — the finished cut, chunk by chunk: source window, song position, and speed for every scene.
- `GATE_LOG.md` — the final gate results and every disclosure (warps, the shipped dark take, the onset lag, the override, the recovery).
- `MUSIC_VIDEO_LEDGER.md` — the master table with hashes, plus the track's provenance note.
- `MV20_PROGRESS.md` — the short build diary, including the coordinator's death and the recovery.
- `MV20_DELIVERED.flag` — the delivery record.
- `work/CDN_TAKES_VERIFICATION_2026-11-17.md` — the take-by-take CDN hash verification.
- `work/analysis/` — the analysis, conform, caption and gate scripts, plus per-take recognition results.
- `work/qc/` — per-volley QC notes.
- `takes/` — generation receipts (JSON) for every fire; the take videos themselves live on the media CDN.
- `masters/` — the house master and the chat copy.
