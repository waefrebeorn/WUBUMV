# Master assembly — ffmpeg mechanics and the gates' blind spots

Rules for turning a shot plan into a delivery master. Each one is a defect that shipped or
almost shipped.

## Frame contract

`frames == round(duration * fps)` is the only proof the cut is the length of the song.

- Synthetic still cards must be rendered with `-frames:v N+2`, never `-t <seconds>`. A `-t`
duration is a rounding target; a clip that comes up two frames short makes the master
`2706 != 2708` while playing perfectly in any viewer.
- Every slot boundary must be closed: give the last piece `t1 = t0 + (slot_end - slot_start)`
  so float rounding is absorbed inside the shot instead of leaving a gap between shots.
- Sum the plan's frames before encoding. A missing intro span shows up as an exact shortfall
  (e.g. 2,513 vs 2,708 = 8.1 s of unplanned instrumental).
- **A tail remainder is absorbed into the last shot, never appended as its own.** A tiling
  loop that stops at `TOTAL - guard` leaves a sub-second sliver; giving it its own shot
  renders 6 frames (0.25 s) and fails the **sub-0.5 s = 0** law while every other line
  passes, so the cut looks finished and the gate refuses it. When the remainder is under
  ~2.4 s, compute the final shot's duration as `TOTAL - start` so the timeline closes in one
  legal shot; check the plan's `min` shot length before encoding, not after.

### Forcing an exact master (do not trust the default mux)

Muxing a joined stream against the song without an explicit frame contract produces a
master that is a few frames short with a container duration that looks right — the old
`-shortest`/duration-inherited encode gave 4,486 frames on a 4,492-frame grid while
reporting 187.2 s, and every viewer played it happily.

- End the master in ONE pass with the count named: `-fps_mode cfr -r <fps> -frames:v N`
on the video and `-af <audio-chain>,apad -t <N/fps>` on the output. `cfr` duplicates/drops
to exactly the requested rate, `-frames:v` stops the video stream after N frames, and the
output `-t` ends both streams at the same instant. `apad` guarantees the audio can reach
that instant instead of truncating the mux.
- Probe the JOINED file before spending the master encode and assert `frames == N`.
`nb_frames` is frequently absent from `concat -c copy` output, so fall back to
`-select_streams v:0 -count_packets -show_entries stream=nb_read_packets`.
- Gate the finished master on measured values, not on ffmpeg's exit code: `frames == N`,
`|video_duration - audio_duration| < 0.05`, `start_time == 0`, audio `codec_name == aac`.
Print them — a passing silence is indistinguishable from a skipped check.

## Subtitles

- The builder runs ffmpeg with `cwd=<project>/work`, so a relative `--ass` resolves to
  `work/work/…` and libass reports **"Could not create a libass track"** — the same message
  as a malformed file. Resolve subtitle paths against the project, then hand ffmpeg a **bare
  filename relative to its own cwd**.
- An absolute Windows path inside a filtergraph breaks the option parser (`Unable to parse
  "original_size" … "C:/…"`) because `:` separates filter options. Escape as `C\:` only if
  the file genuinely lives outside the cwd.
- Caption size for phone legibility: ~58 px at 720p with a tight bottom margin, not 40 px.

## Freeze law

`freezedetect=n=0.003:d=0.25` is strict enough that a flat cartoon shot with only mouth
movement counts as frozen. **Never defeat the detector with a filter trick** — no
constant-velocity pan/crop drift, no added grain. Faking motion in the encode to turn the
gate green is cheating the gate, not fixing the take, and it reads as wandering framing
on playback. Freeze events are fixed at the source, in this order:

0. **Look for `tpad=stop_mode=clone` before anything else.** A per-slot conform that
   pads a slot longer than its take with a cloned tail manufactures frozen picture: the
   frozen seconds equal `sum(slot_duration - take_available)` to within a frame. Compute
   that deficit from the plan BEFORE encoding — a plan where the deficit is a large share
   of the runtime (a handful of ~5 s takes stretched over 14 slots reached 60 % of the
   song) cannot be rescued in the encode. Re-cut so each slot is covered by its own line's
   take and trim into the slot instead of padding it.
1. **Count coverable lines before planning the cut.** A lyric line is coverable only when
   some take of that line is at least as long as its lyric window; anything shorter will be
   padded and frozen. If the bank covers a minority of lines, the next step is generation,
   not assembly — say that plainly instead of shipping a stills-with-holds master.
2. **Map events to slots/takes.** Run freezedetect on the master, map each event time to
   its scene/take, and measure the same take's whole-file freeze count.
2. **Refire with a constant-motion prompt that names BOTH motion channels separately**:
   the subject channel (continuous sway/weight-shift/head-nod/gesture change on every
   beat) and the camera channel (a named move with duration — a slow push-in is the
   working default). "Static camera / locked-off / minimal movement" language
   suppresses the body and returns a mouth-flap take over a frozen torso; a generated
   push-in is real camera travel, not post drift, so it does not cheat this gate. Replace the original only on measured improvement:
   fewer freeze events than the original take **and** the normal gates still pass (ASR
   lyric match for singing takes, identity/mouth on sheets). Log kept-originals with
   their exact event count instead of forcing a worse refire in.
3. **Trim to the moving span** where the frozen stretch is a tail/held pose: size the
   slot to the take's moving coverage (uniform piece `t0`/`t1` into the clean span)
   rather than stretching the whole file over the slot.

If a slot still fires after refire + trim, deliver with the count and times stated
plainly. A disclosed freeze count is a flaw; a drift-cropped master that "passes" is a
lie the viewer can see.

## Pacing law is necessary, not sufficient

Median shot ≥2.5 s, sub-1 s ≤5 %, sub-0.5 s = 0, ≤15 segments/30 s — a **39-second type card
passes all four**. Add a maximum-shot rule to the planner (≈5.5 s) and split long spans into
equal pieces. Then look at the cut: one frame per shot as a contact sheet, and any frame that
looks wrong at thumbnail size re-checked at ≥460 px before you call it a defect — a mic
shadow reads as a hairline at 260 px.

## Card design

Type cards must not be the character. Extreme crops of a white t-shirt read as a white blob.
Use purpose-built graphic plates (warm gradient + paper grain + slow drift) so type sits on a
designed surface, and so the character's face is earned by a performance shot instead of
repeating twenty times.

## Coverage from framing

When generations are the scarce resource, extract more shots from the takes you own: alternate
medium (`crop=iw/1.25`) and close (`crop=iw/1.7`) framings on the same take, and split a
≥3.4 s window into two legal shots. That doubles performance coverage with zero submissions.

## Encode once

Pre-rendering every shot to its own clip (CRF ~19), then re-encoding the assembled master
(CRF 18), then a chat preview (CRF 23) is **three generations of loss**. Flat cartoon line art
is the worst material for it — thin outlines soften first, and the delivered file reads as
"blurry bullshit" even though each individual encode was reasonable. Pick one of:

- render the shot clips losslessly (`-crf 0`, or ProRes) so the master is the only lossy
  encode; or
- assemble straight from the source takes in a single filter graph (trim + crop + concat +
  burn in one pass), then make the delivery copy from that master in exactly one more
  encode.

Never a third lossy pass on the same pixels. And when a delivered file looks soft, check the
encode chain before blaming the source: pull a frame from the take itself and compare it with
the same moment in the master.
