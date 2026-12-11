# MV-3 "I Am Your Dad (HE IS NOT YOUR DAD, RUN)" — making-of dossier

## 1. The song

A low crooning mantra song built almost entirely on one repeated claim:
"I am your dad." Verses explain the joke — he is the old man on the
corner and in the room, his voice comes out of every speaker and radio,
you can close your eyes and plug your ears and the words still bounce
around inside your head — and the choruses just repeat the claim until
it sticks, ending in a long mantra outro with a call-and-response
("Say it back to me… say it to yourself"). The full title, as recorded
at intake, is "I Am Your Dad (HE IS NOT YOUR DAD, RUN)".

The track arrived on 2026-11-04 as a user upload — a Suno video export
(.mp4, 354.8 seconds), not an MP3. The master audio `track.mp3` was
extracted from it with no re-timing and no trim (354.816s, md5
`4948827344208de31df17dd9d2e52799`). There is no Suno prompt in this
record; the song came in finished. The user's pasted lyric sheet is in
`lyrics.txt` — and, as the measurement stage found, that sheet is an
abridged draft, not the performed song (see section 2).

## 2. Intake and analysis

Intake is recorded in `INTAKE.md` (2026-11-04). Two measurements were
made before anything was planned:

- **Lyric timeline.** The track was transcribed with faster-whisper
  (base model, word timestamps): 45 segments, 729 words, written to
  `SONG_WORDS.json` and `LYRIC_TIMELINE.md` — 12 sections, 40 lines,
  each line with a start and end time. The transcription was
  cross-checked against the supplied Suno lyric video's on-screen lines,
  which confirm the words where Whisper garbles them (its known habit
  here: hearing "game" or "dead" for "dad").
- **Sheet vs performance.** The performed song is the authority, not the
  pasted sheet: the sheet matches the performance in shape but not in
  verse detail. Scene prompts and captions were therefore built from
  performed lines. (The 2026-11-12 lyrics redo later quantified how far
  off the sheet was — see section 6.)

Section map (354.816s total): Intro 2.82–18.34 · instrumental break to
32.16 · Verse 1 to 62.20 · Chorus 1 to 87.50 · Verse 2 to 123.40 ·
Chorus 2 to 149.10 · Bridge mantra and bridge to 191.94 · Verse 3 to
245.10 · Extended chorus to 287.80 · Breakdown to 321.44 · Final
chorus–outro to 353.71.

## 3. The plan

One performer, invented for this track on the user's direction
(`INTAKE.md`, `ASSET_BOARD.md`, `POSE_CARDS.md`): the MONSTER MAN — a
monster man in a dark suit with a cadmium tie whose head is a big yellow
ball with a smiley face. He is not MV-2's crooner and not UNC; the
record is explicit that MV-2's performer lock must not be reused. One
detail caused trouble later: the eye description. The pose cards say
"two round dot eyes," but the line written into every scene prompt says
"small solid black oval eyes, no white showing" — the ledger records
that the prompt version governs, and takes that came back with white
eye-sclera visible were rejected on it.

The plan (`MV_PREPRO_MV-3.md`) is 39 scenes cut on measured line
boundaries — not an even grid — covering the full song:

- 38 singing scenes and 1 instrumental cutaway (S03, a walking shot that
  plants the wall speaker the next verse sings about).
- Settings cycle through everyday places — street corner, doorway,
  speaker wall, living room, study, bedroom doorway, a bare room with
  one lamp for the bridge — because the repeating idea is that the ball
  head turns up wherever you look.
- A pointing-at-the-viewer gesture lands on every invitation line
  ("say it with me"), five times across the song.
- The choruses escalate: chorus 1 stays close, chorus 2 leans in
  further, and the widest staging is saved for the last chorus and
  outro. The final scene uses the same corner and framing as the first
  scene, with his arms open and the smile held through the fade.
- Every chorus occurrence gets its own fresh take at its own song
  position; reusing one take to cover the repeated line somewhere else
  is banned (a rule carried over from MV-2).
- Both ratios from one cut: 16:9 master plus a 9:16 reframe using
  measured crop positions, never a blind center crop. Captions in post,
  no text in generated footage, `~ WuBu ~` corner mark on the masters.

The plan passed a written pre-flight check in the prepro (hook in the
first seconds, motif repeated at least three times, peak saved for the
last chorus, bridge contrast, last frame rhyming with the first).

## 4. How it was made

Scenes were generated as 9–10-second clips from written prompt files
(`mv3_sNN_vehicle*.txt`, one per scene per attempt), fired in volleys of
up to six under standing authorization — no per-volley approval. Eleven
volleys are QC'd in the `QC_VOLLEY*.md` files; every take, its
checksum, and its verdict is in `TAKE_HISTORY.md`. Each take was
transcribed and scored the MV-2 way: does it sing its own line, exactly
once, facing camera, text-free, with the right eyes — and how does its
sung time compare to the song's (usable band 0.80–1.25).

Assembly history:

- **v1 (delivered 2026-11-04).** 39 scenes assembled with whole-clip
  time-stretch factors per scene, captions keyed to song word times.
  **Rejected by the user the same evening (~19:23 EST).**
- **The diagnosis (2026-11-04, `MV3_TIMING_DIAGNOSTIC.md`).** A
  measurement-only pass over seven sampled takes found the actual fault:
  every take starts singing exactly on time, then drifts — the
  generator sings each line at its own tempo. Fast takes finish up to
  1.8s early; slow takes lag up to ~1.7s and lose their line endings to
  the scene cut entirely (three of seven sampled takes never show their
  last words). Shifting a take cannot fix a tempo difference. S39 was a
  different fault: its take sings the mantra once and then goes quiet
  while the song repeats it three more times.
- **Re-cut (build 3, delivered and user-accepted 2026-11-05 ~01:20
  EST).** Same scene boundaries; every singing take trimmed at its first
  word and placed so the first word lands on the song's first word;
  whole-clip stretch factors re-derived from measured take timings
  (`MV3_RECUT_MEASUREMENTS.md`); shortfalls covered by looping the
  take's own moving tail footage, never a freeze; overshoots trimmed by
  the boundary. Captions unchanged — they were already keyed to the
  song, so they matched better once the mouths did.
- **Retimed base (2026-11-06).** A further retime produced
  `mv3_i_am_your_dad_16x9_retimed.mp4`, kept untouched from then on as
  the base for corrections.
- **Corrected build (delivered 2026-11-06).** A mouth-event audit read
  the mouth state (open / parted / closed) at all 99 vocal onsets on the
  retimed master. Fixes were assembly-only, no new generation: 13
  head-trim shifts (nudging scenes earlier by 4–16 frames against their
  measured mouth lag) and one phrase-level split re-stretch (S02, split
  at the mantra attack). One build incident is recorded: the first final
  mux was killed mid-encode by a VM reboot; the verified intermediate
  survived and the mux was re-run to completion.
- **Q5 build (delivered 2026-11-12).** Two scenes were re-fired to close
  the last two disclosed faults (below), swapped into the corrected
  master; everything else frame-identical.
- **Lyrics redo (delivered 2026-11-12).** Captions rebuilt from three
  sources (see section 6) and re-encoded onto the Q5 picture.

## 5. QC and problems

- **Tempo drift in every take.** The project's central fight, detailed
  in section 4. Starts were always right; endings were not.
- **Eyes.** Several early takes came back with white showing in the
  eyes, against the prompt's "small solid black oval eyes, no white
  showing" — rejected outright (S01, S02, S11 first takes). A legible
  neon "OPEN" sign in the background killed three more first takes on
  the zero-text rule; their re-fires passed.
- **Incomplete mantra delivery.** The generator repeatedly sang fewer
  repeats than the line contains: S21 sang 2 of 3, S24 sang 2 of 7 then
  3 of 7, S25 sang 2 of 4 twice. After two denied attempts each, these
  became structural — covered in assembly rather than re-fired a third
  time. S28's first take simply dropped its second line.
- **Pacing misses.** A few verse takes were far outside the time band
  (S04 0.47, S05 0.46, S23 1.67) and were re-fired or went structural
  after a second denial (S04, S05 both carry repeat defects in their
  second takes — a repeated phrase tail — which ended their rerolls).
- **S13's frozen smile.** The one S13 take holds a near-static painted
  smile through its whole opening — no mouth opening exists to align.
  The corrected build disclosed it as the single remaining closed-mouth
  onset (of 99). Q5 re-fired the scene and closed it: the new take's
  mouth is parted at the exact onset frame and wide open a beat later.
- **S39's silent tail.** The original finale take sings once, then
  nothing. It shipped as a disclosed cover through three versions; Q5
  re-fired it too, and its replacement is open-mouthed at all four
  mantra onsets. Disclosed trade-off: the Q5 S39 take sings one phrase,
  not four repeats — the repeats are carried by the time-stretch.
- **Caption defects (found by the lyrics redo).** The original captions
  came from the abridged sheet: whole lines wrong, mantra stretches
  shown as one static block while the song repeats the phrase, and 153
  of 234 caption events too wide for the frame, with long lines cut off
  at the edges.
- **Known leftover nits, disclosed in the ledger:** a "Pharmacy"
  background sign in the Q5 S39 take; the Q5 S13 and S39 takes sing
  invented words on camera (their prompts carried no lyric quotes) while
  the captions carry the song's words at the song's times.

## 6. Versions and verdict

- **v1** (2026-11-04, md5 `4df7a121a38a064527dd8fb3bd23d715`) —
  **rejected by the user** the same evening; the ledger marks it never
  re-deliver.
- **Re-cut** (2026-11-05, md5 `300c89feaf5276763e0f8598bc2656d6`) —
  **delivered and accepted by the user** (~01:20 EST). Also marked do
  not re-deliver once superseded.
- **Retimed base** (md5 `24af63b9c2e4b64a6f038efb3bd39e3b`) — never a
  delivery itself; the protected base for corrections.
- **Corrected** (2026-11-06, md5 `5752200b68e1d816e59ca612712fc7d1`) —
  delivered; delivery flag written after the parent's own gate (mouth
  onsets improved from 62 open / 15 closed to 70 open / 8 closed, with
  the remaining mouth-scene closure being S13 alone).
- **Q5** (2026-11-12, md5 `c88da1544f6479df5b485c1b2b699518`) —
  delivered; both Q5 fixes verified on the built master, leaving zero
  closed mouth onsets in singing scenes.
- **Lyrics redo** (2026-11-12, md5 `e993e043de2081f9ef6a67342212b459`) —
  made after the user's playback verdict on the Q5 master that day:
  "lyrics on screen are wrong and no alignment to music." The redo
  rebuilt the word list from the Suno lyric video (words), per-word
  transcription anchors (times), and a separated-vocal pass for five
  dense stretches: 612 words against the old 493 — 94 changed, 123
  added, 4 dropped, 17 of 40 lines different. It also found, from the
  separated vocal track, that one whole stretch everyone had captioned
  as mantra (about 201–215s) is actually instrumental, and that the big
  transcription model on its own is unusable on a chant track like this
  — it drops real repeats and stamps the first word 2.24s late. The
  lyrics-redo master is the latest version.

All masters are 1280×720, 24fps, 8,516 frames, 354.833s, with the song
audio bit-identical across every version after the re-cut.

## 7. Where it shipped

The record shows delivery to the user in chat, with delivery flags
written for the re-cut's successors: corrected (2026-11-06), Q5 and
lyrics redo (both 2026-11-12). The folder records no public platform
posts (no TikTok, Instagram, or Threads entries or post IDs), so
platform publication is not recorded here. Standing instructions in the
ledger: the rejected v1 and the accepted-but-superseded re-cut must
never be re-delivered; the retimed base must never be overwritten. No
holds or platform exclusions are recorded against MV-3.

## 8. Key files

- `INTAKE.md` — intake record: source file, character direction, rules
  carried over from MV-2.
- `LYRIC_TIMELINE.md` + `SONG_WORDS.json` — the measured line timings
  and the 729-word transcription.
- `ASSET_BOARD.md` + `POSE_CARDS.md` — the performer lock, poses, and
  per-scene design rows (note the eye-wording conflict the ledger
  resolves).
- `MV_PREPRO_MV-3.md` — the 39-scene plan and its pre-flight check.
- `QC_VOLLEY1.md` … `QC_VOLLEY11.md` — volley-by-volley QC.
- `TAKE_HISTORY.md` — every take, checksum, transcription, verdict.
- `MV3_TIMING_DIAGNOSTIC.md` — the measurement that explained v1's
  rejection.
- `CUTLIST_RECUT.md` + `MV3_RECUT_MEASUREMENTS.md` — the re-cut's scene
  table and stretch factors.
- `MV3_CORRECTED_NOTES.md` — the corrected build's audit, changes, and
  gate results.
- `MUSIC_VIDEO_LEDGER.md` — the master list with checksums and status
  for every version, plus the Q5 and lyrics-redo records.
- `work/q5/` and `work/lyrics-redo/` — the Q5 verdicts and the caption
  redo's full record.
- `MV3_DELIVERED.flag`, `MV3_CORRECTED_DELIVERED.flag`,
  `MV3_Q5_DELIVERED.flag`, `MV3_LYRICS_DELIVERED.flag` — delivery
  markers.
