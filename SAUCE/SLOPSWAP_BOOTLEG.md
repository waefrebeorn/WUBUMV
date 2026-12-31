# Slopswap Bootleg — Director Process (agent start here)

Free-route character-swap / music-video repair. Proven: MV-6 lemons slopswap APPROVED 2026-12-30 (29/32), MV-6 Sell the Lemons fix-all v1-v10 lessons.

## Route law
- FREE only where ordered: Loremotion (loremotion.com/generate) MiniMax H3 480p, ads fine, credits/premium NEVER. LTX = mushy, rejected.
- Cloud browser only for long runs (device browser pauses when user apps away).
- Native aspect, DO NOT crop into garbage. Source audio is master, unshifted. Subtitles/kinetic local in code, never generated, never double-burn over baked-in lyrics (MV's own special kinetic stays; rebuilt layer fills montage windows only).
- REAL HUMAN HANDS REJECTED. Blocky Roblox hands, no fingers, no realistic skin, in every prompt. Regenerate human-handed clips.
- Likeness 101: identity in bound reference ONLY. Never describe person/face in prompt text. Open prompt: "Use the likeness in image exactly, same person, same face and same costume as reference images, likeness 101, do not redesign, do not beautify, do not change age." Rest = action/camera/set/light. Each reference one named job (face only / composition only, text ignored...).
- Real reference sheets from site user points at; never generated substitutes; credit travels.

## Input assumptions (99% case — CeleryMan method)
User gives: (1) reference image SET, (2) a VIDEO. Nothing else assumed.
- Extract timeline input frames from the video at each beat/line boundary
  (ffmpeg fps/scene frames + contact sheet). Those frames are the staging,
  camera, set and timing truth — do not invent a storyboard over them.
- Generate likeness101 frames FROM those timeline frames: bind single-figure
  reference images (face close-up + full-body, FACE LOCK, BACKGROUND LOCK to
  people-free location plate) + timeline frame as composition-only ref
  (text in it ignored). Identity in images only, never described in text.
  One individual per ref, never grid/lineup sheet, <=9 refs/scene, print
  per-scene ref table before firing.
- Sound locked first: source audio unbroken master, take-audio phoneme
  endpoints are the splice map. Re-chunk at phrase/silence boundaries,
  never mid-line. Test ONE riskiest scene, review, then batch.
- CAST LIMIT every scene; silent beats = local stills/push-zoom, not generations.
- Free-fix before reroll: composite over plate, closed-mouth reverse,
  splice correct character from another take.

## Boards / plates
- Character board: single-figure scene-matched reference (NEVER grid sheet), FACE LOCK. Pull real sheets (slop.cc/wiki) or user assets; verify image bytes.
- Clean plate: empty set matching scene, for composite/coverage.
- Stick plate per action scene: background set + staging as simple figures; submit with likeness refs, state no stick figure appears in take.
- Storyboard from lyrics: measure song (duration/tempo/peaks from audio), map every line to visible event that second, lyrics = script. No invented plot. Devil's advocate: cold viewer retells in one sentence? Gag density: hook+gag+likeness first 3s, event ~every 3s, 1.5-2.5 events/scene. Count scenes/cuts/events before generating.
- Opening law (MV-6): 3s musical interlude, then character sings to viewer/kids first 4s. First lyric ("Bacon head on the stand") before hook ("sell the lemons") — never ignore it, never montage over it.

## Director tasks / take types
- Singing takes lip-sync, action takes act. NEVER mix in one generation. Cut singing->action->singing.
- Singing: medium shot (not mushy closeup), exact line quoted, articulation, lips close at line end, business outside vocal window.
- Action: wordless, mouth closed, varied angle (profile/over-shoulder/wide/top-down/low), end facing camera. No talking footage as gap filler. No stills over MV gaps (stills only ordered joke/swap).
- No talking face >1 line / 3s: make more action frames to replace long talking stretches.
- Montage ONLY over worst/cover/echo/chant/outro. NEVER over best lipsync/energy. Jetpack-class clips belong in echo, not over variety lipsync.
- Every clip used ONCE in whole video. Inventory all action/montage/visual scenes first; chorus2 != chorus1 clips. Same-type frame back-to-back = reuse. Duplicate audit before delivery, name remaining spans.
- Shot floor >0.25s, 0.5-1s fine, tasteful-fast for happy song, no subliminal/seizure cuts.
- Lyric-matched: name lyric word each coverage shot illustrates; coverage that fits any line is filler.

## H3 rendering
- Loremotion free H3: 5s when queue high, serial ~5-7min/clip incl ad, 480p landscape (720p rare first render). Character-swap/restyle = plan-only; free video-to-video = Extend only. Rebuild from refs + local composite.
- Prompt: likeness opener (if ref bound) + blocky-Roblox-hands line + one visible event, plain words, camera angle + reason, set, light, wordless/mouth closed for action, exact quoted line for singing.
- Policy may block exact lines (profanity etc): label REJECTED, cover with varied unseen cut, never claim PASS.
- Download every MP4, thumbnail-check blocky/no real hands/likeness cold vs boards; kill drifted face/hair/costume/age/build.

## Lipsync / assembly (WUBUMV tools/c11)
- True forced alignment: lyric-sheet timing + take-audio ASR is the splice (not mouth tracking), syllable-to-syllable, phoneme beginning AND endpoint. Whisper-split != per-syllable.
- Time morphing ONLY: no jump cuts, no fades. Natural interpolation/SLERM, not choppy repeats; but NO blanket minterpolate/unsharp over whole video = underwater mush. Native frames default.
- Syllable overlap matrix over ALL takes incl rejects; green spans only, cut mid-take at syllable boundaries, combined cuts; re-measure joined cut whole.
- Hard gate: not synced proper = REJECTED labelled, never substituted, gate never loosened. Whole-video thirds (beginning/middle/end), smoothness gate (jitter/pop/stutter/freeze), duplicate audit every assembly. Mouth inconclusive = say so.
- Mushy/smeared/staring direct-to-camera mouth loses slot even if timing passes. Beginning mouth pauses/uncomfortable staring = reject.
- Kinetic lyrics in code from lyric timeline (ASS/libass), word-timed; fill only windows montage covers; never double-burn.

## Delivery
- One visible in-session pipeline, no invisible token-burning workers. Report compact plain language, honest counts/failures.
- Finished playable file in ~/workspace/your_files/, attached, never bare link/tmp. Push repo text immediately, verify remote. GitHub text only, media local/HF.
- User fires Slopcannon / spends credits only on explicit order. Setup by terminal, individual.

## Action montage scenes from script descriptions (reference-bound)
Write script description first, then bind reference, then prompt:
Script: [lyric word] | [visible event verb] | [angle] | [set] | [light] | wordless
Prompt = likeness101 opener + blocky Roblox hands + script event/camera/set/light.
Never describe person. Examples (MV-6 proven):
- sell | stacking lemon crates, customers arriving | wide | market stall | morning
- climb | counting gold coins into chest | over-shoulder | vault | warm lamp
- upgrade | pressing big green button, factory lights on | over-shoulder | factory | neon
- empire | building lemon castle tower with crane | wide | castle | sunset
- deliver | riding lemon scooter with boxes | profile | town street | noon
- celebrate | dancing around lemon fountain, confetti | wide | plaza | sunset
Montage only over worst/cover/echo/chant/outro, each once, >0.25s shots,
no talking mouth, end facing camera where character present.

## Recreating scenes by understanding the input video
1. `tools/c11/timeline_frames VIDEO OUTDIR [fps]` -> beat frames + plan.csv.
2. Read frames: staging, camera size/angle/move, set, light, who, event, mouth state.
3. Per beat script description + bound refs (likeness101, timeline frame
   composition-only) -> generate H3 scene recreating that beat, wordless action
   or exact-line singing, never both.
4. taste_gate plan, overlap_matrix syllables, duplicate/smoothness on assembly.
