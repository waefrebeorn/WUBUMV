# Assembly and the master gate: what passes, what still ships broken

## The gate is necessary, not sufficient

The gate checks geometry, exact frame count, start_time, stream durations, audio spec,
freezedetect, median shot, sub-1 s share, segments per 30 s and unique pieces. It has no
**maximum shot length** rule, so a single 23 s opening shot plus a 39 s outro card passes
every check while being unwatchable. Enforce min/max shot length **in the plan**:
2.6 s ≤ shot ≤ 5.5 s, splitting long lyric blocks into equal pieces.

It also cannot see composition repetition: a plan of 30 unique files where 21 are the same
still portrait passes `unique_takes 30 of 30`. Judge that from a contact sheet of one frame
per shot, not from the JSON.

## Coverage: one plate solves identity and flattens the film

A single approved "hero plate" (plain background, one face, one wardrobe) is the reliable
way to stop identity drift — and it makes every take look like the same shot. Two thirds
of a cut built that way can be one portrait with a different push on it, while every gate
reads PASS.

- Rotate **settings, not faces**: derive several plates from the approved still (garage
door, barbershop chair, kitchen table, alley, car) and fire each line against the plate
whose set matches its slot. The doctrine that matters is "never rotate between different
good faces", not "never change the room" — the room change is what buys variety.
- A type card must not be the singer's portrait. Use a graphic/textured card so his face
appears only in shots where he actually sings; a held still of the face under moving type
is the composition-repetition failure in its purest form.
- If coverage is short, the honest options are more takes with new sets, or genuinely
different visual forms — not another pass of the same wall.

## Take-gate classification (before ASR verdicts)

- **Action-only volleys are B-roll by construction.** Prompts with no lyric audio guide produce invented or absent speech even when mouth shapes read as singing; an ASR FAIL there is the gate working, not a surprise. Label them wordless cutaways under the master audio.
- **Singing claims need full H3 prompt discipline** (performance window with the exact lyric quoted twice, articulation clause, mouth-closes-after-last-word end state, prohibition footer, spelled-out aspect/duration — see references/performance-window.md) **plus a sound-alike ASR read and a mouth sheet**: sound-alike words whose mouth shapes match the sheet line pass; exact-word similarity is advisory only. This backend accepts no audio input, so there is no audio-guided fire to demand — a prompt with no lyric discipline is B-roll however well the mouth moves. Freeze 0s alone never proves a singing take.
- Gate tooling on Windows: avoid importing numpy in the driver (intermittent DLL Access-denied); delegate ASR to a helper that monkeypatches PyAV's `av.open` (strip `metadata_errors`) for faster-whisper compatibility, and run it via the absolute python path in terminal — execute_code subprocesses lose env/module path.
- **Gate the source take, not the conformed slot:** freeze/ASR verdicts belong to the take as fired. A tpad-held span in an assembly trips freezedetect by construction and proves nothing about the source take — label holds per segment in the rough notes instead of re-gating the rough as if it were takes.
- **Audit a rough as an assembly, with holds named (measured procedure):** tile the rough at 4 s (`fps=1/4,scale=256:144,tile=8x6`) and vision-read it cold for location count, era/wardrobe mix, karaoke presence, and reuse density; run freezedetect on the rough and map every freeze span to its segment label in the rough notes — spans inside disclosed tpad holds are expected, a freeze span inside a supposedly-live segment is a real defect. Assert exact frame count/duration after render (`round(duration*fps)`), and remember a tile grid sampled past the runtime shows a black tail cell that is a sampling artifact, not a black frame in the cut — verify before reporting it as a defect. Ship criteria for replacing rough slots: per-panel takes gated at the source (ASR sound-alike + mouth shape, freeze 0s), no reused take in the ship cut, no tpad holds.
- **While a lane is blocked, build the watchable rough anyway.** When generation lanes are down (server shedding, upload dead), spend the wait on the banked-takes assembly: contiguous coverage 0→full duration on the house conform path (per-slot 1280×720/24fps conform, concat copy, karaoke LAST, master audio loudnorm two-pass with measured values logged, AAC), disclosed as rough — reused takes and tpad-held spans labeled per segment, rejects excluded, exact frame count asserted after render. A rough the user can watch beats a status narration and exposes timing/spacing problems early. It never ships: slots are replaced one by one as real takes land.

## One segment directory per render

Key the per-segment scratch dir to the OUTPUT name (`assemble_<master-stem>/seg_NNN.mp4`), never a
shared `assemble/`. Two renders that name segments by index collide: the newer run overwrites
`seg_000..N` while the older is still concatenating, and the master inherits another plan's shots.
Symptoms are a master that disagrees with its own plan — an intro showing a take the planner never
chose, takes out of planned order, freeze events where the plan has motion, a cut that looks like a
previous build wearing the new filename.

Before encoding anything, extract frames at the first few segment starts from the **master** and
confirm they match the takes the plan names. A mismatch is not a planning bug: it is a shared scratch
dir or a stale master, and re-planning cannot fix it.

**Never let a rebuild overlap a render.** Deleting and regenerating the per-line source set
(`sync_L*.mp4`, `warp_L*.mp4`) while another assembly is reading those files produces a cut that is
partly the old bank and partly missing — it renders clean, reports a plausible segment count, and the
line coverage silently drops (a plan that names 65 synced lines renders with 61, tail filled by
filler). Run rebuild → plan → assemble → encode strictly in series, and check that the segment count
whose takes the plan names equals the number of synced sources before encoding.

## Frame contract

- Target frames = `round(duration * fps)` of the real master audio. Build a plan whose slot
  spans sum exactly to that; close each slot by making the last piece absorb float
  rounding (`t1 = t0 + (s1 - s0)`), then assert the sum before rendering.
- Materialise a held still with `-frames:v N+2`, never `-t <seconds>`: a duration target
  is a rounding goal, so the clip can come up a frame or two short and the trim runs out of
  source at the tail (symptom: `frames=2706 expected=2708`).
- **Encode the master frame-exact, then assert it.** On the final mux put
  `-fps_mode cfr -r 24 -frames:v N` on the video and `-af <chain>,apad -t <N/24 with 6 decimals>`
  on the audio: cfr duplicates/drops to exactly the requested rate, `-frames:v` stops the
  stream after N frames, and an output `-t` ends both streams on the same instant. Then probe
  the DELIVERED file and assert `nb_frames == N`, |video duration − audio duration| < 0.05 s,
  `start_time 0`, audio codec `aac`. Without the cap a correct grid still lands 4–6 frames
  short and the container duration disagrees with the song by tens of milliseconds.
- **Probe the joined/concat file before spending the master encode.** `concat -c copy` output
  often omits `nb_frames`, so fall back to `-count_packets -show_entries
  stream=nb_read_packets`; a mismatch there is a slate/segment problem and re-encoding cannot
  fix it.
- **Deficit check before any conform:** sum each segment's `slot − (source duration − src_in)`.
  A positive total is the frozen seconds the assembly is about to manufacture via tpad-clone;
  a measured 113.6 s deficit produced a master with 113.33 s of freeze across 42 events. Fix
  the plan (more takes, or a warp inside [0.50, 2.00]), not the encoder.

## ffmpeg filtergraph pitfalls (each produced a misleading error)

- **`ass=` / `subtitles=` cannot take an absolute Windows path.** `C:` is read as an
  option separator: `Unable to parse "original_size" option value "C:/..."`. Hand ffmpeg a
  bare filename relative to its own cwd (the builder runs with cwd `<project>/work`), or
  escape the colon as `\:`.
- **libass reports a missing file as `Could not create a libass track`** — same message as
  a malformed file. A relative `--ass work/x.ass` under cwd `<project>/work` resolves to
  `work/work/x.ass` and fails this way. Check existence before believing the format is bad.
- `scale` + `crop` output dimensions must be constant, so a push-in cannot be done by
  animating crop `w`/`h`; animate `x`/`y` at a fixed crop size instead.
- `zoompan` on a **still** needs `d=<total frames>`; with `d=1` the `on` variable resets
every frame and the image never moves.
- `zoompan` on **video** input does not advance its zoom per frame in this build — framing
  the push with `in` still produced 65 freeze events. Use the crop-pan recipe below.

## Zero-freeze recipes (freezedetect n=0.003:d=0.25)

This threshold is strict: flat cartoon shots with only a moving mouth trip it constantly.

**Filter the source pool with an allow-list of motion families, never a deny-list of "not a still".**
A pool built by exclusion silently admits `still_*`, `phrase_*` and `plate_*` entries, and every one of
those is a frozen frame by construction — a cut built from such a pool reported 50 freeze events while
the plan described motion, and the same leak put stills into a per-line synced set. Name the motion
families explicitly (`mv37_sing_*`, `mv37_act2_*`, `mv37_vid_*`), and keep generated derivatives
(`var_*` crops, `sync_*`, `warp_*`) in separate phases so a pool never mixes source and derivative.
Run freezedetect on the encoded deliverable, not only on the plan: it is the cheapest honest measure of
whether the picture ever stops moving.

- **Takes: constant-velocity crop pan, CRF 20, no grain.**
  `scale=1360:766,fps=24,crop=1280:720:x='(in_w-out_w)*t/<dur>':y='(in_h-out_h)/2'`
  → 0 events, ~430 KB per 3.8 s. Linear, not `sin()`: a sine pauses at its extremes and
  produces 2 events.
- **Stills: `zoompan` with `d=nf`** and `z='1+0.09*on/nf'` plus alternating direction and
  x-offset per card so consecutive cards never match.
- **Grain works but is not free:** `noise=alls=6:allf=t` reaches 0 events and inflates a
  113 s master from 27 MB to 180 MB; at `alls=3` the freezes come back (27 events) because
  the noise is quantised away. Motion, not noise, is the cheap fix.
