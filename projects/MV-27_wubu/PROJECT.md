# MV-27 — "WuBu" — How It Was Made

## 1. The song

"WuBu" is the network's anthem — a song about the host and the station
itself. The choruses are name chants: "WuBu WuBu, say the name", "WuBu
WuBu, in the game", "WaefreBeorn, say it proud", "Clip it up, clip it
up", "keep it going / keep it growing". The verses are about the work
behind the station: long nights on the line, paying the rent and keeping
the lights on, two days off spent going live, old tapes in a box, a rare
but real audience.

The track arrived as a user upload on 2026-11-20: a Suno lyric video
(824x1464, vertical, 10fps) with the lyrics burned in as scrolling
karaoke. The audio was extracted as track.mp3 and used as the only
soundtrack and the only timing source. Length: 252.010 seconds — at
just over four minutes, the longest of this set of builds. The sheet has
73 lyric lines and 11 section tags: Intro, Chorus, Verse 1, Pre-Chorus,
Chorus, Verse 2, Pre-Chorus, Chorus, Breakdown, Final Chorus, Outro.

The Suno prompt used to create the song is not in the record — the record
doesn't say what it was.

## 2. Intake and analysis

- Duration: 252.011s by ffprobe. The frame target for the master was set
  from this in advance: exactly 6,048 frames at 24fps.
- Tempo: measured at 127 BPM with the house tempo tool (spectral-flux
  onset envelope plus autocorrelation, on a 16k mono copy). Beat period
  0.4724s, beat phase 0.190s.
- Lyric text came from OCR of the burned-in sheet; lyric timing came
  from a full-clip speech-recognition pass (Whisper large-v3-turbo, no
  voice-activity filter): 362 words, first word at 6.34s, last word
  ending at 248.36s.
- The central intake problem: the recognizer cannot hear the names at
  all. "WuBu" comes back as woo/woo-woo/oh-oh chant sounds and
  "WaefreBeorn" not at all, so every name-bearing line is unmatched in
  the timing pass. 41 lines are logged as uncertain. Name lines were
  timed by their position in the sequence where possible; the sheet text
  itself was verified against the video frames. Several verse
  mishearings were corrected from the sheet ("Long nights", not "Long
  days"; "Bills on the desk", not "Feels"; "Backroom glow", not "blow";
  "Audience rare", not "real").
- The chant regions (intro chants about 27–48s, the breakdown about
  148–188s, the outro after about 215s) hold single sheet lines on
  screen for long stretches while the recognizer hears extra count-ins
  and ad-libs ("Seven, eight" at about 158s, "Oh, my God" at about
  214s) that are not sheet lines. The final chorus (215.02–246.16s) is a
  dense choir chant the recognizer cannot separate at all; it is also
  the loudest part of the song (peak window at 225s, loudest 2 seconds
  at 232s). Its caption timings were placed by sequence on the beat
  grid, and that is disclosed in the logs.

## 3. The plan

One world: the network's own broadcast city at night — a rooftop antenna
tower over neon streets, a control room, a warehouse studio, a backlot.
Photoreal night-city look, shot-on-35mm feel, deep teal and broadcast
gold. The host works the night shift at the tower; the verses are the
grind, the choruses are the city chanting his name back, and each chorus
the answering crowd is bigger: street crowd, then crane and rooftops,
then a balcony-to-balcony relay, then the breakdown circle, then the
whole skyline, then a dawn wave-back at the end.

Cast (all original, all grown adults, identity descriptions repeated in
every prompt):

- THE HOST: mid-thirties, short dark hair, trimmed beard, navy broadcast
  jacket with gold trim over a black t-shirt, and a chunky gold
  broadcast microphone he carries throughout.
- MARA, the producer: forties, dark bob, red blazer, headset.
- DEX, the engineer: fifties, grey flat cap, denim work shirt.
- SOL, the camera operator: thirties, orange beanie, black utility vest.
- Crowds: adults in their thirties to sixties only, stated in every
  crowd prompt.

23 scenes, S01–S23 (MV_PREPRO_MV-27.md), each with its own event and
motion: the host slamming the tower's master switch as the skyline
lights cascade on; a ripple wave of raised hands through the street
crowd; blank billboards blooming with light one after another; camera
drones passing a glowing baton over the rooftops; the host singing at
the control-room desk; a drawer that opens on a tiny glowing stage; a
vintage switchboard answering faster and faster; a chant from a rising
camera crane; festoon lights strung hand to hand across the roof; a box
of old tapes threaded onto a reel-to-reel; the chant relayed balcony to
balcony; a crew stomping a count-in down a stairwell; a street that
freezes mid-motion and then bursts back to life; a leap onto the rooftop
stage for "One more time"; the whole skyline erupting with light wands
on the song's loudest window; and a dawn salute from the same rooftop
the video opened on, lights switching off as the sun rises.

Rules written into the plan: no legible text anywhere (billboards,
screens and signs blank or pure light), no logos, adults only, every
take already moving at frame 0, no slow openings.

Five reference stills were generated first and checked by eye: the host,
the city street, the control room desk, the three-person crew, and the
rooftop tower (REFERENCE_STACK.md).

## 4. How it was made

Each scene was generated as a separate AI video clip from a written
prompt file (the mv27_sNN_vehicle.txt files); some scenes were fired as
pairs of takes (a/b) to cover their lines. The build was run by a
production coordinator and handed to the parent for verification
(COMPLETION.json).

- Pilot volley (3 fired): S01 (ignition), S05 (verse singing), S09
  (chorus chant) — all passed their checks, so the look, the singing and
  the chant were proven before the rest was fired.
- Volley 2 (6 fired): hit a tool-handoff failure — see section 5. Four
  takes were recovered, one landed normally, one was lost.
- Volleys 3–6 (24 fired): S07, S08, S10, S11, S12 and a wordless cover
  for S06; then S13a/b, S14, S15a/b, S16a; then S16b, S17, S18a/b, S19,
  S20; then S21a/b, S22a/b, S23, and the S15c fix take.

Final spend: 33 video calls out of a budget of 40 (32 landed, 1 lost),
plus 5 image calls for the reference stills. No rate-limit errors. Every
landed take was kept — the two partial-coverage keeps (S15b, S16b) were
closed by the S15c take and by a two-take sub-cut plan for S16.

Assembly was the largest of the three builds: 149 segments
(CUTLIST.md), each one checked for frame count and duration as it was
built. Singing scenes were speed-changed phrase by phrase so the take's
words land on the song's words; chant spans were assembled from
natural-speed sub-cuts on the chant onsets across the donor stagings,
the same method as MV-26's chant. The joined file was probed at exactly
6,048 frames before the master encode. A claim ledger was kept for every
picture span used, and audited at the end: no span of picture is used
twice anywhere in the master.

Master: 1280x720, 24fps, CRF 18, song re-encoded as AAC 48kHz, word-timed
karaoke subtitles burned into the picture (358 word events; display text
is the sheet's words laid onto the recognition timing slots — for the
name lines, onto their chant spans or sequence positions, since the
recognizer can't hear the names), plus a soft subtitle track. The
"~ WuBu ~" mark sits in gold in the bottom-right corner. The master is
156.7 MB — the dense grain, crowds and confetti hold a lot of detail at
CRF 18 — so a chat copy and a 50 MB sibling were made from it.

## 5. QC and problems

**The lost take (S06).** In volley 2, five of six calls came back as
tool-level failures even though the generation service reported success.
Four of the five videos (S02b, S03, S04a, S04b) were recovered intact
from the delivery links inside the results and check out as valid
10-second takes. The fifth, S06's singing take (The Two-Days Chair
Glide), could not be recovered — its signed delivery link failed its
signature check. Under the rule that a failed media request is not
re-fired, it was not re-fired. Its window (59.52–68.54s, three verse
lines) ships as a wordless event cover, The Corridor Dash: the host
hurries down a studio corridor carrying a stack of tape boxes, mouth
closed throughout — verified on a dense strip of mouth frames, closed or
neutral in all 20. The three lines are carried by the burned karaoke
subtitles. (The cover take's own audio made the recognizer hallucinate a
looped phrase over the music bed; take audio is never used in the
master, and the picture is wordless.)

**Lines the takes didn't deliver.**
- S15b never chanted "keep it growing" — its audio ends at 7.4s. A
  dedicated fix take, S15c, was fired from the budget headroom; it
  chants the line twice and the line lands at 150.98–153.04s.
- S16b chanted exactly the two "keep it growing" calls the scene needs
  and then went chant-free; its stomping tail is used as cover inside
  S16.
- S19's take cut the breakdown's second triplet short and sang "growing"
  where the song's line is "going". A wrong word is never stretched into
  place, so those lines (L56–L59) are covered by the take's own crowd
  tail plus short crowd spans borrowed from S02/S03 on the beat, with
  the captions carrying the words.
- Chorus 1's "Clip it up, clip it up" has no distinct phrase in the
  song's performance and no S02 take chanted it; the slot is covered by
  name-chant crowd spans and its caption timing is sequence-inferred.

**Timing fights.** The name lines and the whole final chorus could not
be timed from the song's audio (section 2), so picture placement there
rests on the takes' own audio, which was checked per take. Several speed
changes fell outside the normal 0.80–1.25 band and are listed one by one
in GATE_LOG.md — the worst are one chunk of S13 slowed to 0.57 and one
line of S08 stretched to 1.49. Some windows are longer than the 10-second
takes, so covers were stretched evenly (S03 x1.22, S10 x1.36, S11 x1.17,
S19 x1.07). Two verse lines (L36/L38) had their spans re-measured after
the intake spans were found to clip the final word; the recognizer hears
"rolls" where the sheet prints "grows" — the sheet is the display
authority, and the speed changes used the measured word spans.

**Assembly incident.** The first segment build was killed by the
machine's process reaper at segment 90 of 149, with no fault in the
segments themselves. The resumed run reused the 90 finished segments
only after re-verifying each one's hash and frame count, then built the
remaining 59. The joined file was written exactly once, and the master
encode ran as a single writer.

**Checks that passed.** Frame count exact at every stage (6,048).
Freeze scan of the full master: zero freeze events. Every take checked
at frame 0 already moving; no near-identical runs. Adults-only verified
by eye on every take. No legible text: signage and screens are blank or
abstract in every kept take. The corner mark verified exact on head,
middle and tail frames.

Disclosed texture nits: neon pseudo-glyph shapes (no legible words) in
the street backgrounds of S02/S03/S09/S18 — after the pilot, street
prompts gained a "signs are smooth light bars, no letter shapes" clause;
the host's jacket reads a brighter royal blue in S03; a small illegible
crest texture appears on the jacket in some S20 frames; S13b's first
word ("Backroom") fell below the recognizer's screen at the head of its
span, though the mouth is visibly mid-phrase.

## 6. Versions and verdict

Built 2026-11-20 (MV27_DELIVERED.flag, COMPLETION.json):

- House master: masters/mv27_wubu_16x9.mp4 — 156,710,487 bytes, 6,048
  frames, 252.010s, md5 4933d459bf24b06a8dc8a3efbd3b70e8.
- Chat copy: masters/mv27_wubu_chat.mp4 — 47,745,725 bytes,
  md5 8e1a4f8feaf56b806252a9ec5d81f031.
- Release-lane sibling: masters/mv27_wubu_16x9_50mb.mp4 — the same
  encode as the chat copy, supplied because the house master is over
  100 MB.

COMPLETION.json records the status as "DELIVERED (to parent for
verification)": the coordinator finished the build and handed it over;
the parent verifies and delivers. The build's own gate log closes by
saying every check passed, every flaw is disclosed above, and the
remaining judgements are matters of taste for the parent's playback
pass. The user's verdict on the finished video is not written anywhere
in the folder — the record doesn't say.

## 7. Where it shipped

The folder records the build's delivery to the parent coordinator on
2026-11-20. It does not record which platforms the video was posted to —
the record doesn't say. No hold, ban or platform exclusion for this
project is recorded in the folder.

## 8. Key files

- INTAKE.md — what arrived, track hashes, and the 41 uncertain lines,
  including why the names can't be timed from the audio.
- AUDIO_ANALYSIS.md — measured tempo, energy curve, structure.
- LYRIC_TIMELINE.md — the line-by-line timing table, with the unmatched
  name lines shown as unmatched.
- SONG_WORDS.json / asr_words.json — word-level timing data.
- MV_PREPRO_MV-27.md — the full plan: cast, the broadcast-city world,
  the answering-city build across the choruses, all 23 scenes.
- REFERENCE_STACK.md — the five reference stills and the identity
  descriptions carried into every prompt.
- mv27_sNN_vehicle.txt — the generation prompt per scene
  (mv27_s06cover_vehicle.txt is the wordless cover written for the lost
  S06 take, and explains the loss in its own header).
- VOLLEY_PROGRESS.md — firing order, the volley-2 incident, final spend
  (33/40).
- TAKE_HISTORY.md — every take: status, hash, lyric-check score, motion
  numbers, eye-check notes, and the lost-artifact entry for S06.
- GATE_LOG.md — all master checks and the 13 numbered disclosed flaws.
- CUTLIST.md — all 149 segments: source take, offset, speed change,
  output window, frame range.
- work/swing/plan.json — the machine-readable assembly plan.
- COMPLETION.json — delivery record: the three deliverables with hashes,
  spend, gates summary, disclosed flaws.
- MV27_DELIVERED.flag — delivery marker.
