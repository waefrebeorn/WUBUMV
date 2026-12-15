# Timing a cut to the song (line starts, karaoke, cuts)

## Two authorities, never one

Word identity comes from the lyric sheet. Word timing comes from the aligner run on the separated vocal stem: `large-v3-turbo` int8, beam 1, no VAD, `repetition_penalty 1.1`. Turbo mishears content ("glue" to "blew"); free-running ASR on the mix puts ~9/24 words inside their own window. Never let one authority decide both.

## Line starts come from the line's own first word

Rebuild the line timeline from the aligned words: line start = start of that line's first word. Do not read it from an already-shifted timeline file, because a timeline baked by a bad snap stays wrong however tight the new window is. A line pinned at 21.15 s while the word is sung at 20.34 s is this bug, and 0.8 s of it reads as "everything is mushed".

## Onset snapping must be bounded

Snapping every word to the strongest spectral-flux peak with a +/-0.40 s window moved 88% of words and looked convincing, but it jumps to the next syllable on legato lines (one line landed 1.81 s from any onset). Rules that hold:

- word start: snap within +/-0.12-0.20 s of the aligned time, never past the next word
- line start: snap within +/-0.12 s, otherwise keep the aligned time
- keep the sequence monotonic (`start >= prev_end + 0.01`)

Avoid the circular check: comparing snapped times against onsets detected from the same flux curve scores 0 ms median by construction. The honest check is end-to-end, cutting the stem at the line start and transcribing it, where a word must land within ~0.35 s of the cut point. A spoken tag such as "Let's go!" makes the first line fail that check honestly; that is a content offset, not a maths error.

## Karaoke builder needs a `line` field

`build_karaoke.py --words <json>` groups cues by `w["line"]`; a word file without it dies with `KeyError: 'line'`. Emit `{word, start, end, line}` and gate with `--check` (`cps>20=0 chars>42=0 dur_out_of_range=0 karaoke_missing=0`). `mvass build|check` enforces the same gate.

## Cuts land on line starts

One synced clip per line makes the planner's segment boundary the line start, so cut timing and karaoke timing share a single source and cannot drift apart. When a shot must span several lines, cut at line starts inside the phrase; never cut mid-word.

## Per-segment in-points

Support `src_in` on plan segments and pass it as `-ss` before `-i` in the segment render. Without it every reuse of a take starts at frame 0 and the reuse is obvious; with it, the same take at 0.0 / 0.55 / 1.10 / 1.65 / 2.20 s reads as different footage. Cap any (take, in-point) bucket at ~2 uses and rotate crops.

## Picture time-warp: the c11_tsm M7 map (the sanctioned sync repair)

Retiming the take's own performance onto the song is the house method; repainting or masking a mouth is not (see `references/hard-rules.md`, "The repair is a warp, never a repaint").

- **Build it from source:** `cd ~/wubu/repos/WUBUMV/tools/c11_tsm && gcc -O2 -std=c11 -Wall -Wextra -o c11_tsm.exe c11_tsm.c -lm` with gcc from `~/wubu/tools/mingw64/bin`. Usage: `c11_tsm m7 --in take.wav --out warped.wav --hits H0,H1,... --song S0,S1,... --alpha A --json report.json`; audio in/out is 16-bit PCM mono.
- **The report's per-gap `flag` is the gate:** `none`, `warn` (alpha 0.5–0.7), `hard` (<0.5). A hard gap must not be stretched — that span cuts away to a cover shot. Never relax the guard to make a line pass; a warp outside the usable band is a reject.
- **Trim to the take's own sung span before warping.** Feeding a whole ~5 s take against a ~2 s line puts alpha near 0.4, so every gap flags hard and nothing ever passes. Cut the take to first-word→last-word (+0.10 s head, +0.15 s tail), then warp that span; alpha lands near 1 and the guard clears.
- **Pair words by text, never by index.** Pairing take word *i* with song word *i* invents alphas (observed 0.28–0.94) and trips the guard on every line. Run `difflib.SequenceMatcher` over the two word lists and take only its matching blocks as hits; require at least two matched words and compute alpha across the matched span.
- **Match by word content anywhere in the song, not by line index.** A take that sings a hook phrase can fill *every* occurrence of that phrase — a chorus repeated ten or eleven times multiplies usable footage by that count. Greedy longest-block cover over the song's word list, then merge adjacent placements from the same take into one long hold instead of cutting between them.
- **Transcribe the whole castable inventory first.** Warping needs `{w,t0,t1}` per word for every take; a cache holding word timings for only a handful of takes silently produces zero warps and looks like a matching bug.
- **Apply the map to the picture:** turn the hit/song pairs into a piecewise-linear `setpts` expression — `expr := if(lt(T,a2), b1+(T-a1)*slope, <next hold>)`, substituting `T := (PTS*TB)` — then `setpts='(expr)/TB'`, `fps=24` after it, trimmed to the hold length. Piecewise-linear keeps every hit where the song puts it while stretching only the gaps between them.
- **Only warp a take onto words it actually sang.** A hold built by warping a take onto a line it never performed is the mouth-lie in a new costume.
- **Report the guard as numbers:** how many holds passed, their alpha range, how many lines fell back to covers, and which ones — never "warping applied" without the verdicts.
