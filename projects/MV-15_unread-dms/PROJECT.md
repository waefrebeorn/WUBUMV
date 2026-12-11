# MV-15 — "Unread DMs" — Making-Of Dossier

## 1. The song

- Title: "Unread DMs". A Suno track delivered as `track.mp4` and decoded to `track.mp3` (md5 `3a3cb5e8…`), 173.61 seconds long. Built 2026-11-13. There is no separate intake sheet for MV-15; the intake facts live in `AUDIO_ANALYSIS.md` and `MV15_PROGRESS.md`.
- What it is: a hyperpop/trap hybrid — bright distorted synths stuttering in clipped offbeat bursts over punchy 808s and rapid hi-hats, pitch-shifted vocal chops answering the accents, and a panicked high male vocal locked on the hook. The Suno style prompt is kept in `suno_prompt.txt`, including its production notes: a cold-open full chorus in the first seconds, short looping sections, and an abrupt return to the hook.
- The lyric idea: the singer's phone will not stop buzzing — 200 unread messages he refuses to open. The hook is the refusal ("200 unread / I'm not opening it"), the verses and pre-choruses escalate the flood, and the only release the song offers is the mute button.

## 2. Intake and analysis

- Duration: 173.61s measured. Tempo: the Suno prompt stated 152 BPM and itself warned that stated BPMs have been wrong before. It was measured two ways — with `c11_mir`, a music-analysis tool written in C for this pipeline, and with a spectral-flux autocorrelation pass. The flux result was decisive: a sharp peak at exactly 0.4000s. Working tempo: **150.0 BPM** (the stated 152 does not fit the measured grid — the same error class already seen on MV-9 and MV-10). The track also has a half-time feel underneath (a strong 0.800s / 75 BPM layer); downbeats ride the 0.8s spacing in the verses and every 0.4s beat in the choruses.
- Accent map: 897 accents were peak-picked from the mix and tiered by strength (90 top-tier hits the edit had to land on). At roughly 5.2 accents per second, this map — not a bar grid — is the cutting contract for the video. Per-beat features for all 425 beats are in `work/analysis/`.
- Lyric timeline: transcribed with Whisper large-v3-turbo (house config, no voice-activity detection, in 60-second chunks) — 310 performed words across 34 lines, in `LYRIC_TIMELINE.md`. Where the distorted vocal garbled the transcription, the Suno lyric video's own frames were used to settle the words. The performed song is longer than the sheet: the first chorus's third line is fragmented into pitch-shifted chops (12.08–18.48s — "200 unread / 200 unread / I'm-I'm not opening it"), and pre-chorus 1 carries an extra "Just mute it" tail the sheet doesn't list. Both extras are measured in the audio and both were planned for.
- Energy: the track opens at full level — the chorus is the intro, there is no ramp. No quiet passage anywhere runs longer than about 2 seconds. The loudest sustained stretches are the final chorus and outro (140–173s).

## 3. The plan

- Written in `SCENE_PLAN.md`, with the character/world sheet in `ASSET_BOARD.md` and the reference stills in `REFERENCE_STACK.md`. This build followed a different design from MV-13/14, on the user's directives for this project: graphics first, and a zero-still rule (below).
- Graphics first: the spine of the video is music-timed movement — kinetic type, a badge-counter system, notification explosions, and glitch cuts placed on the measured accent map. Singing takes are accents, used only on hook lines; every other slot is a motion or insert shot, with the words carried by kinetic type on the song's times.
- One character, one world: KIT, a young man, and his room. There is no scene-change spine; instead a graphic system carries continuity — a red unread-badge pinned to the phone's screen corner, and a full-screen counter that climbs through the song on sung numbers and top-tier accents only: 199 before the first word, slamming to 200 on the first "200", then 214, 247, 268, 285, 312, 347, and 389 into the final chorus, where it stops dead and gains a mute icon when he walks out. All numbers are drawn in post, never generated.
- 24 scenes (S01–S24), each built around a named event from the project's event library — the Swarm (notification bubbles pouring off the phone), the Clone Handoff (copies of KIT passing the phone down a line, each refusing it), Interface Takeover (the chat UI flooding an insert shot, with a MUTE stamp landing on the line's end), the Freeze, the Palette Snap (the bridge's colours invert), and so on. Each section has its own colour treatment, from the hot saturated first chorus to the inverted bridge and the dim cobalt outro. Frame 0 is the peak: KIT mid-shout on the hook's first word, phone thrust at the lens, bubbles already exploding.
- Zero-still rule: no near-duplicate run of 2 or more frames anywhere in the master. Every prompt was written for continuous internal motion, and assembly was required to enforce the rule by measurement, not by eye (see §5 for what that cost).

## 4. How it was made

- A pilot came first (2026-11-13): three takes (S01, S02, S07) fired to test the look before committing to the full build. The pilot exposed the build's central problem — the generator flips rendering style per call: scenes referenced from detailed stills came back photoreal, scenes from flat stills held the intended anime look. The build was ruled anime-locked (matching the design source and the Suno cover art), and every prompt from then on carried the line "Anime illustration style, cel-shaded, flat colour with ink outlines — NOT photorealistic, not live-action."
- Generation then ran in batches to 24/24 scenes kept. The counts in the record disagree slightly: `VOLLEY_PROGRESS.md` totals 33 fired (24 scenes + 9 re-fires), while the final ledger reconciliation in `MV15_PROGRESS.md` and `TAKE_HISTORY.md` counts 32 fires (25 keeps including one fragment take, 7 rejects). The record doesn't explain the one-take difference. There were no generator refusals and no budget stops on this build.
- Each scene's prompt file is in `work/vehicles/`; several scenes needed a second version (the `_v2` files) after a reject. Takes are 10 seconds (S20 is 5), trimmed and conformed at assembly.
- Sync checking: the eight singing ("lips") takes were verified with a word-overlap check — the take's own transcribed words against the line it was meant to sing. All eight scored a perfect overlap (1.00). Segment timing ratios mostly sat in the 0.80–1.25 band; one disclosed exception is S21's second line at 1.554, inside the build's legal floor and flagged in the (missing — see §8) cutlist reference in the progress file.
- Motion handling at assembly: a motion scan mapped the still runs at the head and tail of every take, and segment windows were chosen to avoid them. Two takes (S18, S20) are effectively ~16fps sources with duplicated frame pairs; S18's segment was frame-interpolated and S20's was conformed with a slow pan. S05's freeze span got a full-frame drifting-orb graphic layer — real added motion, not grain. S21's segment was built from two takes: take 1 for its first line's phrases, take 2 for a 3.48-second fragment of the second line.
- Overlays: the kinetic type (53 events, from the performed grid), the counter HUD, the MUTE stamps, glitch spans and the closing ident were rendered over the conformed segments. Final encode: a pre-grain pass plus a grain pass, then the gates.
- The assembly phase was interrupted three times by worker restarts (the progress file logs RECOVERY #2 and two RECOVERY #3 entries). Each time, work resumed from on-disk checkpoints — a segment manifest, conformed-scene counts — and was verified before continuing; no finished scene was redone.

## 5. QC and problems

- Style drift (pilot): S01 take 1 and S07 take 1 came back photoreal and were rejected; the anime lock (§4) fixed the axis. S01 needed a third take anyway — take 2 held the style but performed the hook blissful and laughing instead of panicked, and dropped the phone after the open.
- Text appearing inside generated clips, as on the earlier builds — but with a new cause found on this project. The character's name in the prompt prose leaked into the pictures: S15 take 1 rendered wall posters with the legible word "KIT", and S16 take 1 labelled its chat bubbles "KIT". The rule written down from this (in `TAKE_HISTORY.md`): fired prompt text never contains the character's name — "the young man" only — and any scene showing walls carries a bare-walls clause. Both re-fires passed. A related earlier reject, S11 take 1, had a background poster reading "RONT KIT" and was fixed with the same bare-walls wording. S04 take 1 rendered its bubble wall as a chat interface with person icons and letter-like marks; re-fired with orb wording ("pure empty glowing orbs") and passed.
- The zero-still honesty fight (the build's biggest QC event): the first assembled master passed the zero-still check on the final file — but a fuller enumeration of the pre-grain picture found 107 near-duplicate runs of 2+ frames (in S05's head, S09, S13, S17's tail, S18, S19's tail, S20's tail, S24's tail). The film grain added at encode had been making still passages measure as moving. Under the plan's rule — the gate must pass on picture motion, not grain — that master was rejected as dishonest. Eight scenes were re-conformed with a slow 256-pixel pan plus a per-frame light pulse, each verified at conform level to have zero near-duplicate runs, and the master was re-encoded. (Two measurement dead ends are logged on the way: an `eq`-based pulse did not evaluate per-frame in this ffmpeg build while a `hue`-based one did, and the first gates script ran out of memory decoding the whole file at once, so a streaming version with identical maths was written.)
- Final gates on the delivered master: exact frame count (4167 frames = 173.625s at 24fps), audio agreement 0.99895 (worst 10-second window 0.99785), zero-still passing on both the master and the pre-grain picture with a full enumeration (longest run 1, zero runs of 2+), and a visual gate pass (`work/VISUAL_GATE.md`) including an eye-check of the S05 orb span and a zoom check on S23's right-wall posters (abstract bubbles, nothing readable).

## 6. Versions and verdict

- v1 master (md5 `eb67f409…`): superseded before delivery on the zero-still honesty rule (§5), even though its technical gates passed.
- Delivered master: `masters/mv15_unread_dms_16x9.mp4` (md5 `0bef4ae5…`, 792 MB, 4167 frames, 173.625s), delivered 2026-11-13 per `MV15_DELIVERED.flag`, with a ~48 MB chat copy (`masters/mv15_unread_dms_16x9_chat.mp4`).
- The record contains no verdict from the user on MV-15.

## 7. Where it shipped

- The record doesn't say. The delivered flag records the master and chat copy as delivered; no platform, post, or date appears anywhere in the project folder, and there is no hold or exclusion note for MV-15 in its records.

## 8. Key files

- `suno_prompt.txt` / `lyrics.txt` — the Suno style prompt (with its production notes) and the lyric sheet.
- `AUDIO_ANALYSIS.md` — the measured tempo (150.0, not the stated 152), the accent map, the energy read, and the performed-words findings.
- `LYRIC_TIMELINE.md` — the 310-word performed timeline: section and line tables, with sheet differences marked.
- `SCENE_PLAN.md` — the 24-scene contract: the counter system, the colour map, the zero-still rule, the event per scene.
- `ASSET_BOARD.md` / `REFERENCE_STACK.md` — the character/world definitions and the reference stills.
- `work/vehicles/` — one prompt file per scene, plus re-fire versions.
- `TAKE_HISTORY.md` — every take's verdict and notes, including the style-lock ruling and the name-leak rule.
- `VOLLEY_PROGRESS.md` — the batch-by-batch generation log.
- `MV15_PROGRESS.md` — the running build log through assembly, including the restart recoveries and the honesty fix.
- `work/GATE_LOG.md` / `work/qc/GATES.json` — the gate results, including the v1 master's failure enumeration.
- `work/VISUAL_GATE.md` — the visual gate record.
- `MV15_DELIVERED.flag` — the delivery record with hashes and gate numbers.
- `masters/` — the house master and chat copy (media; not part of this repo copy).
- Note: `MV15_PROGRESS.md` refers to warp disclosures being recorded "in CUTLIST", but no cutlist file is present in the project folder.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: MV-15 went live on Instagram and Threads on 2026-11-17. The 2026-11-16 release plan also recorded that MV-15's first master is not uploadable — no file exists on this machine. (Source: research/SESSION_LESSONS.md, Distribution.)
