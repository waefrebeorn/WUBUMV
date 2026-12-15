# Building an MV from a delivered album file (free tier, WUBUMV tooling)

## Non-negotiables (read before any build)

- **On-screen words are the lyrics the user supplied.** A transcript is a timing source
  only; sung vocals transcribe as nonsense and burning it reads as a broken lyric video.
  The sheet also decides which shot belongs under which line — see §2 and §12.
- **A cut is not finished until ffprobe agrees with the plan:** counted frames equal the
  summed contract and duration equals the song (§11). A build that prints "done" over a
  107 s file for a 113 s song is a failed build; assert it, never narrate it.
- **One `MEDIA:` per reply.** A video plus a still in the same message delivers the still.
- **Every shot a different take, and every take a different picture.** See §15; the numbers
  come from `scripts/take_similarity.py`, not from counting filenames.
- The full list of rules a cut gets rejected for lives in `references/review-gates.md` —
  read it before the first build and before the delivery summary.

## The repeatable path from nine ogg files to a finished cut, the order that works, and the
places it breaks. Every step below was run end to end on the Cleveland album.

## 0. Intake the real audio, never a proxy

Delivered album files live at `~/wubu/loremotion/album/ogg/trackNN.{ogg,mp3}`. Identify
each one by transcribing its first ~25 s and matching the words to the sheet — file names
carry no track information.

```python
# duration + first-25 s transcript per attachment; write album/ogg/intake.json
subprocess.run([FF, "-t", "25", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"])
```

Cleveland album, measured: t1 241.0 · t2 206.6 · **t3 112.8** · t4 252.4 · t5 131.8 ·
t6 311.2 · t7 209.2 · t8 199.6 · t9 172.7 s.

Gate: if the cut's timeline is shorter than the file, the wrong audio is in play. A 45 s
edit for a 113 s song is a trailer, not a master.

## 1. Decode once, measure once

```sh
ffmpeg -i album/ogg/track03.ogg -ac 1 -ar 16000 album/ogg/track03_16k.wav
```

Tempo/beat/phase from `tools/tempo-energy/analyze_tempo_energy.py` (set `PROJ`/`WAV`).
Track 3 measured **121.5 BPM, period 0.494 s**; a comb-filter cross-check over 70–180 BPM
gave **122.75 BPM, phase 0.326 s**, which is the number to trust — and it is why tempo gets
**two independent methods** before it is written down. A naive inter-onset-interval median
on the same file said 150 BPM: the peak picker was counting eighth-note subdivisions, so a
single measure of tempo is not evidence. Store the JSON next to the wav; every later stage
reads that file, not a fresh estimate.

## 2. Word grid — text authority vs time authority

Transcribe with `vad_filter=False, condition_on_previous_text=False, beam_size=1,
repetition_penalty=1.1, word_timestamps=True`, feeding a 16 kHz numpy array (the
`transcribe(path)` route dies on this PyAV with a `metadata_errors` TypeError).

Then lay the **sheet's** words on the **measured** times. The sheet is the only on-screen
copy; the transcript contributes timings and nothing else.

On a sung vocal the transcript is unusable as text — it returns things like "Certificator"
and "So we're born of death" for lines that are plainly "searchin' for K-Dot" and "that's
who we're born to be". Fuzzy alignment over that garbage also fails: a global DP alignment
with gap penalties drops a line whenever the stray words score low, and a forward greedy
match cascades (one miss pushes every later line onto the wrong span). Do not tune those
matchers. Map **structurally** instead:

1. Read the sheet's section markers ([Verse 1], [Chorus], [Bridge]) and list its lines in
   order — a header or section tag is not a lyric, and a stray `---` will silently become
   one line if the filter only skips `#` and `[`.
2. Walk the transcript's lines in order beside it; a chorus that repeats in the audio but
   appears once in the sheet gives each sheet line several spans.
3. Where two sheet lines share one transcript span, split at a **word onset**
   (`next(w for w in words if w["w"].lower().startswith("out"))`), so each line owns its
   real start instead of an even divide.
4. Anything left unmapped keeps the neighbouring span; never leave `t0=None`.

Result shape: `[{i, t0, t1, text, repeat?}]` sorted by `t0`, one entry per caption event
including the repeats. Verify the first and last line against the audio before burning:
captions that read correctly but start 0.9 s early are indistinguishable from bad lyrics to
the person watching.

`album/ogg/transcribe_full.py` writes the timing files for the whole album in one pass:
`{dur, lines:[{t0,t1,text}], words:[{w,s,e}]}` per track. `kinetic_ass.py` wants
`{"words":[{word,start,end,line}]}` — convert, do not re-transcribe per run.

`work/track03_lines.json` is the caption-line table; `work/SONG_WORDS.json` is the
`kinetic_ass.py` input.

## 3. Captions through the repo's builder

```sh
python <WUBUMV>/tools/visual-forms/kinetic_ass.py --words work/SONG_WORDS.json \
    --preset HIGHLIGHT --fontsize 40 --out work/kinetic_real.ass
```

`--fontsize 40` matters: at the default 54 the long lines run off the right edge and the
bottom row is clipped. Verify one burned frame at full size before encoding the master.

## 4. Slots

Slot boundaries go on lyric onsets (see §7 — this supersedes an earlier rule of cutting at
the quietest point near a fixed target, which cut mid-word). Quantize boundaries **once** on
the global frame grid (`frame_end = round(end*24)`, cumulative) — rounding per scene
accumulated a 4-frame error and the builder rejected it as drift.

Flag LIP vs VISUAL per slot (see `hard-rules.md`); LIP slots align to complete phrases.

## 5. Assembly

Use `templates/assembly_build.py` — a parameterised, verified version of the builder from
this pipeline: it cuts every slot at 1.0×, forces the frame contract, fails loudly when a
take is shorter than its slot, concatenates, muxes the song and burns the captions. Copy it
next to the project's `plan.py` and edit the CONFIG block. The older route (copy the repo's
`assembly_build.py`, point `BASE` at the project, write its `SCENES` table from a `plan_vN.py`
generator) still works when a build genuinely needs PCHIP phrase warping:

```sh
python assembly_build_v3.py --analyze        # speed/cap report, frame totals
python assembly_build_v3.py W01 W02 ...      # build the segments
python assemble_master_v3.py                 # concat + mux master audio + burn ASS
```

The assembler must mux the **album file itself**, not a re-encode, and run ffmpeg with
`cwd` set to `work/` and a relative `-vf ass=kinetic_real.ass` — an absolute Windows path
inside the filter string is parsed as filter options and fails.

Run these through `terminal`'s python, not `execute_code`: the sandbox interpreter has no
scipy and the builder imports `PchipInterpolator`.

## 6. Verify and deliver

- **Prove the soundtrack is the song, not a re-encode that drifted.** Cross-correlate the
  master's decoded audio against the album file in 2 s windows near the start, middle and
  end: expected result is **offset 0.000 s and correlation ≈ 0.998–0.9996** at each point.
  A non-zero lag means the mux shifted the master; a low correlation means the wrong file
  or the generated take audio got in.
- `ffprobe -count_frames` on the master: width/height, frames, duration vs the song.
- Frames at every hook time to confirm the caption and the mouth agree.
- Delivery copy at CRF 25–27, 720p, ≈8–17 MB; a 50 MB master silently fails to attach.
- **Know the source ceiling, and say it out loud.** Free-tier takes are 480p; 720p is
  refused while the H3 queue holds more than 20 waiting jobs. Upscaling plus a light unsharp
  is the most the encoder can do — the fix is a re-shoot when the queue is quiet, not a
  different preset, and promising sharpness the source doesn't have is a lie the user sees.
- Log md5 + slot table in `CUTLIST.md`, `MUSIC_VIDEO_LEDGER.md`, `GATE_LOG.md`.

## 7. Cut points: phrase onsets, not a fixed grid

A fixed 4.34 s grid on a 112.85 s song cuts mid-word and reads as arbitrary. Group the
timing file's lines into phrases of at least ~3.2 s, then split any phrase over ~4.6 s into
equal pieces: every cut then lands on a lyric onset and no shot overruns a 5 s take's usable
window. The plan generator lives in the project's `work/plan_vN.py`. Aim for one distinct take per
lyric line (§12), and never recycle one to make the arithmetic work (§15): a plan that needs
a repeat is a plan missing a fire. The finished 112.85 s cut runs 2708 frames on 38 distinct
takes across 30 settings, because the slots that outnumbered the takes were filled with new
room takes rather than old ones twice.

Take windows: a 5 s take cannot fill a 5.4 s slot at 1.0×. Split the slot, never stretch.

## 8. B-roll and brand pieces

Library clips live at `projects/<proj>/assets/broll/`. They are usually vertical 720×1280
with baked captions. If they show a different character they are **not usable anywhere in this
film** — not as story b-roll, not as a brand open (§15). Keep the clip branch in the builder
for generic scenery plates of the same world; `crop=iw:iw*9/16:0:(ih-iw*9/16)/2` cuts a baked
caption band out of a 16:9 canvas.
Add `{"kind": "clip", "clip": "assets/broll/x.mp4", "t0", "t1", "s0", "s1"}` to the plan.

## 9. Vertical reel needs its own captions

`crop=ih*9/16:ih,scale=1080:1920` throws away the sides, so the 16:9 burn gets clipped.
Rebuild the ASS at PlayRes 1080×1920 (58 px, ~24-char wrap, lower third) from the same
`_real.json` lines. 16:9 captions: move `\pos(x,576)` to `y=648` so they clear the chest.

## 11. Validate the plan before encoding, then force the contract (learned the hard way)

Four builds died on one 113 s cut. Every failure was a plan that was never checked against
the takes it named:

- **Windows past the end of a take.** Takes are 5.17–5.28 s, not 5.000 s. A window like
  `t0 3.55 → t1 6.90` has no frames to give, so the piece comes out short and the total
  quietly drops. Clamp to `dur_of(take) - t0 - 0.06` and hand the remainder to a different
  take — split the line, never stretch or overrun.
- **Negative pieces.** If a take is missing, its measured duration is 0 and "available"
  goes negative, producing `s0 103.12 → s1 102.86` and ffmpeg's `end_frame out of range`.
  Substitute missing takes *before* computing windows.
- **Gaps between slots.** Absorb each silent gap into the preceding slot (cutaway tail), or
  the timeline ends short of the song.
- **A frame or two short after fps conversion.** After the concat, run
  `tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame=<expected>` so the file is exactly
  the contracted length instead of 2706/2708.

Before any encode: assert every piece's frame count is positive, every window fits its
source, coverage per slot equals `s1 - s0`, and the total equals the song's frame count.
`scripts/validate_plan.py <plan.py> <takes_dir> --end <song_seconds> --settings
work/settings.json` runs exactly those checks, plus the take-repeat and setting-adjacency
gates, and exits non-zero naming the offending slot; run it before every build, not after
the encode fails.
After it: `raise` when counted frames != expected — a master that prints "done" while being
107 s of a 113 s song is worse than a build error.

## 12. Story registration: the take belongs to its line, not to its slot number

Assigning takes by slot index drifts out of phase with the lyrics, so the wall-smash lands
under "searching for Kendrick" and the statues under "break these walls down" — the cut
reads as random even though every shot is fine. Map each take to the line it was authored
for and assert the pair: wall → "break these walls down", bedroom → "to wake up", statues →
"searching for Kendrick", papers-on-fire → "put these rumors", billboard → "the guy they
all see", full gold → "that's who we're born to be".

One distinct take per line where the count allows; a repeated shot within a few seconds
reads as a mistake. Words on screen come from the delivered sheet (`LYRICS_OFFICIAL.md`),
never from the transcript.

**Book the semantic slots first, then let the scheduler fill.** Assign the takes that carry a
line's meaning (wall, statues, billboard, papers on fire, bedroom, the singing hook) before the
variety rules run. A generator that only sees rooms and adjacency will happily move the wall
take off "break these walls down" to satisfy a two-per-setting cap, and the cut loses its
story registration while every individual shot stays good. Reserve the meaning-critical pairs,
assert each one after assignment, then fill the remainder from what is left. Where a reserved
beat ends up beside a shot from the same world, pass `--exempt V22,V24` to
`scripts/validate_plan.py` for those slots instead of loosening the adjacency or share cap,
and say in the delivery summary which slots were exempted and why — an exemption is a
disclosed exception, not a quiet relaxation of the gate.

## 13. One encode, and the geometry concat demands

Two encodes soften a 480p source into mush: cutting CRF-14 segments and then encoding the
master at CRF-18 is two generations of compression on an already-upscaled image. Build in a
**single ffmpeg pass** instead — one input per piece (`-ss t0 -t window -i take`), each
chain `scale=1280:720,fps=24,setsar=1,trim=end_frame=<n>,setpts=PTS-STARTPTS[,unsharp]`,
then `concat=n=<pieces>` on the labels, then `ass=`, then the song as a second input. A light
`unsharp=5:5:0.6` after the scale is worth more than any CRF the free tier can reach.

Three things that pass a plan validation and still break this graph:

- **Mixed pad geometry.** A vertical b-roll clip through `scale=-2:720` yields 406×720 while
the takes yield 1280×720, and `concat` refuses with `Failed to configure output pad` and
writes nothing. Crop the clip to 16:9 *before* scaling (`crop=iw:iw*9/16:0:(ih-iw*9/16)/2`)
so every input is the same shape.
- **`-t` exactly equal to the window.** After the `fps` conversion the trim can run out of
  frames and the piece lands short. Request `dur + 0.8 s`, clamped to the take's real
  remaining length.
- **A plan whose pieces are all valid but whose total is not.** Sum the expected frames from
the plan, and after encode `raise` when `ffprobe -count_frames` disagrees. Then pad the
  concat before the burn — `tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame=<expect>` —
  so a one-frame-short source cannot ship a 112.75 s file for a 112.85 s song.

## 14. Delivery: one MEDIA per message

A reply carrying both the mp4 and a contact-sheet PNG delivered only the image. Send the
video alone; Telegram bots cap at 50 MB, so a 67–80 MB master ships as a ~14 MB web copy
with the master path quoted.

## 15. Never reuse a shot; never use another character's footage

**One take, one shot.** Not for instrumental gaps, not for repeated chorus lines, not as a
"spare" cutaway. A six-take spare pool for the wordless gaps put nine of 28 takes into a
40-piece cut two or three times each — visible within one viewing. Count pieces against
distinct takes before building (`scripts/validate_plan.py` now fails a plan that repeats a
take); if pieces > takes, fire more takes or lengthen a shot.

**A unique file is not unique footage.** Takes fired from one reference still are variations
of one composition. Measure with `scripts/take_similarity.py <takes-dir>` (one frame per
take, 64×36 grey, mean absolute difference): on a real 34-take set the median pair sat at
~62/255 while the closest pair was 6.7 — different files, the same picture.

**The similarity number is a floor, not the gate.** A cut built to a 21.6 minimum still had
five of twelve sampled frames share one composition — same street, same parked cars, chest up —
because the metric only sees large pixel shifts, and a flat cel figure on a repeated
background barely moves them however different the take is. So:

- **Vary the setting, not the angle.** Firing the same street from low angle, very wide,
  side-profile and over-the-shoulder still gives four shots of the same street. Seed takes
  from *different rooms* — bathroom, bedroom, kitchen, hallway, empty theatre, car — cutting
  each seed plate from an existing approved take (`ffmpeg -ss 2 -i take.mp4 -frames:v 1`) and
  uploading it like any other reference.
- **Tag settings and enforce adjacency in the generator.** Keep a `take -> setting` dict
  beside the durations, and let the assignment refuse a take whose setting equals the
  previous shot's, and refuse anything from the dominant backdrop once three of them have run
  consecutively. Regenerate rather than hand-editing a finished plan, so the tags stay true.
  **Cap the world, never the label.** Splitting one location into `street_mcu` /
  `street_wide` / `street_low` / `street_cars` makes a two-per-setting cap count eighteen
  different settings while the eye sees one street — it satisfies the rule and still ships a
  cut that is half one backdrop. Treat every `street_*` label as a single world for
  adjacency, for the running cap, and for a total share cap (~45% of shots), and cap each
  third of the song separately: a global cap is satisfied by spending all of it in the last
  forty seconds, which is exactly where the reviewer notices. `scripts/validate_plan.py`
  enforces all three (`--max-street`).
  Expect the interior pool to run dry two thirds of the way in; fire two or three more room
  takes instead of relaxing the cap — and exclude any take with baked lettering first
  (`references/review-gates.md` §10), since pulling one out re-permutes the whole assignment.
- **Review a contact sheet across the whole cut** before delivering: `scripts/contact_sheet.py
  <master> --from-plan work/plan.py` writes one frame per slot and prints their timestamps;
  ask which two share a room. That review, not the number, decides whether the cut repeats
  itself.

Keep any two takes in one cut at least ~25 apart as a floor, and treat a passing number as
permission to look, never as proof.

**Only the character.** No other character's footage anywhere, including a branded mascot
clip cropped into a brand open. Instrumental gaps get their own takes of the character
(wide and small in frame, back-to-camera walk, leaning on a car).

Report the distinct-take count and the closest pair next to the master; "no reuse" without
those numbers is a claim the user falsifies in one viewing.
