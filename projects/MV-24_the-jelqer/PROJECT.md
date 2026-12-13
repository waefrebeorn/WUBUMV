# MV-24 — "The Jelqer" — how it was made

## 1. The song

"The Jelqer" is a crude comedy western ballad: a storyteller sings the tale of a wanted outlaw — "I said the Jelqer is a wanted man, and makes his way all across the land" — through verses about the town wanting him caught, ending on "Tell you what he's done." The burned-in lyric sheet censors its own strongest words with asterisks (d*ck, Qu**f, f*ck), and that censorship is part of the record: the sheet text, asterisks included, is what the subtitles show. There are only 19 lyric lines and no section tags on the sheet.

The shape is unusual: a 63.5-second instrumental intro (with two spoken "Thank you" stage-patter bits at 3.70s and about 34.8s that are not sheet lines), then four sung blocks separated by gaps — block A (63.52–76.52s, L01–L05), a 6-second gap, block B (82.54–96.04s, L06–L09), a 17.4-second gap, block C (113.46–132.68s, L10–L13), a 6.5-second gap, the final block D (139.14–158.90s, L14–L19), and a 7.5-second instrumental outro.

The track arrived on 2026-11-20 as a user upload: a Suno lyric video (824x1464 at 10fps, lyrics burned in as scrolling karaoke), saved as track.mp4; track.mp3 already existed from a first intake pass. The track runs 166.400 seconds. There is no Suno prompt file in the project folder; the record does not say what prompt produced the song.

## 2. Intake and analysis

- Duration: 166.400s by ffprobe.
- Tempo: measured at 153 BPM (spectral-flux onset envelope plus autocorrelation, on a 16k mono copy). Beat period 0.3922s, beat phase 0.220s.
- Energy: the widest swing of the three 2026-11-20 builds — opening window −21.3 dB, final third averaging −14.3 dB, peak window at 150s (−13.1 dB), loudest 2 seconds at 154s (−12.2 dB); about 8.2 dB of range across 5-second windows.
- Lyric timeline: text from OCR of the burned-in sheet (lyrics.txt); timing from a full-clip transcription (large-v3-turbo, no voice-activity filter) — only 156 words, because most of the track is instrumental: first word at 3.70s (the first "Thank you" patter), last word ending 158.90s. The transcription hears "Joker" for "Jelqer" and "Quiffin'" for the sheet's "Qu**f"; the sheet governs. One line, L02 ("And makes his way all across the land"), could not be matched in the transcription in the first block — the same line is heard in the final block (L15), and the first block's scene sings both lines as a pair.

## 3. The plan

The binding decision, written into the plan before anything was generated: the song is crude, so the picture is a clean comedy western. On screen the outlaw is only ever the Drifter — a charming rogue who gallops, ducks posses, hides in hay and tips his hat. Nothing crude, sexual or violent is depicted, no victim is ever shown, and no young person appears anywhere in the video. The crudest lines ship as wordless scenes whose staging is a clean visual rhyme, never a depiction:

- "twistin' a d*ck in his hands" → he twists a lariat loop (S08); in the repeat, he wrings out his wet neckerchief (S20).
- "bout to bust … supernova" → a firework rocket bursts over the town (S16).
- "Rubbing it out, every day" → he vigorously polishes his boot while, behind him, the Sheriff opens the jail to find the cell empty (S17).
- The "victims / sights / not comin' home" lines stay on the storyteller singing, with grown-adult crowd reactions (S11, S12).

One world: Dustwater, a dusty frontier town — one main street with a saloon (swing doors and wide porch), a jail with a barred door, a water tower, hitching posts, troughs, a poster wall, a livery stable, hay carts and rooftops, with desert flats and a mesa rim beyond. The light runs through a full day across the song: golden hour in the intro, dusk for block A, lantern night for block B, dawn in the posse gap, morning for block C, midday for the final block, sunset for the outro. The look is photoreal western shot on 35mm film — fine grain, dust amber, sage green and denim blue. No legible text anywhere: wanted posters and signs are blank weathered paper and bare wood.

- Cast (original characters, all grown adults, identity descriptions expanded into every scene prompt): Old Eli, the storyteller — 68, long silver-grey beard, deep-lined weathered face, battered brown wide-brim hat, fringed buckskin jacket over a faded red shirt, a honey-wood acoustic guitar across his knee. He sings every sung line, from the saloon porch, straight at his crowd. The Drifter — 38, short dark beard stubble, lopsided grin, black wide-brim hat pulled low, long charcoal duster, red neckerchief. He never sings: every Drifter scene is a wordless cover with his mouth closed. The Sheriff — 55, iron-grey moustache, tan duster, a silver star badge (a star shape, never text). Townsfolk are named grown adults in their thirties to seventies in each prompt; the plan states outright that nobody who could read as under 25 appears.
- Reference stills were generated in-project and read back by eye before use: Eli, the Drifter, and the town (three refs, hashes recorded). Eli's ref carries a tiny illegible brand mark on the guitar headstock, noted as a still-only flaw.
- Structure: 23 scenes tiled across the full 166.40s. Only six scenes are sung (S07, S09 as planned, S11, S12, S19, S21, S22 — all Eli on the porch); everything else is a wordless acted cover, because most of the song is intro, gaps and outro. The intro alone is six set-pieces: a head-on gallop at the camera, a posse riding the wrong way, a main-street scatter, an ejection out of the saloon doors, a peek along the blank poster wall, and the crowd settling around Eli on the porch as he opens his mouth into the first line. The hook is L01/L14 ("I said the Jelqer is a wanted man"), so the pilot volley tested three things before the rest fired: the opener look and gallop (S01), Eli's hook-singing look (S07), and the cover look (S08). A declared bookend: S01 charges at the camera; S23 gallops away into the sunset.
- Every scene event was checked against the used-events ledger — none of MV-22, MV-23, MV-25 or MV-26's events or stagings reused. The plan notes one near-neighbour on purpose: MV-23 also had a swing-door scene, but that was an entrance; S04 here is an ejection out of the doors, hands up — the reverse direction and a different gag.

## 4. How it was made

Generation route: one written prompt per scene (the mv24_s01–s23 vehicle files), conditioned on the reference stills, 10 seconds at 16:9, 1280×720. This build did not chain takes from each other's last frames: the story jumps between the porch and the acted covers, so the character refs carry the continuity. Wide-action covers fired text-first so the ref's standing pose could not lock the opening composition; everything else fired image-first. Five volleys fired on 2026-11-20 against a budget of 40 generation calls: 28 calls, 26 landed, 1 generator refusal, and 1 transient tool error that was retried at no cost. No rate-limit errors.

Each take was checked by transcribing its own audio (sung takes compared against the scene's lines; wordless takes verified silent), by a motion measurement, and by an eye read for the event, identity, legible text, and adults-only.

Notable re-fires and why:

- S07 (the tale opens): take 1 sang well (0.933) but had a legible "SALOON" sign at the top right. Take 2, shot square-on to the porch with no sign in frame, shipped.
- S08 (the lariat twist): take 1 had legible "STORE" / "GENERAL STORE" / "SALOON" signs and was rejected. Take 2 fixed the signs but came back with a clean-shaven man instead of the stubbled Drifter — the re-fire's own "clean jaw" wording caused the recast. Take 3 restored the stubble and face against a blank barn wall and shipped.
- S09 (the story promise, L04+L05): the singing prompt — the only one carrying an asterisk-censored word ("Qu**f") — was refused by the generator. Under the build's rule it was not re-fired or reworded. The window ships as a wordless cover: Eli strums and points his guitar at the crowd. The two lines remain in the burned subtitles and the soft subtitle track.
- S18 (the tumbleweed verdict): take 1 had a legible "DUSTWATER" sign that only showed at full-resolution check. Take 2 was shot from a low angle that killed the sign and shipped.
- After the pilot, a blank-fronts wording (signs and posters as blank weathered boards) went into every town prompt; the three text rejects above are why.
- Every other scene shipped its first take. Final keeper map: 23 of 23 slots covered.

Assembly: singing scenes were speed-adjusted at phrase level from their own word timings (warp the timeline first, then resample to 24fps); covers ran at natural speed with only mild fit factors. Every segment was asserted for exact frame count and duration — 24 of 24 parts exact — and the joined file was probed before the master encode at exactly 3,994 frames (round(166.400 × 24)) and 166.4167s. Before the master encode, a process check confirmed no other encoder was writing to the path. The master has word-timed karaoke subtitles burned in (155 word events across 42 lines) plus a soft track of 42 cues. Caption text comes from the sheet — asterisk censorship intact; the burned captions never show the uncensored words the transcription hears — mapped onto the transcription's timing slots. The two spoken "Thank you" patter bits are captioned as performed, and the record discloses that they are not sheet lines. Master audio is the full track re-encoded as AAC 48kHz from track.mp3, never stream-copied, and the "~ WuBu ~" gold corner mark is drawn in bottom-right.

## 5. QC and problems

The gate log runs fourteen checks, all passing. The ones with a story:

- **Zero legible text** took three re-rolls (S07, S08, S18 — section 4). In the shipped master the wanted posters are blank weathered paper, verified sheet by sheet in S05. Small texture nits remain and are disclosed: an illegible sign board in S04 at about 7s, faint poster texture in S16's first frame, pseudo-print texture on S18's poster sheets — no readable words anywhere.
- **Casting and identity:** one recast was caught and re-rolled (S08 take 2). Eli's hat reads lighter in the bright midday takes (S12, S19); his face, beard, jacket and guitar stay constant — disclosed as a nit.
- **Wrong-lyric check:** S11, S12 and S22 scored 1.0; S07 and S19 scored 0.933; S21 scored 0.778 by the word-set count because the transcription compresses the four repeated "I tell ya"s — the take's four-stage lean-in, one lean per "tell ya," confirms the full delivery by eye, and it passed on hand check. Two wordless takes needed noise overrides: a stray "you." murmur in S09's cover and a "God." stretched over 4.2 seconds of a silent take in S13; both were eye-checked with mouths closed.
- **Motion and freeze checks:** take motion means ran 6.0–31.2, near-still runs no more than 0.25s except S16's disclosed 0.5s near-static sky stretch while the rocket climbs; freeze detection over the finished master found zero frozen spans, and the video opens and closes mid-gallop.
- **Adults-only and clean-picture checks:** every take eye-checked; all crowds are grown adults (S04's crowd verified at full resolution). No victim is depicted for the dark lines; they are carried by Eli and adult crowd reactions.
- **Master checks:** spec probe (1280×720, 24fps, exactly 3,994 frames, 166.4167s, 42 soft cues, faststart); CRF-18 size proof at 1.99× against a CRF-23 encode of the same chain; the corner mark reads exactly "~ WuBu ~" on grabs at 2s, 83s and 164s; burned subtitles verified on grabs at L01, L06, L11 and L19.
- **Disclosed flaws shipped with the master:** S09 is a wordless cover, not a singing take (the refusal, section 4). Two grey-zone warps: S07 at 0.725 and S19 at 0.740, both speeding the picture about 1.35× because the takes sang slower than the song. S04's ejection plays through a plain door instead of swing doors. In S17 a figure is visible behind the cell bars for the first two seconds, before the Sheriff opens the cell and finds it empty — the gag still reads. S18's shipped take has a duplicate hat: one stays on the jail steps while the Drifter puts on another fished from the trough. S21's light reads dusk-warm in a midday slot. A second, distant rider appears in S23's closing seconds, not scripted. S03's scatter reads as ducking more than full comic dives. And, as with the other builds, no frame-exact lip-sync is claimed.

## 6. Versions and verdict

- **House master:** masters/mv24_the_jelqer_16x9.mp4 (md5 4da0e3aa…), 82.7 MB, exactly 3,994 frames, 166.4167s, 1280×720 at 24fps, CRF 18, AAC audio, karaoke subtitles burned in, 42 soft cues, faststart.
- **Chat copy:** masters/mv24_the_jelqer_chat.mp4 (md5 e553e6ef…), 47.1 MB, 3,994 frames, bitrate-capped video encode with the master's audio stream-copied.
- Marked delivered (MV24_DELIVERED.flag; the flag itself carries no date — the build paperwork is dated 2026-11-20). The project folder does not record a user verdict on the finished video.

## 7. Where it shipped

The project folder records delivery of the master and chat copy and nothing further: no platform postings, holds, or exclusions are recorded in the folder. The record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

- `INTAKE.md` — the upload, the three logged uncertainties, and the factual note about the song's content that shaped the plan.
- `AUDIO_ANALYSIS.md` — measured tempo, energy arc, and the transcription summary.
- `LYRIC_TIMELINE.md` — all 19 lines with spans and match status, and the long instrumental spans between them.
- `MV_PREPRO_MV-24.md` — the full plan: the clean-picture rule and its line-by-line visual rhymes, the cast and world, the light arc, the 23-scene table, and the caption ruling.
- `REFERENCE_STACK.md` — the three reference stills, which scenes each one conditioned, and this build's no-chaining approach.
- `mv24_s01–s23_vehicle.txt` (plus `_v2`/`_v3` files for S07, S08, S09, S18) — the per-scene generation prompts, before and after re-fire edits.
- `TAKE_HISTORY.md` — every take's verdict and reason, including the three text rejects, the recast, and the refusal.
- `VOLLEY_PROGRESS.md` — volley-by-volley state and the final keeper map for all 23 slots.
- `CUTLIST.md` — the assembly record: frames, window, take, kind, and warp or slice for all 23 scenes.
- `GATE_LOG.md` — all fourteen checks and the twelve disclosed flaws.
- `COMPLETION.json` — the one-page summary: masters, hashes, spend, keeper map, disclosures.
- `lyrics.txt` — the lyric sheet as OCR'd from the uploaded video, asterisk censorship verbatim.
- `work/` — per-take transcription checks (work/qc/), the segment map (work/segments/segments.json), and the master build scripts and logs (work/swing/).
