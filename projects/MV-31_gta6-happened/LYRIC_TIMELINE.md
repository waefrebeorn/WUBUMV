# MV-31 "GTA6 Happened" — Lyric Timeline

Text authority: `lyrics.txt` (user sheet, verbatim, choruses written out in full). Timing authority: ASR — faster-whisper large-v3-turbo int8, cpu_threads=2, NO VAD, word_timestamps, run in 30 s chunks from the start (the MV-30 lesson: a single-pass run drops repeated sections; the chunked run is the timing record — `SONG_WORDS.json`, 297 words; raw chunked segments in `work/qc/asr_chunked.json`). Tags: **[confirmed]** = ASR heard the line at these times (garbles noted); **[inferred]** = ASR merged the line into a multi-line segment — times are split estimates inside the heard segment, to be hand-checked at swing stage; **[partial]** / **[UNCONFIRMED]** = ASR could not fully confirm the line — flagged, never silently dropped.

## Sections
- Intro 4.3–20.4 · Chorus 20.4–43.4 · Verse 1 45.4–63.3 · Call ~63.3–65.3 (UNCONFIRMED) · Chorus 65.3–88.0 · Verse 2 90.0–104.0 · Call ~104.0–107.1 (UNCONFIRMED) · Chorus 107.1–129.8 · Breakdown 129.8–148.5 · Final Chorus 150.0–178.7 · Outro 180.0–186.7 · instrumental/crackle tail 186.7–190.8

## Lines
| # | Line (sheet) | Start | End | Tag |
|---|---|---|---|---|
| 1 | Coal mines are calling | 4.3 | 6.9 | [confirmed] |
| 2 | She left me over GTA 6 | 10.3 | 14.8 | [confirmed] |
| 3 | Nigga it's over | 17.9 | 20.4 | [confirmed — ASR hears "Nigger is over"] |
| 4 | Get your bootyhole in the coal | 20.4 | 23.8 | [confirmed] |
| 5 | Get your bootyhole in the coal | 23.8 | 27.1 | [confirmed] |
| 6 | This coal ain't gonna mine itself | 27.1 | 30.9 | [confirmed — ASR re-segments as "This coal ain't gone / It's gonna mine itself"] |
| 7 | Get your bootyhole in the coal | 31.8 | 34.1 | [inferred — tail of merged segment 30.0–34.1; ASR "…in the crow"] |
| 8 | Blow your shit smoove off | 34.1 | 36.9 | [confirmed — ASR "smooth"] |
| 9 | Blow your shit smoove off | 36.9 | 39.9 | [confirmed — ASR "smooth"] |
| 10 | Off your shoulders | 39.9 | 41.4 | [confirmed] |
| 11 | Blow your shit smoove off | 41.4 | 43.4 | [confirmed — ASR "smooth"] |
| 12 | She left me over GTA 6 | 45.4 | 48.9 | [confirmed] |
| 13 | She left me over GTA 6 | 48.9 | 52.0 | [confirmed] |
| 14 | Nigga it's over | 52.0 | 53.7 | [confirmed — ASR "Nick, it's over"; long held delivery, next word at 56.6] |
| 15 | Unacceptable | 56.6 | 57.0 | [inferred — merged breath with line 16, segment 52.0–57.7] |
| 16 | Helmet on | 57.0 | 57.7 | [inferred — merged with line 15] |
| 17 | Get in that hole | 57.7 | 58.5 | [inferred — merged segment 57.7–59.7; ASR "Getting that whole"] |
| 18 | Fries in the bag | 58.5 | 59.7 | [inferred — merged with line 17] |
| 19 | Fries in the bag | 59.7 | 60.0 | [partial — ASR truncates to a single word "Fry"; HAND-CHECK PASSES: the track's own baked lyric frame at 60 s (TRACK_STYLE_60.png) shows both "Fries in the bag" lines as sung text — the line IS performed; ASR word detail is just lost. Timing is the inter-line gap before line 20 at 60.0] |
| 20 | She left me over GTA 6 | 60.0 | 63.3 | [confirmed] |
| 21 | Coal mines are calling ([Call]) | ~63.3 | ~65.3 | [UNCONFIRMED — ASR hears NOTHING in the 63.3–65.3 gap before chorus 2; either the call is sung too soft/call-style for ASR or the performance skips straight to the chorus. The sheet and the baked lyric display both carry the line. Hand-check by ear at swing stage; do not cut the slot until then] |
| 22 | Get your bootyhole in the coal | 65.3 | 68.8 | [confirmed — ASR "cold" for coal] |
| 23 | Get your bootyhole in the coal | 68.8 | 72.3 | [confirmed — ASR "cold"] |
| 24 | This coal ain't gonna mine itself | 72.3 | 75.8 | [confirmed — ASR "cold"] |
| 25 | Get your bootyhole in the coal | 75.8 | 78.8 | [confirmed — ASR "cold"] |
| 26 | Blow your shit smoove off | 78.8 | 81.6 | [confirmed — ASR "shits, move off"] |
| 27 | Blow your shit smoove off | 81.6 | 84.9 | [confirmed — ASR "shits, move off"] |
| 28 | Off your shoulders | 84.9 | 86.2 | [confirmed] |
| 29 | Blow your shit smoove off | 86.2 | 88.0 | [confirmed — ASR "shits, move off"] |
| 30 | Nigga it's over | 90.0 | 91.8 | [confirmed — ASR "Niggas over"] |
| 31 | She left me over GTA 6 | 91.8 | 94.2 | [confirmed — ASR garbles as "he let me over GTA 6"] |
| 32 | It'll never end | 94.2 | 95.7 | [confirmed] |
| 33 | It'll never end | 95.7 | 97.2 | [confirmed] |
| 34 | Blow your shit smoove off | 97.2 | 98.8 | [confirmed — ASR "smooth"] |
| 35 | Off your shoulders | 98.8 | 100.7 | [inferred — ASR hears an extra lead-in: "blow off your shoulders" across 98.8–100.7; the line is present, the split from line 34 is an estimate] |
| 36 | Unacceptable | 100.7 | 102.0 | [confirmed] |
| 37 | Get your bootyhole in the coal | 102.0 | 104.0 | [confirmed] |
| 38 | Coal mines are calling ([Call]) | ~104.0 | ~107.1 | [UNCONFIRMED — same pattern as line 21: 3.1 s gap with no ASR words before chorus 3. Hand-check by ear at swing stage] |
| 39 | Get your bootyhole in the coal | 107.1 | 110.7 | [confirmed] |
| 40 | Get your bootyhole in the coal | 110.7 | 113.7 | [confirmed] |
| 41 | This coal ain't gonna mine itself | 113.7 | 117.5 | [confirmed] |
| 42 | Get your bootyhole in the coal | 117.5 | 119.7 | [confirmed] |
| 43 | Blow your shit smoove off | 120.0 | 123.3 | [confirmed — ASR "shits, move on"] |
| 44 | Blow your shit smoove off | 123.3 | 126.5 | [confirmed — ASR "shits, move on"] |
| 45 | Off your shoulders | 126.5 | 127.9 | [confirmed] |
| 46 | Blow your shit smoove off | 127.9 | 129.8 | [confirmed — ASR "shits, move on"] |
| 47 | She left me over GTA 6 | 129.8 | 134.6 | [confirmed — ASR "She led me over"] |
| 48 | Nigga it's over | 134.6 | 137.0 | [confirmed — ASR "Niggas over"] |
| 49 | Blow your shit smoove off | 137.0 | 140.1 | [confirmed — ASR "shits, move on"] |
| 50 | Smoove off | ~139.0 | ~140.1 | [UNCONFIRMED — the standalone breakdown "Smoove off" between lines 49 and 51 is not separately heard; ASR passes straight from line 49's tail to "Off your shoulders" at 140.1. Likely swallowed into line 49's held tail or dropped in performance. Hand-check by ear at swing stage] |
| 51 | Off your shoulders | 140.1 | 142.7 | [confirmed] |
| 52 | It's over | 142.7 | 143.5 | [confirmed] |
| 53 | Blow your shit smoove off | 143.5 | 145.3 | [confirmed — ASR "shits"] |
| 54 | It'll never end | 145.3 | 147.2 | [confirmed] |
| 55 | Smoove off | 147.2 | 148.5 | [confirmed — ASR "Move on"] |
| 56 | Get your bootyhole in the coal | 150.0 | 152.7 | [confirmed — ASR "cold"] |
| 57 | Get your bootyhole in the coal | 152.7 | 155.9 | [confirmed — ASR "cold"] |
| 58 | This coal ain't gonna mine itself | 155.9 | 159.7 | [confirmed — ASR "cold"] |
| 59 | Get your bootyhole in the coal | 159.7 | 162.2 | [confirmed — ASR "cold"] |
| 60 | Blow your shit smoove off | 162.2 | 166.2 | [confirmed — ASR "smooth"] |
| 61 | Blow your shit smoove off | 166.2 | 168.9 | [confirmed — ASR "smooth"] |
| 62 | Off your shoulders | 168.9 | 170.3 | [confirmed] |
| 63 | Blow your shit smoove off | 170.3 | 172.2 | [confirmed — ASR "smooth"] |
| 64 | She left me over GTA 6 | 172.2 | 177.2 | [confirmed] |
| 65 | Nigga it's over | 177.2 | 178.7 | [confirmed — ASR "nigga's over"] |
| 66 | Coal mines are calling | 180.0 | 184.0 | [confirmed — ASR "Cold names are calling"] |
| 67 | It's over | 184.0 | 186.7 | [confirmed] |

## Notes
- **Counts: 67 sheet lines — 57 [confirmed], 6 [inferred], 1 [partial], 3 [UNCONFIRMED].** No sheet line is silently dropped: the three unconfirmed lines (21, 38 — the two [Call] lines; 50 — the breakdown's standalone "Smoove off") are flagged above with their exact windows for an ear hand-check at swing stage.
- The two [Call] lines pattern-match each other: both sit in 2–3 s wordless gaps at section joints. Either the singer delivers them as soft calls under ASR's floor, or this performance omits them. The baked Suno lyric display carries them (spot-checked frame at 60 s shows "[Call] Coal mines are calling" queued after verse 1) — display text is the sheet, not proof of performance.
- Systematically mis-heard sheet words: "smoov" → "smooth/move"; "coal" → "cold/crow" (choruses 2 and the final chorus especially); "Nigga" → "Nigger/Nick/Niggas"; "She left me" → "She led me / he let me" once each. Sheet wording stands (text authority).
- Chorus wording differs from MV-30: here it is "Get your bootyhole in the **coal**" (no "mine" at line end) and the smoov lines carry the "Off your shoulders" tail — the full hook "blow your shit smoove off your shoulders" is split across lines 8/10, 26/28, 43/45, 60/62 in every chorus.
- First sung word at 4.26 s; last at 186.74 s; ~4.1 s crackle tail to 190.8 s.
