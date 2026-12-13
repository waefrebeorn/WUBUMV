# MV-6 — "Sell the Lemons" — how it was made

Project folder of record: `wubutv-network/musicvideo/MV-6_sell-the-lemons/`
Built: November 2026. Delivered 2026-11-06 (two format corrections the same day); lyrics redo delivered 2026-11-12.

## 1. The song

- Title: "Sell the Lemons".
- Length: 228.8 seconds. The user sent their own Suno export on 2026-11-06 (~05:37 EST) with the verbatim lyrics, five game stills, and a video share link that turned out to be dead (`PROJECT_RECEIPT.md`). `track.mp4` (md5 `c9ac04e4218d361d8d961a29d217f459`) was never overwritten; `track.mp3` (md5 `aa7e65560f1b765d156755844eb57aa7`) is the master audio. There is no `suno_prompt.txt` in the folder — the record doesn't say what prompt produced the song.
- The song is about the Roblox clicker game "Sell Lemons": a character clicks a button at a lemon stand, upgrades, automates, and the money piles up to absurd scale. The user supplied the game's screenshots as the look reference and directed their use; the generated clips are new footage in the blocky game style — no game assets, logos, or screenshots are reproduced in them.
- One vocalist only: Bacon Head sings everything. Joe the Alien appears but never sings.

## 2. Intake and analysis

- Tempo: 152.0 BPM, confirmed exactly by three methods (median beat interval, beat tracking, onset autocorrelation). Beat interval 0.3947s, 579 beats, first beat 0.163s (`work/beat_grid.json`). The record calls it a machine-metronomic clicker track. The downbeat phase estimate is marked provisional; the beat times are solid.
- First word grid: faster-whisper base, 376 usable words (`SONG_WORDS.json`). The base model heard nothing before 30.0s, and the first plan's inferred intro times were wrong. A faster-whisper small pass over the loudness-normalised first 30 seconds, backed by an independent tiny-model pass, fixed the head of the song: singing actually starts at 2.72s (not ~14.5s), with "Sell the lemons" phrases at 6.88, 9.92 and 15.70s, and Verse 1 running 19.86–44.2s (`AUDIO_NOTES_MV6.md`, `LYRIC_TIMELINE.md`).
- The performed song differs from the sheet: Chorus 1 has an echo tail the sheet doesn't show ("sell the lemons / never gonna stop" twice, 67.5–73.3s), and the bridge has a sustained "Sell the lemons" chant (133.0–145.2s). The audio notes list the model's repeat mishears so they could be normalised ("Bacon hits" = "Bacon head", "sale" = "sell", "Lemon deep oak" = "Lemon Depot", and similar). Thirteen word stamps piled up at exactly 228.78s were discarded as artifacts.
- The lyrics redo later re-measured the track with large-v3-turbo: 390 words.

## 3. The plan

- Visual idea (`MV_PREPRO_MV-6.md`): the clicker-game loop as an escalation story — one lemon stand at dawn grows into depots, a portal, a space station, and finally a mountain of cash under a portal sky. The final frame (the stand, now on top of the mountain, at dawn) rhymes with the first.
- Cast (`ASSET_BOARD.md`, `POSE_CARDS.md`): BACON HEAD — a blocky game avatar with bacon-strip hair, a white block face and a smug smirk; black jacket over a blue t-shirt — sings everything. JOE THE ALIEN — green, huge black oval eyes, yellow suit and top hat — appears from Verse 2; in any shared frame his mouth stays closed and still.
- Motif: THE LEMON (held, clicked, stacked — returns in the intro, choruses, bridge machine line and final mountain). Secondary motif: the cash mountain, bigger at every chorus.
- References: five banked stills (Bacon close-up as the primary singer reference, a Bacon portrait, Joe key art, an upgrade-panel still, the money-mountain/portal key art) plus six gameplay screenshots the user supplied in chat after the share link failed. A key fact from those stills: the game's endgame is limes, not lemons, with a cash counter reading "$1.243 octovigintillion" — that escalation flavour went into World 2 and the final chorus. Generated clips were barred from showing readable text or counters; numbers were a job for the caption layer.
- Scene plan: 18 scenes (S01–S18), fired in seven volleys — hook test first, then intro/verses, choruses, bridge, World 2, and the final-chorus peak plus outro. Every chorus occurrence gets its own take. One 16:9 master only.

## 4. How it was made

- Takes were generated from written text prompts (the vehicle files) conditioned on the banked reference stills, in volleys with QC after each (`VOLLEY_PROGRESS.md`, `TAKE_HISTORY.md`). 15 takes ended in the keep pool; the assembly used 86 pieces (41 sung-phrase segments + 45 montage chunks).
- Volley 1 was the hook test: the look held on the first pull (identity, world, mouth performance). S01 take 1 was rejected for a "BACON" banner in frame; take 2 was kept for two clean windows.
- Recurring problems and fixes:
  - Action beats invading the sung lines: S03 and S04 take 1 were rejected because the character turned sideways or bent down mid-line (a button slam, a cash scoop). The re-fires removed the actions and locked the facing; both passed. After that, all verse vehicles were written action-free.
  - Readable text in the picture: S07 take 1 (a "Depot District" sign) and S08 takes 1–2 (shopfront signage, then lettering printed on a lemon crate) were rejected on the same grounds twice — the lettering rode the props, not the set. S08 take 3 fixed it by redesigning the scene as an empty yard with no crates in frame.
  - Wrong repeat counts: S13 (the bridge's sustained four-chant scene) twice delivered only 3 of 4 chants; S18 (outro) delivered 2 of 3. Neither got a third singing attempt; both were covered at assembly (see below).
  - S15: take 1 was rejected (last line cut off at the clip edge, plus a readable "12" numeral and pseudo-text placards); take 2 fixed the text and the line ending but never sang the head words of the last line. The clean L5–L7 part was used; the missing line head became a montage-plus-captions cover.
  - S11 (Chorus 2 montage): the generation call failed twice with `integrity_check_failed` on the identical prompt, and the standing rule was not to retry it as written. The parent's redesigned prompt (a different scene, conditioned on a gameplay still) succeeded on the first try.
  - S16 (the final-chorus peak) came back at 1168×640 instead of 1280×720 — three reference stills dragged the raster down — and was upscaled in its slot at assembly.
- Assembly (`MV6_ASSEMBLY_NOTES.md`): mouth onsets were measured from 4 fps face-crop strips (12 fps where needed) and each phrase was fitted with one smooth speed warp anchored to the visible mouth, not the take's audio. Captions were the verbatim lyric sheet (69 events) plus a kinetic type layer (189 events). Sanctioned montage covers: all chorus L4 "Click, upgrade, sell…" lines, the chorus echo tails, the bridge chants including the failed S13 slot, the head of Verse 3's last line, the final-chorus mantra stack, intro hook #3 (no singing take of it exists), and outro chants 2–3 — in each case the captions carry the words over world/machine picture. Disclosed warp extremes: slowest segment 1.925× slowdown (inside the 2× cap), fastest 1.38× speedup; three segments above 1.5× slowdown are named in the notes.

## 5. QC and problems

- Gate 1: 59 of 68 sung onsets were clean. Nine onsets were late (the mouth lagged the song by up to 0.95s); all were re-anchored to the measured visible mouth opening, and one montage chunk that showed a closed face under an onset was swapped for a money plate. Gate 2 verified 9 of 10 fixes; the intro hook still landed late and got one more re-anchor. Gate 3: final tally 67 of 68 onsets open or articulating at the onset. The one soft onset is disclosed: the outro lead-in "Bacon head…" — the only outro take's mouth is closed at the onset and its small mouth movements land mid-phrase; no better picture exists.
- Audio: the decoded audio of the master is bit-exact against `track.mp3` (all 10,982,400 samples). Motion: the only near-freeze (13.71–15.71s) sits inside the wordless click gap; nothing is frozen under sung words.
- **Format correction 1 (2026-11-06, user report):** the delivered master played silent on phones — the song had been stream-copied into the MP4 as a raw MP3 stream, which desktop tools decode but the iPhone player renders silent. Fixed in place: video copied untouched, audio re-encoded to AAC. The original file is preserved in `work/fix_2026-11-06/`.
- **Format correction 2 (2026-11-06, user verdict ~10:50 EST):** "i cannot load or view this — use the exact format used for all the other mv." Comparison against the MV-2/3/4/5 masters found one difference: MV-6 had been encoded at CRF 15 (150 MB) where every other master used CRF 18. Re-encoded with the house recipe (libx264, preset medium, CRF 18, audio copied bit-exact). This is the delivered master: md5 `206ee9b07b85e9731708d96eec67e927`, 111,261,800 bytes, 5,491 frames. A 50 MB chat copy was also made on the user's order (video bitrate only; audio identical).
- **Lyrics redo (2026-11-12):** same user verdict as MV-4/MV-5 (2026-11-12 ~12:41 EST — on-screen lyrics wrong, no alignment to the music). Only the caption layer was replaced; takes, cut, audio and the mouth fixes stand. Method: a full-clip large-v3-turbo pass (390 words) plus separated-vocal transcriptions of the five densest spans as the deciding witness (`work/lyrics-redo/LYRICS_REDO_NOTES.md`). What was wrong:
  - Wrong words: the Chorus 1 tail showed "Never gonna stop." where the song sings "Never gonna sell the lemons"; "Bacon hits" for "Bacon head selling lemons all day"; "Silver lemons" for "Sell the lemons" in two places; "Multipliers stack" had been garbled.
  - Wrong times: intro hook #3 was 0.6s early; Chorus 1 line 7 started 1s late; Chorus 2's "Never gonna stop" started 1.7s early; the outro captions were systematically ~2.3s late; one bridge chant ran 0.76s long (a fourth "sell" that is not sung) and another ran 1.98s into silence.
  - Missing entirely: "And all the lemons" (62.46–64.04s), and the bridge's sustained seven-hit "Sell the lemons" chant (133–143s) had no caption at all — 10 seconds of singing with nothing on screen. Two chorus lines that were one sung phrase had been split into two captions; the Chorus 1 tail actually has three "Never gonna stop" lines where one was shown.
  - A visible glitch was fixed as a side effect: at 127.06s the old master printed two caption layers on top of each other; the corrected timings separate them.
  - One build bug: the first redo encode wrote a font-size override in nested braces, which broke the caption renderer and printed raw tags on screen at 130.06s. That master was discarded; the delivered one is the re-encode from the fixed caption file.
  - New caption file: 318 events (72 captions + 246 kinetic). All gates passed. New master `masters/mv6_sell_the_lemons_16x9_lyrics.mp4` (md5 `442b2cfc06b5aeb667d34e32ef0b9229`) and a chat copy (md5 `7a2a61b7fa59610eea18a791ef11b7ca`), delivered 2026-11-12 ~17:35 EST, parent-verified. The base master was left untouched. Disclosed: the least certain line is "Bacon head" at 206.28–209.98s (the separated stem is silent there and the mix and sheet disagree on word order) — it was carried as measured.

## 6. Versions and verdict

- Delivered master: `masters/mv6_sell_the_lemons_16x9.mp4`, md5 `206ee9b07b85e9731708d96eec67e927` — delivered 2026-11-06 (`MV6_DELIVERED.flag`), after the two same-day format corrections above; both earlier encodes are preserved under `work/fix_2026-11-06/`. A take-sync audit during the lyrics redo found no problems beyond the caption layer.
- Lyrics-redo master (2026-11-12) is the current version for the words on screen; the base master remains the base for any further rework and is not to be overwritten.
- The user's recorded verdicts on this project are the two format reports on delivery day (silent on phones; "use the exact format used for all the other mv") and the shared 2026-11-12 lyrics verdict. No other playback verdict is recorded in the folder.

## 7. Where it shipped

- The records record delivery in chat (house master, the 50 MB chat copy, and later the lyrics-redo chat copy). No platform post (Instagram, Threads, TikTok) is recorded in the project folder — the record doesn't say whether it was posted anywhere.
- No hold or exclusion for MV-6 is recorded in its folder.

## 8. Key files

- `PROJECT_RECEIPT.md` — intake: what the user sent, rights, format. `MV_PREPRO_MV-6.md` — the 18-scene plan. `ASSET_BOARD.md` + `POSE_CARDS.md` — characters, references, poses.
- `AUDIO_NOTES_MV6.md` + `LYRIC_TIMELINE.md` — tempo, the corrected head-of-song measurement, section map, mishear list.
- `TAKE_HISTORY.md` + `VOLLEY_PROGRESS.md` — every take and verdict across the six volleys.
- `MV6_ASSEMBLY_NOTES.md` — mouth-event map, warp table, the three gates, disclosures, and both format corrections.
- `work/lyrics-redo/LYRICS_REDO_NOTES.md` — the 2026-11-12 caption redo, in full.
- `MUSIC_VIDEO_LEDGER.md` — the master list. `MV6_DELIVERED.flag`, `MV6_LYRICS_DELIVERED.flag` — delivery records.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: a Threads promo for MV-6 was posted between 2026-11-07 and 2026-11-09, before the release plan existed (found by the live platform audit of 2026-11-16). MV-6 therefore counts as already posted on Threads and must not be re-posted there as new, and the release plan excluded MV-6's base version from the alternate-take tier as too close to the posted master. (Source: research/SESSION_LESSONS.md, Distribution.)
