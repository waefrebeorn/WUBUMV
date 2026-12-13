# GitHub — ffmpeg-karaoke-animated-text SKILL.md (josiahsiegel/claude-plugin-marketplace)

Source: https://github.com/josiahsiegel/claude-plugin-marketplace/blob/HEAD/plugins/ffmpeg-effects/skills/ffmpeg-karaoke-animated-text/SKILL.md — fetched as the raw file from raw.githubusercontent.com, saved in full as page.txt in this folder.

## WHAT THIS IS

A skill file written for an AI coding assistant, from a public plugin marketplace repo [PUBLISHED]. It is a compact working reference for two jobs: karaoke subtitles that highlight each word or syllable as it is sung, and animated text overlays (scrolling credits, typewriter reveals, bouncing/fading text, countdowns, lower thirds). It covers both tools that do this work — ASS subtitle files rendered through libass, and ffmpeg's own `drawtext` filter — and its main value is that it states plainly which tool fits which job, gives copy-paste commands and an ASS skeleton, and warns about the one mistake that breaks everything: the three different time units the two systems use.

## THE USEFUL CONTENT

**Pick the tool by the job** [PUBLISHED]. ASS is the right tool for word/syllable karaoke highlighting (it has native timing tags), styled subtitles with outline/glow/rotation, and per-word kinetic captions where rotation or scale is wanted. `drawtext` is better for simple overlay text, timecode/frame-number/metadata text (built-in variable expansion), and scrolling credits or news tickers (position is a plain expression). Rotation is ASS-only — drawtext does not rotate text natively.

**The time-unit trap — the single most valuable thing in the file** [PUBLISHED]:
- ASS karaoke tags count **centiseconds** (1/100 s): `{\k50}` = 0.5 s, `{\kf100}` = 1.0 s, `{\ko25}` = 0.25 s. Conversion: seconds × 100.
- ASS animation tags count **milliseconds**: `\t(0,500,...)` animates over 0–500 ms, `\fad(200,300)` fades 200 ms in / 300 ms out, `\move(x1,y1,x2,y2,t1,t2)` times are ms. Conversion: seconds × 1000.
- ffmpeg drawtext expressions count **seconds**: `t`, `enable='between(t,0,3)'`, `alpha='min(1,t/2)'`.
- The file shows the classic bug: `{\k100\t(0,100,...)}` — the `\k100` is 1 second but the `\t(0,100)` is 0.1 seconds. Matched correctly it is `{\k100\t(0,1000,...)}`.

**Karaoke tags** [PUBLISHED]: `\k` highlights a syllable/word instantly at its moment; `\kf` sweeps the highlight across it over its duration (the smooth karaoke fill); `\ko` shows the outline first and fills at the moment. In the Dialogue line, each word carries its own tag with its own duration, e.g. `{\k50}Twinkle {\k50}twinkle {\k50}little {\k50}star`. The style's PrimaryColour is the sung colour and SecondaryColour the not-yet-sung colour — in the skeleton, white primary, red secondary (`&H000000FF` — ASS colours are &HAABBGGRR, blue-green-red order), bold Arial 72, outline 3, alignment 2 (bottom centre).

**The burn command** [PUBLISHED]:

```
ffmpeg -i input.mp4 -vf "ass=karaoke.ass" -c:v libx264 -crf 18 -c:a copy output.mp4
```

**drawtext one-liners worth keeping** [PUBLISHED]:
- Fade in over 2 s: `drawtext=text='Title':alpha='min(1,t/2)'` (centre with `x=(w-tw)/2:y=(h-th)/2`)
- Bounce: `y='h/2+50*sin(t*5)'`
- Text moving across: `x='w-mod(t*100,w+tw)'`
- Scrolling credits at 80 px/s: `drawtext=textfile=credits.txt:y=h-80*t`
- Typewriter: stagger several drawtext layers, each switched on with `enable='gte(t,...)'`

**Workflow the file prescribes** [PUBLISHED]: choose ASS or drawtext first; verify timing units before writing any tag; ffprobe the input for duration/frame rate/resolution; set output encoding explicitly (`-c:v libx264 -crf 18`, audio copy only when compatible); test-render a short section with `-ss`/`-t` before a full render; check readability — karaoke should track words within about 30 ms, and scrolling credits must move slowly enough to read.

## WHAT IT MEANS FOR MAKING

This is the missing companion to the ASS karaoke tutorial that could not be retrieved earlier in this queue (SOURCES #529): where that page's body stayed walled off, this file gives the working syntax directly. Three things transfer straight into the house caption work. First, the `\kf` sweep with per-word centisecond durations is exactly the mechanism behind the word-by-word caption style already built from the DEV.to pipeline (SOURCES #533) — that pipeline generates one Dialogue event per word; this file shows the other route, one event per line with `\k` tags inside it, which is the format hand-authored karaoke files use. Second, the centiseconds-vs-milliseconds warning is a real bug class: any generated ASS that mixes `\k` timing with `\t` animation (word pops, scale pulses on the sung word) will be off by 10× on one of the two unless the units are kept straight. Third, the drawtext recipes cover the non-subtitle text jobs — credit rolls, tickers, timers — in single filters with no subtitle file at all, which suits one-off overlays where authoring an ASS file is overhead.

## FLAGS

- This SKILL.md is an index, not the full method [PUBLISHED]: the deep material lives in three sibling files it points to — `references/karaoke-ass-patterns.md` (per-character timing, BPM timing, neon/gradient styles), `references/drawtext-animation-recipes.md` (spring/elastic formulas, typewriter, lower thirds, countdowns), and `references/scrolling-credits-and-expressions.md` — plus related skill files. None of those were fetched in this pass, so claims about what they contain rest on this file's own descriptions.
- The file opens with an unrelated "Windows file path requirements" section (marketplace template boilerplate about backslashes) that has nothing to do with ffmpeg [PUBLISHED] — noise in the source, ignored above.
- Everything here is the skill author's stated practice [PUBLISHED]; no command was re-run for this distill, and the ~30 ms karaoke tracking figure is the file's own readability guideline, not a measurement made here.
- Fetched from the repo's HEAD on 2026-12-05; the file can change upstream without notice.
