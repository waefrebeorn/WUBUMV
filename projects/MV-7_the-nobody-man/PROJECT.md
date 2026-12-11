# MV-7 — "I'm The Nobody Man" — making-of dossier

## 1. The song

- Title: "I'm The Nobody Man". The user's own Suno track, sent in chat on 2026-11-06 as a Suno video export (track.mp4, 824×1464, with the full lyric sheet pasted in the same message).
- Length: 187.200 seconds. The audio was extracted to track.mp3 and never overwritten; every master uses that file as its only soundtrack.
- What it is: a first-person song about posting on the internet for years without getting popular — on purpose. The user's direction at intake: the song is about "the years and years of posting on the internet and not being popular on purpose to change the world by making endless posts." The singer is the user's own posting persona.
- The Suno prompt used to create the track is not in the record — the record starts at the finished export.

## 2. Intake and analysis

- Intake receipt: PROJECT_RECEIPT.md (2026-11-06). One 16:9 master only, full song, house encode (x264 CRF 18, AAC, faststart), chat copy at or under 50 MB.
- Transcription took three tries. The first pass fed the 48 kHz MP3 into the speech recognizer as raw samples; the recognizer read them as 16 kHz and produced one garbage word on a song it thought was three times longer than it is. The second pass crashed on a decoder option. The third pass decoded the audio to a 16 kHz mono WAV first, then transcribed with word timestamps (330 words), with a second, smaller recognizer pass as a cross-check on the song's head.
- Tempo: 103.36 BPM, measured two ways that agree exactly (median beat interval and beat tracking). One dissenting method read 68 BPM; it was judged a 3:2 accent pattern over the 103 grid, not a rival tempo. Downbeat phase confidence was low, so bar positions were checked against lyric line onsets.
- The lyric timeline (LYRIC_TIMELINE.md) is built from the measured word stamps, not the sheet. It caught a real difference: the performance opens with the hook chant "I'm The Nobody Man" repeated about seven times (0.00–18.74s) before Verse 1 starts at 19.58s. The sheet does not show that opening. One line stayed uncertain: the recognizer heard "can't turn the small things cray" where the sheet says "Yeah, I turn the small things grand" — settled later by what a take actually sang (see section 5).

## 3. The plan

- Visual idea: one singer, one room, across years of posting. The Nobody Man is an original everyman — ordinary man in his 40s, plain dark sweater, tired grin, lit by monitor glow, singing to camera from his desk. The room slowly fills with tiny glowing screens (posts) behind him.
- Recurring image: a small candle flame on the desk (taken from the Suno cover art: phone glow above, candle below). It returns at least three times, and the final frame repeats the first frame's setup — candle plus phone glow — now with a wall of lit screens behind him.
- Structure: verses and pre-choruses are sustained singing, one continuous picture per passage. Choruses build by accumulation — each chorus has more lit screens behind him; the final chorus is the peak, the whole wall lit, with one single steady light burning a bit brighter (the one viewer). The bridge is a beat-matched montage: hands posting, receipts being pinned, cables, the flame carried through.
- Scene plan: MV_PREPRO_MV-7.md — 24 scenes, S01–S24, every scene with song in/out times, lines, setting, pose, and transition.
- A full redesign (redesign_v2/REDESIGN_V2.md) was written the same day because the first design had real weaknesses: one reference still for all 24 scenes, overloaded prompts, every lyric line written twice in each prompt (which invites the generator to repeat or invent words), and the same shot composition for three minutes. The v2 design is the one that was fired.

## 4. How it was made

- Generation route: single generated video takes per scene, conditioned on era reference stills (the room in three states: sparse, filling, full). The first fire of the day, the S07 hook test, failed three times in a row with a server-side safety-service error (HTTP 500) — not a content rejection; firing stopped and the volley was held until the generator came back.
- Eight volleys on 2026-11-06 produced the first build. Every take was checked the same way: transcribe the take's own audio and compare word-for-word with the song line, measure the take's sung span against the song's span (the "line ratio"), and run a frame-motion check. Takes were kept, kept with flags, or rejected with a named fix for the re-fire.
- Recurring failure patterns, and what fixed them:
  - Takes singing too slowly for their slot. Fixed case by case: tighter performance windows in the prompt, splitting one scene into two takes (S05), and one "sing it in one breath, no pause" prompt that removed a 1.9-second mid-line pause.
  - Takes dropping the last line of a passage. Fixed twice by naming every line and ending on the hook (S08, S12, S13). Three scenes never fixed this way — S01 (the chant), S15 and S20 (the last chorus line of a block) — and were declared structural: the missing span is covered at assembly by a split-chant restage or a beat-cut montage plate.
  - The S01 chant: the generator capped the repeated chant at about three repeats, and one prompt that asked it to count the repeats made it sing the count words out loud ("nobody man three", "nobody man four"). Assembly split the chant across two takes plus S02 to cover all seven occurrences.
  - One re-fire (S24 t2 in volley 7) returned an error and no file; it was re-fired once in volley 8 and kept.
- Assembly (MV7_ASSEMBLY_NOTES.md): 63 segments, all 24 scenes covered by 22 kept takes plus the 3 structural treatments. Each segment got one smooth speed change (a "warp") to fit its song span; no per-word stepping. First master: masters/mv7_im_the_nobody_man_16x9.mp4, exactly 4493 frames / 187.208s, plus a 50 MB chat copy. Final check on the master: audio matched the track (lag 0), mouth state passed at all 58 checked word onsets, motion check passed. Disclosed flaw: the visible mouth ran about 0.25 seconds behind the song onsets throughout.

## 5. QC and problems — the version history

This project has four builds. The first three were rejected by the user; the fourth was delivered and the record shows no verdict on it yet.

1. **First build ("hobo" build), delivered 2026-11-06 ~20:03 EST.** Then a timing correction the same night (user order: "work on the timing"): 34 of 64 segments shifted or re-warped so each mouth movement lands on its song onset, using visible mouth movements as the anchors. Measured result: median mouth offset went from 0.146s to 0.000s, worst onset from 1.000s to 0.083s, zero onsets still late. Corrected master delivered ~22:40 EST.
   **User verdict (2026-11-07 ~05:47 EST): completely rejected** — "creepy and no timing — make it a weeb otaku now — this is a hobo, creepy and no market." Both the build and its timing correction are dead; the files stay on disk as rejected reference and are never to be re-delivered.
2. **Otaku rebuild, delivered 2026-11-07 ~06:53 EST.** New character from zero: the Nobody Man as a bright anime-fan creator in his mid-20s — tousled dark hair with one yellow streak, round glasses, oversized cobalt hoodie with a star pattern, cat-ear headphones around his neck — in a bright, cozy fan room. The candle became a small glowing star-shaped desk lamp. The plan was re-split at line level into 40 short units (1–2 lines each, every chant repeat its own take), 46 generations total. A visible lyric layer was added in post: the current line on screen with the active word highlighted in yellow exactly on its song onset, so the timing can be seen landing. The rebuild's own check disclosed a weakness plainly: at the exact onset frame only 30 of 61 mouths were open (48 of 61 by a third of a second later) — the anchors had been taken from the takes' audio, and visible mouths lag the audio.
   **User verdict (2026-11-07 ~08:17 EST): rejected** — "the timing of the lyrics to the actual music is off — you just have videos of someone saying nobody man over and over and over."
3. **Rebuild-2, delivered 2026-11-07 ~15:30 EST.** Re-analysis first: every otaku take's sung span was re-measured against the song. Fifteen units were clear misses (takes singing far too slowly — the old cut had squeezed them up to 1.74×, which is why the mouths read as generic chant). Those lines were re-fired as single-line takes with pacing as the named fix (26 re-fires, all 26 with the exact words). Kept takes were re-anchored on visible mouth movements instead of take audio. Seven lines could not be sung at an honest speed even after re-firing; those exact spans are covered by beat-cut montage with the lyric layer carrying the words, and are listed one by one in MV7_REBUILD2_NOTES.md. Final check on the master, stricter than before: all 56 sung line onsets open or opening at the onset or one frame later; exactly 4493 frames; the one freeze found by the motion scan (a 46-frame held frame at the bridge tail) was fixed with montage from the same take before delivery. Master: masters/mv7_im_the_nobody_man_16x9_rebuild2.mp4 plus a 50 MB chat copy.
   **User verdict: the record does not say.** The progress file ends with "REBUILD-2 COMPLETE — awaiting the user's playback verdict," and no later verdict is recorded in this folder.
- The uncertain lyric from section 2 was settled during volley 6: the S23 take sang the sheet line "Yeah, I turn the small things grand," so the caption follows the sheet.

## 6. Versions and verdict — summary

- masters/mv7_im_the_nobody_man_16x9.mp4 — first build. Rejected by the user.
- masters/mv7_im_the_nobody_man_16x9_corrected.mp4 — timing correction of the first build. Rejected with it.
- masters/mv7_im_the_nobody_man_16x9_otaku.mp4 — otaku rebuild. Rejected by the user.
- masters/mv7_im_the_nobody_man_16x9_rebuild2.mp4 — rebuild-2. Delivered 2026-11-07; no user verdict recorded in this folder.
- Each master also has a 50 MB chat copy with the audio copied untouched.

## 7. Where it shipped

- The records in this folder document delivery of each build as a chat copy, with an announcement through the usual channel. No platform posting (TikTok, Instagram, Threads, or any other) is recorded in this folder for any version — the record doesn't say whether any version was posted anywhere.

## 8. Key files

- PROJECT_RECEIPT.md — intake: track facts, the user's direction, format rules.
- AUDIO_NOTES_MV7.md — transcription failures and fixes, the 103.36 BPM grid.
- LYRIC_TIMELINE.md + SONG_WORDS.json — the measured timeline and word stamps everything was timed against.
- MV_PREPRO_MV-7.md — the 24-scene plan. redesign_v2/REDESIGN_V2.md — the design that was actually fired, and why the first design was replaced.
- TAKE_HISTORY.md — every take, volley by volley, with verdicts and re-fire reasons. VOLLEY_PROGRESS.md — the running log.
- MV7_ASSEMBLY_NOTES.md — first build's assembly, coverage, and checks.
- MV7_TIMING_CORRECTION_NOTES.md — the mouth-lag measurement and correction.
- MV7_OTAKU_REBUILD_BRIEF_2026-11-07.md / MV7_OTAKU_REBUILD_NOTES.md — the rejection, the new character lock, and the otaku build's record.
- MV7_REBUILD2_BRIEF_2026-11-07.md / MV7_REBUILD2_NOTES.md / MV7_REBUILD2_PROGRESS.md — the second rejection, the re-analysis, and the rebuild-2 record.
- work/qc_v7/ — one QC sheet per take. work/gate_final/ and work/gate_corrected/ — the master check evidence.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: a Threads promo for MV-7 was posted between 2026-11-07 and 2026-11-09, before the release plan existed (found by the live platform audit of 2026-11-16). MV-7 therefore counts as already posted on Threads and must not be re-posted there as new. (Source: research/SESSION_LESSONS.md, Distribution.)
