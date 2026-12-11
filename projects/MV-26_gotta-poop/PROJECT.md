# MV-26 — "Gotta Poop" — How It Was Made

## 1. The song

"Gotta Poop" is a comedy chant about a man who urgently needs a bathroom.
The lyric sheet is a repeating loop — "Gotta poop", "Need to go right
now", "Can't hold it", "Poop poop" — with brass stabs and string hits
written into the sheet as performance cues. It is crude by design; the
intake notes that plainly, and the production rule was that the pictures
stay non-graphic.

The track arrived as a user upload on 2026-11-20: a Suno lyric video
(824x1464, vertical, 10fps) with the lyrics burned in as scrolling
karaoke. The audio was extracted as track.mp3 and used as the only
soundtrack and the only timing source. Length: 119.616 seconds.

The Suno prompt used to create the song is not in the record — the record
doesn't say what it was.

## 2. Intake and analysis

- Duration: 119.616s by ffprobe. The finished master was targeted at
  exactly 2,871 frames at 24fps.
- Tempo: measured at 127 BPM with the house tempo tool (spectral-flux
  onset envelope plus autocorrelation, on a 16k mono copy). Beat period
  0.4724s, beat phase 0.290s.
- Lyric text came from OCR of the burned-in sheet: 41 lines and no
  section tags — the sheet has none. The bracketed items in lyrics.txt
  ([Brass Stab], [Short String Hit], [Light Rimshot], [Brass Accent])
  are per-line performance cues, kept inline.
- Lyric timing came from a full-clip speech-recognition pass (Whisper
  large-v3-turbo, no voice-activity filter): 174 words, first word at
  6.14s, last word ending at 118.58s.
- This was the hardest of the three intakes to time. 21 lines are logged
  as uncertain. The performance is a near-continuous "gotta" chant — the
  recognizer counted about 100 "gotta"s in one 30-second segment — so
  many sheet lines could only be matched as inferred, and the fragment
  lines ("op", "OP!", "...", "!") are unmatched. The recognizer also
  heard two things the sheet doesn't show: "Stomach hurts" at about
  28.6s and a final "Poop!" at about 117.8s. Both were frame-checked,
  treated as performed ad-libs, and both were used in the plan.
- Song shape, as measured: 6.1s instrumental intro, distinct sung blocks
  up to 40.48s, then a 42-second near-continuous chant (40.48–82.40s),
  two "Need to go right now" pleas (85.98s and 93.66s), a 21.6s
  instrumental build, and the final shouted "Poop!" at 117.82s.

## 3. The plan

One character and one escalating journey: Danny, a grown man in his
early thirties — short messy brown hair, light stubble, rumpled untucked
pale-blue office shirt, loosened navy striped tie, khaki trousers — is
desperate, and every scene is another leg of his dash to a bathroom,
each leg with a different kind of motion:

- S01 office corridor — sprint; he skids to a stop and sings the first
  block while jogging in place.
- S02 the office restroom door — locked; he bounces in place doing the
  knees-together urgent dance and sings at the door.
- S03 stairwell — folds over clutching his stomach on "Stomach hurts".
- S04 elevator lobby — mashes the call button; the car that opens is
  packed and going the wrong way.
- S05–S08 the chant span, as montage: weaving through a mall, vaulting a
  bench on the street, squeezing sideways through a wedding reception,
  then charging across a park lawn toward a lone porta-potty.
- S09 the porta-potty is occupied — he knocks, drops to his knees and
  sings both "Need to go right now" pleas at the door.
- S10 instrumental build — across a plaza he spots a second door and
  strides toward it.
- S11 the payoff — he bursts through the door, slams it, and slides down
  inside a clean tiled restroom in relief, shouting the final "Poop!".
- S13 and S14 are extra chant scenes (subway platform dodge, airport
  moving-walkway ride) fired as donors to cut into the chant span.

13 slots in all (MV_PREPRO_MV-26.md). Look: bright photoreal daylight
comedy, shot-on-35mm feel. Hard rules written into the plan: grown
adults only (30s–60s, each named as an adult in its prompt), no bathroom
fixture in use, nothing graphic, no legible text or signs in any clip,
no frozen stills, no slow openings. The 42-second chant was planned from
the start as a montage of natural-speed sub-cuts on the chant beats —
not as per-line lip sync, because the chant cannot be matched word by
word.

Two reference stills were generated first and checked by eye: Danny
(the continuity anchor in every take) and the park with the porta-potty.

## 4. How it was made

Each scene was generated as a separate AI video clip from a written
prompt file (the mv26_sNN_vehicle.txt files, with _v2/_v3 files where a
scene was re-fired with a rewritten prompt).

Firing order (VOLLEY_PROGRESS.md, TAKE_HISTORY.md):

- Pilot volley (3 fired): S01, S05, S09 — one ignition scene, one chant
  scene, one plea scene, fired first to prove the look before spending
  on the rest. S01 kept. S05 and S09 rejected (section 5).
- Volley 2 (6 fired): S03, S04, S06, S07, S08 kept; S02 rejected.
- Volley 3 (6 fired): S05's replacement, S10, S11, S13, S14 kept; S09's
  second attempt rejected again.
- Top-ups (2 fired): S09's third attempt and S02's replacement, both
  kept.

Final spend: 17 generations out of a budget of 40. Zero generator
refusals, zero rate-limit errors — the cheapest of the three builds in
this set.

Assembly: 38 segments (work/assembly_notes.md, CUTLIST.md). Sung spans
were given a phrase-level speed change (the speed change applied first,
then resampled to 24fps) so the take's words land on the song's words.
The chant span was assembled from natural-speed sub-cuts across the six
chant takes, cut on chant onsets. Every segment was checked for both
frame count and duration; the joined file was probed at exactly 2,871
frames before the master encode.

Master: 1280x720, 24fps, CRF 18, song re-encoded as AAC 48kHz. Unlike
MV-25, the word-timed karaoke subtitles were burned into the picture as
part of the main build (174 word events, built from the recognition
timings, in the house style — bold white on a semi-transparent black bar,
the word being sung in yellow), with a soft subtitle track (33 cues)
carried as well. The "~ WuBu ~" mark sits in gold in the bottom-right
corner.

## 5. QC and problems

Four takes were rejected, each for a stated reason, and every rejection
was fixed by re-firing on the axis that failed:

- **S05 first take — cast.** A stroller with an apparent infant appears
  at about 5–7s. The rule is adults only. Re-fired with the crowd
  specified as senior shoppers; the replacement take is the one in the
  master.
- **S09 first and second takes — performance.** The song needs "Need to
  go right now" sung twice in this window. Both takes sang it once and
  left the second performance silent. The first take also had a legible
  "OCCUPIED" sign on the porta-potty door, which breaks the no-text
  rule. The third attempt rewrote the staging: sing once at the door,
  spin to camera, sing it again in close-up, then drop to his knees. Both
  performances were confirmed in the take's own audio, and the shipped
  door is blank with only a small red indicator dot.
- **S02 first take — partial lyric.** The singing started late and two
  lines were missing; the lyric check scored 0.400. The replacement take
  front-loads the singing and scored 1.000.

Timing fights that were solved in the edit, and disclosed in
GATE_LOG.md:

- S04's held "poop" (34.58–38.46s): the song holds the word about 3.3
  seconds; the take sings it in 0.46s — too far apart for any allowed
  speed change. The span ships as a short montage instead: the sung
  "gotta poop" slowed 1.79x, a button-mash insert, a slump insert, and
  the elevator-arrival tail. The held note is not lip-matched for its
  full length.
- S01's own ending was a static held pose, which breaks the motion
  rule. It was replaced in assembly with a 1.9x slow-motion sprint plus
  a close-up insert borrowed from S13's unused tail.
- S09's finished scene intercuts the third take (both sung performances)
  with the rejected-for-performance second take, used only for its
  arrival head (slowed 1.51x) and a closed-mouth gap cover. Same set and
  wardrobe; the joins are visible cuts, not hidden.
- S11's pre-shout build is slowed 1.63x across the instrumental build,
  and the final shout is sped up 0.54x to fit the song's 0.76-second
  shout. S10's cutaway is slowed 1.18x to fill its window.
- S02's ending is a near-match: the take sings the closing "gotta poop"
  once clearly amid extra "poop"s, where the song doubles it.

Checks that passed clean: every keeper take scored 1.000 on the lyric
check except the chant donors (0.800–1.000, expected — the chant scenes
are sub-cut by design); no take has a frozen span (maximum near-identical
run 0.0s everywhere); the master freeze scan found zero events; adults
verified by eye in every crowd; the corner mark verified exact on four
sampled frames. Small disclosed nits: blurry unreadable office posters
and glass etching in S01, a small red elevator floor numeral in S04,
small blurry transit signage in S13 — no legible words anywhere in the
master. The master container runs 119.625s against the track's 119.616s
(a 9ms padding difference); the frame count is exact.

## 6. Versions and verdict

Delivered 2026-11-20 (MV26_DELIVERED.flag, COMPLETION.json):

- House master: masters/mv26_gotta_poop_16x9.mp4 — 64,201,757 bytes,
  2,871 frames, md5 7e1afe037d9598088c0500c0f1f20640.
- Chat copy: masters/mv26_gotta_poop_chat.mp4 — 46,218,294 bytes,
  md5 fb9700934f84f2c7822ba582ec35f392.

No later fix version is recorded for this project (unlike MV-25, the
karaoke subtitles were burned in during the main build, so no separate
subtitle pass was needed).

The user's verdict on the finished video is not written anywhere in the
folder — the record doesn't say.

## 7. Where it shipped

The folder records delivery of the master and chat copy on 2026-11-20.
It does not record which platforms the video was posted to — the record
doesn't say. No hold, ban or platform exclusion for this project is
recorded in the folder.

## 8. Key files

- INTAKE.md — what arrived, track hashes, the 21 uncertain lines and why.
- AUDIO_ANALYSIS.md — measured tempo, energy curve, song shape.
- LYRIC_TIMELINE.md — the line-by-line timing table, including the
  unmatched fragment lines.
- SONG_WORDS.json / asr_words.json — word-level timing data.
- MV_PREPRO_MV-26.md — the full plan: Danny's identity description, the
  dash scene by scene, the chant-montage decision, the content rules.
- REFERENCE_STACK.md — the two reference stills and how continuity was
  carried.
- mv26_sNN_vehicle.txt — the generation prompt per scene; the _v2/_v3
  files are the rewritten prompts for re-fired scenes (mv26_s09_vehicle_v3.txt
  is the two-performance staging that fixed S09).
- VOLLEY_PROGRESS.md — the firing order and the spend (17/40).
- TAKE_HISTORY.md — every take with its lyric-check score, speed ratio,
  motion numbers, eye-check note and keep/reject verdict.
- GATE_LOG.md — the master checks and the nine plainly disclosed flaws.
- CUTLIST.md — all 38 segments: source take, offset, speed change,
  output window, frame count.
- work/assembly_notes.md — the segment build log.
- COMPLETION.json — delivery record: specs, gates, rejected takes,
  disclosures.
- MV26_DELIVERED.flag — delivery marker with hashes.
