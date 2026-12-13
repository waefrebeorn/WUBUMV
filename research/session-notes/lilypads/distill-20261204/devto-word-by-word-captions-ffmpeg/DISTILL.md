# DISTILL — Word-by-word captions with Python and ffmpeg (DEV.to tutorial)

Source: https://dev.to/prime619/word-by-word-captions-with-python-and-ffmpeg-no-capcut-watermark-10a — author "prime619"; the linked script repo is `philippprimisser-max/whisper-word-captions` (MIT licence) [PUBLISHED].

## WHAT THIS IS

A short tutorial for making the "current word lights up as it is spoken" caption style locally, offline, with no CapCut account and no watermark [PUBLISHED]. One command does the whole job:

```
python wordcaptions.py clip.mp4
# -> clip_captioned.mp4  and  clip.ass
```

The pipeline has three pieces: transcribe with word-level timings, group the words into short captions, then write an ASS subtitle file with one event per word and burn it into the video with ffmpeg [PUBLISHED].

## THE USEFUL CONTENT

**Step 1 — word timings.** Use faster-whisper with `word_timestamps=True` so every word gets its own start and end time [PUBLISHED].

**Step 2 — grouping.** Group words into captions of at most 3 words by default; also break a group after sentence punctuation (`.?!`) or after a pause longer than 0.6 s [PUBLISHED].

**Step 3 — the ASS trick (the core of the method).** ASS style overrides sit inside curly braces in the text: `\c` changes colour (ASS colour format is `&HAABBGGRR` — alpha, blue, green, red, so the default highlight `#FFD400` is written `&H0000D4FF`), `\fscx`/`\fscy` scale the text, `\r` resets to the base style [PUBLISHED]. For each word in a group, write one Dialogue event that shows the WHOLE group, with only the current word wrapped in the highlight tags. A three-word group becomes three events:

```
Dialogue: 0,0:00:03.20,0:00:03.52,Word,,0,0,0,,{\c&H0000D4FF\fscx115\fscy115}THAT{\r} ALL MEN
Dialogue: 0,0:00:03.52,0:00:03.68,Word,,0,0,0,,THAT {\c&H0000D4FF\fscx115\fscy115}ALL{\r} MEN
Dialogue: 0,0:00:03.68,0:00:03.90,Word,,0,0,0,,THAT ALL {\c&H0000D4FF\fscx115\fscy115}MEN{\r}
```

Each event ends when the next word starts, so nothing flickers during short pauses and the viewer always sees the full caption with one word lit [PUBLISHED]. The generating loop, verbatim from the article:

```python
for group in groups:
    texts = [escape_ass(w.text.upper()) for w in group]
    for i, w in enumerate(group):
        end = group[i + 1].start if i + 1 < len(group) else max(w.end, w.start + 0.05)
        parts = []
        for j, t in enumerate(texts):
            if j == i:
                parts.append(f"{{\\c{hl}\\fscx115\\fscy115}}{t}{{\\r}}")
            else:
                parts.append(t)
        events.append(f"Dialogue: 0,{ass_time(w.start)},{ass_time(end)},Word,,0,0,0,,{' '.join(parts)}")
```

Words are uppercased before writing (`w.text.upper()` in the code) [PUBLISHED]. Header sizing: `PlayResX`/`PlayResY` in the .ass header match the video's own size, so one file works for 1080×1920 vertical and for landscape; font size is a percentage of the shorter side (6.5% by default), with extra bottom margin so captions sit above the like/comment buttons [PUBLISHED].

**Step 4 — burn in with ffmpeg (verbatim):**

```
ffmpeg -i clip.mp4 -vf "subtitles=clip.ass" -c:v libx264 -crf 20 -c:a copy clip_captioned.mp4
```

Audio is copied; the video is re-encoded once [PUBLISHED]. With a non-system font, pass a fonts directory: `-vf "subtitles=clip.ass:fontsdir=./fonts"` [PUBLISHED]. Paths with backslashes or drive letters need escaping for the filter (`C:\…` → `C\:/…`); the script does this itself [PUBLISHED].

**Fixing words without re-transcribing.** The .ass is plain text: open it, correct the names/jargon Whisper got wrong, then re-burn only:

```
python wordcaptions.py clip.mp4 --render-only
```

That takes seconds because Whisper does not run again [PUBLISHED]. `--srt` also writes a plain subtitle file for platforms that take an upload (e.g. YouTube's form) [PUBLISHED].

**Install (verbatim):** needs Python 3.10–3.13 and ffmpeg with libass (common builds include it) [PUBLISHED].

```
# Windows: winget install Gyan.FFmpeg
# macOS:   brew install ffmpeg
# Debian:  sudo apt install ffmpeg
git clone https://github.com/philippprimisser-max/whisper-word-captions
cd whisper-word-captions
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

**Defaults and measured behaviour [PUBLISHED, author's own tests]:**
- Default model `--model small` (~490 MB download on first run), chosen because it is better for non-English than `base`; default highlight colour `#FFD400`.
- `requirements.txt` pins `av<19` because PyAV 19 broke faster-whisper 1.2.1 on a fresh install in October 2026.
- `--threads` is capped at 4 for a reason: in the author's gap checker (`base`, int8, 5 clips × 3 runs, 9 Oct 2026), 8 threads produced timing gaps in 13 of 15 runs (longest 60.5 s), 4 threads in 1 of 15 (longest 28 s), 1 thread in 1 of 15 (longest 6 s); float32 at 8 threads was 0 of 15. Fewer threads reduce the gaps; they do not remove them — check the .ass (a companion `faster-whisper-gap-check` tool exists).
- Speed: a 15-second 1080×1920 clip took 6.1–6.7 s end to end with `small` on an 8-core Linux server (model load + transcription + burn, two runs, model already downloaded).

## WHAT IT MEANS FOR MAKING

This is a complete, free, CPU-feasible recipe for the exact word-by-word burned-in caption style that carries the plot in so much of the short-form corpus this research programme studies — the style previously only available through CapCut or paid web tools, with watermarks. Because the caption layer stays a plain-text .ass file until the burn, captions can be corrected, restyled (colour, scale pop at 115%), and re-rendered in seconds without touching the video or re-running speech recognition. The grouping rules (max 3 words, break on punctuation and on pauses over 0.6 s) are a ready-made readability spec, and the 6.5%-of-shorter-side font sizing with raised bottom margin is a ready-made vertical-video layout spec [INFERRED: these transfer directly to any short-form caption workflow, not just this script].

## FLAGS

- Single-author tutorial; the script, timings, and benchmark are the author's own, not independently verified here [PUBLISHED as his report; not MEASURED by us].
- The benchmark clip is the repo's own test audio (a LibriVox Gettysburg Address recording) — clean read speech, not noisy generated-video audio; real-world timings and word accuracy will differ [INFERRED].
- The multi-thread timing-gap problem is documented but not solved by the tool; the article itself says to check the .ass [PUBLISHED].
- The article is marked AI-assisted for wording; the author states the script was tested and the timings are from his own server [PUBLISHED].
