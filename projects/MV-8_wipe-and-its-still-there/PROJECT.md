# MV-8 — "Wipe and it's still there" — making-of dossier

## 1. The song

- Title: "Wipe and it's still there". The user's own Suno track, 187.200 seconds (track.mp4; audio extracted to track.mp3).
- What it is: a chant track — brass stabs, slap bass, orchestral hits, and a female lead vocal chanting the hook: "Wipe and it's still there / Paper comes back dirty / Brown brown / (Still there)". The lyric sheet (lyrics.txt) is written as a production script, with the brass stabs and orchestral hits marked between the lines.
- The user's concept (DIRECTION.md, 2026-11-07): a music video about "the human thing that happens when you wipe and think you are done but its still brown and its still there" — a journey: a toilet-paper sheet with a brown stain rolling into a flush, down endless tubes, a person riding a giant turd through a toilet paradise, wearing toilet-paper armour, unclogging toilets and wiping away the world's brown. He asked for a "fly into the eye fantasy montage" feel, heavy audio analysis, and variety — "this is a journey", not four looks repeated.
- The Suno prompt used to create the track is not in the record.

## 2. Intake and analysis

- The first analysis (MV8_PROGRESS.md, stage 1) treated the track as a chant track: no singing character, sync from hits and crescendos instead of mouths.
- Tempo: 123.05 BPM measured (two methods agree; a third read 83.35, judged a 2:3 artefact). Downbeat placement evidence was weak and is marked as inferred in the record.
- A hit list was built from the audio: 113 cut events (33 major hits, 78 stabs, 2 intro stabs), an energy curve, and the loudest moments. True peak of the song: 159.435s. Loudest half-second window: 174.75s.
- The measurement disagreed with the lyric sheet in two places that mattered, and the measurement won: (1) the sheet's Drop has a half-bar of silence — there is no performed silence anywhere in the track; the groove keeps running. (2) The sheet's sections were wrong about the shape: the performance has an Interlude (34.40–60.46s) that is not on the sheet, and the Outro is 41.2 seconds of instrumental (146.00–187.20s) that holds the true peak — the sheet's outro is a fraction of that.
- Transcription had the same trap as MV-7: feeding the 48 kHz file in raw made the recognizer read it at the wrong speed and produce slowed garbage; decoding to a 16 kHz WAV first fixed it. Frames from the Suno lyric video were also read as a second witness for line placement, because the recognizer is unreliable inside repetitive chant.

## 3. The plan (v1)

- Form: a journey across nine places, cut on stabs and crescendos, with a visible lyric layer added in post (word pops on the hits, a running "WIPE" counter joke, a "STILL THERE!" slam). No singing takes, no mouth checks — that was the v1 design decision, and it was one of the things the rejection later reversed.
- Cast and world (work/ASSET_BANK.md): a Champion hero in toilet-paper armour (TP breastplate and cape, toilet-seat shield, golden plunger sword, yellow rubber-glove gauntlets), riding Sir Swirl — a glossy chocolate soft-serve swirl mascot (all the "brown" in the video is chocolate-substituted, never realistic). Supporting cast: the Squire (a toilet-roll sidekick), the Brown Ribbon Serpent (the rival), the Clog Colossus (the final enemy). The goal of the quest is the Ghost Wipe — one perfectly clean sheet; the curse is the Marker Wipe — the sheet that always comes back marked. Yellow is the only accent colour.
- Method: a chain of 22 anchor stills (F00–F21), each scene generated from a start-frame/end-frame pair so scenes chain into each other (end frame of one scene becomes the start of the next; the last scene lands back on the first frame, closing the loop). A hero test still was checked before the chain was generated. One practical lesson was logged: never lead a two-image generation call with a 3:2 still — it drags the output to 3:2; 1248×704 became the standard plate size, conformed at assembly.
- Scene plan: SCENE_PLAN.md — 17 scenes tiling the full 187.2 seconds across all nine measured sections, cut points taken from the 113 hit events. The Drop's missing silence was manufactured visually (a held serpent stare-down), and the biggest visual (a loop-the-loop flight) was placed on the true peak at 159.435s.

## 4. How v1 was made

- Firing ran in volleys of at most 6 generations, in journey order, each take checked for clean decode, motion level, no readable text at full resolution, and whether the character/world locks held. 23 ledger rows: every scene got a kept take. Two generations failed with a tool integrity error (H2-A as a two-image call, H2-C quest 1 as a single-anchor call); per the tool's instruction they were not repeated as-is — both scenes were redesigned on a new axis (different anchor setup) and then kept.
- Assembly notes: two kept takes had dead middles that were cut out (one take's middle was a bed — the generator read "a sheet snapping taut" as bed linen; one world-hop take had an empty hall section). Shortfalls were covered with speed changes up to 1.93×, inside the 2× limit. A lyric layer with 121 events was built in post.
- v1 master: masters/mv8_wipe_and_its_still_there_16x9.mp4 (md5 b9d30c32…), 4497 frames, 187.375s, plus a 50 MB chat copy. Delivered 2026-11-08 ~02:55 EST. The picture ran up to 4 frames (about 167 ms) behind the song by the end, and the loop-the-loop landed early instead of on the 159.435s peak. Both were disclosed at delivery as small nits. The user did not treat them as small.

## 5. v1 rejected — and held, never posted

**User verdict (2026-11-08 ~02:56 EST, minutes after delivery): REJECTED.** The rejection record (MV8_V1_REJECTED.md) gives three reasons:

1. **Child subject.** The hero reads as a young boy. The track is female-sung club music. In that context a child subject is unacceptable. This was a casting failure in the build, owned plainly in the record.
2. **No lyric linking.** The visuals never linked to the lyrics — v1 had treated the track as pure chant and cut on stabs only, but the song has sung lyrics and the picture ignored them.
3. **Bad timing.** The +4-frame drift and the missed true peak. "Bad timing = unusable."

Remake ordered: the entire video, adults only, artsy journey, visuals learned from the lilypad studies, lyric-linked, the base music as the timing authority, frame-exact 4493 frames.

**Hold: v1 stays on disk as rejected reference only. It was never posted, it is not in any release queue, and it must never be delivered or posted. The same applies to v2 below.**

## 6. v2 — the adults-only, lyric-linked remake (also rejected)

- Re-measurement first: the performed female vocal was re-transcribed with word-level timing (work/rebuild/SONG_WORDS_v2.json, LYRIC_TIMELINE_v2.md), and the cut grid was rebuilt with lyric onsets as the primary grid and stabs secondary (CRESCENDO_MAP_v2.md).
- New casting, reviewed before any video was fired: the Champion is an adult woman — the voice made visible; she sings the lines. The Squire is an adult. No children in any frame, anywhere, as a hard fail at QC. New still chain (22 stills, F00–F21 v2) in the same glossy cartoon style.
- Lyric linking made mandatory: every lyric line gets its linked visual at its onset — sung lines on the singer's mouth, image lines on their image ("Paper comes back dirty" = the marked sheet; "Brown brown" = the brown tide; "(Still there)" = the serpent stare).
- A new standing rule came out of the v1 rejection and was applied from here on: the motion law — every take must already be moving at the cut point; a take that starts still and then moves fails QC.
- Firing: 17 scenes again. The hardest scene was O-A, the loop-the-loop that had to crest exactly on the true peak (frame 3826 of the master). Four takes in a row put the crest too early (2.0s, then ~5.75s, ~6.5s, ~6.25s into the take, where ~6.71s or later was needed); prompt changes could not move it — the generator puts a loop's climax in the same part of a 10-second take regardless of the timing words used. The fix that worked was a split-scene design: a separate short "apex window" take whose crest could be placed by trimming. All 17 scenes reached kept takes.
- v2 master: masters/mv8_wipe_and_its_still_there_v2_16x9.mp4 (md5 999da67b…), exactly 4493 frames / 187.200s, plus chat copy. Delivered 2026-11-09 (MV8_V2_DELIVERED.flag).
- **User verdict (2026-11-09 ~02:52 EST): REJECTED.** Reasons recorded in MV8_V3_PROGRESS.md: bad montage timing, bad lip-sync timing, halted moments; the build had centred a singing character, which was against the told order (the order was: no singing character — cartoon events and a montage of lyrics); and it reused footage. The song's timing and feel were not used properly.

## 7. v3 — montage-first rebuild (accepted)

- New plan the same night (work/rebuild/SCENE_PLAN_v3.md): no singing character as the spine of the video. Cartoon events plus a montage of lyrics; the lyric words are carried by the post lyric layer on the song's own word-onset grid. Six short clips of the v2 singer are used as montage inserts only — each used once, each time-warped and checked by eye on the warped render — under a ruling that the user's "use some of the singer clips if you can timewarp them properly" allowed inserts but not scene footage, and no footage anywhere is used twice.
- Style changed: flat bold 2D cartoon (v2's glossy, near-photoreal look was judged part of the problem). New still chain, 16 stills (G00–G15), all checked by eye.
- Firing: 28 fresh takes across 5 volleys. Two rejects worth naming: the first two attempts at the big loop-the-loop flight had the generator swap Sir Swirl for a horse — an automatic fail at the video's biggest visual; the third attempt, with a changed prompt axis, got the swirl mount right and covered the approach, and the volley-1 take already fired was re-designated as the apex-window take so its crest could be placed on frame 3826. The last three volleys were clean (6/6 kept each).
- Assembly: a no-reuse audit ran before encoding and passed — every kept take used, each exactly once, no rejected take in the cut. The WIPE counter joke was fixed (in v1/v2 it was off by one against the beat count). Disclosed flaws at delivery: the six v2 singer inserts are glossy 3D against the flat 2D montage (about 27 seconds); three brief warp dips; one 3-frame held frame in a wordless window; the serpent dismounts mid-duel in one take; the hero's skin reads yellow in the dam close-ups.
- v3 master: masters/mv8_wipe_and_its_still_there_v3_16x9.mp4 (md5 ef48baee…), exactly 4493 frames, apex verified by eye at frame 3826, plus a 50 MB chat copy (the first chat-copy encode died with a cancelled coordinator session and was re-encoded by the parent with the v2 recipe). Delivered 2026-11-09 ~07:22 EST.
- **User verdict (2026-11-09 ~08:52 EST): ACCEPTED. v3 is the final cut. MV-8 is closed.**

## 8. Versions and verdict — summary

- v1 (2026-11-08): rejected by the user — child subject, no lyric linking, bad timing. **Held: never posted, never to be delivered or posted.**
- v2 (2026-11-09): rejected by the user — montage and lip-sync timing, halted moments, singing character centred against the order, reused footage. Never to be re-delivered.
- v3 (2026-11-09): accepted by the user. Final cut. Project closed.

## 9. Where it shipped

- The records document delivery of each version as a chat copy to the user. No platform posting (TikTok, Instagram, Threads, or any other) is recorded in this folder for any version. For v1 the record is stronger than silence: it is rejected and held, and must never be posted (see section 5).

## 10. Key files

- DIRECTION.md — the user's concept and the producer's read of it.
- LYRIC_TIMELINE.md + SONG_WORDS.json — v1 timeline and word stamps; work/rebuild/LYRIC_TIMELINE_v2.md + SONG_WORDS_v2.json — the sung-vocal re-measurement that governed v2 and v3.
- MV8_PROGRESS.md — stage-by-stage record of the v1 build: analysis, still chain, all firing volleys, assembly.
- SCENE_PLAN.md + work/ASSET_BANK.md + work/STILL_CHAIN.md + work/TAKE_LEDGER.md — v1 plan, cast/world locks, anchor stills, take verdicts.
- MV8_V1_REJECTED.md — the v1 rejection, in full. MV8_V1_DELIVERED.flag / MV8_V2_DELIVERED.flag / MV8_V3_DELIVERED.flag — delivery records.
- MV8_REBUILD_BRIEF_2026-11-08.md — the remake order: adults only, lyric linking, frame-exact timing, the motion law.
- MV8_REBUILD_PROGRESS.md — the v2 build record, including the four failed attempts at the peak shot and the split-scene fix.
- MV8_V3_PROGRESS.md — the v2 rejection, the v3 plan, all five v3 volleys, delivery, and the acceptance that closed the project.
- work/rebuild/SCENE_PLAN_v2.md / SCENE_PLAN_v3.md, ASSET_BANK_v2.md, STILL_CHAIN_v2.md / STILL_CHAIN_v3.md, TAKE_LEDGER_v3.md, DETECTION_GAPS_v3.md — the rebuild plans, still chains, and ledgers.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: a Threads promo for MV-8 was posted between 2026-11-07 and 2026-11-09, before the release plan existed (found by the live platform audit of 2026-11-16), and MV-8 counts as already posted on Threads. This changes nothing about the hold: v1 itself never posts anywhere, under any label — the hold is on the version, and it stands. (Source: research/SESSION_LESSONS.md, Distribution.)
