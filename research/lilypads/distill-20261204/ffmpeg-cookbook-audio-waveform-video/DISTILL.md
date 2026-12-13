# Distill — FFmpeg Cookbook: "Audio Waveform Images and Videos with FFmpeg"

Source: https://ffmpeg-cookbook.com/en/articles/audio-waveform-video/ (published 2026-09-02 [PUBLISHED]; fetched in full via browser.open, page text saved as page.txt in this folder)

## WHAT THIS IS

A recipe page from FFmpeg Cookbook showing how to turn an audio file into pictures of its sound — a still waveform, a moving waveform video, a spectrogram (frequency over time, shown as colour), or equaliser-style frequency bars — using FFmpeg alone, with no other tool [PUBLISHED]. The stated uses are uploading a podcast episode to YouTube, posting a music clip on social media, and making waveform thumbnails [PUBLISHED]. Four filters do all the work, and the page gives a ready-to-run command for each, plus a small measured table of render times and file sizes.

## THE USEFUL CONTENT

Pick the filter by the output you want [PUBLISHED]:

| You want | Filter | Output |
|---|---|---|
| A static waveform of the whole file | `showwavespic` | one PNG |
| A waveform that moves with playback | `showwaves` | video |
| Frequency content, still / moving | `showspectrumpic` / `showspectrum` | PNG / video |
| Frequency bars (equaliser look) | `showfreqs` | video |

**Static waveform (whole track in one image):**

```
ffmpeg -i input.mp3 -filter_complex "showwavespic=s=1920x480" -frames:v 1 waveform.png
```

`-frames:v 1` means "output one frame"; `showwavespic` only outputs one frame anyway [PUBLISHED]. The background is transparent (RGBA) [PUBLISHED].

Colour and split channels — `colors` takes a hex code or a colour name; `split_channels=1` draws the two stereo channels one above the other, colours separated by `|` [PUBLISHED]:

```
ffmpeg -i input.mp3 -filter_complex "showwavespic=s=1920x480:colors=#00d4aa" -frames:v 1 waveform.png
ffmpeg -i input.mp3 -filter_complex "showwavespic=s=1920x480:split_channels=1:colors=#00d4aa|#ff6b6b" -frames:v 1 waveform.png
```

Solid background (needed when transparency is a problem, e.g. social media): make a background with the `color` source and put the waveform on it with `overlay` [PUBLISHED]:

```
ffmpeg -i input.mp3 -filter_complex "color=c=#0f1117:s=1920x480[bg];[0:a]showwavespic=s=1920x480:colors=#00d4aa[fg];[bg][fg]overlay=format=auto" -frames:v 1 waveform.png
```

Appearance options for `showwavespic` [PUBLISHED]:

- `scale` — `lin` (default) / `log` / `sqrt` / `cbrt`. Quiet sound such as speech is easier to see with `sqrt` or `log`.
- `draw` — `scale` (default) paints areas where channels overlap more strongly; `full` paints everything in the given colour. The waveform shape does not change.
- `filter` — `average` (default) / `peak`: when several samples fall on one pixel, use their average or their peak.

```
ffmpeg -i input.mp3 -filter_complex "showwavespic=s=1920x480:draw=full" -frames:v 1 waveform.png
```

**Animated waveform video (`showwaves`):**

```
ffmpeg -i input.mp3 -filter_complex "[0:a]showwaves=s=1280x720:mode=cline:rate=30:colors=#00d4aa,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -c:a aac -shortest output.mp4
```

- `mode=cline` — filled in, the same above and below the centre line. Other modes: `point`, `line`, `p2p` (points joined by lines) [PUBLISHED].
- `rate=30` — video frame rate (default 25) [PUBLISHED].
- `format=yuv420p` — showwaves outputs RGBA; converting to yuv420p lets the H.264 video play in most players [PUBLISHED].
- `-shortest` — end the video when the audio ends [PUBLISHED].
- `-filter_complex` is required instead of `-vf` because this filter takes audio in and puts video out [PUBLISHED].

With a background colour, give the `color` background the same frame rate with `r=30` [PUBLISHED]:

```
ffmpeg -i input.mp3 -filter_complex "color=c=#0f1117:s=1280x720:r=30[bg];[0:a]showwaves=s=1280x720:mode=cline:rate=30:colors=#00d4aa[w];[bg][w]overlay=format=auto[v]" -map "[v]" -map 0:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest output.mp4
```

**Waveform strip over cover art (the podcast layout)** — `-loop 1` repeats a still image into a video; the waveform strip is 200 px tall and sits at the bottom via `overlay=0:520` (y = 520–720) [PUBLISHED]. The `scale=...:force_original_aspect_ratio=decrease,pad=...` chain fits the image inside 1280×720 without stretching and fills the margins with black [PUBLISHED]:

```
ffmpeg -loop 1 -i cover.png -i input.mp3 -filter_complex "[0:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2[bg];[1:a]showwaves=s=1280x200:mode=cline:rate=30:colors=#00d4aa[w];[bg][w]overlay=0:520:format=auto[v]" -map "[v]" -map 1:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest output.mp4
```

**Spectrogram** — time along x, frequency up y, strength as colour; useful for seeing noise bands and whether high frequencies are cut off (e.g. the 16 kHz cut-off in an MP3), so it doubles as an audio-quality check [PUBLISHED]. The default image carries a legend (axes and scale marks); `legend=0` turns it off. Colour scheme via `color` (default `intensity`; `rainbow` and others available) [PUBLISHED]:

```
ffmpeg -i input.mp3 -filter_complex "showspectrumpic=s=1920x480" -frames:v 1 spectrum.png
ffmpeg -i input.mp3 -filter_complex "showspectrumpic=s=1920x480:legend=0:color=intensity" -frames:v 1 spectrum.png
ffmpeg -i input.mp3 -filter_complex "[0:a]showspectrum=s=1280x720:mode=combined:color=intensity:slide=scroll[v]" -map "[v]" -map 0:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest output.mp4
```

For video, `slide=scroll` moves the picture from right to left [PUBLISHED].

**Frequency bars (`showfreqs`)** — one bar per frequency band, equaliser look; `rate` defaults to 25 fps, add `rate=30` for 30 fps [PUBLISHED]:

```
ffmpeg -i input.mp3 -filter_complex "[0:a]showfreqs=s=1280x720:mode=bar:colors=#00d4aa[v]" -map "[v]" -map 0:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest output.mp4
```

**Measured render times and file sizes** — the page's own measurements [PUBLISHED] on a 3-minute (180 s) stereo MP3 made from pink noise (`anoisesrc=color=pink:d=180:r=44100:seed=1`, `-ac 2`, 192 kb/s); noise is the worst case for waveform detail, so real music and speech give smaller files. Commands as above with `-preset veryfast` added (`-crf 23` default). Test machine: i9-14900KF, FFmpeg 8.1, measured 2026-10-09 [PUBLISHED]:

| Output | Time | Size |
|---|---|---|
| `showwavespic` 1920×480 PNG | 0.17 s | 11 KB |
| `showspectrumpic` 1920×480 PNG | 0.41 s | 1.4 MB |
| `showwaves` cline 1280×720 / 30 fps / 3 min | 21.6 s | 148.4 MB |
| `showwaves` cline 1920×1080 / 30 fps / 3 min | 24.8 s | 160.9 MB |
| `showspectrum` 1280×720 / 3 min | 6.1 s | 13.0 MB |
| `showfreqs` bar 1280×720 / 3 min | 17.2 s | 35.8 MB |

Two findings the page draws from the table [PUBLISHED]:

1. `showwaves` video compresses badly with H.264 — thin lines move across the whole frame every frame, so motion prediction barely works. The 3-minute cline video came out at 148.4 MB (about 6.6 Mbps) while the spectrogram video of the same audio is 13.0 MB. At 1280×720, `mode=point` brought it down to 71.2 MB, a 200-pixel strip to 80.6 MB, and `-crf 28` to 95.7 MB (`mode=line`: 92.0 MB). The filled `cline` mode gives the largest file.
2. 720p and 1080p are close in size (148.4 MB vs 160.9 MB) — 2.25× the pixels grew the file by less than 10%.

**Troubleshooting points from the FAQ** [PUBLISHED]:

- Output all black / no waveform visible: the filters output a transparent (RGBA) background, and players/viewers that cannot show transparency display it as black — add a `color` + `overlay` background. For quiet recordings, `scale=sqrt` or `scale=log` makes the waveform easier to see.
- One waveform for a stereo file: by default `showwavespic` draws channels on top of each other (`split_channels=0`); put `aformat=channel_layouts=mono` in front of it to mix down to mono first.
- Waveform video has no sound: `-map 0:a` is missing — once any `-map` is used, FFmpeg stops choosing streams automatically, so after `-map "[v]"` you also need `-map 0:a`.

## WHAT IT MEANS FOR MAKING

- A complete, free, code-only visual form for audio-first posts: a song, narration, or podcast clip becomes a publishable video (cover art + moving waveform strip) with one ffmpeg command and no generator involved [INFERRED].
- The spectrogram commands double as a quality check on a track before it is used — a visible high-frequency cut-off or noise band shows up in one still image [INFERRED from the page's stated use].
- Budget the file size before choosing the look: the filled cline waveform is the expensive option (about 11× the spectrogram video's size on the page's test); point mode, a thin strip, or a higher crf are the named levers [PUBLISHED numbers; INFERRED as planning advice].
- The podcast layout (still cover + 200 px waveform strip at the bottom) is a ready-made template for posting audio to video platforms [INFERRED].

## FLAGS

- All render times and file sizes are the page's own measurements on one machine (i9-14900KF, FFmpeg 8.1) with one synthetic pink-noise source [PUBLISHED] — they are the site's reported numbers, not independently re-measured here.
- The commands are version-sensitive in principle: they were published against FFmpeg 8.1 [PUBLISHED]; filter option names should be checked against the local ffmpeg build before a long render [INFERRED].
- The page also links a browser-based "Waveform video tool" on the same site [PUBLISHED] — not tested here.
