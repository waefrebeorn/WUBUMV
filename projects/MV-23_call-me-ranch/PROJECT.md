# MV-23 — "Call Me Ranch" — how it was made

## 1. The song

"Call Me Ranch" is a brag song sung in character: the singer is the best-dressed man in town and says so for three minutes — "Call me Ranch cause I be dressin', I'm the best, no stressin', better than you, no question" — over verses of claims about money, style and skill, two pre-choruses built on "You can try, you can try / I stay higher," a breakdown of short hook chants, and a final chorus that ends on "One more time." 70 lyric lines in all.

The track arrived on 2026-11-20 as a user upload: a Suno lyric video (824x1464 at 10fps, lyrics burned in as scrolling karaoke), saved as track.mp4; track.mp3 already existed from a first intake pass. The track runs 176.800 seconds. There is no Suno prompt file in the project folder; the record does not say what prompt produced the song. One quirk of the source: the hook block after the intro is tagged [Outro] on the burned-in sheet itself, and the final outro repeats the tag — the sheet was transcribed as shown.

## 2. Intake and analysis

- Duration: 176.800s by ffprobe.
- Tempo: measured at 100 BPM (spectral-flux onset envelope plus autocorrelation, on a 16k mono copy). Beat period 0.6000s, beat phase 0.510s.
- Energy: a slow build — opening window −20.9 dB, final third averaging −16.9 dB, peak 5-second window at 135s (−15.6 dB), loudest 2 seconds at 120s (−15.1 dB). Range across 5-second windows about 5.3 dB.
- Lyric timeline: text from OCR of the burned-in sheet (lyrics.txt), frame-verified; timing from a full-clip transcription (large-v3-turbo, no voice-activity filter) — 365 words, first word at 0.00s, last word ending 176.72s. The transcription systematically mishears "Ranch" as "rich" or "range" and "dressin'" as "dressing"; the sheet text governs, and that mishear pair was written down as a known class so take checks could normalise it on both sides.
- Three sheet lines could not be isolated in the performance — "I'm the best" in the intro (L04), "Cause I be dressin'" in the first hook block (L07), and "I'm the best" in the final chorus (L67) — because the singer substitutes extra "Call me Ranch" and "yeah" phrases inside the dense hook repetitions. Their spans are left unmatched in the grid; the scene prompts sing the full sheet blocks and the takes were judged against the sheet's words. The transcription also heard "We'll be right back" at about 174.8s, after the last sheet line; the record treats that as a transcription hallucination over the fade, not a line.

## 3. The plan

One world: a sunlit vintage western tailor shop on a small-town main street — wooden boardwalk and saloon swing doors out front; inside, wooden floors, a long red carpet runner, a three-panel mirror wall, hat racks, boot shelves, a fitting platform, and a short staircase to a mezzanine balcony. No text anywhere; signs blank, labels unseen. Warm photoreal live action, 16:9, golden afternoon light, shallow depth of field.

- Cast (original characters, adults only, identity descriptions restated in every scene prompt): Ranch, the singer — a flamboyant dandy cowboy tailor in his mid-thirties, slicked dark hair with a wave, thin pencil moustache, cream fringed western suit, turquoise bolo tie, polished tan cowboy boots, cream Stetson. Tilly, the seamstress — fifties, auburn hair in a victory roll, teal blouse, yellow measuring tape around her neck. Guests: Hank (burly, fifties, grey beard), Pearl (early thirties, red polka-dot dress), Cole (lean, early forties, denim jacket).
- Reference stills were generated in-project and read back by eye before use: Ranch, Tilly, the shop interior, and the boardwalk front (four refs, hashes recorded). Tilly's tape carries numerals as prop texture, so the prompts avoid tape close-ups.
- Structure: 24 scenes tiled across the full 176.80s. Ranch sings everything except the wordless breakdown montage (S18); Tilly shares one soft two-shot at the end (S23, the last stitch). Every scene stages the brag as a shop event — a tape measure snapped taut across his chest on "that's the thing," a register drawer popping open while he fans bills on "you got the bill," rivals tossing hats at a rack and missing while he lands his without looking.
- Recurring action, exactly three times, bigger each time: the strut down the red runner — Ranch solo (S08), Pearl and Cole in new outfits while Ranch sings from the balcony (S15), the whole shop in line (S21). Bookend: the hat — already mid-tip at frame 0 in S01, and in the final scene (S24) tipped once more and hung back on its peg by the door.
- Cut-density plan: verses around 16 cuts/minute, pre-choruses held to about 12, choruses about 26, the breakdown a fast montage at about 45, the final chorus the densest at about 30, with the peak staged at S19/S20 on the loudest windows.
- Every scene event was checked against the used-events ledger (MV-25's events and MV-22's invented set) to make sure nothing was reused.

## 4. How it was made

Generation route: one written prompt per scene (the mv23_s01–s24 vehicle files), conditioned on the reference stills, mostly 10-second takes at 16:9, 1280×720 (the two 5-second scenes, S13 and S22, asked for 5). Within a section, a take could be chained from the previous take's last frame; never from a rejected take. Six volleys fired on 2026-11-20 against a budget of 40 generations: 29 landed, 2 were generator refusals, and there were no rate-limit errors.

Each take was checked by transcribing its own audio and comparing the word set against the scene's sheet lines (with the Ranch/rich-range mishear normalised), by a motion measurement (mean frame difference and longest near-still run), and by an eye read for the event, identity, costume, text, and adults-only. Volley 1 carried the chorus-hook test (S08, the first strut): it passed on identity and staging, so the rest fired as planned.

Notable re-fires and why:

- S06 (the calendar flip): take 1 changed the singer mid-take — the back half is a different, lighter-haired man with no moustache and no bolo — and had red smudges on the calendar pages. The re-fire's prompt added a same-man-in-every-frame clause and spelled out blank pages with gold stars only. Take 2 is the same man throughout with clean pages and shipped.
- S11 (the doorway entrance): take 1's suit came back embroidered with red and blue floral patterns in every frame instead of the plain cream fringed suit. The plain-suit re-fire was refused by the generator twice, and under the build's rule a refused prompt is not re-fired again — so take 1 ships with the costume drift disclosed (section 5).
- S13 (the cufflink snap): take 1 dropped the word "You" before "stay late" and truncated the tail. Take 2 sings the full lines and shipped.
- S14 (the staircase rise): take 1 had the same floral embroidery drift as S11. Its plain-suit re-fire was accepted and came back clean, so take 2 shipped.
- S18 (the breakdown relay): take 1 performed the back half of the relay on an older grey-bearded man wearing Ranch's suit. The re-fire (same-young-man wording) keeps the young Ranch throughout and shipped.
- S20 (the hat rain): take 1's singer was a different man (light brown hair, no pencil moustache). Take 2 is the right man, catches his Stetson out of the air, and shipped.
- Five rejected takes are kept on disk: S06 t1, S13 t1, S14 t1, S18 t1, S20 t1.

Assembly was resumed from disk by a recovery coordinator after a stall (section 5): scenes were cut to their windows and speed-adjusted at phrase level — warp the timeline first, then resample to 24fps, the order fixed after MV-22's duration defect — with per-segment assertions on frame count and duration. The joined file was probed before the master encode at 4,243 frames and 176.791s (round(176.800 × 24) = 4,243; the −0.008s sits in the wordless outro tail). S18 was assembled as seven sub-cuts on the chant onsets at natural speed. Unlike MV-22, the karaoke subtitles were burned into the master from the start: word-timed captions (349 word events) built from the transcription timings with sheet text, sung word highlighted yellow, plus a soft subtitle track of 70 cues. The corner mark "~ WuBu ~" was drawn in during the same encode. Master audio is the full track re-encoded as AAC 48kHz from track.mp3, never stream-copied.

## 5. QC and problems

- **A corrupt first master, deleted unshipped.** The first master encode raced a recovery coordinator's parallel encode: two ffmpeg processes wrote the same master file at once for about seven minutes, interleaving their output. Both were killed, the corrupt file (51.7 MB, no valid header) was deleted without ever being probed or shipped, and the master was re-encoded alone from the joined file, verified as the only writer throughout, and checked end to end. The assembly notes record the same collision from the recovery coordinator's side; it stood down from all further writes and did read-only verification only.
- **A QC stall and recovery.** Partway through, the take-QC chain deadlocked (waiter shells waiting on each other). The parent killed the waiters by process ID and ran the remaining QC directly; all chains completed. The assembly itself was finished by a recovery coordinator working from disk.
- **Master checks, all passing:** spec probe (1280×720, 24fps, 4,243 frames counted, video 176.792s, audio re-encoded from the track, 70 soft cues, faststart); CRF-18 size proof at 1.80× against a CRF-23 encode of the same chain; freeze detection found zero frozen spans; burned karaoke verified by eye at 3.0s and 52.0s (bar present, current word yellow mid-line); the corner mark reads exactly "~ WuBu ~" on head, mid and tail grabs.
- **Wrong-lyric check:** every shipped singing take scored at least 0.90 after hand-checks, except S19 at 0.857 — the transcription drops "Ranch" into the rich/range class on its single hook line, and a hand check confirms the full line is sung. S19 has a second, disclosed compromise: the song sings the hook twice inside its window and the take sings it once, so the take covers the first pass and its turn-and-reveal tail covers the second span, where the picture is wordless.
- **Motion check:** every take's longest near-still run measured 0.0s except S23 at 0.25s, under the 0.30s flag threshold, in a wordless span.
- **Disclosed flaws shipped with the master:** S11's embroidered suit (see section 4). Eight scenes sit outside the comfortable 0.80–1.25 warp range: S02 1.425, S04 0.626, S05 0.770, S06 0.686, S13 0.655, S16 0.786, S17 0.718, S22 0.604 — all sing their exact lines with clean motion. S23 has mild turquoise swirl embroidery on the jacket (a nit); S18's replacement take has faint embroidery on the jacket back in one wordless sub-shot. A small real-world "SINGER" brand plate on the prop sewing machine is legible in S24's tail frames. Ranch's moustache reads thinner in some close frames in S04 and S12 — the same man throughout. And the standing limit: word-sync is anchored on the takes' own word times, and mouth events may lag the song's onsets by a few tenths of a second on some lines; no frame-exact lip-sync is claimed.

## 6. Versions and verdict

- **House master:** masters/mv23_call_me_ranch_16x9.mp4 (md5 0573d8c6…), 105.3 MB, 4,243 frames, 176.792s video, 1280×720 at 24fps, CRF 18, AAC audio, karaoke subtitles burned in, 70 soft cues, faststart.
- **Chat copy:** masters/mv23_call_me_ranch_chat.mp4 (md5 e2e037c2…), 44.9 MB, 4,243 frames, bitrate-capped encode from the master (subtitles burned in), audio and soft track copied.
- The masters folder also holds mv23_call_me_ranch_16x9_50mb.mp4, a 50MB-capped encode; the paperwork does not describe it separately.
- The corrupt first encode (51.7 MB) was deleted before delivery and is not a version anyone received.
- Delivered 2026-11-20 (MV23_DELIVERED.flag). The project folder does not record a user verdict on the finished video. It does record that the burned-in karaoke subtitles follow the user's standing instruction (two messages) that subtitles must be in the picture, not only in a soft track.

## 7. Where it shipped

The project folder records delivery of the master and chat copy on 2026-11-20 and nothing further: no platform postings, holds, or exclusions are recorded in the folder. The record doesn't say whether it was posted anywhere afterwards.

## 8. Key files

- `INTAKE.md` — the upload, the sheet quirks (including the doubled [Outro] tag), and the seven logged uncertainties.
- `AUDIO_ANALYSIS.md` — measured tempo, energy arc, and the transcription summary.
- `LYRIC_TIMELINE.md` — all 70 lines with spans and match status, including the three unmatched hook lines.
- `MV_PREPRO_MV-23.md` — the full plan: world, cast, energy arc, the strut motif, and the 24-scene table.
- `REFERENCE_STACK.md` — the four reference stills and which scenes each one conditioned.
- `mv23_s01–s24_vehicle.txt` (plus `_v2` files for S06, S11, S13, S14, S18, S20) — the per-scene generation prompts, before and after re-fire edits.
- `TAKE_HISTORY.md` — every take's scores, eye read, and verdict, volley by volley, with the hand-check overrides explained.
- `VOLLEY_PROGRESS.md` — volley state, the QC deadlock and recovery, and the delivery update including the dual-writer race.
- `CUTLIST.md` — the assembly record: window, take, parts, and warp for all 24 scenes.
- `GATE_LOG.md` — take and master checks, the warp table, the dual-writer incident record, and every disclosed flaw.
- `COMPLETION.json` — the one-page summary: masters, hashes, spend, QC results, disclosures.
- `work/assembly_notes.md` — the recovery coordinator's assembly log, segment by segment, with its own collision note.
- `lyrics.txt` — the lyric sheet as OCR'd from the uploaded video, frame-verified.
- `work/` — per-take transcription checks (work/qc/), the caption build (work/swing/), and the segment map (work/segments/segments.json).
