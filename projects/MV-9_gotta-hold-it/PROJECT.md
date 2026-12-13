# MV-9 — "Gotta hold it" — making-of dossier

## 1. The song

- Title: "Gotta hold it". The user's own Suno track (track.mp4, md5 bad11958…), 184.0 seconds.
- The Suno prompt is in the record (suno_prompt.txt): "Anthemic Festival Meme Rock, driving electric guitars, punchy drums, slap bass under the verses, sudden orchestral brass stabs and short string hits on key lines, group chant hook, clear male lead with slight grit, 128 BPM."
- What it is: a festival porta-potty song. A man stuck in the porta-potty line, desperate, chanting "Gotta hold it" and "Need to go" through verses, choruses, a bridge about running out of toilet paper ("Four squares left"), paying 99 for a QR code, and soap and water — then a final chorus and a short outro. Full sheet: lyrics.txt.

## 2. Intake and analysis

- The user ordered the audio itself analysed for tempo and energy before anything was built ("MUST BE ANALYZING THE AUDIO FOR THE TEMPO AND ENERGY NOTES — THIS IS NEEDED TO MAKE THE MUSIC VIDEO MATCH"). AUDIO_ANALYSIS.md is that analysis, all measured from the delivered track.
- Transcription: faster-whisper (small model), 231 words with word timestamps. One trap logged: running the recognizer with its voice-activity filter on blanked the vocal entirely (0–1 words); with the filter off it heard all 231. First word at 14.18s, last at 181.92s.
- Tempo: the prompt says 128 BPM; the audio measures 133 BPM. Three measurements support 133 (autocorrelation, the gap histogram between the 300 strongest onsets, and a phase search) and all three score it clearly above 128. Working grid: 133 BPM, beat every 0.451s starting at 0.200s. The measured grid governs; the prompt value does not.
- Energy: the final chorus (120.86–172.68s) is the loudest stretch of the song (loudest 2 seconds at ~170s), so the visual peak was planned there, not in chorus 1. The intro (0–14.18s) is a quiet brass-stab cold open with no words. The bridge has a real half-bar hole in the music after "Four squares left" — measured in the track, and used as a design hinge.
- Lyric timeline (LYRIC_TIMELINE.md): sections and cut anchors from the measured word times, with confidence tags. Where the recognizer and the sheet disagree ("line" heard as "light", "porta" as "portal", "Addicts standing near" as "I've extended near"), the sheet's word is captioned at the recognizer's time.

## 3. The plan

- This video is half of a pair. CONCURRENT_DESIGN.md (user concept, 2026-11-09): the man in MV-9 is the same man as in MV-10 "Aging tropes" — young here (late 20s, at a festival), old there (late 60s/70s, prostate checks). Same face, same build, same mannerisms; age is the only difference. Five objects appear in both videos and must be framed the same way: the QR code glowing on his phone, four squares of toilet paper held up and counted, the soap-and-water station, the fence, and the blue porta-potty. His phone is a memory object — in his hand in both eras.
- The bridge carries a layer that is insinuated, never shown: in the user's telling, something happened to him in the line during a hazy drug trip at the soap-and-water station; he doesn't remember it; his butt hurt afterwards. The design rule written into the plan: haze only — blur, smeared colours, the line doubling, the fence tilting, time skipping. No sexual content, no depiction of assault, nothing graphic, adults only in every frame. In MV-10 the same objects return as his hazy memory during a prostate check.
- Visual direction (user order, standing for this build): not just singing — montage is the spine, psychedelic passages carry the bridge, fast cutting on the beat, more cuts written into the prompts. Chant sections are montage volleys, not one singing take per line. Lines that are sung get a sung picture. A visible lyric layer is added in post on the song's word grid.
- Style: flat bold 2D cartoon (the MV-8 v3 family) — cel shading, thick ink outlines, flat colour. Palette: sky blue, grass green, porta-potty blue, cadmium yellow, vermilion stage glow, bone white.
- Cast (work/CHARACTER_LOCK.md): one singer, THE MAN — lean, restless, sharp nose, dark messy hair, one eyebrow raised; young version sunburned, damp grey t-shirt, cargo shorts, sneakers. Signature props that never change: a cadmium-yellow paper festival wristband on his left wrist, and a black phone with a cracked corner in his hand. (The lock says the phone is in his right hand; the anchor still put it in his left, and the still became the authority — the drift is logged in MV9_PROGRESS.md.)
- Scene plan (work/MV_PREPRO_MV-9.md): 15 scenes, 25 takes. The hook is the S04 chorus block; the visual peak is the S14 kaleidoscope passage inside the final chorus; the last scene repeats the first scene's framing (the line, the blue box, the horizon).

## 4. How it was made

- Generation route: generated video takes conditioned on one anchor still of the young man (work/stills/anchor_young_man_1248x704.png), fired in volleys of up to 6, hook scene first. Every take was checked for style, readable text at full resolution, motion, and — for sung takes — the take's own transcribed words against the song line, with the sung-span ratio measured.
- Seven volleys, 36 generations: 25 kept, 11 rejected. The dominant rejection cause was one defect, over and over: **generated readable text** — EXIT and OCCUPIED signs on the porta-potty doors, printed words and a barcode on the wristband, a big SOAP sign and lettering on the soap dispensers, PORTA-POTTIES signage. Each was re-fired with "text" as the named fix (plain doors, blank wristband, pictogram-only labels), and every one of those re-fires passed. The other rejection causes: one photoreal take where the style had to be flat cartoon (re-fired with the anchor still attached; fixed), one take singing far too slowly for its slot (re-fired with pacing as the fix; the take's line went from 5.02s to 7.02s against an 11.30s slot), and one identity failure — the outro take came back as a different person (curly hair, olive t-shirt, backpack); re-fired image-led from the anchor still and fixed.
- Assembly (work/assembly_notes.md): 15 scenes cut to exactly 4416 frames / 184.000s, each scene boundary rounded from true song time so the cuts sum exactly. Sung pieces are fitted with one smooth speed change per phrase — never per-word stepping, never slower than the 2× cap. Notable assembly work:
  - S03 had an extra "hold it" pair the song doesn't sing there; the cut jumps to a moving cutaway for exactly that span and comes back.
  - S04b's second phrase was re-split so its "Gotta" lands exactly on the song's 40.62s; its chant tail runs about one word out of phase by the end (the take sings two "hold it" pairs where the song sings four) — disclosed, not hidden.
  - S08b's last word ("Box") leads the song by about 1.6 seconds because the song holds "festival" for 2.34s and the take sings it in 0.98s; matching it would have needed a 2.39× slow-down, past the cap. Disclosed in the notes.
  - S02 has one 8-frame freeze of the take's own last frame in a wordless gap — disclosed.
  - A no-reuse audit: all 25 kept takes used, each frame at most once, no rejected take in the cut. Generated throwaway audio in the takes ("Thanks for watching!", "Subscribe to the channel!") is dropped; the song is the only soundtrack.
- The lyric layer was built from the measured word times (343 events). Building it caught a bug in the lyric-layer tool itself: on back-to-back lines, the last word of a SLAM line stayed on screen into the next line (at 145.99s the caption read "goty" over the next line). The tool was fixed, the layer rebuilt, and the first assembled master was scrapped and re-encoded — the fix verified by eye on the new master.

## 5. QC and problems

- Gates on the delivered v1 master, all measured on the file itself: exactly 4416 frames; audio agreement with the track above 0.99 in all five checked windows; mouth open at every checked sung onset (10 onsets checked by eye between coordinator and parent); motion audit passed — no frozen run of a second or longer anywhere.
- v1 master: masters/mv9_gotta_hold_it_16x9.mp4 (md5 7eee36c4…), 147.7 MB house master, plus a 44.2 MB chat copy with the audio copied untouched. The first encode (md5 e1cc0349…) is superseded — it carried the caption-overlap defect described above and is never to be delivered.
- **The user approved v1.** MV9_PROGRESS.md and the delivery flag treat 7eee36c4… as the approved master.
- Q7 fix build (2026-11-13) — a v2 made after v1's approval, fixing specific timing and visual faults found on review:
  - S08b's "Box" lead cut from −1.60s to −0.38s by re-warping the take in pieces, one piece sitting exactly at the 2× slow cap. Four attempts to fix it by generating a new take all failed QC first — the re-warp is what shipped.
  - S11a replaced with a new take where the water fountains up out of the basin (the v1 take ran the water downhill; the plan wanted the impossible, psychedelic direction).
  - S12a's chant pairs re-warped one by one: pair onsets went from +1.13s/+0.50s late to +0.09s/+0.08s.
  - S12b's captions rebuilt from separated vocal-stem timings: the song is actually silent from about 137.0 to 141.8s, and v1 had captioned three "Need to go" pairs there that the song never sings — removed. Disclosed the other way: the S12b picture still chants visually through that silent break; a picture re-fire for that is listed as a future candidate, not done.
  - S04b's chant tail re-cut so the phase error is gone; the count mismatch (take sings 2 pairs, song sings 4) stands disclosed.
  - Two optional re-fires (S06's missing line-doubling effect, S15's missing door-swing cut) were not fired — the volley budget went to the priority fixes, and they stay open in the record.
  - v2 master: masters/mv9_gotta_hold_it_16x9_v2.mp4 (md5 345e658b…), all house gates pass, plus a 43.2 MB chat copy. All 11 unchanged scenes are byte-identical copies of v1's segments. Delivered 2026-11-13. **The record says v2 awaits the user's verdict; v1 stays the approved master until the user rules.**

## 6. Versions and verdict — summary

- v1 (2026-11-09): delivered and approved by the user. The approved master.
- v1 first encode (md5 e1cc0349…): superseded before delivery for the caption-overlap defect. Never deliver.
- v2, the Q7 fix build (2026-11-13): delivered, parent-verified, awaiting the user's verdict. Does not replace v1 unless the user says so.

## 7. Where it shipped

- The records document delivery to the user in chat (house master plus chat copy) for both v1 and v2. No platform posting (TikTok, Instagram, Threads, or any other) is recorded in this folder for either version — the record doesn't say whether it was posted anywhere.

## 8. Key files

- suno_prompt.txt + lyrics.txt — the Suno prompt as recorded, and the lyric sheet.
- AUDIO_ANALYSIS.md — the measured tempo (133 BPM vs the prompt's 128), energy map, and transcription traps.
- LYRIC_TIMELINE.md + analysis/SONG_WORDS.json — sections, cut anchors, and the 231 word stamps.
- CONCURRENT_DESIGN.md — the two-age MV-9/MV-10 pairing, the five shared objects, and the haze-only rule for the bridge.
- work/MV_PREPRO_MV-9.md — the 15-scene plan. work/CHARACTER_LOCK.md + work/ASSET_BOARD.md — the character lock and asset board.
- MV9_PROGRESS.md — volley-by-volley record: every take's verdict and re-fire reason, plus the Q7 summary.
- work/TAKE_LEDGER.md — the take ledger. work/qc/ — per-take word transcripts used for alignment.
- work/assembly_notes.md — the v1 assembly record, scene by scene, with every warp and disclosure, and the Q7 v2 changes.
- work/q7/GATE_LOG_Q7.md + VISUAL_GATE_Q7.md + Q7_PROGRESS.md — the fix build's full record.
- MV9_DELIVERED.flag / MV9_V2_DELIVERED.flag — the delivery records for v1 and v2.
