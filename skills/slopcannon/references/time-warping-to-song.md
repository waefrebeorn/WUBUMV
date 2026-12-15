# Time-warping takes onto the song (the sync method that ships)

Takes carry their own audio, so their mouths articulate that audio, not the master. The house answer is
the one our own notes state: prompt-steering plus **post-hoc picture warping** — keep each sung hit,
stretch the gaps between hits so the hits land on the song's word onsets. Mouth repaint is not part of
this path.

## Build the tool

```
cd ~/wubu/repos/WUBUMV/tools/c11_tsm
export PATH="/c/Users/eman5/wubu/tools/mingw64/bin:$PATH"
gcc -O2 -std=c11 -Wall -Wextra -o c11_tsm.exe c11_tsm.c -lm
```

M7 keeps each hit window (±25 ms) sample-identical and stretches every inter-hit gap to land the hit on
the song-grid onset (Driedger/Müller/Ewert gap DSP). Audio form:

```
c11_tsm m7 --in IN.wav --out OUT.wav --hits H0,H1,... --song S0,S1,... --alpha A \
           [--words W0,W1,...] [--guard 0.5] [--opguard 0.7] [--json report.json]
```

## Apply the same map to the picture

The breakpoints are a plain time→time table: `(take word onset → song word onset)`, plus a head point
`(0,0)`. Turn it into one piecewise-linear `setpts` expression and let ffmpeg do the retime — no frame
surgery, no per-gap stitching:

```
expr = last_out_time
for each pair (a1,b1),(a2,b2) walking backwards:
    slope = (b2-b1)/(a2-a1)
    expr  = f"if(lt(T,{a2}),({b1}+(T-{a1})*{slope}),{expr})"
-vf "setpts='({expr with T -> (PTS*TB)})/TB',fps=24,scale=1280:720:..."
```

Keep the table monotonic (drop breakpoints closer than ~0.02 s, clamp each output time to ≥ the previous)
or ffmpeg produces duplicated/reversed frames.

## The squeeze guard is the take selector

A gap with alpha < 0.5 is refused (`--json` reports `flag: hard`); alpha in [0.5,0.7) is `warn`. Treat a
HARD flag as "this take cannot carry this line": try another take, and if none passes, cover the span
with action — never force the stretch and never substitute a repainted mouth.

## Pitfalls that each cost a whole pass

- **Squeezing the whole take into a line fails by construction.** A 5 s take into a 2 s line is alpha
  ≈ 0.4, so every gap trips the guard and nothing passes. Trim to the take's own sung span first
  (first sung word − 0.1 s → last sung word + 0.2 s), then warp that span onto the line; alpha lands
  near 1 and the guard passes.
- **Index pairing invents alphas.** Pairing take word *i* to song word *i* when the counts differ
  produced alpha 0.28–0.94 and a hard flag on every line. Pair by text instead:
  `difflib.SequenceMatcher` over the two word lists, use only the matching blocks as hits, and compute
  alpha over the matched span.
- **Only takes that actually sing the line can be warped.** Score candidates by word overlap of the
  take's ASR against the line text (≥0.45). Whole-transcript similarity is too strict — a take sings
  part of a line, so the ratio stays low and every line looks unmatched.
- **Transcribe the whole castable bank first** (`work/qc_g1/asr_words/<take>.json`). A 9-take ASR cache
  silently caps the warp at 9 takes and reads like a guard failure.

## Line starts come before any warp

Derive lyric line starts from the ASR backbone (large-v3-turbo on the separated vocal stem) mapped
through the lyric sheet, then snap at most ±0.12 s to a vocal onset. Free ±0.4 s onset snapping grabs
the NEXT syllable ("Pray," moved 20.34 → 21.15) and every cut and karaoke cue downstream inherits the
error; the user hears it as everything being mushy.

## Report honestly

State how many lines actually warped and why the rest did not (guard refusal, no matching take). A cut
with nine warped lines and action covers over the rest is defensible; a cut that claims full sync
without the numbers is not.

## Per-word map renderer (frame-level) — when a map is built, not a c11 call

The cap is [0.50, 2.00] on every instantaneous slope. Two measured facts decide whether a
take can be warped at all, and both were learned by watching the gate refuse:

- **A single slope per phrase never holds interior words.** Fitting one constant slope to
  matched whole-line takes left interior-word errors at median 335 ms / p95 1248 ms — only
  4 of 28 lines inside a 125 ms band. Landmarks are (take word onset → song word onset)
  pairs; interpolate monotonically between them, never fit one ramp to a phrase.
- **Extend past the first and last landmark at slope 1.0.** The lead-in and trail-out of a
  take is silence: play it at real time. Extrapolating the phrase's average slope into that
  silence produced slopes of 0.42–2.92 and failed 23 of 26 banked takes at the cap gate.
  Silence at 1.0× is inside the cap by construction and is what the footage actually shows.
- **The slope histogram is the blocking gate.** Print min / max / mean and the count out
  of cap before encoding and refuse the render if the count is non-zero. A take that needs
  more than 2× anywhere is a different take or a re-cut at a pause — never a harder warp.

Render recipe (24 fps, exact frames):

1. decode the take once at 24 fps to a numbered PNG sequence, scaled/padded to 1280×720;
2. for each output frame `i`, `t_song = win0 + i/24`, map it to take time through the
   landmark map, and take frame `round(t_take*24)` of the sequence;
3. materialise the chosen frames as a contiguous numbered sequence (hardlink repeats) and
   encode with `-framerate 24 -i s_%05d.png -frames:v N -fps_mode cfr -r 24`. Do NOT use
   the concat demuxer with per-frame `duration` lines — it exits non-zero on this ffmpeg
   build while the numbered sequence works;
4. assert output frames == `round((win1-win0)*24)` and print the histogram again.

A take whose word json is empty (0 bytes or zero words, or a 2-frame stub) is not a
candidate: check the file is non-empty BEFORE building landmarks, or the coverage report
reads as an empty bank instead of a dead indexer.
