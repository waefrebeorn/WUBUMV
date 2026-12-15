# Review gates — the rules a delivered cut is rejected for

Standing user rules. Read before building a master, and again before describing one as
finished.

## 1. One take, one shot

Never the same take twice: not for an instrumental gap, not for a repeated chorus line, not
as a "spare" cutaway. Count pieces against distinct takes before building; if pieces >
takes, fire more takes or lengthen a shot. A six-take spare pool used for wordless gaps put
nine of 28 takes in the cut 2-3 times each, and that is the first thing the user sees.

## 2. A unique file is not unique footage

Takes fired from one reference still are variations of one composition. Measure, do not
assume: `python scripts/take_similarity.py <takes-dir>` compares one frame per take on a
64x36 grey thumbnail by mean absolute difference. On a real set the median pair sat at
~62/255 while the closest pair was 6.7 — two files, one picture. Pairs under ~25 look like
the same shot.

So: fire from different plates (wide street, low ground angle, walking profile, between
parked cars, stage, interior) and name the camera in the prompt; keep any two takes used in
the same cut at least ~25 apart; report the distinct-take count and closest pair.

**Tag the setting, then let the plan enforce it.** The distance number is a floor; the rule
that actually stops sameness is categorical. Give every take a setting tag (`bathroom`,
`bedroom`, `kitchen`, `hallway`, `theatre`, `street_mcu`, `street_wide`, `wall`, …), have the
plan generator refuse two neighbours with the same tag, and cap any unbroken run of the
dominant backdrop at **three** shots. A 21.6 minimum still shipped five chest-up street
frames in twelve samples, and the plan that finally passed had its setting sequence
interleaved by construction: stage → theatre → kitchen → mirror → street → doors → street →
kitchen → doorway → street → fire escape → street → bedroom → street → kitchen → bedroom.
When the interiors run out mid-cut, **fire more interiors** — accepting a six-shot street
stretch because the pool is empty is the same failure wearing a different hat.

## 3. Only the character

No other character's footage anywhere, including a branded mascot clip cropped into a brand
open. Instrumental gaps get their own takes of the character — wide and small in frame,
back-to-camera walk, leaning on a car. Scenery of the same world is acceptable only where
the beat does not need him.

## 4. On-screen text comes from the user's sheet

ASR supplies time only, never wording. Caption text is the sheet's text; where the sung
audio repeats a chorus the sheet lists once, repeat the sheet's line rather than inventing a
variant. One misquoted hook and the user declares the system broken.

## 5. The album master is the song

`album/ogg/trackNN.{ogg,mp3}` — full length, 113-311 s. A 45 s file is an ASR excerpt and
building from it yields a trailer. Check duration with ffprobe before planning; if your
timeline is shorter than the file, the wrong audio is in play.

## 6. "Verified" is a measurement, not a mood

Before any summary says done, verified or "no reuse", print and read:

1. `ffprobe -count_frames` equals the plan's frame contract;
2. slots contiguous, first 0.000, last equals the song duration;
3. zero duplicated takes, closest-pair distance above the floor;
4. each caption's text matched against the sheet, one frame looked at per lyric change;
5. one frame per take looked at for **baked lettering** before the take enters a plan (§10);
6. the master gates printed with their numbers — CRF-18 size differential against a CRF-23
   twin, freezedetect zero, median/sub-1 s/sub-0.5 s shot counts, segments per 30 s, stream
   durations and start_time. Recipe and targets: `references/master-gates.md`.

A build that prints a happy line over a 107 s file, or a summary claiming 28 distinct takes
over a plan with nine repeats, is read as a lie rather than an oversight.

## 7. Delivery

One `MEDIA:` per reply — a video and a PNG in the same message arrive as the picture only.
Telegram bots cap at 50 MB: send a ~14 MB web copy, quote the master path and md5 beside it.

## 8. Rejection language is specification

"Plot was lost", "reusing clips too much", "choppy panning", "bad cuts", "low quality" map
to: shot/lyric phase error, take reuse, no camera variety, cuts off phrase onsets, and 480p
sources pushed through two encodes. Fix the named mechanism and say which one changed; do
not re-describe the cut with better adjectives.

## 9. An approval closes the judgement call

When the user looks at frames or a cut and says it looks fine, that is the verdict: write
KEEP into the QC table and build from it. Do not re-flag identity, framing, "off-model"
faces or general look afterwards — those are opinions, and the person who watches the video
owns them. Keep judgement for measurable defects (repeated take, same-setting neighbours,
baked lettering, frame count, duration, wrong words on screen), which stay yours to raise
even after an approval.

Why it matters: re-litigating frames the user already accepted reads as arguing with them
and wastes a review cycle. The QC table (`work/scene_qc.json`) is the single source of truth
for which take a scene uses — flip the verdict there, and the plan generator picks it up,
instead of holding two opinions at once.

## 10. Nothing legible baked into the frame

A take that carries printed words — a newspaper cover, a sign, a label, readable graffiti —
is unusable, the same way an off-model face is unusable. It cannot be cropped around at 16:9
and it fights the burned captions. Check one frame per take before it enters a plan, and
re-check on the contact sheet, because this class of defect passes every structural
validation: a build with correct frames, correct timing and unique takes still shipped a
take holding a newspaper whose cover read "CLEVELAND'S EPISODE". Pull that take out of the
pool, regenerate the assignment without it, and if removing it breaks the setting
alternation, fire replacements rather than letting the run grow.
