# FFmpeg "Fancy Filtering Examples" — distill

## WHAT THIS IS

A page on the FFmpeg project's own wiki (trac.ffmpeg.org) collecting worked example filtergraphs — copy-paste `ffplay`/`ffmpeg` commands for FFmpeg's built-in generated sources and analysis filters. A cookbook, not a tutorial: each section is a heading, a command line, and a screenshot. Last modified Dec 3, 2022 [PUBLISHED]. The live URL is behind an Anubis bot-check; the text was read from the Internet Archive's snapshot of the same URL (2026-08-20) [MEASURED].

## THE USEFUL CONTENT

**Procedural video sources (no input footage needed), via lavfi:**

- Cellular automaton: `ffplay -f lavfi -i cellauto=rule=110` — the page lists ~55 other interesting rule values (30, 90, 150, 154…).
- Game of Life, with size, frame rate, seed ratio and colours settable: `life=s=300x200:mold=10:r=60:ratio=0.1:death_color=#C83232:life_color=#00ff00`, then scaled up.
- Fractal zoom source: `ffplay -f lavfi -i mandelbrot`
- Animated gradients in four shapes: `gradients=n=3:type=linear`, plus `type=radial`, `type=circular`, `type=spiral` (with `n=7`), each followed by `,format=rgb0`.

**Mirror effect** (filtergraph worth keeping verbatim):

```
ffmpeg -i INPUT -vf "crop=iw/2:ih:0:0,split[left][tmp];[tmp]hflip[right];[left][right] hstack"
```

**Channel separation strip** — original + R-only + G-only + B-only panels side by side: `split=4`, zero channels with `lutrgb` (e.g. `[b]lutrgb=g=0:b=0`), then `hstack=4`. A YUV version uses `lutyuv` (chroma pinned at 128, luma zeroed per panel).

**Scopes for checking footage.** Stacked filtergraphs combine `histogram`, `waveform`, and `vectorscope` into one monitoring display via `split=4` + `vstack`/`hstack`. Best trick: a waveform that colours the broadcast range green and out-of-range red — split the waveform, recolour a copy with `geq` (`geq=g=1:b=1` for red), crop the 16–235 luma band from another copy, `overlay` it onto a padded frame. A second version adds the envelope (`waveform=e=3`) and stacks "too high / in range / too low" bands.

**Audio turned into pictures** (the music-video-relevant half):

- Waveform + spectrum stacked: `amovie=april.flac,asplit=3[out1][a][b]; [a]showwaves=s=640x240[waves]; [b]showspectrum=s=640x240[spectrum]; [waves][spectrum] vstack[out0]`
- Spectrum variants: `showspectrum=color=channel:scale=cbrt:orientation=vertical:overlap=1:s=2048x1024`, and a hotter look with `color=fire:scale=log:...:s=1024x1024`.
- Polar audio vectorscope: `avectorscope=m=polar:s=800x400`
- Constant-Q transform (pitch-accurate, musical spectrum): `showcqt`; wavelet version `showcwt` with `scale=mel`, e.g. `showcwt=logb=-120dB:direction=ud:s=1600x900:r=25:pps=32:mode=channel:scale=mel`.
- Video beside its own audio visualisation — the page gives the ffplay preview and the render-to-file form; the render form is the one to keep:

```
ffmpeg -i INPUT -filter_complex '[0:a]showcqt=s=400x900[vfun],[0:v]scale=-2:900[v];[v][vfun]hstack[vo]' -map '[vo]' -map 0:a out.mp4
```

Two working rules the page states: `hstack` needs both inputs at the same height (hence `scale=-2:900`), and `asplit` duplicates the audio so one copy is heard and the other feeds the visualiser.

- A spectrum as a single still: `ffmpeg -i input.flac -lavfi showspectrumpic=s=hd720 out.jpg`
- Generative audio: an `aevalsrc` example playing random "musical keys" — an expression using `st()`/`ld()` memory slots, `random()`, and an `exp(-4*…)` decay envelope to fake echoing notes.

**Pattern:** preview with `ffplay -f lavfi -i …`; to render, move the same graph into `ffmpeg -filter_complex` and `-map` the labelled outputs.

## WHAT IT MEANS FOR MAKING

- **Music visualisers for free, locally, in code.** `showcqt`/`showcwt`/`showspectrum` turn any track into a moving spectrum panel; the side-by-side command puts performance footage next to its own visualiser in one render — a ready-made visual form for instrumental sections, intros, and lyric-free stretches of a music video.
- **Generated backgrounds and texture B-roll.** `mandelbrot`, `gradients`, `life`, and `cellauto` produce endless abstract motion with no generation model and no cost — backgrounds under type, transitions, filler plates.
- **Cheap effects and QC.** The mirror graph is a one-line kaleidoscope-style effect for performance shots. The scope stacks and the green/red waveform check levels and colour on finished cuts before delivery, in the same tool that renders them. `showspectrumpic` also makes a full-song spectrum still in one command — cover art, thumbnails, or a structure map for a track.

## FLAGS

- The page is old: last modified Dec 3, 2022 [PUBLISHED]. Check filter names/options against the installed FFmpeg version before relying on them [INFERRED].
- Almost every example is written for `ffplay` preview, not file output; the conversion pattern above is required, and only the showcqt example shows it explicitly.
- Two sections ("more waveforms and vectorscope", "datascope") are screenshots with no command text — nothing reusable could be extracted.
- The live URL refuses non-browser fetches (Anubis bot-check, error code a70335624c6246c) [MEASURED]; this distill rests on the 2026-08-20 Archive snapshot, which may lag later edits.
