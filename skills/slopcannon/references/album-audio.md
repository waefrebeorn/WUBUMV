# WuBu album audio — one master per track, no excerpts

Companion files: `references/album-pipeline.md` for the measured-timing → phrase-onset →
build → captions → reel path (§7–10 are the current cut rules), `references/loremotion.md`
for firing mechanics (UA gate, ephemeral refs, resumable volley), `references/qc.md` for the
verdict ledger. This file only answers "which audio is the song, and what do I do when a
source is rejected."

## The masters

`~/wubu/loremotion/album/ogg/` holds the songs. These are the only files a cut may be
built on:

| track | duration |
|---|---|
| track01.ogg | 240.96 s |
| track02.ogg | 206.61 s |
| track03.ogg | **112.85 s** (Golden) |
| track04.mp3 | 252.40 s |
| track05.ogg | 131.76 s |
| track06.ogg | 311.25 s |
| track07.ogg | 209.17 s |
| track08.ogg | 199.59 s |
| track09.mp3 | 172.68 s |

48 kHz stereo. Measure with ffprobe before planning anything: that number is the timeline.

## Excerpts are not songs, and this set was rejected

The album once carried 45.000 s 16 kHz mono WAVs per track under `album/track_audio/`,
plus the word and timing JSONs derived from them. The user's verdict on that set is that it
is rejected garbage — deleted, together with every artifact built from it. Do not rebuild
it, do not fix it into something usable, and do not cite it as a transcription source.
Transcription runs on the real track in `album/ogg/`.

Signs you are holding an excerpt: a round 45.000 s duration, a 16 kHz rate, or a plan that
needs half the song cut away. Any of those means stop and re-point at the master.

## Timing source

`album/ogg/track03_real.json` is the authoritative full-song timing for Golden:
`{"dur": 112.85, "lines": [{t0,t1,text}], "words": [{w,s,e}]}` — 37 lines, 235 words. Use
it for caption and cut timing instead of re-transcribing: a fresh ASR on sung audio
garbles the words and costs minutes for a worse answer.

## Which song is which

`album/ogg/intake.json` holds a 25 s head transcript per delivered file, which is how a
file is identified — names carry no track information. Measured heads:

| track | dur | first sung words |
|---|---|---|
| track01 | 240.96 | "I'm on my way, I'm typing, don't change the channel … praying for my show" |
| track02 | 206.61 | "Hello, I am currently driving my station wagon … smooth jazz station" |
| track03 | 112.85 | "I was a joke, I wasn't alone, ha, out of my old show" (Golden) |
| track04 | 252.40 | "I've heard there was a spinoff show … Disney doesn't care for ratings" |
| track05 | 131.76 | "Once there was a way to get a spoon" (outro-ish, short) |
| track06 | 311.25 | "I just have to squeeze those mustache" |
| track07 | 209.17 | "Yeah, yeah, yeah, yeah" (long spoken opening) |
| track08 | 199.59 | "Ten on that high, I just wanna find my PDA" |
| track09 | 172.68 | "It was just two fellas sitting in the bar" |

## Building any track, not just Golden

- `album/ogg/transcribe_full.py` writes `trackNN_real.json` for every master it does not
  already have (faster-whisper large-v3-turbo, cpu int8, 4 threads, word timestamps). Run it
  once per batch; it skips existing files, so it is safe to re-run.
- The fire queue is project-parameterised: `MV_PROJECT=<project dir> python fire_queue.py
  <project>/work/jobs_*.json --gap 45`. Without it the runner writes into MV-35's `takes/`.
- `~/wubu/loremotion/build_track.py` is the generic builder: `--project --plan --song --ass
  --out --asm`. It enforces the per-segment frame contract, verifies counted frames, muxes
  the song untouched and burns captions with a relative `ass=` and `cwd=<project>/work`.
  A new track therefore needs only: timing JSON → phrase plan → takes → one build command.

## When the user rejects a source, purge it and keep the picture

Deleting the file is half the job — its derivatives keep the mistake alive in the cut:

1. Delete the rejected audio and every timing/word JSON, list file, analysis folder and
   transcription script derived from it.
2. Delete the project artifacts built on it: caption ASS files, word lists, slot plans and
   builders pinned to the old duration, the segment tree, and any master muxed with it.
3. Keep the *picture*: move surviving video assets into `projects/<mv>/assets/broll/` and
   re-cut from the takes that remain. Report what was deleted, what was kept and why.

## The album's clip library is branding, not b-roll

`assets/broll/` holds the album's own 15 s clips. They are vertical 720×1280, they carry
burned-in lyric captions and painted wall text, and they star the WuBu wizard rather than
the song's cast. That makes them unusable as story b-roll inside a Cleveland cut: wrong
character, and their baked text breaks the no-text gate.

Sanctioned use: a **brand open** — centre-crop one clip to 16:9
(`crop=iw:iw*9/16:0:(ih-iw*9/16)/2`, which also cuts the burned captions out of frame) and
hold it ~1.5 s over the instrumental head before the first vocal. One brand sting, then the
cast owns the frame.
