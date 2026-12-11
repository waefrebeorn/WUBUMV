# MV-21 — "Wowie Pants That Fit" — how it was made

## 1. The song

"Wowie Pants That Fit" is an instrumental atmospheric track the user uploaded from their phone on 2026-11-15. It was not a routine build: the user's message called it a test track — a piece sent specifically to judge the work against the new research standard — with a brief for "a journey of sound and sight, a mesmerizing art piece," a looping projector piece for popup museums and conventions, preppy and emotion-evoking, with fast cuts pushed as far as they would go.

The track is a wash of sound with no sung lyric. The user's sheet (lyrics.txt, kept verbatim) opens with the concept line — "Deep Powerful Atmospheric Music About Pants Being Comfy, Incredibly Comfy Pants That Make You Comfy Even While Standing" — then marks the piece instrumental, with three breathy vocalise hits written as (Ooh) / (Aah) / (Ooh), each followed by the word "pants." The record does not include a separate Suno prompt file, and does not say whether that first line was the prompt itself. The track runs 131.605 seconds and arrived as a Suno cover-art slideshow video (track.mp4, 824×1464); the audio is the master, and the cover art became the video's identity source (see section 3).

The user's brief was explicit that there would be no singing video: pure visuals, one subject. The subject is a single pair of trousers.

## 2. Intake and analysis

There were no lyrics to grid, so the intake produced a structure map instead of a lyric timeline (it is saved in the folder as LYRIC_TIMELINE.md).

- Tempo: the beat tracker's grid runs at 183.0 BPM (period 0.3279s), with the musical pulse at half-time, 91.5 BPM; 282 beats were kept. Cuts ride the beat grid and flux peaks, with section-boundary picture changes leading the downbeat by 2–6 frames.
- Sections, read from the loudness curve and a vocal-band envelope (300–3400 Hz): A DAWN 0–24.8s (near-silence opening into a gentle wash), B STANDING 24.8–55s (a lift at 25s, with vocal swells at 36.7–42.9s and 47.2–53.2s), C JOURNEY 55–95s (a full plateau, the densest cluster of accents), D COSMOS 95–122.4s (peak sustain), E RETURN 122.4–131.6s (decay back to silence, built as the loop tail).
- The three vocalise hits: speech recognition over the track hears only breathy "oh" phrases — the word "pants" is sung too breathily for it to catch, and two "Thank you" segments it reported are hallucinations on the wash, recorded as such. Combining the recognition with the vocal envelope pinned three phrase-groups matching the sheet's (Ooh)/(Aah)/(Ooh) order: HIT1 at about 61.32s, HIT2 at about 94.22s, HIT3 at about 121.42s. The timeline marks all three as inferred, and each one carries a peak visual event in the plan (section 3).
- Master length: 3,159 frames at 24fps = 131.625s, the audio padded by at most 20ms at the tail to meet the frame count.

## 3. The plan

The plan document is MV_PREPRO_MV-21.md. The idea: one pair of deep-navy tailored trousers — soft matte fabric, a gentle centre crease, folded on a sunlit wood floor exactly as in the Suno cover art — travels through a soft, preppy dreamscape where comfort is physics: linen fields, cloud floors, silk rivers, warm golden light. The palette is locked to deep navy (the pants) plus tennis white and warm gold, with pastel accents held under ten percent. The environments change constantly; the subject never does. Nothing wears the pants — wearing is implied by shape and motion only. There are no people, no bodies, no faces, no mannequins, no other garments, and no text anywhere; the ban list was pasted into every prompt pack.

- Form: a pure-visuals journey in five acts matching the song's sections, built as a loop — the final frames rhyme with frame 0 so the piece can run continuously on a projector. 16 scenes, each a named event. Three of the events are forms banked from the research studies the week before and not yet spent by any video: a gag-transformation (a mundane folded pile on a porch bench twitches, then snaps upright standing at attention), the loophole (the pants dive through their own leg-hole as a portal), and the fog seam (golden fog carries the world-change into the cosmos act). The rest were invented for this piece and checked against the previous two videos' event lists.
- The journey in brief: the folded pants breathe, unfold and rise (the Awakening); drift around the sunlit room; snap to attention on the porch; stand and slow-dance on a cloud floor; stride through a linen field; hover at golden hour; surf a silk river; dive through their own leg-hole; billow as a sail over a pastel sea; bounce down a staircase of light; skip across a fogged lake; shrink into the fabric itself, walking between giant thread trunks in a weave forest; cross a fabric plain under a huge button moon; glide through a pocket cave; crest a mountain ridge made of zipper teeth at dawn; and come home through the fog to fold themselves back into the exact opening composition.
- One motif returns four times, escalating: the breath — the fabric visibly inhales and exhales — at the waking, during the dance, in the weave itself, and in the final fold.
- Density was a user order, applied as binding targets. A standing instruction from the user that morning (Telegram msg 435) said to go above and beyond, that more is better in video, and that this work is not nature documentaries. The prepro wrote it into numbers: no held shot longer than about 2 seconds anywhere; per-section cut-rate targets set above the usual bands (26–36 cuts a minute in the quiet dawn, rising to 52–72 in the journey); and every prompt packed with four layers at once — a primary event, a secondary motion, environmental motion, and a texture or light event — in each of its three beats.
- Reference stills: eight, generated from the cover-art identity and read back by eye before use — the folded hero shot (the opening/closing composition), the standing pose, the sail, the weave forest, the silk river, the button moon, the pocket cave, and the fog meadow. The identity wording pasted into every prompt: the same single pair of deep-navy tailored trousers, soft matte fabric with a gentle centre crease, plain waistband with one dark button, no belt, no logos.

## 4. How it was made

Generation route: one prompt per scene against the reference stills, fired as a pilot first and then in three volleys. Since no take has a mouth or a lyric, the word-match check used on the sung builds was adapted: every take was transcribed anyway, and any words the recognition claimed were treated as suspected hallucinations to be hand-checked (see section 5).

- Pilot (3 takes: the awakening, the gag, the portal dive) — chosen to test the pants' identity and the packed-motion read before the rest was fired. The awakening and the gag kept (the gag with a trim, below). The portal dive came back partial, and the pilot set the build's three standing prompt lessons, baked into every later vehicle: (1) say the emptiness explicitly — "completely empty and hollow, open waistband and cuffs show only dark empty interior, nothing inside them: no feet, no legs, no skin, no person"; (2) never point the camera into a cuff during a dive — use side and tracking angles; (3) use glide, hover and surf verbs, never stepping or wading.
- Full generation: 19 video fires — the 16 slots, re-fires for the portal dive and the linen field, and one extra take (S17, the breath) fired specifically as loop-tail material — plus the 8 reference stills. No rate-limit errors and no generator refusals.
- Assembly: the takes were cut into 97 segments, most of them 1–3 seconds, following the energy arc's cut-rate targets. The three vocalise hits were solved as anchors before assembly: HIT1 lands on the portal-ring crossing (master frame 1468, picture leading the hit by 3 frames), HIT2 on the fog-seam reveal that opens the cosmos act (frame 2261), HIT3 on the homecoming entry (frame 2912). The joined file was probed at exactly 3,159 frames before the single master encode. The only text in the finished video is the `~ WuBu ~` mark, added as a post layer.

## 5. QC and problems

- The build's one recurring fight: the generator kept putting a person into the pants. The plan bans people outright — the whole piece depends on the trousers being empty — so every intrusion span was banned from the cut by timecode, and the finished cutlist was checked against that ban table by the build script itself. The intrusions: in the gag take, a person's torso in a light shirt fades in above the waistband from 8.3s on — the take ships trimmed to its clean first 8.2 seconds. In the first portal-dive take, a bare foot kicks from a cuff and bare soles are visible inside the portal tunnel — only its clean river-ride head and sail-flight tail were used, and the dive was re-fired with the hollow-cuff language from the pilot lessons; the re-fire is clean. In the linen field, bare feet appear in both takes (the first from about 5s, the re-fire around 3–5.5s — walking mechanics kept producing them); the slot is covered by combining the clean spans of both takes, and the record states plainly that there was no third re-fire. In the fog-seam take, foot-forms appear at the cuffs in the lit skipping spans, so only its opening fog glide ships. One silk-river span with suspect pale shapes at the cuffs was excluded unless frame-checked.
- The wordless-slot check: all 19 takes were transcribed; 16 came back fully empty. The exceptions were judged hallucinations and logged as hand-check overrides — "Thank you" twice in one take, a "You" in the pilot gag take, and a "Transcription by CastingWords" credit line in the first dive take, which is a known failure of the recogniser on ambient audio. The track itself produces the same false "Thank you" under the same settings, which is recorded as the basis for the judgement. No take contains a mouth, a face, or any performance; all take audio is dropped in assembly regardless.
- The loop joint took three attempts. The first tail (a push-in on the breathing fold) measured a frame-difference error of 60.45 against frame 0 — a scale jump, rejected. A wide version of the same material measured 38.32. The shipped version plays the window in reverse, so the breath exhales back toward the resting fold as the camera settles wide: 17.81, and the eye check passes it — same room composition, same folded pair on the same patch of sun, and the piece restarts cleanly.
- Gates on the finished master: audio agreement against the track 0.99928 overall, worst 10-second window 0.99902. The stillness enumeration passed with a worst near-identical run of 1 frame. A full-master eye pass over section sheets confirmed one subject in every frame, no people or faces, and no generated text or logos.
- Disclosed flaws, all on record in the gate log: HIT2 lands on the fog-seam reveal, with the weave-forest entry following about two seconds later rather than carrying the hit itself; the weave-forest take has no literal dive-in (it opens inside the forest — the cosmos entry is built by the fog cut and a camera rush in assembly); the gag's planned courteous bow never materialised — the snap to attention carries the beat; belt loops appear on the trousers in some takes, a minor drift from the plain-waistband identity (colour, crease and button never drift); and the re-fired dive's trousers trail a white silk streamer picked up from the river world, accepted as part of that world's fabric.

## 6. Versions and verdict

- House master: masters/mv21_wowie_pants_that_fit_16x9.mp4 (md5 628c386c…), 74.5 MB, 3,159 frames, 131.625s, 1280×720 at 24fps, CRF 18, AAC audio, faststart, with the `~ WuBu ~` mark. The loop tail went through the three versions described in section 5 before the master was encoded; no superseded master file was kept.
- Chat copy: masters/mv21_wowie_pants_chat.mp4 (md5 0d34886b…), 47.65 MB, video capped at 2.7 Mbps with the audio copied from the house master.
- Delivery: the delivered flag records delivery on 2026-11-15. The record does not contain the user's verdict on the test build — the progress file ends at delivery, and no judgement is written down after it. The 16 events were annexed to the shared event library at delivery, as the prepro required.

## 7. Where it shipped

The project record shows the master delivered on 2026-11-15. No platform postings are recorded in the folder, and no holds or exclusions are recorded for MV-21 — the record doesn't say whether the loop was ever shown or posted anywhere afterwards. This project's record is thinner than MV-19's and MV-20's: there is no separate audio-analysis file, no scene-plan file (the prepro carries the plan), no ledger file, and no takes folder in the project directory — the take hashes and verdicts live in TAKE_HISTORY.md.

## 8. Key files

All paths are inside the project folder in the wubutv-network musicvideo tree (MV-21_wowie-pants-that-fit/):

- `lyrics.txt` — the user's sheet: the concept line, the instrumental marking, and the three vocalise hits.
- `MV_PREPRO_MV-21.md` — the plan: the subject and world locks, the density doctrine and cut-rate targets, the 16-scene table with events and joints, the look block, and the ban list.
- `LYRIC_TIMELINE.md` — the structure map: beat grid, the five sections with their energy reads, the three inferred vocalise hits, and the flux-peak accent list.
- `REFERENCE_STACK.md` — the eight reference stills, what each was used by, and the chain contract between scenes.
- `TAKE_HISTORY.md` — every take's verdict with notes, including the banned intrusion spans and the pilot lessons they produced.
- `GATE_LOG.md` — the final gate results, the hand-check overrides, the hit placements, the loop-joint attempts, and the disclosed flaws.
- `CUTLIST.md` — the finished cut: all 97 segments with source windows, speeds, frame counts and master positions.
- `MV21_PROGRESS.md` — the build diary, including the user's brief, the test-build framing, and the density doctrine as it arrived.
- `MV21_DELIVERED.flag` — the delivery record.
- `work/` — the assembly script (build_segments.py), the beat and feature data (mir_beats.json, mir_features.json), the track's recognition output, and the master-comparison arrays used in the loop-joint checks.
- `work/stills/stack/` — the eight reference stills, ST-01 through ST-08.
- `masters/` — the house master and the chat copy.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: MV-21 reached Threads on 2026-11-18, after eight failed attempts on 2026-11-16 (the first was cut mid-post by a service restart; repeat live scans confirmed it was not live before the retry went ahead). (Source: research/SESSION_LESSONS.md, Distribution.)
