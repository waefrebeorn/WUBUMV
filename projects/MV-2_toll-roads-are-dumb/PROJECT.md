# MV-2 "Toll Roads Are Dumb" — making-of dossier

## 1. The song

A big-band crooner complaint song about toll roads and express lanes: the
paid lanes cause the crashes, the free lanes take the hit, and the toll
ticket is a bad deal sold as speed. The hook, repeated through three
choruses and an extended mantra chorus, is "Toll roads are dumb / fast
lanes make crashes, the wrecks just come." The lyric sheet is the owner's
own text (`lyrics.txt`), opening with a spoken intro ("Yeah… listen here,
baby") and ending with a soft warning: "don't pay for the fast lane,
honey — it ain't worth the crash."

The track arrived on 2026-11-01 as a user-sent Suno lyric video (an MP4
with the lyrics burned into its frames). There is no Suno prompt in this
record — the song came in finished. The audio extracted from that video,
`track.mp3`, is 268.01 seconds long and is the master audio for every
version of the video. (Intake file md5 `abc857aa9e169aa1d009e6695edef07d`;
track md5 `9e5ff10876cda8ac17dcb22b79c3f00a`.)

## 2. Intake and analysis

Intake is recorded in `NOTES.md` (2026-11-01). The track was measured two
ways:

- **Lyric timeline from the lyric video itself.** Frames of the supplied
  Suno video were pulled every 5 seconds; the bold (currently sung) line
  was read off each frame, then every section boundary was re-read at
  1-second steps. Result: `LYRIC_TIMELINE.md` — 8 sections and 48 lines,
  each with a start and end time. Line starts pinned from frames are good
  to about ±1 second; starts that fell between samples are marked
  "bracket" and are good to about ±2.5 seconds. The timeline also caught
  where a simple even grid would go wrong: the bridge really starts at
  165.5s, the extended chorus at 190s, and the outro at 238.5s.
- **Word-level transcription of the song.** The track was transcribed
  with Whisper (faster-whisper, base model) into a word list with times
  (`SONG_WORDS_BASE.json`), which later versions used as the timing
  authority for matching takes and for captions. Whisper's repeatable
  mishearings of this singer were catalogued and treated as the words
  they obviously are (for example "tall" / "told" / "toe" = "toll",
  "paid" = "pay").

Section map: Intro 0–12.5s · Verse 1 12.5–51.5 · Chorus 1 51.5–91.5 ·
Verse 2 91.5–121.5 · Chorus 2 121.5–165.5 · Bridge 165.5–190 ·
Extended chorus 190–238.5 · Outro 238.5–268.01.

## 3. The plan

One singer, one world, one object carried through the whole song
(`MV_PREPRO_MV-2.md`, `ASSET_BOARD.md`):

- **The singer** — THE VOICE, an original crooner written to be identical
  in every scene: slicked-back dark hair, clean shave, dark suit, bone
  shirt, gold pocket square, a vintage chrome microphone on a stand,
  singing deadpan straight to camera with a wink on the punchline. The
  character description block was pasted word-for-word into every scene
  prompt. The user directed one character only — no second person appears
  in any scene, and cars are empty props. (A real singer's likeness was
  considered and killed at the planning stage: original character only.)
- **The world** — a foggy night highway: toll plaza, express lane,
  overhead gantry, headlights in fog. Flat cartoon rendering with ink
  outlines; palette limited to ink, bone, and one gold accent.
- **The carried object** — a paper toll ticket. Scene 1 plants it (held
  up to camera); it must be visible or in hand at the start of every
  scene and is planted again at each scene's end; in the final scene he
  tears it and the pieces blow away.
- **The cut plan** — 27 scenes of about 10 seconds each, one new thing
  introduced per scene, transitions rotating from a fixed menu (match cut
  on the ticket, plaza-arch pass, scale jump, sound-bridge cut, gold
  wipe, lyric-word cut, fog dissolve) and never the same one twice in a
  row. Scenes fired 16:9; the 9:16 version is a blurred-pad reframe of
  the same cut made in assembly.
- **Hard rules for footage** — no words or letters anywhere in generated
  footage (road signs, booths, gantries all blank), captions added in
  post as a subtitle track and never burned into the picture, generated
  clip audio always dropped at assembly, the Suno track the only audio.

## 4. How it was made

Every scene was generated as a 10-second 1280×720 clip from a written
prompt file (the `mv2_sNN_vehicle*.txt` files — one per scene per
attempt). Scenes were fired in batches ("volleys") of up to six. Each
take was checked on sampled frames (usually at 2s/5s/8s) for: the singer
facing camera with his mouth visibly singing during the line, no text
anywhere in frame, the ticket present, the right face, and — from v6 on —
by transcribing the take's own audio and comparing how long the take
takes to sing its line against how long the song takes (the "time
ratio"; usable band 0.80–1.25, grey zone 0.60–0.80 and 1.25–1.60).

The production ran in seven full versions over twelve days:

- **v1 (delivered 2026-11-01).** All 27 scenes fired in five volleys.
  Two problems showed up immediately: volley 1 came back photorealistic
  while volley 2 came back flat cartoon, so the first six scenes were
  re-fired flat to close the style break; and several takes had legible
  road-sign text (STOP signs, a TOLL panel, the character's name written
  on a gantry), which were re-rolled on the text problem alone. Assembly
  used a cheap lip-sync trick the user directed: each take's own audio
  envelope peaks were matched to the song's onset peaks in the same
  window and the picture was time-bent to fit, then the take audio was
  dropped. The user rejected v1 — the sync was not timed up.
- **v2 (delivered 2026-11-01, same day).** Re-planned on the measured
  lyric timeline. Eleven scenes were re-fired with "performance-window"
  staging — the action happens before the first word or after the last
  word, and during the line the singer stands still and sings to camera —
  plus one scene (S26) re-planned after its window turned out to contain
  singing after all. No time-bending this time; trims only.
- **v3 (delivered 2026-11-02).** A "best cut" built under a triple
  devil's-advocate audit (three adversarial passes over the cut). The
  audit proved real faults in the earlier build — most plainly S04,
  which was singing the wrong stretch of the song entirely — and re-fires
  fixed them (including the lesson that a one-word sung opener gets
  swallowed by the generator unless the word is the very first event in
  the prompt). The user disputed v3's sync the same morning.
- **v4 (2026-11-02).** Rebuilt around visible mouth movement: each
  scene's first word was re-anchored to the first frame where the mouth
  is visibly open, instead of to the take's audio.
- **v5 (2026-11-02).** Rebuilt again after the user pointed out that the
  v4 matcher had matched words across a ±12-second window and never used
  the scene prompts, so mouths were moving to unrelated words. In v5 each
  take could only anchor to its own prompt's line, at that line's own
  song position. Fresh transcripts of all 27 takes showed most takes did
  sing their lines — the earlier failure had mostly been the matcher.
- **v6 (delivered 2026-11-04).** The user rejected v5 (see section 6)
  and ordered the generation itself fixed: takes had to sing their line
  in close to the song's own time. Eighteen volleys of re-fires followed
  over 2026-11-02/03, scored on the time ratio plus frame, text, facing,
  and character gates. A "warp rescue" pass then time-stretched sixteen
  held grey-zone takes to the edge of the usable band instead of firing
  more. Assembly filled the remaining gaps with moving cover footage.
  The final v6 was verified from the delivered file itself: exactly
  6,432 frames, 268.010s, captions built from measured word times with
  per-word highlighting.
- **Viewing cut (delivered 2026-11-03, between v5 and v6).** On the
  user's order ("use what we have now, no new generation"), a complete
  cut was assembled from the best takes on hand, with the stretched
  fallbacks and word gaps disclosed in `VIEWING_CUT_2026-11-03.md`.
- **v7 (delivered 2026-11-12).** A restage of the three slots where v6
  had shipped a different cartoon face (about 24.5 seconds), using an
  image anchor taken from a good take to lock the right face, plus three
  small re-cuts. All parent gates passed. One incident is recorded: two
  recovery processes fired at once after an interruption, seven clips
  were generated against a cap of three, and one process overwrote the
  other's takes; the damage was repaired from the raw files and verified
  by checksum.
- **v7 lyrics redo (delivered 2026-11-12).** Captions only, rebuilt from
  a fresh hybrid transcription of the song (large Whisper model backbone,
  base-model times where the large model dropped repeats, and a
  separated-vocal pass for four disputed stretches). 29 caption words
  changed, 21 added, 8 dropped, 345 timing shifts.

## 5. QC and problems

The recurring fights, in the order they cost the most time:

- **Takes sing at their own tempo.** The single biggest problem across
  all versions. The generator stretches a four-word hook line over
  4–5 seconds where the song sings it in about 1.5–2 seconds, so the
  mouth is still moving long after the song has moved on. Prompt changes
  (brisk wording, spoken/chanted delivery, staging changes, empty sets)
  moved individual takes but never reliably; the chant instruction was
  simply ignored — the generator sang anyway. What finally worked was
  volume plus measurement: fire many takes, transcribe each one, keep
  only takes whose sung time lands in the usable band, warp the near
  misses, and cover the rest. Some slots took nine takes (S08).
- **Text appearing in footage.** The zero-text rule failed constantly:
  STOP signs, TOLL panels, painted road letters, the character's name on
  a gantry. Removing signs and structures from the prompt's setting
  (open road, empty stage, fog only) fixed it more reliably than telling
  the model not to write.
- **Wrong face.** Selection variance sometimes returned a different
  singer — different face, sometimes different skin tone, sometimes an
  off-spec gold chain. v6 shipped three such slots with the
  inconsistency disclosed; v7 restaged them with an image anchor.
- **Style break.** Volley 1 photoreal vs volley 2 flat cartoon (v1 era);
  closed by re-firing the photoreal scenes flat.
- **Repeated lines.** Several takes sang their line twice, or repeated
  the last word as a tail. A "sing it exactly once" prompt rewrite fixed
  the class; the QC scan had to be taught to catch partial repeats, not
  just full-line repeats.
- **Frozen picture.** v5's assembly froze or heavily slowed too much
  footage (measured: 49.56 of 268.01 seconds frozen or freeze-adjacent).
  From v6 on, every take and every master was motion-audited: a take
  whose picture barely moves while words play fails, no matter how good
  its timing numbers look. Two v6-era takes were disqualified on exactly
  this after passing on timing.
- **Frame-count drift.** Both the first v6 build and the first v7 build
  came out long by a handful of frames from per-clip rounding; both were
  re-rendered with exact frame caps and decode-counted to exactly 6,432.
- **Small disclosed defects that shipped:** the pocket square renders
  blue or red-orange instead of gold in many takes; in the v7 lyrics
  redo, two slots still mouth the old misheard chorus line ("we've been
  slamming") while the song and captions now say "weaving and slamming"
  — a property of the v7 picture that a captions-only redo could not
  change.

## 6. Versions and verdict

- **v1** — 16:9 + 9:16 masters delivered 2026-11-01. **Rejected by the
  user** (sync not timed up). Both v1 master files were later deleted
  with the user's approval (2026-11-06 cleanup); their checksums remain
  in the ledger as the delivery record.
- **v2** — delivered 2026-11-01 on the user's order to "make the best
  music video." Superseded within a day.
- **v3** — "best cut" delivered 2026-11-02. **Sync disputed by the user**
  the same morning; superseded by v4.
- **v4** — visual-event cut, 2026-11-02. Superseded by v5 after the
  user's correction about the matcher.
- **v5** — **Rejected by the user** 2026-11-02, in his words as recorded:
  words with no video, frozen motion, halted moments from too-slow time
  splices; verdict "REJECTED, ~50%, getting closer."
- **Viewing cut** — delivered 2026-11-03 on the user's order to use what
  existed, no new generation.
- **v6** — delivered 2026-11-04, parent-verified from the delivered
  files; the delivery note disclosed the three wrong-face slots openly.
  No rejection is recorded against v6.
- **v7** — delivered 2026-11-12 (restage + re-cut, gates all pass).
- **v7 lyrics redo** — delivered 2026-11-12, after the user's playback
  verdict that day ("lyrics on screen are wrong and no alignment to
  music" — given on the MV-3 master and applied to this track too). The
  redo also settled the one open question v6 had shipped with: the
  chorus line really is "weaving and slamming, the danger grows," as the
  lyric sheet said all along.

Final masters on disk: v6 16:9 (`b2d386bf138aa5e3b654a8382b7b68c0`), v7
16:9 (`701fa50b19f6697fb37511dec6f932eb`) + chat copy, v7 lyrics-redo
16:9 (`18baecc2a1c4728b20802789e2332c74`) + chat copy, and the viewing
cut. The lyrics-redo master is the latest version of the video.

## 7. Where it shipped

The ledger records delivery of each version to the user in chat and an
announcement to the #wubu-mv-6a90e1 channel on v1 delivery. The record
does not name any public platform post (TikTok, Instagram, Threads) for
MV-2 — no post IDs or platform entries appear in this folder, so platform
publication is not recorded here. No holds or exclusions are recorded
against MV-2. One standing instruction is recorded: v1 must never be
re-delivered.

## 8. Key files

- `NOTES.md` — intake record (2026-11-01) and standing direction.
- `MV_PREPRO_MV-2.md` — the 27-scene plan with the character lock and
  the ticket carry rule.
- `ASSET_BOARD.md` — what was kept, what was killed at planning, and why.
- `LYRIC_TIMELINE.md` — the measured section and line timings.
- `TAKE_HISTORY.md` — every take, its checksum, and its QC verdict,
  volley by volley, v1 through the v7 restage.
- `MUSIC_VIDEO_LEDGER.md` — the delivery record for every master,
  including the v7 and lyrics-redo sections.
- `CUTLIST.md` / `CUTLIST_V2.md` / `CUTLIST_V3_SWING.md` /
  `CUTLIST_V4_VISUAL.json` / `CUTLIST_V5.json` — the cut plan per version.
- `LIPSYNC_REPORT.json` — the v1 peak-matching data.
- `V5_DESIGN.md`, `DEVILS_ADVOCATE_V4.md`, `V6_TIME_RATIO_AUDIT.md`,
  `WARP_RESCUE_2026-11-03.md`, `VIEWING_CUT_2026-11-03.md`,
  `V6_ASSEMBLY_MAP_2026-11-04.md` — the audit and rebuild records behind
  v5, v3/v4, v6, the warp pass, the viewing cut, and the v6 assembly.
- `VOLLEY_PROGRESS.md` + the `TAKE_WORDS_V6_VOLLEY*.json` and
  `VOCAL_WINDOW_*.json` files — the v6 volley-by-volley measurements.
- `work/q6/` and `work/lyrics-redo/` — the v7 restage and caption redo
  records.
- `CLEANUP_2026-11-06.md` — what scratch was deleted after delivery and
  what was protected.
- `MV2_V7_DELIVERED.flag`, `MV2_LYRICS_DELIVERED.flag` — delivery
  markers with the final checksums.

## Wider record — distribution

The project folder records no platform postings, but the wider session record does: a Threads promo for MV-2 was posted between 2026-11-07 and 2026-11-09, before the release plan existed (found by the live platform audit of 2026-11-16). MV-2 therefore counts as already posted on Threads and must not be re-posted there as new. The same release plan excluded the v6 and v7 non-lyrics versions from the alternate-take tier as too close to the posted master, and v1 is not uploadable — no file exists on this machine. (Source: research/SESSION_LESSONS.md, Distribution.)
