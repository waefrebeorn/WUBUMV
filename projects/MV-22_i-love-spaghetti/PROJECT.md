# MV-22 — "I Love Spaghetti" — how it was made

## 1. The song

"I Love Spaghetti" is a straight, joyful food song: a chef singing his love for spaghetti, penne, meatballs, marinara and parmesan, with the hook "I love spaghetti / I love pasta" repeated through three choruses and an outro. The structure is intro, two verses, two pre-choruses, two choruses, a breakdown of short chants ("Spaghetti / Spaghetti / So so good / Pasta pasta / Meatballs sauce / Love it all"), a final chorus, and an outro — 63 lyric lines in all.

The track arrived on 2026-11-20 as a user upload: a Suno lyric video (824x1464 at 10fps, lyrics burned in as scrolling karaoke), saved as track.mp4. The audio file track.mp3 already existed from a first intake pass. The track runs 174.400 seconds. There is no Suno prompt file in the project folder; the record does not say what prompt produced the song.

## 2. Intake and analysis

- Duration: 174.400s by ffprobe.
- Tempo: measured at 122.5 BPM (spectral-flux onset envelope plus autocorrelation, on a 16k mono copy). Beat period 0.4898s, beat phase 0.260s. The nearest rival candidates (122, 121.5, 121, 120.5 BPM) all scored lower.
- Energy: the track builds gently — opening 5-second window at −21.9 dB, final third averaging −17.4 dB, peak window at 150s (−16.4 dB), loudest 2 seconds at 172s. Total dynamic range across 5-second windows is about 5.5 dB.
- Lyric timeline: the lyric text comes from OCR of the burned-in lyric sheet in the uploaded video (lyrics.txt), frame-verified against the video. Timing comes from a full-clip transcription (large-v3-turbo, no voice-activity filter): 212 words, first word "Spaghetti" at 3.38s, last word ending 171.70s. The sheet's line sequence was aligned to that word stream to make the 63-line grid in LYRIC_TIMELINE.md. Most lines are marked confirmed; a handful are inferred where the transcription could not separate them, and one line — "Penne for the older mouths" (L24) — could not be heard by the transcription at all (it heard "And for the old mouse"), so its span (61.16–63.46s) was inferred between its neighbours and the sheet text governs.
- Known sheet-vs-performance quirks, all logged at intake: the sheet writes three "yeah"s per chorus but the performance sings extra "yeah" ad-libs; the transcription heard a stray "Why?" at about 72.6s that is not on the sheet; in the final chorus the two "I love pasta" lines (L52/L53) share one span, 129.24–134.50s, and were split at the midpoint for subtitles.

## 3. The plan

One world for the whole video: a cozy Italian family trattoria — open kitchen and dining room, exposed brick, copper pans, hanging garlic braids, red-and-white checkered tablecloths, warm evening light, and no text anywhere in the picture. The style is warm photoreal live action, 16:9, golden light, shallow depth of field.

- Cast (original characters, adults only, with the identity description restated in every scene prompt): Marco, the singer — a jovial Italian chef in his early fifties, salt-and-pepper hair swept back, big dark moustache, white double-breasted chef jacket, red neckerchief, flour-dusted dark apron. Rosa, his wife — late forties, dark hair in a neat bun, burgundy blouse, black waist apron. Background guests: an elderly gentleman in his seventies with round glasses and a grey cardigan, a woman in her thirties in a green dress, a tall man in his thirties in a blue shirt.
- Reference stills were generated in-project and read back by eye before use: Marco, Rosa, the trattoria dining room, and the kitchen (four refs, hashes recorded). The kitchen ref shows the giant pot with its lid off, so the lid-lift scenes prompt the lid explicitly.
- Structure: 25 scenes, each with its own staged event, tiled across the full 174.40s. Marco sings almost everything; Rosa leads the wordless candle-pass scene and performs the serving twirl in S13 while Marco sings from the pass behind her. The song's two wordless spans ship as planned wordless event scenes: the pasta machine (S02) over the intro-to-verse bridge, and the long-strand carry (S18) plus the candle pass (S19) over the post-breakdown instrumental.
- Recurring action, staged exactly three times, bigger each time: the fork twirl — Marco's teaching demo to the elderly guest in the pre-chorus (S06), Rosa's service twirl (S13), and the whole table twirling in unison at the peak (S23, on the loudest window around 150s). A bookend frames the video: the giant pot's lid lifts in the first scene (S01, already lifting at frame 0) and again in the last (S25), which ends on the pot steaming quietly.
- Cut-density plan: verses around 18 cuts/minute, pre-choruses held to one scene each, choruses around 20, the breakdown a fast chant-relay montage at about 45, the outro down to about 8.
- Before firing, every scene event was checked against the event ledgers of MV-20, MV-21 and MV-25 to make sure none of their staged events was reused.

## 4. How it was made

Generation route: one written prompt per scene (the mv22_s01–s25 vehicle files), each conditioned on the reference stills, asking for exactly 10 seconds at 16:9, 1280×720. Within a section, a take could be chained from the previous take's last frame; the record forbids chaining from a rejected take. Scenes fired in five volleys across 2026-11-20, with a budget of 40 generations. Total spend was 28; there were no generator refusals and no rate-limit errors.

Each take was checked three ways: its own audio was transcribed and the words compared against the scene's lines (the wrong-lyric score), a motion measurement (mean frame difference and longest near-still run), and an eye read of frames for the staged event, identity, text, and adults-only.

Volley 1 included the chorus-hook test scene (S07, the standing ovation). It passed, so the plan's look was confirmed and the remaining volleys fired as planned.

Notable re-fires and why:

- S01 (the lid lift): take 1 sang the line sprawled across 3.38–7.06s and repeated the final word "good." The re-fire's prompt added "briskly and energetically, the whole line delivered ONCE only in about two seconds." Take 2 sang it once, in full, and shipped in a three-part assembly (a slowed wordless head cover of steam and stride, the sung span warped, a natural tail). Take 1 was rejected.
- S04 (the sauce ladle): take 1's delivery sprawled over 0.0–8.94s against a 5.72s song span. Take 2 had the same sprawl and no gain, so it was rejected and take 1 shipped with the warp disclosed.
- S10 (the fresh batch): take 1 sang the wrong delivery — it repeated L22 and dropped "Delicious" from L23. Take 2 sang both lines once each, in full, and shipped; take 1 was rejected.
- Every other scene shipped its first take.

Assembly: each scene was cut to its window and speed-adjusted at phrase level — the take's measured sung span was warped onto the song's span (the warp factor k), then resampled to a uniform 24fps — and the 25 scenes were tiled contiguously into 4,186 frames (round(174.400 × 24); the extra 0.017s sits in the wordless outro tail). S17 (the chant relay) was assembled as seven sub-cuts landing on the chant onsets. The master audio is the full track, re-encoded as AAC 48kHz from track.mp3, never stream-copied. The master carries a soft subtitle track of 63 lyric cues and the "~ WuBu ~" gold corner mark, bottom-right.

## 5. QC and problems

- **The first master failed and was deleted.** It probed at 185.250s / 4,446 frames against the track's 174.400s / 4,186 — about 6% slow against the song, and worse, the warped segments' content spans were wrong (the worst-warped scene held only 3.83s of its 7.48s sung delivery). Root cause: the segment build scaled timestamps (fps before setpts) without resampling frames, then truncated each segment to its first n frames. The fix was made at segment level — warp the timeline first, then resample to 24fps — with per-segment assertions on exact frame count and duration; all 41 parts passed, the joined file re-probed at 4,186 frames / 174.416s, the worst warp's content was spot-checked by eye, and the master was re-encoded in a single pass. The bad master was never delivered.
- **Master checks on the fixed master, all passing:** spec probe (1280×720, 24fps, 4,186 frames counted, audio exactly 174.400s, 63 subtitle cues, faststart); a CRF-18 size proof (the master's video stream is 1.819× the size of a CRF-23 encode of the same file); freeze detection over the full master found zero frozen spans; frames at ten song onsets were read by eye (lid raised mid-word at the first line, belting at the hook, the whole room twirling at the peak); the corner mark reads exactly "~ WuBu ~" on all sampled frames.
- **Wrong-lyric check:** every shipped singing take scored 1.00 after hand-checks, except S06 at 0.929 — its "Yum" interjection is not audible in the take's transcription, though all content words are sung. Several hand-check overrides are logged where the transcription's screening hid quiet words that were in fact sung ("stable" heard as "table," "Penne" heard as "Bene," and repeated-line words at low confidence in six scenes).
- **Motion and casting checks:** every take's longest near-still run measured 0.0s; all cuts land on frames already moving; every shipped take was eye-checked adults-only.
- **Disclosed flaws shipped with the master:** eight scenes sit outside the comfortable 0.80–1.25 warp range, most speeding a drawled delivery up — S10 is the extreme at 1.95× speedup (word-perfect take; internal drift no more than 0.35s). Four wordless spans are stretched, the deepest being S06's tail at exactly the half-speed floor. A small equipment brand badge on the pasta machine is faintly present in S02's used span (the trim keeps it small). S09 and S16 sing two of the song's three "yeah"s; the third is covered by stretched mouth motion. S07 has small blurred wall pictures in the background, no legible text. And the standing limit for all of these videos: mouth movement may lag the song's onsets by a few tenths of a second on some lines; no frame-exact lip-sync is claimed.
- **Subtitle fix after delivery.** The delivered master carried only a soft subtitle track, which chat and social players do not render. A follow-up job the same day built word-timed karaoke subtitles (sheet text, timed from the transcription's word timings; sung word highlighted yellow) and burned them into two extra masters — a subtitled house master and a subtitled chat copy — verified by frame grabs mid-line and a freeze check.

## 6. Versions and verdict

- **House master:** masters/mv22_i_love_spaghetti_16x9.mp4 (md5 9f7588c0…), 89.7 MB, 4,186 frames, 174.417s, 1280×720 at 24fps, CRF 18, AAC audio, 63 soft lyric cues, faststart.
- **Subtitled house master:** masters/mv22_i_love_spaghetti_16x9_subs.mp4 (md5 efa53afb…), 86.3 MB, same frame count and duration, karaoke subtitles burned in, soft track kept.
- **Chat copy:** masters/mv22_i_love_spaghetti_chat.mp4 (md5 d7bbabd3…), 40.3 MB, bitrate-capped encode from the house master, audio and subtitles copied.
- **Subtitled chat copy:** masters/mv22_i_love_spaghetti_chat_subs.mp4 (md5 3778752e…), 46.0 MB.
- The first master (md5 f4640464…) failed the duration check and was deleted before delivery; it is not a version anyone received.
- Delivered 2026-11-20 (MV22_DELIVERED.flag). The project folder does not record a user verdict on the finished video. It does record that the subtitle fix was made because the user pointed out (in two messages) that the soft subtitle track did not show in chat/social players.

## 7. Where it shipped

The project folder records delivery of the masters on 2026-11-20 and nothing further: no platform postings, holds, or exclusions are recorded in the folder. The record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

- `INTAKE.md` — the upload, the lyric-sheet source, and the six logged uncertainties.
- `AUDIO_ANALYSIS.md` — measured tempo, energy arc, and the transcription summary.
- `LYRIC_TIMELINE.md` — all 63 lines with spans and match status.
- `MV_PREPRO_MV-22.md` — the full plan: world, cast, energy arc, the twirl motif, and the 25-scene table.
- `REFERENCE_STACK.md` — the four reference stills and how each scene used them.
- `mv22_s01–s25_vehicle.txt` (plus `_v2` files for S01, S04, S10) — the per-scene generation prompts, before and after re-fire edits.
- `TAKE_HISTORY.md` — every take's scores, eye read, and verdict, volley by volley.
- `VOLLEY_PROGRESS.md` — volley state and spend (a mid-build snapshot; TAKE_HISTORY.md carries the final state).
- `CUTLIST.md` — the assembly record: window, take, lines, and warp for all 25 scenes.
- `GATE_LOG.md` — the duration defect and fix, the master checks, and every disclosed flaw.
- `COMPLETION.json` — the one-page summary: masters, hashes, spend, QC results.
- `SUBS_FIX.json` — the burned-in karaoke subtitle job and its verification.
- `lyrics.txt` — the lyric sheet as OCR'd from the uploaded video, frame-verified; `lyrics_draft.txt` is the raw OCR before cleanup.
- `work/` — the intake and assembly tooling, per-take transcription checks (work/qc/), and the subtitle build files.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: MV-22 was posted twice on Threads in a lane race. The copy to keep is 18128969353809923; the duplicate, 17886467211527740, is the one to remove in-app. (Source: research/SESSION_LESSONS.md, Distribution.)
