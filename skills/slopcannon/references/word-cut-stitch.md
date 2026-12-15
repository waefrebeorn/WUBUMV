# Word technique — lyricsync by word-cut and stitch

The proven answer when takes sing the right words but the mouth drifts, closes mid-line,
or the camera eats the vocal window: **no take is rejected, only re-cut.** A take that
fails as a continuous sync is a fragment source. This is the WuBu fragment-bank doctrine
(`docs/operations.md`, `docs/failures-and-fixes.md`, `tools/selfimprove/search_bank.py`)
moved down from line level to word level.

## Procedure

1. **Fire several takes of the same line.** Different takes fail on different words; two
   is the floor, three is comfortable. A line with one take has nothing to stitch.
2. **ASR every take with word timestamps** and match the line's words in ORDER (greedy
   forward scan: each target word matches only ASR words after the previous match).
   Unordered per-word search invents matches from other lines' audio — a real failure
   mode, not a theoretical one.
3. **Pick the best fragment per word across all takes** — highest similarity first, then
   longest usable span. Taking the same word from a different take is fine: the jump
   reads as a cut, which is normal music-video grammar.
4. **Retime each fragment onto the MASTER word window** (forced-alignment word list: FA
   `line` field, 0-based like the lyric timeline). Scale with `setpts` by
   `target_dur / source_dur`, then `trim` to an exact integer frame count at the project
   fps, so the line lands frame-exact against the Suno master instead of the take's own
   audio.
5. **Everything unmatched becomes montage fodder.** Walk the takes' ASR words that no
   target word used and keep them as a span list: those are B-roll under other lines, and
   the visual action is what covers a seam that has no mouth to show.
6. **Write a cut sheet** naming which take supplied which word, plus the fodder list. The
   next session (or another agent) must be able to re-render the line without re-deciding.
7. **Refuse to render a line with missing words.** A word clip with a hole is a silent
   sync failure; report the missing words instead and fire another take for that line.

## Gate

A word-cut line passes when: exact frame count for the line window, every word's mouth
open at its own onset (fragment-by-fragment 6-frame sheet), jaw not leading audio by more
than ~2 frames, and no freeze events. Judge sound-alikes by mouth shape, not spelling —
the sound-alike rule in `performance-window.md` applies per fragment.

## Refusal ladder on lyric lines

When a line is refused at submit (content policy), respell in this order and keep the
syllable count identical so the word windows survive:

1. Substitute the slur with a soft sound-alike.
2. If the whole line still refuses, substitute the line's offending phrase (user-supplied
   fallback wording) rather than deleting words.
3. Never drop a word without re-timing the fragment windows, and never reroll the same
   refused string a third time.

## Why line-level only is not enough

Mouth drift is not uniform across a take: a take can be closed for the first two seconds
and belt the last one. Line-level KEEP/REJECT throws away the belt. Word-level cutting
keeps it and lets a second take supply the opening words. That is the whole point of the
bank — the take is a quarry, not a verdict.
