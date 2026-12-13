# MV-17 — "Fridge Light Mystery" — how it was made

## 1. The song

"Fridge Light Mystery" is a Suno track the user delivered on 2026-11-13 in the same batch of five as MV-16. It is a comic investigation song: a man alone in his kitchen at night is obsessed with one question — why does the refrigerator light go off when he closes the door? He checks, he records it on his phone, and by the second verse he is starting to think "it's not just the fridge anymore." The hook line is "Why does the refrigerator light go off when I close the door," answered by "I checked twice, I checked twice / And it's never on."

There is no Suno prompt file in the project folder; the record does not say what prompt produced the song. The user's lyric sheet is saved verbatim as lyrics.txt. The track runs 162.816 seconds.

## 2. Intake and analysis

Intake was verified by file hashes (track.mp4 and the decoded track.mp3, both 162.816s). No BPM was supplied, so the tempo was measured:

- Tempo: 113.6 BPM (beat period 0.528s). The in-house tool's first estimate was 112.0 BPM; the spectral-flux autocorrelation peaked sharply at a 0.5280s lag and the beat tracker's median beat interval matched it exactly, so 0.528s became the working period.
- Accent map: 621 picked accents, about 3.8 per second — cuts ride word starts and downbeats.
- Energy: the song builds almost steadily. Verses sit low, there is a quiet pocket in the bridge (120–130s), and the final chorus (140–160s) is the loudest sustained passage. The plan's density follows that build.
- Lyric timeline: speech recognition over the track produced 271 words in 56 segments, which were aligned to the sheet and built into a grid of 34 performed lines. The important discovery was that the choruses are not sung the way the sheet is written: instead of five clean lines, the performance sings the full hook, then short fragments of it ("Why does it go off," "I check twice," "I check once"), then the full hook again. The third chorus is denser still — hook twice, fragments, hook. Where the recognition and the sheet disagreed on single words (a few low-confidence words in the pre-chorus, bridge, and outro), word-probability checks showed the recognition was garbling fast repeats, so the sheet's words stand for the captions. The sheet's ad-libs (yeah/what/uh) are not performed as separate words and were dropped from the grid.

## 3. The plan

The visual idea follows the song literally: a one-man stakeout. The whole video stays in one night kitchen, and the investigation escalates inside that single room — watching the door crack, sitting on the floor keeping vigil, setting a phone trap, and finally ending up inside the fridge himself.

- Form: sung performance in anime style (the style-lock sentence went into every prompt from the first take — the direct lesson of MV-16's photoreal pilot). 34 scenes, one per performed line or line pair, each scene a different staged event.
- Cast: one singer only, the Checker — a man in his early thirties in blue-and-white striped pajamas, with a yellow flashlight. There are no other characters; the fridge is the antagonist, and its light is treated as the second performer.
- Reference stills: four, all read back and passed before use — the Checker crouched at the cracked fridge door (the anchor), a singing close-up, the inside of the fridge as a giant world of jars and a milk-bottle tower with a tiny Checker on a glass shelf, and a dark stakeout wide shot.
- Events include: the door cracking open on its own in the dark; a tiny lit kitchen sitting inside the fridge; the spilled light rewinding back into the door crack as he slams it; his reflection in the glossy door watching the crack when he looks away; the fridge itself rippling and changing shape; the kitchen tilting a few degrees around him; a bridge sequence where he is tiny inside the fridge among giant jars; and a final scene where the light slit in the closed door widens and narrows like breathing, rhyming with the opening shot.
- Recurring pieces: the door crack, the check ritual (open slow, peer, close fast, floor-sit), the flashlight, and the count — "checked twice" tallies and magnet letters that land on the door in post-production.
- Two planned ideas were dropped on purpose and the record says why: a phone-screen interface gag (already used as MV-16's main device) and a crowd or multi-world approach (the song is a solo stakeout).

## 4. How it was made

Generation route: one prompt per scene (work/vehicles/, fired as a pilot plus volleys), each take checked by running speech recognition over its own audio and comparing the words against the scene's lines, and by reading frames.

- Pilot first (3 takes: the hook close-up, the slow-open verse scene, the inside-fridge scene). The template worked — anime style held everywhere and all three sung takes scored a perfect word match. One fix came out of the pilot and went into every later prompt: the refrigerator door must be described as smooth and clean with no cracks or marks, because a mark in the reference stills kept showing up as a crack on the door.
- Full generation: 43 fires, 41 takes landed. Every shipped sung take scored a perfect 1.0 word match.
- Two scenes could not be generated as planned and were restaged, not forced: the mirror-reflection scene was refused by the generator and became a scene of chairs arranged as witnesses; one generation call errored and produced no file, and its scene was replaced with a close-up of the pulsing light in the door seam.
- Re-fires that mattered: scene 2 was rejected once for a warm amber interior (wrong palette) and text-risk jar labels, then landed cold and clean; scene 7 needed three tries because the generator kept singing "I checked" once instead of twice; scene 13's room-tilt was missed by the first take and landed on the second; scene 19 needed three takes (see section 5).
- Assembly: the 34 scenes were cut and speed-adjusted phrase by phrase into 3,908 frames exactly, then joined. A caption layer of 262 events was drawn over the top: word-by-word highlighted captions, emphasis hits on the hook, tally marks for the counting scenes, magnet letters on the door, and the `~ WuBu ~` mark throughout. Three scenes that sat too still got a slow push-in repair (see section 5).

## 5. QC and problems

- **The short master (the big one).** The first completed master came out at 94.667 seconds instead of 162.8. The cause: two assembly runs overlapped, and the encode read the joined file while the next pass was still rewriting it. That master was rejected and never shipped. The joined file itself was verified complete on disk (3,908 frames), every segment was re-verified, and the delivered master was re-encoded in one clean pass from the verified file and probed end to end.
- **Scene 19's costume.** The scene was planned around a costume snap — his pajama top changing stripes to plain and back on the two "checked" hits. The generator rendered the plain end-state top for the whole take, twice. A third take got the striped top but sang at a speed that could not be fitted. The scene ships with the plain blue top throughout; the words land correctly (0.613× slowdown), the counting tallies in post carry the beat, and the flaw is disclosed in the gate log and the visual gate as the weakest scene in the cut.
- **Stillness repairs.** A motion audit found three scenes (16, 19, 20) with near-identical frame runs of 24 frames or more during sung words. A slow zoom push-in was applied to each; afterwards their longest runs were 16, 3, and 20 frames — under the bar. The delivered master passed the motion audit: no sung line has a frozen run of 24 frames or more. The longest still stretch in the video is the slow door-crack opening before any words start.
- **Fast warps, disclosed.** A few scenes needed speedups above the comfortable range: scene 12 at 1.60×, scene 32 at about 1.48×, scene 7 at 1.372× in a single window where his mouth finishes the phrase early and he holds the knock pose. The slowest slowdown anywhere was 0.548×, above the half-speed floor.
- **The door crack that would not die.** A crack texture inherited from the reference stills reads on the fridge door through several crouch-shot scenes despite the "clean door" prompt line. The visual gate notes it reads as a damaged fridge in an obsessive man's kitchen; it is disclosed, not hidden.
- **Mouth checks.** Frames were pulled from the finished master at every sung line's start and 0.15s later: every readable frontal start is open or opening, including all six full-hook occurrences. Fragment lines play over planned montage covers with no mouth required. Two borderline frames are named in the visual gate (scene 19's start frame, and one closed-mouth smile frame at the exact start of a line in scene 27 whose take was verified singing).
- **Audio agreement.** Master audio versus the track: correlation 0.99885 overall, worst 10-second window 0.99802.

## 6. Versions and verdict

- **Rejected master:** the first encode (md5 959e4269…) at 94.667s — a production accident, never shipped, kept on record in the gate log so it is never delivered by mistake.
- **House master:** masters/mv17_fridge_light_mystery_16x9.mp4 (md5 844dde83…), 105.7 MB, 3,908 frames, 162.833s, 1280×720 at 24fps, CRF 18, AAC audio, faststart. A 50 MB version and a chat copy (md5 80795f6e…, 42.1 MB, audio copied from the master) also sit in the masters folder.
- **Delivery:** the delivered flag records delivery by the parent on 2026-11-13 at about 15:58 EST, with the chat copy as the delivered file. The record does not contain a user verdict on MV-17.

## 7. Where it shipped

The project folder records delivery of the chat copy to the user on 2026-11-13. No platform postings are recorded in the folder, and no holds or exclusions are recorded for MV-17 — the record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

- `MV17_PROGRESS.md` — the build log from intake to the corrected master, including the short-master incident.
- `AUDIO_ANALYSIS.md` — measured tempo, accents, energy, and how the performed grid was settled.
- `LYRIC_TIMELINE.md` — the 34 performed lines with timings.
- `SCENE_PLAN.md` — all 34 scenes, their events, and the energy arc.
- `ASSET_BOARD.md` / `REFERENCE_STACK.md` — the Checker, the kitchen, the motifs, and the four reference stills.
- `TAKE_HISTORY.md` — every take with its verdict and reason.
- `CUTLIST.md` — the final scene-by-scene assembly: which take shipped, at what speed adjustment.
- `GATE_LOG.md` — the master gate results and the four plainly disclosed flaws.
- `VISUAL_GATE.md` — the frame-by-frame mouth and picture check on the finished master.
- `work/qc/` — the per-take recognition transcripts used for the word checks, and the visual-gate frame sheets.
- `lyrics.txt` — the user's lyric sheet, verbatim.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: MV-17 was posted on Threads on 2026-11-17 — twice, one second apart, with the identical caption, because the two Threads lanes raced and the shared lock did not keep them apart. The live copy is 18129522979903119. The lesson the sessions kept: a stale lock is not proof a post failed — verify live before any retry. (Source: research/SESSION_LESSONS.md, Distribution.)
