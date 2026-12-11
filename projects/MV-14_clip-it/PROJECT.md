# MV-14 — "CLIP IT" — Making-Of Dossier

## 1. The song

- Title: "CLIP IT". A Suno track the user delivered as `track.mp4` (a vertical 824×1464 Suno video, AAC audio), 161.6 seconds long. Intake was 2026-11-10. The Suno video itself is only a static cover image (a vinyl record on concrete) with scrolling lyrics, so the music video had to supply all of the motion.
- What it is: "mutation funk" — a low, dark spoken-word chant with stacked hook harmonies, slap bass, brass stabs, a gated snare and warehouse percussion, produced to sound like tape-saturated hard-cut edits. The Suno style prompt is kept word for word in `suno_prompt.txt`.
- The lyric idea: the song is about the clipping workflow itself — years of late nights nobody watched, a hard drive full of good seconds nobody saw, and the chorus as a set of commands: "Clip it / post it / keep the work alive", "help me stay online", "don't overthink the cut", "just find the moment and put it up". The intake calls the concept out directly: the song is its own brief, and the video should show the work — the late nights, the hard drive, the hands, the cut.

## 2. Intake and analysis

- Duration: 161.600s, measured from the delivered file (md5 `f2226f24d846e3b31a9689189c2c4352`). A 16kHz mono WAV was extracted for analysis.
- Tempo: the Suno prompt claimed 92 BPM. Measured with the same spectral-flux/autocorrelation script used on the earlier videos: top pick 92.5, plateau 90.5–92.5 — the claim held. Working grid: 92.0 BPM (one beat = 0.649s, one bar = 2.594s, phase 0.240s).
- Lyric timeline: transcribed with Whisper large-v3-turbo (fixed config, no voice-activity detection) — 212 words, written up in `LYRIC_TIMELINE.md`. First word at 14.14s; the last sung word ends at 128.20s, after which the track runs a 33-second wordless outro that is also the loudest stretch of the song (peak −10.0 dB at 150s). Energy climbs almost all the way through; the quietest point is the start (−30.3 dB at 0s), and there is a clear dip at 115s (−19.2 dB) inside the final chorus.
- Transcription traps, all resolved in favour of the lyric sheet: the recogniser heard "Trip it" for "Clip it" on all three chorus-1 passes, and produced a four-word tag — "We'll be right back." at 153.50s — that was judged an almost certain hallucination. No scene was built on it, and it was dropped at assembly. One thing the sheet missed was real: a "No, no, no" ad-lib at 94.02–95.24s, which got its own scene (S43).

## 3. The plan

- Written in `work/MV_PREPRO_MV-14.md` (2026-11-10, while MV-13 was still being generated; MV-14 was queued to build after MV-13 under the user's "free parking" test directive — maximise scenes, cuts and events; montage for anything that can't be lip-synced).
- Visual idea: flat, bold 2D cartoon in a tape-saturated warehouse-night palette (sodium orange, concrete grey, cadmium, cobalt). One original character — the Editor (late 20s, shaved head, thick-rimmed glasses, dark apron over a striped tee, fingerless gloves; his hands are always working). The song's "I" is the Editor. The crowd appears only as hands and backs, never faces. No real people, no likenesses, no children in any frame.
- The one thing that carries through every scene: a glowing CLIP — one luminous film-frame rectangle. Like MV-13's tablet, it is blank in generation (no text is ever generated inside a clip) and its title is drawn on in post, gaining a word per chorus.
- Three worlds, joined by hard cuts: the cutting room at night (desk, blank monitors, tape reels, a splicer), the hard-drive vault (towering shelves of drives with blinking lights), and "the wire" (a night rooftop antenna, the signal going out over the city).
- Form: 65 scenes (S01–S65), back to back across the whole track. The chorus is a command chant, so it is montage plus kinetic type, not lip-sync. Verse lines are spoken chant, staged with the Editor's back to camera, his hands, or wide shots wherever possible; a visible mouth is allowed only on a line's anchor word where the plan marks the scene as singing. The 14-second instrumental intro is staged as a moving establishing sequence. The final scene mirrors the first — the same night desk, the clip resting where it started.
- Before any scene was fired, its planned cut points were checked against the measured word times. Where a chorus phrase straddled a scene boundary, the split was moved to the phrase rather than cutting through a word, and the decision was written into the progress log (this happened repeatedly — see §5).

## 4. How it was made

- Route: reference stills first, then video, in batches ("volleys") of at most 6 videos. Character and world reference sheets ("locks": editor_lock, clip_lock, vault_lock, and a wire_lock built when the rooftop world was first needed) were generated and read back at full resolution before firing. Each scene's prompt file (a "vehicle", in `work/vehicles/`) combines the locks, the action, the camera move and the anti-text rules. Takes came back at 1248×704, 24fps, mostly 5 seconds (some 10 seconds, trimmed down at assembly).
- 13 batches ran from 2026-11-11 ~02:32 EST to 2026-11-12 ~01:13 EST, closing at 65/65 scenes kept. Counting re-fires, about 75 videos were generated. Verdicts, hashes and per-take measurements are in `work/TAKE_LEDGER.md`; the batch-by-batch story is in `MV14_PROGRESS.md`.
- QC per take: frames pulled and read at full resolution (7 frames plus a contact sheet), motion measured frame-to-frame, and each take's own generated audio transcribed to find where the line was actually sung inside the take — because the generator rarely sings it at the speed or position the plan assumed.
- Interruptions: two batches lost their coordinator to restarts mid-work and were recovered from what was already on disk (QC finished from the saved frames and transcripts; nothing was re-fired blindly). One batch (volley 9) hit the daily video budget limit partway through; a user-ordered probe retry the next morning still hit the limit, and the remaining scenes were fired that night when the budget rolled over.
- Assembly (2026-11-12): 65 segments, one per scene. Sync was the labour-intensive part — 39 scenes needed per-word time-warps to land each word of the take's singing on the song's word times, 22 wordless scenes ran at a uniform rate, and the rest needed special handling (one mouth-anchored scene, one bad-word repair, one three-part build, one uniform-plus-tail). The kinetic type layer (410 events, 32 lines; the CLIP title gaining a word per chorus; the "~ WuBu ~" corner mark) was built from the sheet words on measured times. The master was encoded in two halves (split at 76.54s) with the type burned in, then joined with the track audio; a ~38 MB chat copy was encoded for delivery. One split-encode was killed by a runtime restart and left a corrupt, header-less first half — it was deleted and re-run clean.

## 5. QC and problems

- The dominant failure of this build was burned-in subtitles. The generator kept rendering the sung line as caption text at the bottom of the frame, which is banned. It happened five times: S16 take 1, S19 take 1, S25 take 2, S55 take 1, and S62 take 1 — the last one garbled ("'other auid mithers we, ther.") and on a wordless scene that had no line to caption. Fixes escalated in steps: first the prompt wording named subtitles explicitly (worked for S16 and S19); when S25 take 2 burned one in anyway despite the clause, the wording was strengthened to name the bottom of the frame as empty (S25 take 3 passed); when that still failed on S55 and S62, the fix became compositional — the bottom third of the frame was filled with set (a dark drive shelf; a rooftop ledge and antenna mast) so there was nowhere for a caption to sit. Both compositional re-fires passed.
- Identity drift was the second failure class: S18 take 1 put the Editor in a red/white striped shirt instead of the locked blue/black (fixed by a wardrobe-focused re-fire); S25 take 1 gave him a full head of dark hair instead of the shaved head (fixed by an identity-focused re-fire that then hit the subtitle problem above, so S25 took three takes in all); minor stubble drift on S32 was disclosed and kept.
- One scene was refused outright by the generator's content check: S38 (the Editor holding the clip against a rooftop antenna). It was first redesigned, still refused, and finally re-staged entirely in the cutting room with the clip resting on the desk — that version fired clean. The record notes the refusal was not about the rooftop staging itself, since the redesigned rooftop version also failed.
- Timing fights: the generator's singing almost never matched the song's timing, so per-word warps were the norm (most between about 0.6× and 1.8×, inside a 2× cap). Disclosed exceptions and near-misses are listed on the delivered flag: S39's "Clip" needed a 2.08× warp, just past the cap; S39's held "it" could not be warped at all (it would have needed 7.45×), so that stretch was cut to the take's own closed-mouth tail; S37's take audio lagged its visible mouth by ~0.88s, so the scene was anchored on the mouth; several lines land a fraction early or late (S08's line onset 0.70s early is the largest). Two takes also sang a repeat of the line in their tails — always outside the used window and trimmed away.
- Smaller recurring notes: nearly every take fades to black after ~3.57s (always outside the used slot, trimmed); the CLIP sometimes reads as a large monitor-like rectangle rather than a small film frame (disclosed, kept); S43's take mouths three silent "No"s during a wordless gap (disclosed on the flag).
- Master gates: exactly 3878 frames (161.60s at 24fps), audio agreement 0.9989 minimum correlation, motion audit with no near-still run of 24+ frames while words are playing. Two disclosed near-stills: 14 frames at 44.00s during words (a held close-up, under the bar) and 39 frames at 153.54s in the wordless outro (the S63 comedown, by design). Ten full-resolution frames of the burned-in type were read back clean — no overflow, no cut-off words.

## 6. Versions and verdict

- One master: `masters/mv14_clip_it_16x9.mp4` (md5 `04a1bd09…`, 3878 frames, 161.600s), delivered 2026-11-12 ~04:04 EST, plus the chat copy. The delivered flag lists all disclosed flaws (§5) and closes with "MV-14 CLOSED — awaiting user's verdict."
- The record contains no verdict from the user on MV-14.

## 7. Where it shipped

- The record doesn't say. The delivered flag records delivery of the master and chat copy; no platform, post, or date appears anywhere in the project folder, and there is no hold or exclusion note for MV-14 in its records.

## 8. Key files

- `MV14_INTAKE.md` — intake sheet: source file, style, the "song is the brief" concept, measured tempo.
- `suno_prompt.txt` / `lyrics.txt` — the Suno style prompt and the lyric sheet, verbatim.
- `LYRIC_TIMELINE.md` — the 212-word measured timeline, section map, energy notes, transcription traps.
- `analysis/SONG_WORDS.md` (+ the analysis JSON) — the word-timing source the scene splits were checked against.
- `work/MV_PREPRO_MV-14.md` — the 65-scene plan.
- `work/REFERENCE_STACK.md` — the character/world locks and their read-back verdicts.
- `work/vehicles/` — one prompt file per scene, plus the re-fire variants (t2/t3 files carry the fix history in their names).
- `work/TAKE_LEDGER.md` — every take's verdict, hash and measurements.
- `work/qc_motion*.txt` — per-batch motion measurements for the takes.
- `MV14_PROGRESS.md` — the running build log, batch by batch, including assembly.
- `work/blender/BUILD_NOTE.md` + `work/blender/clip_impact_frame.py` — the Blender impact frame (see below).
- `MV14_DELIVERED.flag` — the delivery record with gate numbers and disclosed flaws.
- `masters/` — the house master and chat copy (media; not part of this repo copy).

## Blender impact frame (tooling note)

- During a downtime sprint on 2026-11-11, a still image for MV-14 — "the glowing CLIP in the cutting room at night" — was built entirely in Blender instead of being generated: a real 3D scene (desk, film reels, splicer block, monitor, lamp, scattered papers) with the CLIP modelled as geometry — four emissive gold bars, a blank luminous interior plane and perforation dots — lit mainly by the CLIP itself, and rendered with Cycles on CPU (Blender 4.5.15, 64 samples, denoised, 1280×720; render time 4m46s on this machine). The interior of the frame is blank by design, so a title can be composited over it in post, the same treatment the generated takes get. The script (`work/blender/clip_impact_frame.py`), the saved scene and the render live in `work/blender/`; `BUILD_NOTE.md` there records the build and the traps hit (a removed view-transform setting, a factory-reset call wiping the world settings, a plane modelled edge-on to the camera in the first render, and relative output paths landing at the filesystem root).
- The note proposes re-lighting and re-framing the same scene for later MV-14 shots (the splicer snap, the wire world, the peak). The assembly record does not mention the Blender frame being used in the delivered master, so on the record it stands as a proven side path — a way to make an exact, text-free impact frame with no generation involved — rather than a shot in the shipped video.
