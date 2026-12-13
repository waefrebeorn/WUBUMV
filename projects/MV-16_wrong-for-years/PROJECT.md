# MV-16 — "Wrong for Years" — how it was made

## 1. The song

"Wrong for Years" is a Suno track the user delivered on 2026-11-13 as part of a batch of five new tracks. It is a sung pop confession: a man has been singing the wrong lyrics to a song for ten years, everybody around him knew, and nobody stopped him. The chorus is built from short repeated lines — "I've been singing the wrong lyrics / For a decade / Nobody stopped me" — plus the title line "Wrong for years" and "And I'm still going."

There is no Suno prompt file in the project folder; the record does not say what prompt produced the song. The lyric sheet the user supplied is saved verbatim as lyrics.txt.

Length is the complicated part, because the song exists in two takes:

- The first delivered take ran 183.200 seconds. The whole first video was built on it.
- After delivery, the user said that take was the wrong one — same song, "bad music energy" — and supplied the correct take, which runs 198.016 seconds. The video was rebuilt on it. The wrong take is preserved in the folder under names ending in `_wrongtake` and must never be delivered.

## 2. Intake and analysis

The track arrived as track.mp4 with the lyric sheet. The analysis was measured from the audio, not taken from any stated metadata — no BPM was supplied with the track.

- Tempo: measured at 150.0 BPM (beat period 0.400s). Two methods were compared: the in-house C11 analysis tool suggested 147.5 BPM, and a spectral-flux autocorrelation gave a sharp peak at exactly 0.400s per beat, which was decisive. A beat grid of the whole song was written to work/swing/beat_grid.json.
- Accent map: 692 picked accents from the mix, used as the contract for where cuts and events could land.
- Energy: the song builds. The first chorus is the quietest full section; the final chorus (150–170s in the first take) is the loudest sustained passage. The scene plan's density arc follows that build.
- Lyric timeline: the performed words were transcribed with speech recognition (354 words on the first take, 314 on the correct take) and turned into a line-by-line grid with start and end times for every sung line — 97 performed lines on the first take, 86 on the correct take. This grid, not the lyric sheet, became the timing and text authority for everything downstream. That distinction mattered: the performance does not match the sheet in several places (see section 5).

## 3. The plan

The visual idea: the song is set in a karaoke bar, because the song itself is about singing the wrong words in public. One singer — the Guy — belts his wrong version with total confidence while the room's reaction travels from nodding along, to strain, to noticing, to finally converting and singing his version with him.

- Form: a sung performance video in warm slice-of-life anime style (cel shading, bold ink outlines), one scene per chunk of lyric lines, 28 scenes in all. Every scene carries a different staged event — a head that swells cartoon-big on the title line, a costume peel (bowling shirt, then a red-and-gold hawaiian, then a gold glitter jacket), a disco ball that only spins while he sings, a room that shrinks around him, a bridge where the whole room turns into pale paper cut-outs while he stays in full colour, clones of him passing the microphone down a line, and a final walk out into a street where night races into dawn.
- Cast: the Guy (singer), two friends (the Nodder and the Sideye), and the Host who runs the bar. Nine reference stills were generated and checked by eye first — the Guy in each of his three outfit states, a frame-0 pose, the friends, the Host, the stage, the car, the street — and the same face had to read as the same person across all of them.
- Sets: the karaoke stage, the friends' booth, the bar, a car interior for the first verse (a memory), and the street outside for the outro.
- A running gag was planned for post-production: a small karaoke window in the corner of the frame whose lyric bars are grey blocks that glitch and slip while he sings confidently, and which finally turns into a gold equalizer in the last chorus. The monitors in the generated footage were kept blank; all screen content was drawn in afterwards, and the window never shows a second set of lyrics.

## 4. How it was made

Generation route: each scene was generated as a short video take from a written prompt (the "vehicle" files in work/vehicles/, one per scene) conditioned on the reference stills. Takes were fired in a pilot plus five volleys on 2026-11-13.

- The pilot (3 takes) failed the style check: the footage came back photorealistic with the wrong faces, because the prompts did not lock the anime style in words. The fix was a style-lock sentence added to every prompt — anime illustration, cel-shaded, not photorealistic, not live-action — plus written character introductions. The re-fired pilot held the style.
- Every sung take was then checked by running speech recognition over the take's own audio and comparing the words it actually sang against the performed grid (the wrong-lyric check). Word delivery was also timed: a take whose lines landed too early or late to be corrected in editing was rejected.
- First build total: 48 takes fired, no refusals from the generator, no rate-limit errors. 24 takes shipped as-is; 4 shipped after their sung lines were reordered in editing to match the song's order (see section 5).
- The rebuild on the correct take (same day): 26 of the 28 ship takes carried over, because their sung lines matched the new performance word for word; they were re-timed to the new grid. Only two scenes needed new takes — the bridge and the outro, where the correct take sings different content (the bridge has three "Wrong for years" lines instead of two; the outro drops the "still going" lines). Both were re-fired and passed the word check (bridge 1.00, outro 0.857).
- Assembly: each scene was cut and speed-adjusted phrase by phrase so the sung words land on the song's timing, then the 28 segments were joined back to back. A caption layer was drawn over the top: the sung words highlighted word by word, the title lines slammed in larger, the karaoke-window gag, letters assembling on the stage's blank wall in one scene, words drawn across the singer's blank t-shirt in another, and the `~ WuBu ~` mark in the corner throughout. The rebuild's caption layer has 1,404 events.

## 5. QC and problems

- **The grid audit (the big catch).** The first scene plan had been written from the lyric sheet. When the takes were checked against the performed grid, it turned out the performance rotates its chorus lines in a different order than the sheet and changes several verse and outro lines. Fourteen prompts had to be corrected to the performed words and re-fired. Four takes (scenes 3, 11, 20, 26) had sung the right words in the wrong order; those were salvaged by reordering the line chunks in editing. The lesson written into the plan: plan words must always be generated from the performed grid, never copied from the sheet.
- **Generator drift on scene 5.** One take passed the pilot check and was only caught at assembly: it sang the friends' lines over the car scene's span. The prompt text was right; the generator delivered the wrong lines anyway. It was re-fired, and the replacement sang the correct lines (with one homophone, "rode" for "wrote," accepted).
- **Timing fights.** Individual phrases were sped up or slowed down to fit the song; the extremes are disclosed in the gate log. The largest squeezes were about 2.86× (scene 3's first line; scene 5) and the slowest phrases about 0.54×. The floor rule — never slow a sung phrase below half speed — was never broken.
- **Frozen ending (rebuild).** A motion check on the first assembled rebuild master found the last scene's take stops moving at about 8.5 seconds, leaving the final 2.2 seconds frozen. The fix used only the live part of the take for the sung span and a slow push-in on the held final pose for the wordless tail music. The delivered master was re-checked and moves continuously to the last frame.
- **Mouth checks.** Frames were pulled from the delivered master at nine line starts, plus full-resolution strips at the three tightest ones: every checked line starts with the mouth open or opening. Frame 0 is the singer mid-belt with his mouth wide open.
- **Audio agreement.** The rebuild master was compared sample-by-sample against the correct track: overall correlation 0.99812, worst 5-second window 0.99736 — the master's audio is the correct take, unedited. (The first build never recorded this figure; the gate log says so plainly.)
- **Process problems.** Twice during the build, results were reported by background processes that had not actually saved their files; the rule that came out of it, written all over the records, is that only files verified on disk count. The first build's coordinator also ended without a final report, and the parent recovered the state from disk. During the rebuild, one coordinator died on a transport error after firing the two new takes, and a recovery coordinator finished the job.

## 6. Versions and verdict

- **First build (wrong take), 2026-11-13:** house master masters/mv16_wrong_for_years_16x9.mp4 as built on the 183.2s take (md5 8313d30a…), 4,397 frames, plus a chat copy. Delivered in chat at about 13:12 EST. Then superseded the same day.
- **The user's verdict:** the user corrected the record at about 13:22 EST — the intake track was the wrong Suno take ("bad music energy"). That correction is the reason the rebuild exists. The record does not contain a later user verdict on the rebuilt video itself.
- **Rebuild (correct take), 2026-11-13:** house master masters/mv16_wrong_for_years_16x9.mp4 (md5 e9a64e89…), 4,752 frames exactly, 198.016s, 1280×720 at 24fps, CRF 18, AAC audio. A bitrate-capped chat copy (45.3 MB) was made from it. Delivered by the parent at about 15:47 EST. There is also a file named masters/MV16_REBUILD_correct_take_198s.mp4 in the masters folder.
- The wrong-take masters are kept in the folder with `_wrongtake` names, marked never to be delivered. The first build's delivered flag was renamed with a "superseded-wrongtake" suffix; the current MV16_DELIVERED.flag describes the rebuild.

## 7. Where it shipped

The records in this folder show delivery as a chat copy sent to the user on 2026-11-13. No platform postings (Instagram, Threads, TikTok) are recorded in the project folder — the record doesn't say whether it was posted anywhere afterwards. No holds or exclusions are recorded for MV-16.

## 8. Key files

- `MV16_PROGRESS.md` — the running build log, intake to rebuild, including both deliveries.
- `AUDIO_ANALYSIS.md` — tempo, accent map, and energy measurements for the first take; the rebuild's measurements are summarised in MV16_PROGRESS.md and GATE_LOG.md (the archived wrong-take analysis sits under work/rebuild/ and work/analysis/wrongtake/).
- `LYRIC_TIMELINE.md` — the performed line grid for the correct take (86 lines, timed).
- `SCENE_PLAN.md` — the 28-scene plan, the events, the karaoke-window gag, and the binding grid correction.
- `ASSET_BOARD.md` / `REFERENCE_STACK.md` — cast, sets, style lock, and the nine reference stills.
- `TAKE_HISTORY.md` — every take's verdict and reason, for both builds; the ledger of record.
- `VOLLEY_PROGRESS.md` — volley-by-volley firing and QC notes, including the grid audit.
- `CUTLIST.md` — the rebuild's scene-by-scene assembly record (which take, which lines, what was done to it).
- `GATE_LOG.md` — the rebuild master's measured gate results and disclosures.
- `work/vehicles/` — the per-scene generation prompts, including the two rebuild prompts (files ending `_rb`).
- `lyrics.txt` — the user's lyric sheet, verbatim.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: MV-16 went live on Threads on 2026-11-17 (post 18017397185756510), as a verified retry of an interrupted attempt. (Source: research/SESSION_LESSONS.md, Distribution.)
