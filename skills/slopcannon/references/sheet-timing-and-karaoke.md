# Word timing and burned-in karaoke

Both the cut and the captions read from one file: the per-word timeline of the true
lyric sheet on the real audio. Get that file honest and everything downstream lands;
fake it and every cut looks arbitrary no matter how the plan is tuned.

## Timing law

- **Word times come from forced alignment of the sheet onto the audio, never from
  spreading each line's words evenly across the line's span.** Even spreading fabricates
  onsets: every word gets an identical duration (e.g. 0.58 s), so cuts and karaoke
  highlights land on times nobody sings. The tell is a lyric grid where every word inside
  a line is the same length — rebuild it, do not tune around it.
- ASR supplies line windows and screening text only. It is never the clock and never the
  text authority.
- **Align against the vocal stem.** Separate the song first (Demucs `--two-stems=vocals`,
  CPU is fine), align on `vocals.wav`, and judge sync on the stem too — drums and bass
  hide mouth errors and blur word boundaries.
- The sheet may list a repeated chorus once while the audio sings it twice. Build cue and
  scene groups from **contiguous runs in time**, never by line id, or the repeat collapses
  into the first instance.

## Forced alignment with torchaudio MMS_FA (CPU, free)

```bash
python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
python -m demucs --two-stems=vocals -n htdemucs -o work/stems track.ogg
python tools/forced_align.py --audio work/stems/htdemucs/track/vocals.wav \
    --lines work/official_lines.json --out work/SONG_WORDS.json --md LYRIC_TIMELINE.md
```

Model download is ~1.2 GB on first `get_model()`; the alignment itself is seconds.

Traps, each one cost a run:

- `aligner(emission, tokens)` returns **TokenSpan objects**, not tuples — read `.start`,
  `.end`, `.score`. Indexing `span[0][0]` raises `TypeError: 'TokenSpan' object is not
  subscriptable`.
- torchaudio ≥ 2.11 no longer decodes on its own: `torchaudio.load()` demands TorchCodec.
  Skip it — read the WAV with stdlib `wave` + `numpy.frombuffer` and build the tensor.
- Per-line search windows must be **non-overlapping**: `lo = max(prev_hi, t0 - pad)`,
  `hi = min(next_line_t0, t1 + pad)`. Overlapping pads let one line's words be placed
  inside its neighbour's audio, which then runs the timeline backwards.
- Clamp the result monotonic afterwards (start ≥ previous end, minimum ~0.06 s per word,
  end ≤ next start). Non-monotonic word times break both the plan and the ASS.
- Low mean CTC score is normal: short function words ("I", "a", "the") score near zero and
  drag the average down. Judge the alignment by whether each line's run lands on the
  sheet's own `t0`, not by the mean.
- **A line window must fit CTC or the whole run dies.** The aligner needs at least one
  frame per token plus a blank between repeated tokens (~50 fps emission): a window
  shorter than `tokens/50 + margin` seconds raises "targets length is too long for
  CTC" and aborts every remaining line. Enforce a minimum window when building line
  windows (interpolate unanchored lines between substantial anchors by token share —
  never default them to a fixed 0.5 s), and keep a tool-level backstop: retry with an
  expanded window, then even interpolation flagged score 0.0, instead of crashing.
- **Check screen density before aligning.** Demucs artifacts can starve or garble dense
  rap verses in stem ASR while the full-mix ASR tracks cleanly (or vice versa). Compare
  words per 10 s between stem ASR and full-mix ASR; build line windows from the denser
  screen, and still run the forced alignment itself on the vocal-stem audio.

## Snapping onsets onto the vocal (alignment is a neighbourhood, not an attack)

Even a good CTC alignment puts a word *near* its attack; the start can sit 0.3–0.5 s early,
and line-initial words often land in the silence before the phrase. Fix it with a second pass
that moves each onset onto measured energy rather than trusting the aligner:

1. Compute a log-magnitude **spectral-flux onset envelope** on the isolated vocal stem
   (10 ms hop, 1024-pt FFT, positive differences only, normalised). `c11_superflux` does
   this in the repo; a numpy loop is ~50 lines and fast enough for a 3-minute song.
2. Also compute a smoothed RMS activity curve on the same frame grid. Score candidates as
   `flux * (0.35 + 0.65 * activity)` so a consonant in silence cannot win.
3. For each word take the arg-max inside `[start - 0.40, start + 0.40]`, bounded by the
   previous word's end. Clamp monotonic, minimum ~0.06 s per word.
4. Rebuild karaoke and the plan from the snapped file — not from the raw alignment.

Expect most words to move (88% on a real track). A word with no attack inside the window is
a legato syllable; leave it where it is rather than dragging it to a neighbour.

## Verifying alignment (do not use short-clip ASR)

- **Transcribing a 0.2–0.6 s clip proves nothing.** Whisper hallucinates on fragments
  ("thanks for watching", "obey me") and the hit rate collapses regardless of whether the
  alignment is good. Two checks that do mean something:
  - *Phrase check*: transcribe each 2–4 s phrase window and compare to its sheet text.
  - *Energy check*: a word window on the vocal stem should carry more RMS than the gap that
    follows it.
- **The decisive artefact is a picture**: render a vocal-stem spectrogram for a 20–25 s span
  and draw a vertical line at every onset. A line sitting on the left edge of a bright burst
  is correct; a line in a gap or mid-burst is wrong. Look at it before claiming sync.
- Keep the word list that produced the winning sync (sheet spelling, snapped times) and
  rebuild karaoke from it, so the caption cannot drift away from the cut.

## Karaoke ceilings (counted, not eyeballed)

| check | limit |
|---|---|
| reading speed | 17 CPS target, **20 CPS hard ceiling** |
| line length | ~32 chars norm, **42 absolute max**, max 2 lines |
| cue duration | **0.83 s – 7.0 s** |
| highlight lead | 50–100 ms = 2–4 frames at 24 fps |
| per-word timing | `{\k<centiseconds>}` on every cue |

- A cue that would exceed 20 CPS is **split at a clause**, never sped up. Split until it
  passes even if the pieces run shorter than the cue minimum; readability wins.
- **A caption file with no `\k` tags is a line subtitle, not karaoke.** Check before
  claiming karaoke in a status message. A 31-cue file shipped as "burned-in karaoke" with
  zero `\k` tags and 8 cues over 42 characters because nobody counted.
- Validate with a counter before the master encode, the way warp samples are counted:

```bash
python tools/build_karaoke.py --words work/SONG_WORDS.json --out work/karaoke.ass
python tools/build_karaoke.py --check work/karaoke.ass
# want: cps>20=0 chars>42=0 dur_out_of_range=0 karaoke_missing=0
```

- ASS times are centiseconds, and the style block must carry every field including
  Layer — a missing field stacks all captions into one pile.
