# MV-13 — "Movin' On Newton" — Making-Of Dossier

## 1. The song

- Title: "Movin' On Newton". A Suno track the user delivered as `track.mp4` (a vertical 824×1464 Suno video, AAC audio), 185.6 seconds long. Intake was 2026-11-10.
- What it is: early-2000s hip-hop — a raw, gritty male rap with a barked delivery, trumpet stabs, chorus swells, a punchy drum machine and deep 808 bass. The Suno style prompt is kept word for word in `suno_prompt.txt`.
- The lyric idea: the singer moves so fast and so differently that Newton would need a fourth law of motion to explain him. The hook — "If Newton saw the way I be moving these days he'd add a fourth law of motion" — repeats three times per chorus, with a "Fourth law" chant after it. There is a barked breakdown section (labelled "DMX Rap Breakdown" on the user's lyric sheet — a delivery-style label, not a person), two verses, a mostly instrumental bridge, and an outro.
- The fourth law is fictional. The plan states this plainly: it is never presented as real physics anywhere in the video; on-screen type only ever quotes the song.

## 2. Intake and analysis

- Duration: 185.600s, measured from the delivered file (md5 `cc08e5b469ec6edc9352d0e2d67eaf9c`). A 16kHz mono WAV was extracted for analysis.
- Tempo: the Suno prompt claimed 96 BPM. It was measured before planning with a spectral-flux/autocorrelation script (`analysis/analyze_tempo_energy.py`, the same method used on MV-9 through MV-12). Measured result: a plateau at 95–97 BPM; the working grid was set to 97.0 BPM (one beat = 0.619s, one bar = 2.474s, phase 0.250s). The claimed 96 sat inside the measured plateau, which the intake notes call one of the rare honest prompt BPMs — but planning still used the measured top pick, because a 1 BPM error drifts about 1.1s across the full track.
- Lyric timeline: the track was transcribed with Whisper large-v3-turbo (fixed config, no voice-activity detection), giving 394 words with times in `analysis/SONG_WORDS.json` / `SONG_WORDS.md`, written up as `LYRIC_TIMELINE.md`. The full-clip pass heard all 12 sections cleanly, so no per-segment second pass was needed. The lyric sheet (`lyrics.txt`) is the authority for which words are sung; the transcription times are the authority for when. The transcription garbled the hook several ways ("If gluten's all the way", "Putin saw") and read "cock" for "clock" — all corrected back to the sheet.
- Measured facts that shaped the plan: the first word lands at 1.84s (not a cold open — there is a short instrumental runway); the intro call is performed twice; the bridge is mostly instrumental (the sheet's bridge ad-libs are not in the audio — verified, and no scene was built on them); the "Fourth law" chant runs to four repeats in choruses 2 and 3, not three; energy ramps upward all the way, with the loudest stretch at the end (peak at 174s), so the visual peak was saved for the final chorus.
- A structure map of the track (dadaspec spectrogram image) was rendered at `analysis/dadaspec.jpg` and read as part of the analysis.

## 3. The plan

- Written in `work/MV_PREPRO_MV-13.md`. Research first: `research/MV13_RESEARCH.md` covers the Newton/three-laws background (the apple story is flagged as legend — Newton saw an apple fall; there is no evidence it hit his head), the early-2000s hip-hop video look, and montage cutting rules.
- Visual idea: flat, bold 2D cartoon. Two original characters only — the Mover (a lanky young man in a varsity jacket and flat cap who glides, slides and moonwalks instead of walking) and Newton (a cartoon 17th-century scholar with a white wig, quill, pocket watch and a notebook that is always blank when it matters). No real people, no likenesses.
- The one thing that carries through every scene: a glowing "fourth law" tablet. In generation the tablet is a blank glowing slab — generated clips were never allowed to contain text — and the words "FOURTH LAW" and the equation were drawn on afterwards during assembly, growing a term per chorus. Every prompt file repeated the rule: no text, no letters, all signs and screens blank.
- Form: montage-first, under a test directive from the user (2026-11-10) to maximise everything — more scenes, more cuts, more events, montages for the parts that can't be lip-synced. 70 scenes (S01–S70) cover the track back to back with no gaps. Hook lines run one shot per bar; the "Fourth law" chant pile-ups run one shot per two beats; verses and the breakdown run one shot per bar; the bridge is deliberately slow. Every shot has one gag and one camera move, and no two neighbouring shots share a camera move (checked by script). Worlds change by hard cut: dawn street, a textbook world, a clockmaker's workshop/lab, a blue night city, a library, a park, and a street parade for the final chorus. The last scene mirrors the first (same dawn street, the tablet resting on the same kerb).
- Running gags, all added in post rather than generated: an apple falls upward once per section; Newton's stopwatch always reads the wrong time (in the final chorus it reads right once, and he shakes it back to wrong); a "FOURTH LAW" caption in a different typeface per world.
- Generation was budgeted as 12 batches ("volleys") of at most 6 videos each.

## 4. How it was made

- Route: still images first, then video. For each batch, character reference sheets ("locks" — a Mover sheet, then a Newton sheet from batch 2 on) and one start still per scene were generated and read back at full resolution before any video was fired. Each scene's prompt file (a "vehicle", in `work/vehicles/`) combines the character lock, the scene's start still, the action, the camera move, and the no-text rules, and asks for a 5-second clip (10 seconds where the slot needed it). Videos were fired in pairs, at most 6 per batch.
- Stills that came back in the wrong aspect ratio (3:2 or 2:1 instead of 16:9) were centre-cropped, never squished. Still read-backs caught problems before firing: one S18 still came back as a caped hoverboard superhero instead of the Mover and was regenerated; two S06 still attempts were rejected (one showed bare legs).
- All 70 scenes were fired across 12 batches on 2026-11-10/11. Final count: 70 scenes kept. Rejected takes: 8 (see §5). Two batches were interrupted by worker restarts and resumed from the on-disk ledger without re-firing anything already kept; batch 11 hit the daily video budget limit (a 429 "video_daily_budget_exhausted" error) with two scenes left, and those two were fired about four hours later when the budget window rolled over.
- Assembly (2026-11-11): the 70 kept takes were trimmed straight to their planned slots at natural speed — no take needed time-stretching anywhere in the build. The sung words were checked take by take: only two takes in the whole build contain a visible mouth event (see §5). The post layers were then added: the tablet captions, the per-world typefaces, and kinetic lyric type (hook lines slam in, chants cascade, story lines highlight) built from the sheet words on measured times. The master was encoded in two halves (split at 94.30s), the type burned in, then the halves were joined with the original track audio. A smaller "chat copy" (about 44 MB) was encoded from the house master for delivery.

## 5. QC and problems

- Every take was QC'd the same way: frames pulled and read at full resolution, motion measured, and the take's own generated audio transcribed and checked for stray words (the generator sometimes adds speech-like sounds; any real wrong word near an open mouth is a sync risk). Verdicts and file hashes are in `work/TAKE_LEDGER.md`.
- The recurring fight was readable text appearing inside generated clips, which is banned. It decided most rejects:
  - S06 take 1: the character froze in one running pose, sliding like a cutout — rejected; take 2, re-staged, kept.
  - S28 take 1: a readable "24H" neon sign entered the frame — rejected; take 2 was re-fired against a plain brick wall and kept.
  - Volley 9 was the worst batch for this: S50 (Arabic numerals on background rulers), S51 and S52 (Roman numerals on clock faces) all rejected. S50 was fixed with a new background; S52 by strengthening the prompt wording; S51 needed the clocks removed from the scene entirely before take 3 passed.
  - S57 take 1: digits "0" and "1" on a large ruler — rejected; take 2 with the ban spelled out ("no digits, no 0, no 1") passed.
- Sync fights: this build was montage-first, so almost nothing had to lip-sync. The two exceptions were handled openly. In S04, the "Come on!" bark in the take sat about 3.9 seconds away from where the song sings it, and fixing it would have needed an ~8.8× slow-down — the bark was trimmed out and the slot plays as a closed-mouth moonwalk shot with the words carried by the on-screen type. In S25, the "What?!" mouth was closed on the first bark and open on the second — kept at first as a disclosed partial sync (see §6 for its later fix).
- Master-level QC failure (v1): the first assembled master passed every technical gate, then failed visual QC on the type layer — the type-width estimate in the subtitle file was too narrow, so long lines ran off the edges of the frame (one line lost its first word; the peak chant lost words at both ends), and a doubled backslash in the style overrides broke the bold parade typeface and the tablet caption font. The subtitle file was rebuilt with per-line font scaling and clean overrides, and the master was re-encoded from the halves up. The fix was verified on frames from the rebuilt master before delivery.
- Final gates on the delivered master: exact frame count (4454 frames = 185.6s at 24fps), audio agreement with the source track at 0.9984 minimum correlation, motion audit clean (no near-still run of 12+ frames anywhere).

## 6. Versions and verdict

- v1 master: superseded before delivery (type overflow, §5). Never deliver — the delivered flag says so in those words.
- v2 master: `masters/mv13_movin_on_newton_16x9.mp4` (md5 `2559d575…`), delivered 2026-11-11 ~02:30 EST, with a ~44 MB chat copy. Disclosed flaws carried on the flag: the S25 partial sync, the S04 trimmed bark, Newton's mouth opening slightly at ~54.4s as a reaction (not singing), and the second chorus's chant carried as actually heard (three "Fourth law" hits plus "of motion").
- v3 master: on 2026-11-12 the user approved MV-12 and ordered fixes plus re-fires for the other videos (user message 319, per the progress file). MV-13's fix batch ("Q4") re-fired the two disclosed sync scenes with the sung words staged later into the take, so the mouth event would land inside the slot. S25 take 2 passed — mouth open on both "What?" onsets, verified on the built master — and was swapped into a v3 master (`masters/mv13_movin_on_newton_v3_16x9.mp4`, md5 `a816fa6f…`, delivered 2026-11-12 ~09:00 EST, all gates re-run and passed). S04 take 2 failed and was rejected: mouth closed at the onset, a different face with no flat cap, and legible shop signs ("Bakis" / "BAKLIS") in frame. So v3 keeps the v2 montage treatment for S04, and that disclosure stays open on the v3 flag.
- The record contains no verdict from the user on MV-13 itself — the flags mark it delivered, and the only user judgement in the file is the MV-12 approval that triggered the fix round.

## 7. Where it shipped

- The record doesn't say. The delivered flags record delivery of the master and chat copy to the parent agent for sending on; no platform, post, or date appears anywhere in the project folder, and there is no hold or exclusion note for MV-13 in its records.

## 8. Key files

- `MV13_INTAKE.md` — intake sheet: source file, style, structure notes, the test directive.
- `suno_prompt.txt` / `lyrics.txt` — the Suno style prompt and the lyric sheet, verbatim.
- `analysis/AUDIO_ANALYSIS.md` — measured tempo, energy curve, section map.
- `LYRIC_TIMELINE.md` — the 394-word measured timeline the plan was built on.
- `research/MV13_RESEARCH.md` — background research (Newton lore, video look, cutting rules).
- `work/MV_PREPRO_MV-13.md` — the 70-scene plan.
- `work/REFERENCE_STACK.md` — the character locks and per-scene start stills, with read-back verdicts.
- `work/vehicles/` — one prompt file per scene (plus re-fire variants).
- `work/TAKE_LEDGER.md` — every take's verdict and hash.
- `MV13_PROGRESS.md` — the running build log, batch by batch, including assembly.
- `MV13_DELIVERED.flag` / `MV13_V3_DELIVERED.flag` — the v2 and v3 delivery records with gate numbers and disclosed flaws.
- `masters/` — the v2 and v3 house masters and their chat copies (media; not part of this repo copy).
