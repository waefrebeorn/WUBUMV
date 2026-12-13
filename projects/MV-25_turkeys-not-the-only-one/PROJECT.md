# MV-25 — "Turkey's Not the Only One" — How It Was Made

## 1. The song

"Turkey's Not the Only One" is a Thanksgiving song sung by a husband who is
proud of the dinner his wife cooked. The verses list the food (turkey,
stuffing, mashed potatoes and gravy, cranberry sauce, pie); the choruses
repeat "So proud of my wife / For this Thanksgiving feast"; the hook line is
"The turkey is not the only thing being stuffed tonight."

The track arrived as a user upload on 2026-11-20: a Suno lyric video
(824x1464, vertical, 10fps) with the lyrics burned into the picture as
scrolling karaoke. The audio was extracted as track.mp3 and used as the
only soundtrack and the only timing source. Length: 196.0 seconds.

The Suno prompt used to create the song is not in the record — the record
doesn't say what it was.

## 2. Intake and analysis

- Duration: 196.000s by ffprobe.
- Tempo: measured at 122.5 BPM with the house tempo tool (spectral-flux
  onset envelope plus autocorrelation, run on a 16k mono copy). Beat period
  0.4898s, beat phase 0.080s.
- Lyric text came from OCR of the burned-in lyric sheet in the uploaded
  video: 60 lyric lines plus 10 section tags (Intro, Verse 1, Pre-Chorus,
  Chorus, Verse 2, Pre-Chorus, Chorus, Breakdown, Final Chorus, Outro).
- Lyric timing came from a full-clip speech-recognition pass (Whisper
  large-v3-turbo, no voice-activity filter): 279 words, first word at
  2.78s, last word ending at 190.56s. The sheet is the authority for the
  words; the recognition pass is the authority for the times. Both are
  combined in LYRIC_TIMELINE.md and SONG_WORDS.json.
- Two uncertainties were logged at intake: the singer performs ad-libs the
  sheet doesn't show (an "of my wife" echo after some "So proud of my
  wife" lines, a "thanksgiving feast" echo in the second chorus — both
  verified against the video frames and left out of lyrics.txt), and one
  sheet repeat is sung as a single phrase sharing the previous line's time
  span.
- Energy: the track builds steadily; the loudest window is at about 175s,
  in the final chorus. The plan put the visual peak there.

## 3. The plan

One world for the whole video: a cozy American house — open kitchen and
dining room, warm golden late-afternoon light, autumn garlands, no text
anywhere. Warm photoreal live-action, 16:9.

Cast (all original, all adults, identity descriptions repeated in every
scene prompt):

- THE HUSBAND, the singer: early forties, short dark hair greying at the
  temples, round friendly face, rust-red crewneck sweater.
- THE WIFE, the cook: late thirties, long dark wavy hair in a low
  ponytail, cream apron over a deep-green blouse.
- GUESTS: an elderly couple, a tall brother in a plaid shirt, a young
  woman in a mustard cardigan.

25 scenes were planned in song order (MV_PREPRO_MV-25.md), each with its
own event and its own kind of motion — the table setting itself, the
turkey carried in and landing on its lyric, the family freezing while the
husband weaves between them singing, dishes passing hand to hand down the
table, the wife hoisting the turkey overhead like a trophy, napkins
tossed into the air, and a candlelit wind-down at the same table the
video opened on. One action returns three times, staged differently each
time: the husband's open-arm presenting gesture toward the wife. The hook
line was planned to play as a cheeky grin and a full-belly pat — the
content stays suggestive at most, never graphic.

Cut density was planned per section: held single scenes for the
pre-choruses, the densest cutting in the breakdown and final chorus.

## 4. How it was made

Each scene was generated as a separate AI video clip from a written
prompt file (the mv25_sNN_vehicle.txt files). Four reference stills were
generated first — the husband, the wife, the dining room, the kitchen —
read back and checked by eye, then attached to the scene prompts to hold
the characters and rooms steady. Within a section, a scene could also be
conditioned on the previous take's last frame.

Firing went in volleys:

- Volley 1 (6 fired, 5 landed): S01, S02, S03, S06, S07 landed; S08 was
  refused by the generator.
- Volley 2 (6 fired, 4 landed): S04, S05, S09, S11 landed; S08 re-fired
  with a completely different staging and refused again; S10 refused.
- Volley 3 (6 landed): S12, S13, S14, S16, S19 singing, plus a wordless
  cover for S08.
- Volley 4 (6 landed): S18, S20, S22, S24, S25, plus a wordless cover
  for S10.
- Volley 5 (4 landed): wordless covers for S15, S17, S21, S23.
- Volley 6 (re-fires, see section 5): five scenes re-fired for cast
  reasons, plus S18 re-fired separately.

Final spend: 31 landed generations and 3 refusals out of a budget of 40,
plus the 4 reference images. No rate-limit errors.

Assembly: each scene was trimmed to the span where it is already moving.
For singing scenes, the take was given one smooth speed change (slight
slow-down or speed-up) so its sung words land on the song's words, with
the first word anchored to the song's first word; wordless scenes play at
natural speed. Segments were rendered frame-exact and joined; the joined
file was verified at 4,704 frames / 196.000s before the master encode.
The master is 1280x720, 24fps, CRF 18, with the song re-encoded as AAC
48kHz, a soft lyric subtitle track, and the "~ WuBu ~" mark in gold in
the bottom-right corner, burned in during post.

## 5. QC and problems

Three problems ran this build.

**The generator refused the hook line.** S08 was refused twice under two
different stagings (the belly-pat, then literally stuffing the bird), and
S10 was refused once. The common element was the sung line itself — "The
turkey is not the only thing being stuffed tonight" — not the staging.
Ruling, following the MV-18 precedent: no more singing prompts quoting
that line; all six windows that carry it (S08, S10, S15, S17, S21, S23)
ship as wordless event covers — the events happen on screen (applause as
the stuffing lands, the dish cascade, the slumped full table, kitchen
chaos behind the calm singer, the trophy lift, the feast erupting) but
nobody mouths the line. This is flagged in GATE_LOG.md and CUTLIST.md
and disclosed in COMPLETION.json.

**Children appeared in the background of six takes.** The eye check of
all 25 first-take contact sheets found apparent minors in S10, S16, S20,
S21 and S22, and in the family-eating spans of S18. The build rule is
adults only, so all six scenes were re-fired with every guest explicitly
described as a grown adult, named one by one. All replacement takes were
verified adults-only by eye. The rejected first takes are not used
anywhere. S18's replacement was also cut so only food and hands spans
are used.

**Timing fights.** Every shipped singing take was checked by running
speech recognition over the take and comparing its words to the planned
lines: all scored 1.00 except S16's replacement take at 0.889 (it drops
one small word, "for", in the tail phrase — passed and disclosed). Three
takes needed speed changes outside the normal band to fit their words to
the song (S03 at 0.794, S04 at 0.767, S22's replacement at 1.286); they
ship because the words are exact and the motion is strong, and each is
disclosed in the gate log. A planning error split song line L60 across
the S24/S25 boundary, which corrupted both scenes' measurements; the
windows were corrected to S24 = 179.00–187.68s and S25 = 187.68–196.00s.
Even so, S25's final line ends about 1.1 seconds after the song's line
ends, resolving into the wordless outro tail — disclosed. S19's take
chants "So proud" three times across the song's two chant lines; the
extra chant reads as mouth motion on the held second line. On the two
wordless covers S17 and S23, the recognizer hallucinated one stretched
"word" out of crowd noise; both were hand-checked and passed as
wordless. A freeze scan of the finished master found zero frozen spans,
and 22 frames sampled at line onsets were read by eye from the master:
right scene every time, mouths moving at the singing onsets, the corner
mark reading exactly "~ WuBu ~".

Small disclosed nits: the husband's sweater reads a darker burgundy than
the reference still in S01; S11 has one faint, illegible, blurred sign in
the background; S07's freeze event reads more like a posed family than a
hard freeze; S06's appliance choreography reads mostly through the
wife's cooking.

## 6. Versions and verdict

Delivered 2026-11-20 (MV25_DELIVERED.flag, COMPLETION.json):

- House master: masters/mv25_turkeys_not_the_only_one_16x9.mp4 —
  105,921,643 bytes, 4,704 frames, 196.0s, md5 a74c3f279e4d2c30fb198bd334d57aa2.
- Chat copy: masters/mv25_turkeys_not_the_only_one_chat.mp4 — a
  bitrate-capped encode at 45,355,156 bytes, because the house master is
  over the 50 MB chat limit. A same-size _16x9_50mb.mp4 sibling is also
  on disk.
- Subtitle fix, same day (SUBS_FIX.json): the delivered master carried
  only a soft subtitle track, which chat, Telegram and social players do
  not display. A second master was made with word-timed karaoke subtitles
  burned into the picture (all 60 lines covered, the sung word turning
  yellow as it is sung): masters/mv25_turkeys_not_the_only_one_16x9_subs.mp4,
  plus its own chat copy (…_chat_subs.mp4) and a 50 MB version
  (…_16x9_subs_50mb.mp4). The fix record cites the user's messages
  793/794 as the reason.

The user's verdict on the finished video itself is not written anywhere
in the folder — the record doesn't say. The only user feedback recorded
is the subtitle complaint that produced the fix above.

## 7. Where it shipped

The folder records delivery of the masters and chat copies on
2026-11-20. It does not record which platforms the video was posted to —
the record doesn't say. No hold, ban or platform exclusion for this
project is recorded in the folder.

## 8. Key files

- INTAKE.md — what arrived, track hashes, lyric-sheet notes, the two
  uncertain lines.
- AUDIO_ANALYSIS.md — measured tempo, energy curve, structure.
- LYRIC_TIMELINE.md — every line with measured start/end times.
- SONG_WORDS.json / asr_words.json — the word-level timing data the
  timeline and subtitles were built from.
- MV_PREPRO_MV-25.md — the full plan: cast, world, scene table, energy
  arc.
- REFERENCE_STACK.md — the four reference stills and how they were used.
- mv25_sNN_vehicle.txt — the generation prompt for each scene
  (mv25_s08_vehicle_v2.txt is the re-staged hook scene that was refused
  again).
- VOLLEY_PROGRESS.md / TAKE_HISTORY.md — what was fired, what landed,
  what was rejected and why, including the refusal ruling and the
  adults-only re-fires.
- GATE_LOG.md — per-scene check results, the window fix, the grey-zone
  speed changes, and the master check.
- CUTLIST.md — the final assembly: which take, which span, which speed
  change, per scene.
- COMPLETION.json — delivery record: master specs, spend, check summary,
  and the plain list of disclosed flaws.
- SUBS_FIX.json — the burned-in karaoke subtitle fix: method and
  verification.
- MUSIC_VIDEO_LEDGER.md — master/provenance table.
- MV25_DELIVERED.flag — delivery marker with master and chat-copy hashes.
