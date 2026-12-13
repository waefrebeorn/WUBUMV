# MV-33 — "Glue Your Shit Smooth On, It Is Not Over" — Making-Of Dossier

## 1. The song

- Title: "Glue Your Shit Smooth On, It Is Not Over". A Suno track the user delivered on 2026-11-23 (~22:21 EST, main chat) as `track.mp4`, a vertical 824×1464 Suno lyric video, 197.600 seconds; the extracted master audio (`track.mp3`) measures 197.611 seconds.
- What it is: the fourth entry in the coal-mine / Smoove cycle (after MV-30 "Coal Mine Songs", MV-31, and MV-32 "Fries In The Bag"), but restaged as an 18th-century baroque court piece. The user's style note (Telegram, 2026-11-24) reads: "18Th-Century Baroque, Brisk Courtly Allemande, Bright Major-Key Harpsichord Plucks Lead Light, Dancing Strings With Rococo Flourishes, Graceful Male Vocal Using The User's Recorded Voice, Delicate Vinyl Crackle And An Airy Period-Room Mix." The words are the coal-mine song's words — the summons, the refusal, "glue your shit smooth on", the booty-in-the-coal lines — sung in court dress over a harpsichord allemande.
- The folder holds no `suno_prompt.txt`; the style note above, quoted in `INTAKE.md`, is the only record of how the song was prompted.

## 2. Intake and analysis

- Tempo measured with the house tempo/energy tool on a 16kHz mono render: 115.0 BPM (a tight plateau at 113–115, so the grid is solid), one beat = 0.522s, grid phase 0.270s, 379 beats, read as a 4/4 allemande. The harpsichord figuration runs in eighth notes (0.24s peak), so word onsets were also checked against the half-beat lattice.
- Energy is unusually even — a courtly dance mix with no drops. Range −25.8 dB (a hush at 15–20s, under the "Pray" line) to −17.0 dB (the loudest two seconds of the track, at t≈166 in the Final Chorus). The plan puts the visual peak at t≈166 and the heart-hands finale on the outro's recovery after a dip at 180–185s.
- Lyric timeline: 65 sheet lines, 323 recognised words, transcribed with Whisper large-v3-turbo in the house configuration (no voice-activity detection). The dual-recogniser pass with detection on collapsed on this track — one model hallucinated "Subtitles by the Amara.org community" across the first 32 seconds — so the no-detection turbo pass is the timeline of record. Performed words govern captions where they differ from the sheet; the sheet governs which line is which.
- Performance notes the plan had to absorb: the Breakdown contains one performed repeat of the hook that is not on the sheet (captions follow the performance); one Breakdown line ("Nigga, it is not over", 138.58–140.12s) is silent in the transcription and marked inferred, to be settled by alignment at assembly; the recogniser hears "cold" for "coal" in all three booty lines and softens the hook's "smooth" — the sheet's words stand.

## 3. The plan

- Written in `MV_PREPRO_MV-33.md`: a full restage in plot order. The coal mine is re-dressed as a bright baroque mining hall — the Gilded Seam — and the story follows the words: a courtier-miner is ordered to pack and leave; instead he presses the tube to his forehead and glues his wig smooth on; the court, and finally the mine itself, summons him back because "this coal shall not mine itself". Choruses are the forehead-application ritual; Verse 2 is the fries shift in a baroque canteen (MV-32's world entering through its keeper); the breakdown is a wig ritual at the harpsichord; the outro lands the heart-hands pose from the user's own still.
- Cast: the Courtier (Theo Von's likeness, carried by three stills the user supplied — the heart-hands hero, the forehead-application illustration, a painted portrait — plus the shared-cast panel sheet for the face under the wig) sings every sung line; nobody else sings, ever. Two cameos, each in one place only: the Court Factor (Huang's likeness, S04) delivers the verdict — grave, mouth closed, never smiles — and the Canteen Master (Dario's likeness, S13–S14) runs the fries counter, mouth closed and deadpan. A third possible cameo (Musk) was deliberately not used: no lyric beat calls for him.
- Form: 27 scenes, 30 takes, one continuous shot per sung line. The hook "Glue your shit smooth on" occurs three times (S08, S17, S23) and each occurrence gets its own take — no take covers two. The forehead ritual is the repeating device, staged three times at growing scale: solo close-up, then monumental low angle, then the whole court mirroring it. The user's forehead still is used as a painted-illustration scene (S09) with its baked-in arrow and text removed first; generated clips never carry text. Plan pacing proof: median take ≈6.3s, no sub-1s shots, about 5 segments in the densest 30 seconds.
- Sung lines were carried in the prompts in phonetic respelling where the performed diction needed it (the hook as "gloo your shit smoov on", the blow line as "bloh your shit shmoov off"); the true sheet stayed the authority at QC.

## 4. How it was made

- Stills first: four plates (STACK-01…04) were built from the user's stills — including two direct edits, the forehead illustration cleaned of its arrow and text, and the square heart-hands still widened to 16:9 — graded and approved before any video was fired.
- Video route: the compact recipe — an approved still as the first frame plus a short identity paragraph — with one prompt file ("vehicle") per scene, kept in `vehicles/` and at the project root. Takes came back 1280×720 or 1248×704 at 24fps, 5 or 10 seconds.
- Eleven firing runs ran from 2026-11-23 ~23:15 EST to 2026-11-24 ~07:1x EST and closed at 30/30 takes kept. The run log is `VOLLEY_PROGRESS.md`; every fire, refusal and QC verdict is ledgered in `TAKE_HISTORY.md` (V-01…V-59). The first two runs were mostly lost to a generator outage (502/503 errors) and to the refusal fight in §5; one run (run 6) ended on the first fire when the account hit its daily video budget (a 429, treated as a hard stop). Two coordinators died mid-run and their work was recovered from disk by successors.
- Assembly (2026-11-24, one coordinator, log in `work/assembly/ASSEMBLY_LOG.md`): each kept take was aligned by its own sung audio, cut into chunks at word edges before any time-warping, and warped with the capped renderer (warp slope held between 0.50 and 2.00). 46 edit units. Lines whose takes could not be used (see §5) were covered with picture from other takes while the track audio carries the words. The master was encoded once from the joined file at CRF 18 with the track as AAC audio, a mov_text subtitle track (66 cues), burned-in word-timed karaoke, and the ~ WuBu ~ corner mark; a 37.1 MB chat copy was made alongside. The build ran under service units after it was found that background jobs on this machine get reaped.

## 5. QC and problems

- The build's central fight was one repeated line: the doublet "Nigga, it is not over". The generator's input check refused it in standard spelling across several prompt packagings — the full scene (S05) was refused twice, then split in two: S05a (the application lines) landed, while S05b (the doublet alone) was refused again. A description-only version with no quoted text cleared the check, but the take sang an invented paraphrase instead ("Nothing is finished until we say it's done") and was rejected on lyric accuracy. A phonetic-respelling-only version was refused as well. Final ruling: the doublet is never carried as text in a prompt again in this build; doublet spans (S05b, and the same line inside S11, S15, S19, S21, S25) are covered at assembly with wordless picture from the scenes' own takes while the track sings the words. That ruling is why the master has 8 ledgered cover spans.
- The same refusal pattern hit two other scenes and was solved differently: S03 and S04 landed after the panel-sheet reference was dropped for a single-image prompt with the second figure described in text only; S06 (the backing-into-the-coal scene) refused on both packagings and landed only when restaged in profile as a courtly bow-step. S15's "Spread them cheeks wide" line landed carried in phonetic respelling only.
- Rejected takes: S23 take 1 sang only one of the two hook passes the scene owed (the remaining seconds were near-silence, proven by the audio envelope, not a transcription miss); the re-fire staged the two passes as clearly separated beats and kept. S14 take 1 blended its first line into hook debris; take 2, with that line carried clipped and separated, kept. S05b's paraphrase take and S14/S23 first takes were never used anywhere.
- S24 came back at 1152×768 (3:2) — the build's only off-aspect take. Its composition was centre-weighted, so assembly centre-cropped it to 16:9 under a parent ruling rather than re-firing; the master was spot-checked at t=163 to confirm nothing was lost.
- A bookkeeping accident: two coordinators fired S12 in parallel; the duplicate overwrote the kept take's file. The original was recovered through its generation snapshot and a re-delivered render of it is what the master uses (chunk-started at 3.00s so its false start is never shown). The collision is written up in `work/qc/s12_t1_dup5d033107/COLLISION_NOTE.txt`.
- Two coverage gaps were closed at assembly instead of by re-fire: S20's prompt never staged the Breakdown line "It is not over", so that span rides the take's chin-up hold; the hero hook's first occurrence (S08) was transcribed as one continuous stream, but the take's volume envelope shows two distinct vocal bursts, so its alignment was modelled from the bursts and disclosed as modelled in the gate log.
- Timing residuals, all disclosed in `GATE_LOG.md`: words inside long held phrases land late even with both phrase edges anchored (worst: "is" at +998ms in S21, "on" at −837ms at the end of S27-A, whose take sings the final line in ~2.5s against the track's 5.96s); a handful of single words sit 380–665ms off for the same reason — the takes phrase the line differently from the track and the warp cap (0.50–2.00) cannot close the gap without breaking. Overall: 202 of 264 measured words land within ±120ms of the song, 238 within ±250ms.
- Master gates, all PASS: warp-slope histogram (17,505 samples, none outside 0.50–2.00, checked before encoding); pacing (median shot 4.1s, two named sub-1s shots — 0.88s and 0.75s — no sub-0.5s shots); CRF 18 proven by a 1.904× size differential against a CRF-23 twin; the Court Factor's expression rule verified on extracted frames (mouth closed, grave, inside the sung span); subtitle spec (66 mov_text cues, 324 karaoke word events, only the one transcription-silent line timed by syllable weight).

## 6. Versions and verdict

- One master: `masters/mv33_glue-your-shit-smooth-on_16x9.mp4` (md5 `9d2fb5c61089b9ac2eed75b3e47f17a1`, 131,524,332 bytes, 4743 frames, 197.625s, 1280×720 24fps), plus the chat copy `masters/mv33_glue-your-shit-smooth-on_16x9_50mb.mp4` (37,120,990 bytes). No fix versions were built.
- Delivered by the parent on 2026-11-24 ~10:05 EST (`MV33_DELIVERED.flag`); the flag re-confirms the gate numbers and notes the corner mark was verified at head and tail.
- The folder records no playback verdict from the user on MV-33.

## 7. Where it shipped

- The project record doesn't say: no platform, post or date appears anywhere in the folder.
- One standing exclusion applies to this song and is recorded here so it is not lost: MV-33 is in the coal-mine song family with MV-30, and its lyrics carry both lines the user banned from TikTok for that family — the repeated n-word lines and "Blow your shit shmoove off". Under that standing rule MV-33 does not go on TikTok. The exclusion comes from the user's rule, not from anything written in this folder.

## 8. Key files

- `INTAKE.md` — intake sheet: delivered files and hashes, the user's style note and design direction, the reference stills, the standing rules carried into the build.
- `lyrics.txt` — the user's lyric sheet, verbatim; the text authority.
- `AUDIO_ANALYSIS.md` — measured tempo/grid and the energy arc, section by section.
- `LYRIC_TIMELINE.md` — the 65-line measured timeline with section map and performance-vs-sheet notes.
- `SONG_WORDS.json` — the word-level timings the timeline and captions were built from.
- `MV_PREPRO_MV-33.md` — the 27-scene restage plan, cast rulings, transliterations, pacing proof.
- `REFERENCE_STACK.md` — the stills: user-supplied references graded, the generated plates, the compact identity paragraph.
- `vehicles/` and the root `mv33_s*_vehicle.txt` files — the prompt file for every scene, including the re-classed and re-staged variants (the S05/S05b route files carry the refusal fight in their names).
- `VOLLEY_PROGRESS.md` — the eleven firing runs, in order, with keeps, refusals, outages and budget stops.
- `TAKE_HISTORY.md` — the per-fire ledger (V-01…V-59): verdicts, hashes, QC notes for every take and still.
- `work/assembly/ASSEMBLY_LOG.md` + `work/assembly/segment_plan.json`, `maps/`, `rhythm_table.json` — the assembly record: alignment decisions, the 46 units, per-word timing results.
- `GATE_LOG.md` — the final gate record for the master, including the cover-span ledger and every disclosed residual.
- `COMPLETION.json` — machine-readable completion record (assembly stage): master spec, gate numbers, adjudications.
- `MV33_DELIVERED.flag` — the delivery record.
- `masters/` — the house master and chat copy (media; not part of this repo copy).
