# The word-sync text layer — use the repo's tools, not a hand-rolled ASS

WUBUMV already ships this layer. Do not retype `\k` values by hand; run the tools.

## The clock (non-negotiable)

`visual-mv-forms/SKILL.md` rule 1: **song is tempo gospel.** `track.mp3` is the sole
timing authority; every word, cut and graphic lands on a measured song time. **Nothing
syncs to a take's generated audio.** A caption layer timed off the model's invented
speech is a random clock and will not survive assembly.

Order: measure the song → build `SONG_WORDS.json` → place takes against that grid →
burn type from the same grid.

## Tools that already exist

| tool | job | call |
|---|---|---|
| `tools/tempo-energy/analyze_tempo_energy.py` | tempo, period, phase, energy | set `PROJ`/`WAV`, run |
| `tools/lyrics/scripts/build_grid.py` | word grid, multi-ASR | per-project copy, edit `LINES` |
| `tools/visual-forms/kinetic_ass.py` | words JSON → kinetic ASS | `--words SONG_WORDS.json --preset HIGHLIGHT --out k.ass` |

`kinetic_ass.py` presets: SLAM, CASCADE, HIGHLIGHT (default lyrical treatment), STACK,
MIXED. Emits a dim full line, the active word popping in CADMIUM, and a palette accent
bar. PlayRes 1280×720, Noto Sans. Palette: COBALT #1B3FD1, VERMILION #E23A1B, CADMIUM
#FFC61E, BONE #F4EEDC, INK #141414, FOREST #1E4D33 — use theirs, not a hand-picked yellow.

**Every word in the JSON needs a `line` index.** Without it the tool infers lines from
timing gaps and can merge a whole verse into three giant captions — 78 words came back
as "3 lines" until each word carried `line: <i>`, which produced the 18 real lines. The
line index is also what makes the block boundaries match the song's actual lines.

## Lyric timing method (from `tools/lyrics/README.md`)

- faster-whisper `large-v3-turbo`, int8, cpu_threads=2, `language="en"`,
  `condition_on_previous_text=False`, `beam_size=1`, `repetition_penalty=1.1`,
  **`vad_filter=False`**. VAD is fatal on singing: it deletes sung phrases as silence
  (measured here — track02 collapsed to 6 lines with VAD on).
- Text authority is the lyric sheet, always. Time authority is **forced alignment of that
  sheet onto the song** (next section); ASR is a screening tool and a line-window finder,
  never the clock. Stem onsets run 0.3–1.1 s earlier than mix.
- Repetitive hooks need `no_repeat_ngram_size=0` or the repeats vanish.
- HAND ASR A NUMPY ARRAY, NOT A PATH. On this box `model.transcribe("file.wav")` dies in
  PyAV with `TypeError: open() got an unexpected keyword argument 'metadata_errors'`.
  Decode to 16 kHz mono float32 yourself and pass the array:
  `ffmpeg -i x.mp4 -ac 1 -ar 16000 -f s16le -` → `np.frombuffer(raw, int16)/32768.0`.

## When the audio bed is an excerpt, not the whole song

Series clips often carry three 15 s slices of a longer track (start / mid / end), and
concatenating them gives a bed that jumps at every seam — the lyric order does not run
continuously across 15 s and 30 s. Do not fake continuity in the captions:

1. Transcribe the bed once; treat its line spans as the only real times.
2. Match each ASR line to a sheet line by similarity across the WHOLE sheet, then
   enforce monotonic order with high-confidence matches (ratio ≥ ~0.7) as anchors and
   fill the gaps between them.
3. Lay the chosen sheet line's words EVENLY inside that measured line span and tag each
   word `src:"sheet"` / interpolated, so a later pass can see which times are estimates.
4. Say it plainly in the delivery: text is sheet-accurate, section order across seams is
   approximate by construction. Never invent word times for a section the bed never
   contains.

A DP alignment that maximises total similarity over the whole sequence drifts badly on
garbled chant — a strong hook line (ratio 1.0) gets sacrificed to keep the walk cheap.
Anchor-first, fill-between beats free alignment.

## Forced alignment — the clock the playbook requires

`musicvideo/tools/forced_align.py` aligns the sheet's own words onto the audio with a CTC
forced aligner (`torchaudio.pipelines.MMS_FA`, wav2vec2). Text comes from the sheet; only
the times are measured. Run it on the **Demucs vocal stem**, not the mix —
`python -m demucs --two-stems=vocals -n htdemucs -o stems track.ogg` — because drums and
music smear the boundaries.

Traps that cost a run each:

- **Search windows must not overlap.** Pad each line window but clamp it to the previous
  line's end; overlapping windows let one line borrow its neighbour's audio and produce
  words that run backwards. Clamp monotonic afterwards anyway (each word start ≥ previous
  end, minimum span) and re-check the count of non-monotonic words is 0.
- **A repeated chorus is one sheet line and two sung passes.** Group cues by contiguous
  runs in time, not by `line` id, or the second pass is dropped or duplicated.
- `torchaudio.load` in ≥2.11 wants torchcodec. Read the 16 kHz WAV with the stdlib
  `wave` module + numpy and `torch.from_numpy` instead of installing anything.

Line-start offsets should land within ~1.3 s of the sheet's own line times; bigger
misses mean the alignment found the wrong region, not that the sheet is wrong.

## Karaoke gate — count the violations before the encode

A caption layer is not karaoke because it is burned in. `musicvideo/tools/build_karaoke.py`
builds per-word `\k` from the aligned word times and its `--check` mode counts offences
against the house numbers:

| check | limit |
|---|---|
| reading speed | 17 CPS target, **20 hard ceiling** |
| line length | ~32 chars norm, **42 max**, max 2 lines |
| cue duration | **0.83–7.0 s** |
| highlight lead | **2–4 frames** (83 ms) ahead of the voice |
| per-word highlight | one `\k` per word, none missing |

A layer labelled "burned-in karaoke" audited at zero `\k` tags, 8 cues over 42 chars and a
7.4 s cue — check the file, not the label. `--check` prints `cps>20 / chars>42 /
dur_out_of_range / karaoke_missing` counts; deliver only at 0/0/0/0.

## Burning

Run ffmpeg with the ASS path RELATIVE to the working directory:

`ffmpeg -i take.mp4 -vf "ass=kinetic.ass" -c:a copy out.mp4` (cwd = the project's work dir)

libass scales PlayRes to the clip, so 864×480 footage takes a 1280×720 grid without
re-laying out. Never interpolate an absolute path into the filter on Windows: the drive
colon ends the `ass` filter's argument and ffmpeg dies with
`Unable to parse "original_size" option value …` while naming the file as if it were an
image size. Either run from the directory or escape the colon (`ass='C\:/p/k.ass'`).

SET THE FONT SIZE, THEN LOOK AT A FRAME. `kinetic_ass.py` defaults to 54 px at
1280×720 with `WrapStyle: 2` (no wrapping) and positions each word with `\pos`,
so a long line runs off the right edge and sits half out of the bottom of the
frame — the text is correct and unreadable. Pass `--fontsize 40` (and drop to 34
for very long lines), burn, then pull a frame at a word onset and check both
edges and the bottom margin before calling the layer done. Bigger is not better
here: the caption only has to stay legible over a white shirt.

## What this replaced

A hand-built karaoke layer timed to the take's own audio (`\k38 Gonna \k40 be, ...`).
It burned correctly, looked right, and was still worthless: the take's speech is
invented, the song's is not. Sync to the song or don't call it sync.

