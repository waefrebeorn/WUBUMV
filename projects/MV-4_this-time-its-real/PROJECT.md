# MV-4 — "This Time It's Real (Futurama is cancelled)" — how it was made

Project folder of record: `wubutv-network/musicvideo/MV-4_this-time-its-real/`
Built: November 2026. Delivered 2026-11-05; lyrics redo delivered 2026-11-12.

## 1. The song

- Title: "This Time It's Real (Futurama is cancelled)".
- Length: 238.8 seconds (about 4 minutes). The track file is `track.mp3` (md5 `d46af0ef2e5abfca97db16905d20fb7d`), extracted from a Suno video export the user sent (`track.mp4`, 238.800s).
- The lyrics sheet (`lyrics.txt`, 57 lines) is the owner's verbatim text. The song is a farewell song about the cartoon Futurama being cancelled; the sung words name Futurama and quote its "Good news, everyone" line, and those words stay in the video exactly as sung.
- There is no `suno_prompt.txt` in the folder — the record doesn't say what prompt produced the song.

## 2. Intake and analysis

- The lyric timeline (`LYRIC_TIMELINE.md`) was built with faster-whisper (base model) word timestamps on mono 16 kHz audio. The first full-track pass was prompted with the lyric sheet, and that pass hallucinated over Verse 1 and missed the first ~11 seconds of vocal. So the team re-decoded two spans without a prompt (0–65s and 155–238.8s) and checked frames from the Suno lyric video, then merged everything into `SONG_WORDS.json`: 360 words, 57 lines.
- The first word ("They") lands at 0.00s — there is no instrumental lead-in. The last word ends at 238.03s.
- Many Whisper mishears were corrected against the sheet and the lyric video (for example, "Good news" was heard as "Cut news").
- The production records call the song "tempo gospel": its tempo and word grid are treated as fixed, and every take is fitted to that grid. No BPM number is recorded in the folder.

## 3. The plan

- Visual idea (`MV_PREPRO_MV-4.md`, `PRODUCTION_BIBLE.md`, `ASSET_BOARD.md`): an original retro-future cartoon spaceport farewell dance party. The user's direction for this track was to "recreate the Futurama stuff", but the production bible set a hard rule: no licensed characters, no logos, no copied designs. The cast is all original: NOVA, a space-crooner lead who sings everything; BOLT, a robot dancer; ZIB, a three-eyed alien dancer; and a crowd. Devil's-advocate passes on the asset board killed licensed likenesses and designs, and the Suno cover art was rejected as a set.
- Motif: THE PAPER SHIP — a folded paper ship is launched at the hook, returns at each chorus, and at the end becomes the real ship lifting off. The final frame rhymes with the first.
- Scene plan: 30 scenes (S30 split into a/b), fired in six volleys of at most 6 scenes. Every chorus occurrence gets its own take — reusing a take as vocal coverage was retired. One 16:9 master only.

## 4. How it was made

- Each scene was generated from a written text prompt (the "vehicle" files) that specified a 6, 9, or 10 second 16:9 clip: who sings, the pose, the set, the exact lines sung, and closed mouths for everyone who is not singing.
- About 35 takes were produced from about 38 requests across six volleys. Notable re-fires:
  - S05 (the hook scene): the first vehicle was denied by the generator (`integrity_check_failed`) in volley 1. It was restaged from scratch in volley 3 and kept. The denied vehicle was archived and never re-fired.
  - S21: same denial, restaged in volley 5.
  - S06: take 1 and take 2 were both rejected for readable text on screen (name signs, then a letter glyph); take 3 fixed it.
  - S18: take 1 was rejected for a burned-in "WuBuTV." watermark; take 2 fixed it.
  - S23 and S25: repeated lines were delivered only once instead of twice across multiple takes, and one re-fire was denied. No seventh volley was fired; both scenes were covered at assembly with montage pieces cut from the tails of other takes, with the captions carrying the words.
- Assembly (`masters/ASSEMBLY_REPORT.md`, `CUTLIST.md`): 49 pieces — 26 singing scenes, 2 montages, 3 cutaways, 8 tail loops. Each scene was fitted with a grid search over speed warp (0.80–1.25) and trim, scored by how many sung words landed within ±0.50s of the song's word times. All generated clip audio was dropped; `track.mp3` is the only audio in the master. Captions were burned in (346 events) along with a "~ WuBu ~" corner mark.
- The first encode attempt died mid-encode when its session was reaped; the master was rebuilt detached.

## 5. QC and problems

- Master gates: audio PASS (median word offset 0.020s), motion PASS, picture PASS. The overall verdict was WORKING SYNC — a step below the top SYNCED tier, because some takes drift in tempo inside the take.
- Weak spots disclosed in the assembly report: S12 (8 of 17 words inside the ±0.50s band, median offset 0.528s), S26 (1 of 4 words, median 0.876s), S29's take sings a repeated line once, S19's take audio garbles its first half (the master audio carries the correct words), colour/face drift in S10, S16, S17 and S25, and BOLT's design drifted from the bible (round head and an antenna ball).

## 6. Versions and verdict

- Base master: `masters/mv4_this_time_its_real_16x9.mp4` (md5 `dca20f5c1bc4878a30897291be4911c7`, 5,731 frames). Delivered 2026-11-05 (~05:15 EST, per `MV4_DELIVERED.flag`).
- Lyrics redo (2026-11-12): the user's playback verdict on 2026-11-12 (~12:41 EST) was that the on-screen lyrics were wrong and not aligned to the music, and a redo was ordered for MV-4 (and MV-5, MV-6, MV-2). The redo record (`work/lyrics-redo/LYRICS_REDO_NOTES.md`) found the old caption text was mostly right but the times were wrong. A new grid was built with faster-whisper large-v3-turbo (full clip, no voice-activity filter; 55 segments, 364 words): 81 of 360 words moved more than 0.10s, median shift 0.22s, 21 words moved 0.5s or more. The worst error was the outro — the old final line was one 17.26-second static caption block sitting through about 10 seconds of silence, and it burned the sheet's stage direction "(repeat, soft)" onto the screen. The redo split it into two per-phrase blocks and left the silence uncaptioned. Two mislabelled lines regained their karaoke highlighting.
- Lyrics-redo master: `masters/mv4_this_time_its_real_16x9_lyrics.mp4` (md5 `1456487dde2be81577fbb0b69c07acd4`), plus a chat copy. All gates passed (an early gate failure was traced to the gate script itself — re-encode noise and the removed caption — and the re-encode reproduced the master bit-identically). Delivered 2026-11-12, parent-verified (`MV4_LYRICS_DELIVERED.flag`). The base master was left untouched.
- Disclosed limit of the redo: the takes themselves still sit on the old grid's timing (segment boundaries used the old first-word times). Re-warping the takes to the new grid was a separate job that stayed blocked; no takes were re-warped.

## 7. Where it shipped

- The project record records delivery of the masters in chat. The assembly report notes that masters ship via the Hugging Face CDN, not the text repo. No platform post (Instagram, Threads, TikTok) is recorded in the project folder — the record doesn't say whether it was posted anywhere.
- No hold or exclusion for MV-4 is recorded in its folder.

## 8. Key files

- `MV_PREPRO_MV-4.md` — the scene plan. `PRODUCTION_BIBLE.md` — cast, looks, and the no-licensed-designs rule. `ASSET_BOARD.md` — reference stills and what was rejected.
- `LYRIC_TIMELINE.md` + `SONG_WORDS.json` — the measured word grid. `lyrics.txt` — the verbatim sheet.
- `TAKE_HISTORY.md` + `QC_VOLLEY1–6.md` — every take and its verdict. Scene prompt files (`*_vehicle.txt`) — what was actually asked for.
- `CUTLIST.md` + `masters/ASSEMBLY_REPORT.md` — how the master was assembled and gated.
- `work/lyrics-redo/LYRICS_REDO_NOTES.md` — the 2026-11-12 caption redo, in full.
- `MV4_DELIVERED.flag`, `MV4_LYRICS_DELIVERED.flag` — delivery records.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: an unnumbered "Futurama's finished" Threads promo — this video — was posted between 2026-11-07 and 2026-11-09, before the release plan existed (found by the live platform audit of 2026-11-16). The 2026-11-16 release plan excluded MV-4's base version from the alternate-take tier as too close to the posted master. (Source: research/SESSION_LESSONS.md, Distribution.)
