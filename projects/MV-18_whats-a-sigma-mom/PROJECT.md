# MV-18 — "What's a Sigma? ~Mom" — how it was made

## 1. The song

The Suno title on the delivered track is "Whats a Sigma? ~Mom." It is a comedy song about the exact moment a son says a piece of internet slang in front of his mother: she asks "What's a sigma," starts googling it, texts his aunt the definition she found, and the question will not die. The chorus hook is "Trying to explain a meme to my mom and immediately regretting it," with her question — "What's a sigma" — cutting in twice per chorus, and the answered line "(And now I want to die)."

The track was delivered on 2026-11-13 in the user's batch of five new tracks and runs 157.600 seconds. The user's lyric sheet is saved verbatim as lyrics.txt. There is no Suno prompt file in the project folder; the record does not say what prompt produced the song.

## 2. Intake and analysis

- Tempo: no BPM was supplied. It was measured at 156.25 BPM — the beat tracker's median interval was 0.3840s and the spectral-flux autocorrelation peaked at the same lag, so the two methods agree. The beat period is 0.384s.
- Accent map: 684 accents from the mix; cuts and event peaks key to the strong ones.
- Energy: verses sit around −4.5 dB relative, choruses from about 40s lift to roughly −2.7 to −3.2 dB, and the bridge and outro ease back.
- Lyric timeline: the performed words were transcribed (faster-whisper, large model, no voice-activity filter) into a word stream, and the grid was built by aligning the sheet's line sequence to that stream — 46 performed lines. The performance differs from the sheet in structure, and the grid follows the performance: the first chorus sings the hook once before the first "What's a sigma" (the sheet sings it twice), the pre-choruses sing each phrase once instead of twice, and most of the sheet's ad-libs are not performed. One line (L45) was garbled by the transcription and was verified from the audio segments by hand; every other line is marked confirmed by word match.

## 3. The plan

The visual idea: a two-person dialogue in one house. The son sings the narration; the mom sings her question every time it occurs, staged as dialogue over the song's single performed vocal. The question escapes the couch, escapes the room, and comes back with the rest of the family.

- Form: photoreal live action — deliberately different from MV-16 and MV-17's anime. The look is shot-on-35mm-film: fine grain, warm tungsten lamp light, warm amber and bone palette with the mom's mustard cardigan as the accent colour and the phone's cool screen glow as the one cold note. All phone and laptop screens are blank in the generated footage; every word on a screen is post-production type.
- Cast: the Son (late twenties, grey hoodie over a white t-shirt), the Mom (late sixties, silver-streaked bob, reading glasses on a chain, mustard cardigan), and the Aunt (sixties, curly grey hair, teal raincoat), who only arrives at the final chorus. Reference stills were generated and checked by eye: the Son, the Mom, the Aunt, and a couch two-shot used as the base for the couch scenes.
- Sets: one house all the way through — living room, kitchen, hallway, front door.
- Structure: 36 scenes, each with its own staged event. The phone is the recurring object — offered, leaned into, raised, used to text, used to take photos, and finally raised by the Aunt at the door — each return staged as a different event. Events include the mom lifting her chained glasses to ask the question, the son literally backpedalling across the room on "walk it back" and bumping the bookshelf, the mom two-finger typing on a laptop in time with the beat, the son lecturing from a big blank notebook page, a printer spitting out multiplying printouts, the son following a paper trail, the mom popping up out of the paper pile to ask again, and a closing truce on the couch that mirrors the opening shot.
- One reuse was allowed through the ledger check on purpose: a door-reveal event also used in MV-17 — but there it revealed a tiny kitchen inside a fridge, and here it reveals a person, the Aunt, at a real front door. The record calls out the difference in subject, scale, and mechanics.

## 4. How it was made

Generation route: one written prompt per scene (the vehicle files in work/vehicles/, grouped as a pilot and six volleys), conditioned on the character reference stills. Every sung take was checked by transcribing its own audio and comparing the words to the scene's lines, and by reading frames for the staged event and for stillness.

The build ran in two pushes because the generator's daily budget ran out in the middle:

- **2026-11-13 (first push):** intake, analysis, casting, and the 36-scene plan. Pilot plus three volleys fired — 19 takes on disk, 17 kept, one spare, one reject. Then the daily video budget was exhausted (rate-limit 429s) with three volleys unfired and 17 of 36 scenes covered, and the build was parked with written resume steps.
- **2026-11-14 (resume):** the budget relented in the morning. Volleys 4 and 5 were fired; the coordinator running them died in a daemon restart mid-check, and a recovery coordinator finished the checks from disk. A second recovery coordinator worked in parallel for a while and completed volley 6 and several re-fires. By the end: 41 takes on disk across the pilot, six volleys, and the re-fires, and all 36 scenes covered by a kept take or a disclosed cover (section 5).
- Assembly: scenes were cut and speed-adjusted phrase by phrase into 3,782 frames exactly, joined into one file, and that joined file was probed at 3,782 frames before the master encode — a step written into the plan because MV-17's first master had been ruined by encoding from a file that was still being rewritten. The caption layer has 294 events: word-by-word highlighted captions plus the post type that lands on the notebook page, the phones, and the printouts.

Notable re-fires and why:

- Scene 19 (the fog window): the first take sang only the first of its two phrases. The re-fire sings both. (A duplicate of that re-fire briefly overwrote the good file during the double-coordinator recovery; it was restored from the surviving generation source and its hash re-verified against the ledger before assembly.)
- Scene 28 (the mom's two bridge questions): the first take sang the question once and smiled through where the second should be. The re-fire sings both.
- Scene 30 (the join-in dance): the first take failed twice over — its opening two seconds were a near-frozen held photo under sung words, and nobody in it actually stood up and danced. The re-fire dances from the first frame.
- Scene 26 insert: the first version's floor papers were covered in dense printed text, which fails this build's no-generated-text rule. The re-fire's pages are blank.
- Scene 11: the first take had handwriting on the notebook page — rejected for the same no-text rule; the re-fire's page is blank and the words land in post.

## 5. QC and problems

- **Five scenes could not be generated singing, and ship as wordless covers.** The generator refused the sung prompts for scenes 4, 14, and 22 outright, and the same "die" line blocked scenes 26 and 33. Per the build's rule, a refused prompt was not retried in altered form. Those spans ship as mouth-closed inserts — a facepalm, a frozen statue pose while the mom circles him, a corpse pose flat in the paper drift, a sympathy sandwich between the mom and the aunt — and scene 22 as a two-fragment montage cut from mouth-closed material borrowed from other takes. The sung vocal and the captions carry those lines. All five are named in the gate log's first disclosure.
- **Warp extremes.** Two scenes needed speedups slightly beyond anything shipped before: scene 19's first phrase at 1.920× and scene 28 at a uniform 1.944× (chosen because it holds both question starts within 0.05s of the grid). The slowest slowdown is 0.619×; the half-speed floor was never broken. Two tiny gaps between phrases were compressed hard (6.08× over 3 frames, 2.28× over 4 frames) — closed-mouth dead air only, no sung content.
- **Scene 25's sync compromise.** The mom's re-ask was performed by the generator at about 2.5 seconds against a 1.00-second line. It was stretched evenly across the whole 2.90s slot: the "What's" lands exactly on time and her mouth is closed by the slot's end, but the tail of the ask lands late inside its own slot. Nothing sings against it — the next span is a wordless cover.
- **Wrong-lyric check.** Every shipped sung take scored at least 0.909 against its scene's words, and all but two scored a perfect 1.0. The two lower scores are the recogniser hearing "mum" for "mom." One insert (scene 14) carries a logged hand-check override: its transcription hallucinated a "Thank you" at low confidence while full-resolution frames show both mouths closed.
- **Flags shipped with the master, all disclosed:** scene 17's take audibly sings only one of the two "I regret it" lines (the repeat is sung through a breaking grin; the word-set check passes); the background son in scene 3 reads younger than the casting; scene 29's hand covers his mouth from the start of the second phrase instead of only on the final word; scene 35 was returned as a medium shot instead of the planned close-up and needed the slow push-in repair to pass the stillness gate; scenes 32 and 33 came back at 1152×768 (3:2) instead of 16:9 and were centre-cropped at assembly.
- **Master gates.** Audio agreement against the track: 0.99867 overall, worst 10-second window 0.99800. Stillness enumeration on the finished master: worst frozen run 0 frames — a clean pass, including across the corpse-pose insert and the push-in confession.
- **Process problems.** The build was stopped once by the generator's daily budget and finished the next day. Two coordinators died mid-build (one in a daemon restart) and their work was recovered from disk by successors; for a stretch two recovery coordinators worked in parallel, which caused the duplicate scene-19 file incident described above. The gate log names all four coordinators and what each one did.

## 6. Versions and verdict

There is only one master — no superseded encode exists for MV-18:

- **House master:** masters/mv18_whats_a_sigma_mom_16x9.mp4 (md5 5e191983…), 88.5 MB, 3,782 frames, 157.610s, 1280×720 at 24fps, CRF 18, AAC audio, faststart.
- **Chat copy:** masters/mv18_whats_a_sigma_mom_16x9_chat.mp4 (md5 bb049338…), 45.2 MB, audio copied from the house master.
- The delivered flag records delivery on 2026-11-14. The build records end with the parent owing the final gate pass and chat delivery, and the flag's presence records that it happened. The record does not contain a user verdict on MV-18.

## 7. Where it shipped

The project folder records delivery of the chat copy to the user on 2026-11-14 and nothing further. No platform postings are recorded in the folder, and no holds or exclusions are recorded for MV-18 — the record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

- `MV18_PROGRESS.md` — the build log across both days, including the budget stop and the two resumes.
- `AUDIO_ANALYSIS.md` — measured tempo, accents, and energy.
- `LYRIC_TIMELINE.md` — the 46 performed lines with timings and who sings each.
- `SCENE_PLAN.md` — all 36 scenes, their events, the phone motif, and the restaging notes for the five cover scenes.
- `ASSET_BOARD.md` — cast locks, sets, look, and the forbidden list (no generated text, no children, no licensed material).
- `REFERENCE_STACK.md` — the character and couch reference stills.
- `TAKE_HISTORY.md` — every take's verdict and reason, including the refused and never-generated rows.
- `VOLLEY_PROGRESS.md` — volley-by-volley state and the resume instructions used after the budget stop.
- `CUTLIST.md` — the assembly record: which take shipped per scene, at what speed.
- `GATE_LOG.md` — the master gate results and all 12 disclosures.
- `MUSIC_VIDEO_LEDGER.md` — the one-page summary: track, masters, gates, build record.
- `work/vehicles/` — the per-volley generation prompts, including the fire-ready volleys written before the budget stop.
- `lyrics.txt` — the user's lyric sheet, verbatim.
