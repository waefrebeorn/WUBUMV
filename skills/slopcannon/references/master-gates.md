# Master gates — the numbers the finished file must hit

Structural validation (frames, contiguity, unique takes) is not enough: a build can pass
every plan-level check and still ship a soft, frozen, off-spec master. These are the
numbers measured on the encoded file and the plan that made it. Print them with the master,
not instead of it.

## File spec

| gate | target | how to read it |
|---|---|---|
| geometry | 1280×720, 24 fps, h264 | ffprobe `width/height/r_frame_rate` |
| frames | exact contract (e.g. 2708 for 112.833 s) | `nb_frames` vs plan |
| start_time | 0.000 on every stream | generated takes can carry ~0.125 s that concat preserves |
| stream durations | equal within ~2 ms | video vs audio `duration` |
| audio | AAC 48 kHz, ~192 kbps | never MP3 inside MP4 |
| faststart | on | `-movflags +faststart` |

## CRF 18 is proved by size, never by the encoder string

The x264 SEI string on this ffmpeg build always reads `crf=23.0` whatever rate control was
requested, so quoting it proves nothing. Encode the same chain a second time at CRF 23 and
compare bytes: a genuine CRF 18 lands at **1.8–2.1× the CRF-23 size**. Outside that band,
the encode is not what the delivery note claims.

## Freeze and motion

`freezedetect=n=0.003:d=0.25` on the master must return **zero** events. This is the gate
that catches a five-second take frozen for its back half, and it is invisible in a contact
sheet of stills.

Fix it upstream, not in the encode: measure every take once (`takes/*.mp4`), store the
frozen spans per take, and give the planner a window chooser that scores candidate in-points
by **moving seconds inside the window**. A slot sized from file duration sits in the frozen
stretch by construction. Measured on a real set: 4 of 53 takes had >2 s of static inside a
5.28 s clip, and one master shipped 18 freeze events at `d=0.5` before the map existed.

## Pacing law (assembled cut)

| gate | target |
|---|---|
| median shot | ≥2.5 s (mean too) |
| sub-1 s shots | ≤5% of shots AND ≤8 total |
| sub-0.5 s shots | zero |
| segments in any 30 s window | ≤15 |
| repeated takes | zero — pieces == unique takes |

Compute from the plan file rather than eyeballing the render: median, sub-1 s count and
percentage, sub-0.5 s count, max segments in any 30 s window, unique takes vs pieces.

## Records

- Store the gate results beside the master, keyed to its md5, so a rebuild can be compared
  with what actually shipped.
- **When a handoff says work was "committed", verify it before citing the file as the
  record** — check the repo contents listing or fetch the raw path. A commit that never
  landed leaves the production with no record, and a local transcription becomes the only
  surviving copy; say so in the file itself when you have to reconstruct one.
