# MV-28 — "Pull Me Into Your Orbit" — how it was made

## 1. The song

"Pull Me Into Your Orbit" is a romantic pop song sung by a woman: two
people circling each other across one long night, drawn closer every
chorus — "Pull me into your orbit / Keep me right where the sparks
begin / Don't let go until the morning."

It arrived as a user upload on 2026-11-20: a Suno lyric video
(824×1464 at 10 fps) with the lyrics burned into the picture as
scrolling karaoke. The track is exactly 240.000 seconds long. There
is no Suno prompt in the record — the record doesn't say what prompt
produced the song.

The lyric sheet (40 lines, 9 sections: Verse 1, Pre-Chorus, Chorus,
Verse 2, Pre-Chorus, Chorus, Bridge, Final Chorus, Outro) was
recovered by reading the burned-in karaoke text off the video frames
and cross-checking it against speech recognition.

## 2. Intake and analysis

- Duration: 240.000 s (ffprobe). Frame target for the master:
  240 × 24 = 5,760 frames exactly.
- Tempo: measured at 141.5 BPM with the house tempo tool (spectral
  flux onset envelope + autocorrelation) — beat period 0.4240 s,
  phase 0.080 s.
- Lyric timeline: the whole track was transcribed with
  faster-whisper large-v3-turbo (no voice-activity detection), giving
  280 timed words from 29.66 s to 232.30 s. The burned-in sheet is
  the authority for the words; the transcription is the authority
  for the timing.
- The transcription fought back on the hook. Eleven lines were
  flagged uncertain at intake, including five occurrences of "Pull me
  into your orbit" that the transcription could not match at all (it
  heard things like "Hold me into your oven" and "No need to be above
  it" under the choir). In pre-production the missing spans were
  recovered from the transcription stream itself — the garbled words
  still marked where the line was sung (work/swing/gap_analysis.txt).
  Backing ad-libs ("You know the way / Show us the way") are sung in
  every chorus but are not sheet lines; they were timed and
  captioned as backing lines. Two sheet repeats that are sung as one
  drawn-out phrase had their shared time span split equally between
  the two printed lines, and that is disclosed in the plan.

## 3. The plan

One world for the whole song: the Orbit Room, a grand domed
planetarium ballroom on one long night. At its centre stands a huge
brass orrery — planets on brass arms circling a glowing amber
sun-lamp — with a slow rotating ring walkway around it and marble
tables at the edge.

Cast (written as fixed identity descriptions and expanded into every
generation prompt):

- HER — the lead singer: a grown woman in her late thirties, long
  dark wavy hair, crimson lipstick, midnight-teal velvet gown, thin
  gold pendant. The sheet is first-person hers ("My lipstick marks
  the porcelain"), so she sings every lead line.
- HIM — a grown man in his early forties, salt-and-pepper hair,
  charcoal suit, open-collar white shirt. He never sings a lead line;
  in her singing takes his mouth stays closed.
- THE KEEPER — a man in his sixties with a white beard who winds and
  tends the orrery. THE HOSTESS — a woman in her fifties who seats
  guests and carries drinks. Crowds are grown adults in evening
  dress only.

The recurring idea: every chorus, the couple's circling brings them
one ring closer — separate wide orbits in verse 1, the turning ring
carrying them in the pre-choruses, a first close pass with sparks in
chorus 1, the closest pass in chorus 2, one step back out of the
orbit in the bridge (the one reversal), a merged orbit dancing
inside the orrery's rings in the final chorus, and dawn in the
outro.

The plan (MV_PREPRO_MV-28.md) lays out 23 scenes in song order, each
with its own invented event and its own motion idea — no event or
motion repeats inside the video. Five reference stills were
generated for the project (her, him, the room, the keeper/hostess,
the room at dawn; all 2048×1152, checked by eye before use, no
legible text in any of them). Look: photoreal romantic night, 35mm
film grain, deep indigo and warm gold, crimson kept to a small
accent. No legible text anywhere was a hard rule — the phone in
frame is dark and blank.

A pilot volley came first: the hook scene (S06), one verse singing
scene (S03) and the final-chorus centre dance (S19) were generated
and checked before the rest were fired.

## 4. How it was made

Each scene was generated as 10-second video takes, conditioned on
the project's reference stills, from a written prompt file per scene
(the mv28_sNN_vehicle.txt files). Singing takes were then time-warped
at phrase level so the sung words land on the song's word timings;
gaps and wordless spans were filled with cover material from the
same scene's own takes, tracked in a claim ledger so no span of
picture is used twice.

Production ran in volleys against a budget of 40 video calls:

- 2026-11-20: pilot volley (3 calls), volley 2 (6), volley 3 (6) —
  15 takes banked, covering the song from 0 to 97 seconds plus the
  final-chorus scene.
- Volley 4 hit the generator account's 24-hour video limit — all six
  calls came back "video_daily_budget_exhausted." That is a hard
  stop under the house rules: no retries, production halted, state
  written down (GATE_LOG.md holds the full remaining-work list).
- 2026-11-21: generation reopened and a continuation coordinator
  fired the 16 owed takes in volleys 4R/5/6, plus refires (below).

Final spend: 33 of 40 video calls, plus 1 generator refusal, plus
the 5 reference images. Assembly produced 72 segments (CUTLIST.md) —
a frame-exact partition of the 5,760 frames — and the joined file
was verified at 5,760 frames and 239.998 s before the single master
encode.

## 5. QC and problems

Every take was transcribed and scored with a word-overlap check
against the lines it was supposed to sing (called G7 in the records;
1.00 = exact), and eye-checked for identity, adults only, no
on-screen text, and the other singer's mouth staying closed.

Problems found, and what happened:

- **Two prompt files paraphrased the sheet.** The S03 prompt had
  "Then you took the long way around the room" where the sheet says
  "I take the long way past your door"; the S09 prompt had "Your
  jacket on the chair where you left it" for "Your jacket's hanging
  on my chair." Both takes sang their (wrong) prompt wording exactly.
  S09 was fixed with a corrected refire that scored 1.00. For S03,
  the corrected refire was refused by the generator and was not
  re-attempted in altered form (house refusal rule) — so line L02
  ships as a wordless cover shot, with the burned-in karaoke
  captions carrying the line. Disclosed in GATE_LOG.md.
- **S17's first take sang only 4 of its line's 10 words** (the
  bridge line "No need to hurry, no need to pretend"). The refire
  was word-complete and became the primary.
- **S19's pilot take garbled the hook** ("Pull me night, come
  rushing in"). It was rerolled with slower pacing; the reroll
  anchors all four of the scene's lines, and the garbled span was
  never used under a sung line.
- **S22's take was lost in the tool handoff** — the render reported
  success on the server but no file was saved locally, and the
  failed request could not be repeated. Following the MV-27
  precedent it was not re-fired; the final "Pull me into your
  orbit" plays over a wordless dawn cover, captions carrying the
  line. Disclosed.
- **Grey-zone warps:** ten sung phrases sit outside the clean
  0.80–1.25 warp band and are listed one by one in GATE_LOG.md;
  the worst is the outro's "Until the morning" at k=0.57 (the take
  holds the phrase 3.52 s over a 2.0 s song span). Three cover
  stretches are also disclosed (up to k=1.70).
- **Small picture nits kept and disclosed:** a spark flare in
  s12_t1 that reads as part of the scene; her hair reading longer
  and curlier in the dawn takes; a neckline drift in s05_t1; his
  hair reading darker in s07_t1; the orrery's scale varying between
  takes (tabletop instrument in some, room-scale machine in
  others).
- **Process incidents:** the first segment build was killed by the
  runtime at segment 45 of 72 and resumed cleanly from
  checksum-verified segments; the first master encode was killed by
  a VM reboot at about 37 MB and was re-encoded in full. No picture
  was lost either time.

Master checks all passed: freezedetect found zero freezes; the
"~ WuBu ~" gold wordmark was eye-verified at six points through the
master; karaoke subtitles (46 lines, 278 word events) are burned in
with a mov_text track alongside; 38 of the 40 sheet lines carry a
matched singing take (the two exceptions are the disclosed covers
above; L24/L36 are doubled vocals sharing another line's span, so
no separate picture exists in the song for them).

## 6. Versions and verdict

- House master: masters/mv28_pull-me-into-your-orbit_16x9.mp4 —
  1280×720, 24 fps, 5,760 frames, 240.000 s, 124,317,595 bytes,
  CRF 18 (proved by size: 1.94× its CRF-23 twin), audio re-encoded
  from the track, faststart.
- Chat/release copy: masters/mv28_pull-me-into-your-orbit_16x9_50mb.mp4
  — 46,073,919 bytes.
- Delivered 2026-11-21 (COMPLETION.json, MV28_DELIVERED.flag).

The user's verdict on the finished video is not recorded in this
folder — the record doesn't say.

## 7. Where it shipped

The project record doesn't say which platforms it was posted to.
COMPLETION.json records delivery of the master and the 50 MB copy
on 2026-11-21, and nothing in the folder names a platform, a post,
or a hold.

## 8. Key files

- INTAKE.md — receipt of the track, lyric recovery, uncertain lines.
- AUDIO_ANALYSIS.md — measured tempo (141.5 BPM) and energy.
- LYRIC_TIMELINE.md — all 40 lines with measured start/end times.
- lyrics.txt — the lyric sheet (text authority).
- SONG_WORDS.json — the 280 timed transcription words (timing
  authority).
- MV_PREPRO_MV-28.md — the full plan: cast, world, 23-scene table,
  warp and assembly method.
- REFERENCE_STACK.md — the five generated reference stills and the
  identity descriptions.
- mv28_sNN_vehicle.txt — the generation prompt for each scene.
- VOLLEY_PROGRESS.md — volley-by-volley spend and outcomes,
  including the 429 halt and the resume.
- TAKE_HISTORY.md — every take: checksum, score, eye verdict, keep
  or cover-pool.
- CUTLIST.md — the 72 segments of the finished cut.
- GATE_LOG.md — delivery gates and every disclosure.
- COMPLETION.json — master checksums, sizes, gates, spend.
- work/swing/gap_analysis.txt — how the five unheard hook lines got
  their time spans.
