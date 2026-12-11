# MV-10 — "Aging Tropes" — Making-Of Dossier

Built 2026-11-09. One 16:9 master. This dossier is extrapolated from the project's record folder in the wubutv-network repo (`musicvideo/MV-10_aging-tropes/`). Where the record is thin or silent, it says so.

## 1. The song

- **Title:** "Aging Tropes."
- **What it is:** A funk-soul song about getting old — getting up at night to pee, prostate checks, a doctor visit ("Bend over for the doc"), a paid-off but quiet house, grown kids paying rent, soup on the stove, water by the bed. Refrain lines: "It sucks to get old / But the pocket stays tight" and "But the bass don't quit." Structure: Intro, Verse 1, Pre-Chorus, Chorus, Verse 2, Pre-Chorus, Chorus, Bridge, Final Chorus, Outro.
- **Suno prompt (recorded verbatim in `suno_prompt.txt`):** "Funk Soul, dry punchy drums with ghost notes, warm mid-range male lead, hushed and close-mic with grit and swagger, group call-and-response, slap bass, horn stabs, wah guitar, electric piano, Bop-bee-bop hooks, 112 BPM."
- **Length:** 178.0 seconds.

## 2. Intake and analysis

- Duration measured from the delivered track: 178.0s. 277 words transcribed; first word at 16.68s ("Got"), last at 164.82s ("stop"), with about 13 seconds of music after the last word.
- **Tempo:** the Suno prompt says 112 BPM, but the measured tempo is slower. Autocorrelation peaked at 106.5 BPM; the onset-interval histogram pointed to roughly 107–111 BPM. The working grid adopted was **108 BPM, period 0.556s, phase 0.152s** — and the notes say the measured grid wins over the prompt value where they drift.
- **Energy:** mean RMS −18.0 dB. The loudest 2 seconds are at 175s (−12.4 dB, the outro tail); the quietest at 1.5s (the cold intro). The outro does not fade — the final chorus plus outro tail are the climax, so the visual climax was planned there.
- **How the lyric timeline was built:** the track was extracted to a 16kHz mono wav, transcribed with faster-whisper (`small`, int8, no voice-activity filter — the filter blanked the vocal). Tempo and energy came from a spectral-flux onset envelope with autocorrelation, an onset-interval histogram, and a phase search. Word times live in `analysis/SONG_WORDS.json`; `LYRIC_TIMELINE.md` labels each section [confirmed] (measured), [inferred] (split inside a merged transcription group), or [assumed] (lyric sheet only). The transcription mis-heard several lines ("Bop-bee-bop" as "Pop", "Prostate check" as "price state didn't check", "Bend over for the doc" as "Been over for the duck"), so the standing rule was: the lyric sheet is the lyric record; the transcription is the timing record.
- Section timings: Intro 0.00–16.68 · Verse 1 16.68–27.42 · Pre-Chorus 29.82–~44 · Chorus 1 ~44–62.90 · Verse 2 66.94–87.88 · Chorus 2 89.18–106.40 · Bridge 113.86–139.02 · Final Chorus 140.86–165.24 · Outro 165.24–178.00. The 7.5-second gap at 106.40–113.86 is the longest breath in the song.

## 3. The plan

- **Paired design with MV-9.** `CONCURRENT_DESIGN.md` records the user's concept (2026-11-09): one character at two ages. MV-9 "Gotta Hold It" is the same man young (late 20s) at a festival, stuck in a porta-potty line; MV-10 is the same man old (late 60s/70s), up at night to pee, dealing with prostate checks. The identity description in the prompts is identical except for the age markers.
- **Five shared motifs** had to appear in both videos: the QR code glowing on the phone screen, four squares of toilet paper, the soap-and-water wash station by the fence, the fence, and the porta-potty. In MV-10 they are memory objects — same framing as MV-9, but older, dimmer, smeared.
- **The bridge back-story rule, stated plainly in the design file:** the bridge hints at a hazy memory — a drug trip at the wash station, something happening in the line that he does not remember. The file's hard line: haze only on screen; nothing shown directly, nothing graphic; adults only in every frame.
- **Form:** flat bold 2D cartoon — cel-shaded, thick ink outlines, flat colour fields, squash-and-stretch. Palette: deep night blue, bone white, warm lamp gold, cadmium yellow (the QR glow, the same glow as MV-9), vermilion accent. Montage is the spine; no assembly segment over 10 seconds; long lines split at phrase boundaries, each piece its own take. Kinetic type was added in post (per-line highlight by default, slam on hook hits, cascade on the "drink it" patter, stack on "It sucks / But the pocket / Stays tight" and on "Four squares / QR code / 99"). Text generated inside the footage itself was banned.
- **Scene plan:** 13 scenes, 22 planned takes (full table in `work/MV_PREPRO_MV-10.md`):
  - S01 "Nighttime Every Hour" (0.00–16.68) — montage, 1 take: dark bedroom, water glass glowing on the nightstand, clock.
  - S02 "Gotta Pee Again" (16.68–29.82) — singing, 1 take.
  - S03 "Bend Over" (29.82–44.72) — singing, 2 takes (doctor's office in the original plan).
  - S04 "Bop-Bee-Bop" (44.72–55.46) — singing/montage, 2 takes: slow funk shuffle in the hallway, call-and-response with his mirror reflection.
  - S05 "Soup Tastes Better" (55.46–66.94) — montage volley, 1 take: kitchen, soup, the "drink it" patter at roughly half a second per cut.
  - S06 "Standing Up Is Slower" (66.94–87.88) — singing, 3 takes.
  - S07 "Bop Again" (89.18–106.40) — 2 takes (one singing, one montage).
  - S08 "The Longest Breath" (106.40–113.86) — montage, 1 take: the memory starts here, the QR glow appears.
  - S09 "Four Squares of TP" (113.86–127.56) — psychedelic montage, 2 takes: the matched pair with MV-9's bridge.
  - S10 "Bop in the Memory" (127.56–140.86) — 2 takes: a two-image journey, old → young → old.
  - S11 "Final Bop" (140.86–154.48) — 2 takes.
  - S12 "It Sucks / Pocket Tight" (154.48–165.24) — singing, 1 take.
  - S13 "The Memory Resolves" (165.24–178.00) — montage, 2 takes: the visual climax; the last frame (water glass, morning light) rhymes with S01's first frame.
- **Cast:** one singer only — THE MAN. Lean build, sharp nose, dark messy hair, one eyebrow always raised, stubbled jaw. Two props never change: a plain cadmium-yellow paper festival wristband on his **left** wrist (he never took it off, in either era), and a black phone with a cracked corner and glowing screen in his **right** hand. Old version: grey at the temples, deeper lines, navy cardigan, slippers, reading glasses on a chain. The young version appears in MV-10 only as a memory (S09/S10). Supporting cast, background only: the doctor (white coat, clipboard, mouth closed) and his grown kids at the door with a rent envelope.
- **Sets:** night bedroom, hallway/bathroom, doctor's office, kitchen, and the memory festival (MV-9's festival and wash-station world, older and dimmer, bridge only).
- Killed at the planning stage: photorealism, any second singing character, lyric text inside generated footage, and the young man as a present-tense character.

## 4. How it was made

- **Route:** the Slopcannon pipeline, one 16:9 master. Takes are image- or text-conditioned generated video clips, mostly 10 seconds (a few 5 seconds), 1248x704 or 1280x720, 24fps. The records do not name the specific external video model used for the calls.
- **Vehicles:** each scene's generation prompt is a self-contained package in `work/vehicles/` (28 files). Most singing and bedroom takes are conditioned on one anchor still of the old man (`work/stills/anchor_old_man_1248x704.png`, its checksum recorded in the vehicle). Every vehicle restates the style lock, the full character lock, the exact lyric line with mouth instructions (mouth closed before the first word and after the last), camera instructions, and the bans. A notes block checks the line against the measured word times. Two exceptions worth naming: S09's vehicle is text-only, because the old-man anchor still would have dragged the bedroom into the festival memory; and S13 uses a two-image journey from MV-9's young-man anchor still to the old-man anchor.
- **Volleys and takes:** planned 22 takes in 4 volleys; actually fired in 5 volleys on 2026-11-09. **28 generation calls attempted — 26 takes landed, 2 calls never fired; of the 26 landed, 22 were kept and 4 rejected.** All 22 planned slots ended with a kept take. Volley 1 was fired by a recovery coordinator after the previous coordinator process died in a daemon restart.
- **Notable re-fires** (each re-fire changed one thing at a time):
  - **S02:** take 1 rejected — the singer turned to profile during "prostate check." The re-fire locked the head facing camera and the camera locked off. Take 2 kept.
  - **S06a:** take 1 rejected — he turned and walked away, back to camera, mid-line. The reroll on the same fix was rejected again (turned at ~7.95s, full profile mid-"rent"). After two failed rerolls the scene was restaged from scratch: seated in an armchair for the whole sung part, rising only after the last word. Take 3 kept.
  - **S07a:** take 1 rejected on a hard rule (see §5). The re-fire removed the doorway figures entirely. Take 2 kept.
  - **S03a:** never a normal reroll — see §5.

## 5. QC and problems

Every take was checked with ffprobe specs and checksums, frame sheets, a motion measurement (average frame difference and longest near-duplicate run), and a transcription of the take's own audio to verify the sung line against the song.

- **Facing failures (3 rejects):** S02 take 1, S06a takes 1 and 2 — the singer turned to profile or walked away while words were still playing.
- **Hard-rule reject:** S07a take 1 put a child (about 8–10, yellow cardigan, holding the soup pot) in the doorway for the whole take, even though the prompt specified grown kids/adults. Adults-only is a hard ban. The take was otherwise strong, and it was still rejected.
- **Legible text (2 secondary fails):** a red envelope reading "RENT" appeared in S06a take 2 and in S07a take 1. Later prompts specified a plain envelope with no lettering.
- **S03a and the content filter (the project's longest fight):** the generation call failed before firing twice — in volley 2 with the doctor's-office staging, and in volley 4 with a seated exam-table restage. Neither was retried as-is. The recorded decision (2026-11-09, ~11:36 EST) was that the filter was reacting to the exam-room depiction itself, not the pose. The third version moved the scene out of the clinic entirely — a hazy fence/memory recollection, no doctor, table, clipboard, or clinic on screen, the clinical content carried by the lyric audio alone. That version passed and was kept.
- **Timing and sync fights in assembly:**
  - The song holds notes through its gaps — measurement on the track proved the long gaps are sustained sung notes, not silence ("nighttime" held 3.18s; "you" in S12 held 3.04s). Ten phrase-warp pieces broke the 2× slow-down cap at audit; all ten were these held-note stretches. They were placed as exactly as possible and left for the eye check to judge.
  - S11b's take sang "Bop-bee-bop" much slower than the song (about 2.9× compression needed). The eye check on the built segment passed it; no re-fire owed.
  - S12's held notes were kept as sustained singing but are disclosed in the record as the weakest passage in the master. Also: the Suno vocal drops the tail words ("It sucks / But the pocket / Stays tight") in 154.48–165.24, so the take's tail was not used and the planned stacked kinetic for that section was skipped.
  - S11a's take sang "drink it" 3 times where the song has 10; the remaining 7 were covered by the cascade kinetic type over the take's held dancing pose and montage material.
  - Three kept takes sat in the grey zone on sung-line speed and were fixed with assembly warps: S02 slowed 1.5×, S10a sped up 1.51×, S12 slowed 1.30× — all inside the caps.
- **The flaw that shipped, disclosed in the record:** the warps place every audio word exactly on the song grid, but the takes' visible mouths lag their own generated audio by about 0.5–1.4 seconds at the start of takes, so six sampled line openings land on closed mouths (at 29.82, 44.72, 66.94, 89.18, 140.86, 154.48), with mouths tracking correctly for the rest of each line. The record states this is a property of the kept takes, not a warp error; re-timing cannot fix it and no unused cover footage exists. The recorded ship decision: the pattern is real but bounded, the only fix would be a re-fire volley on a mouth-timing axis, and — following the MV-9 precedent of shipping disclosed flaws — MV-10 shipped with the flaw disclosed at exact times, with the user's playback verdict as the final gate.
- **Assembly facts:** 13 segments built frame-exact, totalling exactly 4,272 frames; the final encode was split at the S07/S08 boundary (106.40s) because a single-pass full encode ran out of memory twice on MV-8. The kinetic layer has 36 lines, 257 words, 400 events, built from the measured word times with a written correction map from transcription errors to the real lyrics. Master motion audit: average frame difference 5.32; the only long near-still runs are the disclosed S12 held notes.

## 6. Versions and verdict

- **House master:** `masters/mv10_aging_tropes_16x9.mp4` — 77,720,242 bytes, exactly 4,272 frames, 178.008s, 1280x720, 24fps, CRF 18, AAC 48k stereo, faststart. All master gates passed, including audio agreement with the track (correlation 0.9982–0.9989 across five windows).
- **Chat copy:** `masters/mv10_aging_tropes_16x9_50mb.mp4` — 42,314,896 bytes, same frame count, audio identical to the house master.
- **Delivered:** 2026-11-09 ~15:25 EST (`MV10_DELIVERED.flag`).
- **The user's verdict: the record doesn't say.** No playback verdict, approval, or rejection of MV-10 is recorded anywhere in the folder. The assembly notes and the delivery flag both leave the user's playback verdict as the outstanding final gate. The only user statements in the folder are the 2026-11-09 concept and design orders behind §3.
- There is no COMPLETION JSON in the folder; the delivery record is the flag file.

## 7. Where it shipped

**The record doesn't say.** Nothing in the folder — progress file, assembly notes, delivery flag, ledgers — records posting to any platform, a release-queue entry, a hold, or a platform exclusion for MV-10. The only delivery facts recorded are the two master files and the delivered flag dated 2026-11-09.

## 8. Key files

- `suno_prompt.txt` — the one-line Suno style prompt.
- `lyrics.txt` — the full lyric sheet by section; treated throughout as the lyric record, over the transcription.
- `AUDIO_ANALYSIS.md` — measured tempo/energy analysis: how the 108 BPM grid was derived, the energy shape, transcription caveats, method.
- `LYRIC_TIMELINE.md` — section-by-section timeline with confidence labels and measured cut anchors.
- `CONCURRENT_DESIGN.md` — the MV-9 + MV-10 two-age design: shared motifs, the bridge rules, and the standing build rules for both videos.
- `work/MV_PREPRO_MV-10.md` — the scene plan: the 13-scene table with spans, tags, and kinetic treatments, and the original 22-take inventory.
- `work/CHARACTER_LOCK.md` — the shared character lock for the man (young and old), signature props, style lock, forbidden list.
- `work/ASSET_BOARD.md` — cast, motif props, places, signature poses, and killed/demoted items, each with a board ID.
- `work/vehicles/` (28 files) — every generation prompt package, including the v2/v3/fresh variants that document each re-fire's one changed fix.
- `work/TAKE_LEDGER.md` — the complete per-take record: checksums, keep/reject/not-fired verdicts, speed ratios, motion numbers, and the reason for every verdict.
- `MV10_PROGRESS.md` — the running production log: volley-by-volley results, decisions (S03a restages, S06a fresh staging), timestamps.
- `work/assembly_notes.md` — the assembly record: piece plan, warp audit and decisions, eye checks, the kinetic build, the disclosed mouth-lag flaw, and the ship decision.
- `MV10_DELIVERED.flag` — the delivery record: master and chat-copy paths, checksums, sizes, specs, gate summary.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: MV-10 was the first post when TikTok posting relaunched on 2026-11-17 (the profile was checked first, to avoid double-posting), and it then went up on all three platforms. (Source: research/SESSION_LESSONS.md, Distribution.)
