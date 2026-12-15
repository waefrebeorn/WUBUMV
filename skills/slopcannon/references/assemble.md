# Slopcannon assembly — window-first section-timing

Stage 6 of Engine v2. Read references/qc.md first: only QC-passed
takes enter the cut, and no master assembles with a failed gate open.

## Cut rules

**Probe the file, then know which file you are holding.** Two classes of audio sit in the
album tree and they differ by a factor of two to seven:

- `~/wubu/loremotion/album/ogg/*.ogg|*.mp3` — the masters, 48 kHz stereo, 112–311 s. Every
  cut is built on one of these.
- Any file that ffprobes at exactly 45.000 s at 16 kHz mono — a transcription excerpt. It
  is not a short song and not the arrangement; building on it produces a master a third of
  the length the user asked for.

The slot grid must sum to the probed duration of the master exactly (`112.848 s × 24 =
2708f`). A timed-plan whose lines run past the audio is usually a sheet for the full song
against a short render — resolve it by finding the full master, not by truncating the plan,
and never by concluding the song is short. The authoritative timing for a track, when it
exists, is `album/ogg/trackNN_real.json` (`dur`, `lines[{t0,t1,text}]`, `words[{w,s,e}]`):
use it for captions instead of re-transcribing, and check its `dur` against the file.

- QC-passed takes only, in plan order. Two kinds of placement, and they are not
  interchangeable:
  - **Word-synced scenes get the PCHIP picture warp.** Build one anchor per
    matched word from BOTH grids (the song's word onsets from SONG_WORDS.json and
    the take's own word onsets from its ASR `words.json`), plus an explicit END
    anchor at the last word's end. Warp the PICTURE interval by interval so the
    take's words land on the song's words. Speedups are unrestricted (disclose
    extremes); never slow an interval past 2x slow (playback rate < 0.5x).
  - **Wordless / no-vocal slots get a uniform fit** across the scene's window.
  - Either way the scene's cut points are its section/line boundaries and cuts
    land on line changes.
- NO peak warp, NO time-stretch of the SONG, NO stretching a short
  line to a scene, NO slowing a take to cover a hold, NO freezing a frame
  while words play. If a scene's window is shorter than its take, trim. If
  longer, cover the hold with the planned hold coverage. The cheap peak-tween
  method is DEAD and must never be reused in any form.
- Refuse the warp, do not fudge it: when a take's natural spoken span is far
  longer than the song line (measure both with ASR word times, not clip
  lengths), the picture needs a compression far past the caps and the mouth
  falls out of phase even though every word lands. That is a casting miss —
  fire a take whose spoken span sits near the song line — not an assembly
  problem to solve with more compression.
- Concatenate the trimmed takes in song order with ffmpeg.

## Audio, captions, masters

- Mux the original Suno track as the only master audio. Drop all
  generated scene audio outright: it is never a soundtrack and never
  a timing source.
- Add lyric captions in post as a subtitle track, from the lyric
  timeline's word times. Never burn captions into the generated
  footage. A caption fix never triggers a re-render.
- Caption mechanics (line indices, font size that fits the frame, burning an ASS
  without breaking the filter graph on Windows paths) live in
  `references/word-sync-text-layer.md` — read it before building the layer.
- **Re-check the caption layer's span against the track every time the cut length
  changes.** A caption file built for an earlier, shorter cut keeps valid-looking
  timestamps and simply stops: the words run to 44.5 s on a 45 s song, and on a longer
  master they die a third of the way in with no error anywhere. Assert mechanically that
  the last dialogue event ends within ~1 s of the probed track duration, and rebuild the
  word times from the track itself (`faster-whisper`, `word_timestamps=True`, decoded to
  float32 at 16 kHz) rather than recycling a JSON from the previous timeline.
- **Build the slot grid from vocal pauses, not from a division and not from line starts.**
  Boundaries come from the timing JSON, so every cut lands where a phrase begins; spans
  longer than the source takes (5 s) are split into sub-slots, never stretched. A fixed
  `song_duration / n` grid cuts mid-phrase and reads as arbitrary montage even when every
  frame is correct.
  Line windows in a timing JSON are usually **tiled edge-to-edge** (each line's end equals
  the next line's start), so line starts are not pauses, and a grid cut on them chops a
  continuous phrase. Take the boundaries from the WORD times instead: cut where the gap
  between consecutive words is ≥0.35 s, which is the same pause rule the vocal chunking
  uses. Then assign every word to the slot containing its **onset** — a strict
  `start ≥ t0 and end ≤ t1` filter silently drops the words straddling a boundary and
  makes a fully covered song look partly uncovered. Emit an explicit intro slot (no lyric)
  and a tail slot, and assert the grid sums to the probed song duration before planning a
  single take: intro + sung pauses + tail must equal the song exactly, not approximately.
- Add the `~ WuBu ~` corner bug in assembly.
- One 16:9 master only unless a vertical cut is asked for. When it is, do not reframe the
  finished master: rebuild the captions at PlayRes 1080×1920 (58 px, two-line wrap, lower
  third) and composite the segments with `crop=ih*9/16:ih,scale=1080:1920` plus that ASS.
  The burned 16:9 caption line is wider than the crop and gets cut off at both ends, so
  inheriting it is never acceptable.

## The PCHIP assembly, concretely

Copy `projects/MV-10_aging-tropes/work/assembly_build.py` into the project as
`work/assembly_build_mv22.py`-style and re-point `BASE` / `TAKES` / `SCENES`.
Do not rewrite the warp.

- `SCENES` rows are `(name, song_start, song_end, contract_frames, [pieces])`;
  `contract_frames = round((song_end - song_start) * 24)`.
- A `pchip` piece carries `anchors: [(take_t, song_t), ...]` and an END anchor.
  Generate the block with `scripts/align_anchors.py <take> <track> <t0> <t1>`
  rather than eyeballing it: it aligns the two word lists, emits monotonic
  anchors plus END, and prints every token dropped on either side. Every dropped
  SONG word is a lip-sync hole — cover it with a cut; never stretch the song.
- `--analyze` prints per-piece speed min/max/mean and flags `<0.5x` cap
  violations and scene-total drift before anything renders. Read it.
- The builder checkpoints `assembly_manifest.json` after every segment and
  encodes each segment to 1280×720 CRF 14; concat after all segments exist.

## Rebuild hygiene (learned on a full v2 rebuild)

- **Keep the shot list as DATA.** Write `work/plan_<n>.py` holding `SLOTS = [(name,
  song_start, song_end, [pieces])]` and a `emit()` that rewrites the `SCENES` block
  of the adapted builder. Plans get rewritten repeatedly; regenerating the table
  from a readable list beats editing Python dict soup inside the builder, and the
  emit prints the frame total so a 1-frame drift is caught before a render.
- **Changing the plan does not re-render an existing segment.** `build_scene`
  skips a segment whose frame count already equals the contract and asserts
  otherwise, so a new plan that happens to produce the same frame count leaves the
  OLD cut on disk and it ships silently. Delete `assembly/seg/*.mp4` and
  `assembly_manifest.json` whenever the plan changes, then rebuild.
- **Prefer uniform trims at 1.0x.** A shot that plays at native speed needs no
  anchors at all; reserve `pchip` for slots that actually sing the song's words.
  Every 1.0x piece in a nine-shot cut is one less thing that can drift. For an
  all-1.0x cut use `scripts/uniform_build.py` instead of adapting the PCHIP builder:
  it pre-flights take lengths, grid contiguity, distinct takes and the caption span,
  forces each segment to its frame contract and re-counts frames after encoding.
- **Measure every take's duration before writing `t0`/`t1`.** Backend takes come
  back ~5.28 s, not 5.00, and a `t1` past the file's end truncates or throws.
  Set trims inside the measured length and re-check after every new take lands.
  Check the arithmetic for the whole table before the build — `t0 + slot_seconds <=
  take_seconds` on every row. The builder's frame assert is the expensive way to find
  out: a 4.091 s slot starting at 1.2 s inside a 5.0 s take writes 79 frames against a
  98-frame contract, and one bad row stops the run after every earlier segment rendered.
- Keep the builder for the previous cut (`assembly_build_v2.py`, `plan_v2.py`)
  when rebuilding — the rejected version stays reproducible as evidence.

## Mapping scenes to takes

- **Derive the scene list from the timed lyric file, never author it by index.** Scene
  concepts written against a hand-typed list drift out of step with the real lyric order at
  the first repeated or skipped line, and a hook lands on a concept that cannot sing it (a
  bedroom waking beat on *gonna be golden*, mouth closed). Build the rows from the
  lyric groups (`i`, `t0`, `t1`, `text`), attach each concept by matching the **line text**,
  and then assert mechanically that every row whose text contains the hook has singing
  language in its prompt. A hook take that does not open its mouth costs a reroll and is
  invisible in a duration check.
- **Assign one distinct take per slot.** Mapping each slot to "the line with the most
  overlap" silently reuses the same shot in adjacent slots — the same picture twice inside
  ten seconds, which reads as a mistake. Walk the slots in order, prefer candidates whose
  take is unused, and fall back to the least-used take only when every candidate is spent.
- **Give the intro a plate.** The first slot often has no lyric over it, so the overlap test
  returns nothing and the slot ships empty or borrows a scene take. Point it at a purpose-
  fired or archived establishing shot (an empty street in the video's world) and label it
  `intro` in the note.
- Print the assignment table (slot, window, take, source scene) before building segments —
  duplicates, empty slots and wrong-line hooks are all visible in that one table, and none
  of them are visible in the frame count.

## Verify and log

- **Assert the master's duration equals the track's.** ffprobe both and compare to the
  frame (`1080f @ 24 fps = 45.000 s`); count frames with `-count_frames`, do not trust
  `nb_frames` alone. A master that is longer than its song, or shorter by a slot, is the
  signature of a plan built on the wrong timeline.
- Verify the master with ffprobe for duration, frame count, and
  aspect ratio, and record its md5. GATE: master boundaries equal
  lyric times; spot-check frames at line starts; verify full-length
  alignment, not just the first 30 s.
- **Prove the master carries the SONG, not a take.** Transcribe the finished master's
  audio and check that the words at a few known times match the track's own grid. It is
  the cheapest way to catch a mux that silently used a generated take, a track that got
  rebuilt from the wrong slice, or an encode that dropped the audio bed — all of which
  look fine in a frame check.
- **Say out loud when the master is an upscale.** Under load the free tier drops takes to
  480p, and a volley fired over an hour often comes back all-480p. `scale=1280:720` in the
  builder then produces a 480p picture wearing a 720p filename, with no warning anywhere in
  the run. Probe one take, and if the volley is 480p, disclose it in the delivery line
  ("all takes are 480p; the master is a disclosed upscale") or queue for a 720p window.
  A scale filter that quietly papers over the source resolution is the same class of error as
  a caption track that silently stops early.
- Write `CUTLIST.md` with the active take per scene and its trim
  points. Log the master in `MUSIC_VIDEO_LEDGER.md` with its
  provenance manifest (scene/take/QC/rights).
- Deliver the master in chat as an attachment and announce it to
  `#wubu-mv-6a90e1`, disclosing flags and the honest lipsync limit:
  this pipeline maximizes the plausibility of mouth motion against
  the master; it has no audio-conditioned generation and must not
  claim phoneme-accurate lipsync.
- **Ship a size-checked delivery copy, and never claim a delivery you did not make.**
  A CRF-14 master is 25–50 MB and attachments that large silently fail to arrive;
  the user then gets a message describing a video they never received. Encode the
  delivery copy from the same cut (`-crf 25 -preset medium -movflags +faststart`,
  typical 8–15 MB), verify its duration and frame count with ffprobe, and quote the
  size and md5 in the message. One encode of the cut, two files: archive master and
  chat copy.
- **One video per message, alone.** A reply carrying a video plus a still or a contact
  sheet surfaces as the still and the user reports they were sent an image, not a video.
  Attach exactly one `MEDIA:` line to a video message and put the proof sheet in its own
  message afterwards.
- **A take the user has approved is KEEP.** Stop re-litigating identity or framing on
  frames they have already looked at — write the approval into the verdict file with the
  reason and move the judgement to structure, timing and what is missing. Reversing an
  approved take costs a rebuild and reads as arguing with the client.
