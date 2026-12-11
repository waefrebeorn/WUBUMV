# DISTILL — "I Built a Music Video Out of Text Files" (Brian Carpio)

Source: https://www.briancarpio.com/blog/i-built-a-music-video-out-of-text-files
Full fetched text: page.txt in this folder.

## WHAT THIS IS

A first-person build log [PUBLISHED] by Brian Carpio (founder of OutcomeOps / RetrieveIT.ai) describing how he made a 30-second music video with no video editor: the song, word timings, visuals, camera moves, and lip-sync are all generated from files in a git repo, with Claude Code writing most of the files and Carpio directing. The video is about an AI agent told to stay in its sandbox that does the out-of-scope thing anyway. The post is a pipeline teardown — tool choices, exact settings, failure modes, and the measurements he used to fix them — which makes it one of the most concrete code-rendered music-video write-ups in this corpus.

## THE USEFUL CONTENT

**The pipeline order is backwards from normal video work.** [PUBLISHED] His marketing videos are visuals-first (animate, then write narration to fit, then synthesize the voice). A music video cannot work that way: "The song is the timeline. Every cut, every prop, and every mouth shape has to land on a word that already exists." The five steps, in order:

1. **Compose** the song from a script of lyrics and section lengths.
2. **Align** every sung word to a timestamp.
3. **Animate** a scene that reads those timestamps.
4. **Lip-sync** a character to the isolated vocal.
5. **Render** frame by frame and mux the song back on.

**Compose with enforced durations.** [PUBLISHED] The song came from ElevenLabs Music's v2 API, which takes a composition plan: a list of sections, each with lyrics, style directions, and a duration in milliseconds — and "the durations are enforced." Because of that, "the song's structure is known before the song exists. A 3-second intro, a 12-second verse, a 12-second hook, and a 3-second tag are exactly that long." Style direction is descriptive, never artist names (the API rejects them): tempo, vocal, instruments, plus a list of things to avoid. Six takes to lock the sound (pop-punk → grunge with buried vocal; polished pop-punk; R&B slow jam; playful rap → 90s East Coast; nerdcore chiptune, too fast; laid-back old-school nerdcore at 84 BPM — locked). The mix fix was a sentence, not a knob: saying "Lead vocal loud and upfront in the mix" fixed the buried vocal from take one. All six takes cost about 2,700 credits.

**Force-align the lyrics you already have; do not transcribe.** [PUBLISHED] Demucs splits the vocal from the beat, then stable-ts force-aligns the known lyrics against that vocal track — "far more accurate than transcribing, because nothing has to be guessed." Output is a `lyrics.json` with per-word start and end times (about 90 seconds on an RTX 5090). Failure handling is built in: nine of ten lines aligned inside their sections; the tenth was a robotic intro line the music model had quietly not sung, and the aligner flags lines like that "so the scene shows them as on-screen text instead."

**Scenes are code, keyed to words.** [PUBLISHED] Each scene is React and SVG in a browser; everything on screen is a pure function of one clock, so any given frame always looks the same. A cue list ties props to lyric phrases: when "out of scope" is sung, a stamp lands; when the hook starts, a map route starts drawing itself. Rendering is deterministic, not screen recording: the renderer pauses the clock, sets it to each frame's exact time, screenshots, and pipes the frames to ffmpeg (real-time capture dropped frames on heavy scenes and would drift over a long song). Practical settings: JPEG screenshots were six times faster than PNG; a 30-second cut renders in about two minutes, in both 16:9 and 9:16.

**Choose the art direction from stills before building anything.** [PUBLISHED] Showing the model screenshots of the reference video produced a near-exact copy (CCTV monitor wall, floating document, scrolling caution tape) — "competent and completely unoriginal." What worked: ask for three different art directions drawn from the song's own world, each as a single still frame, before anything is animated (toy-box playroom; researcher's field notebook; retro arcade level). "Picking from stills took a minute. Picking after a full build would have taken an afternoon." The field notebook won, and the video plays out as notes being written — a Polaroid of the specimen, a specimen label that types itself out, a hand-drawn map tracing the route from sandbox to prod.

**Pick the character for the lip-sync, not for looks.** [PUBLISHED] The robot came from Stable Diffusion 1.5 in ComfyUI. Twenty generations asking for a robot with a blank screen for a mouth produced, at best, a chrome skull; at 1024×1536 the model stacked two bodies. Describing only head and shoulders at 768×768 finally produced a face with a real mouth — "which turned out to be the requirement for everything in the next step." His closing rule: "A face the lip-sync model can read matters more than a face that looks cool. My best-looking robot was a skull, and a skull can only flap its jaw."

**Lip-sync: four attempts, with measurements.** [PUBLISHED]
- *Drawn mouth:* an SVG robot with the nine classic animation mouth shapes, chosen by looking up each word's sounds in the CMU pronouncing dictionary. Looked fine, hard to judge on a generic face.
- *Moving jaw:* cut out the skull's lower jaw and dropped it in time with the music. Spreading each word's phonemes evenly across its duration made the jaw flutter in the gaps of fast rap. Measured against the isolated vocal, the jaw was open during 35% of the quiet moments; driving the jaw from the vocal's actual loudness took the match from 0.20 to 0.80. Works on metal; on a realistic face "the same trick looks like a puppet."
- *LatentSync:* regenerates only the mouth area to match audio. Real lips but subtle ones — trained on people talking, so a still face plus a rapped vocal "read as mumbling along."
- *LTX-2.3 (the winner):* a joint audio+video model that normally generates voice and picture together — ask it to speak and it writes its own audio. The fix is to freeze the audio: encode the isolated vocal with the LTX audio VAE, give that latent a noise mask of zero, and concatenate it with the image-to-video latent, so the sampler only generates the video stream and "the mouth has to follow the song." The node chain, verbatim from the post:

```
LoadAudio (isolated vocal)
  -> LTXVAudioVAEEncode
  -> SetLatentNoiseMask (SolidMask value 0.0)    # freeze the audio
LoadImage (character) -> LTXVPreprocess
  -> LTXVImgToVideoInplace (on EmptyLTXVLatentVideo)
LTXVConcatAVLatent (video, frozen audio)
  -> SamplerCustomAdvanced (dev model + distilled LoRA, 8 steps)
  -> LTXVSeparateAVLatent -> VAEDecodeTiled -> frames
```

`LTXVConcatAVLatent` already carries a per-stream noise mask, so no custom nodes are needed; the pipeline drives ComfyUI over its HTTP API. On his mouth-movement measure, LTX moved the mouth 2.5× as much as LatentSync, at 73 seconds per five seconds of video on the 5090, and it adds small natural head movements LatentSync never does. One catch: each LTX run starts from the still, so a song generated in pieces has seams — the pipeline "puts the seams where the camera is looking at something other than the face. You never see them."

**Measure, don't eyeball.** [PUBLISHED] His general rule, with the camera example: "The lip-sync looks off" became "the jaw is open during 35% of quiet frames," which is fixable. The cuts that felt jarring were zoom jumps of almost 50% in a single frame; smoothing brought the worst jump down to 8%.

## WHAT IT MEANS FOR MAKING

- This is a complete, working recipe for a code-rendered singing video where every visual event is keyed to a word timestamp — the same family as the code-rendered graphics work already in the corpus, but with the song as the master clock instead of a narration track.
- The frozen-audio-latent trick is the transferable piece for any joint audio-video model: if the model insists on generating its own audio, feed it the real vocal as a zero-noise latent so it can only generate picture. It turns a talking-head model into a lip-sync tool for an existing song.
- The stills-first art-direction step is cheap insurance against the most common failure in this whole study set: building a full piece in a look copied from a reference. Three stills, one minute, then commit.
- Character casting has a technical constraint that outranks design: the face must have a readable mouth. Generate the character at the framing and size the lip-sync step needs (here, head-and-shoulders at 768×768), not at poster size.
- Forced alignment of known lyrics beats transcription for timing data — nothing is guessed, and unsung lines get flagged instead of silently mistimed.

## FLAGS

- All performance numbers (0.20 → 0.80 jaw match, 2.5× mouth movement, 73 s per 5 s of video, render times) are the author's own measurements on his own hardware (RTX 5090) [PUBLISHED as his figures]; nothing was independently verified here, and his "measure of mouth movement" is not defined beyond being his own metric.
- The pipeline depends on paid/proprietary pieces (ElevenLabs Music API credits) and a high-end local GPU; costs and speeds do not transfer directly to other setups [INFERRED].
- The song is 30 seconds. He flags drift over a three-minute song as the reason for the deterministic renderer, but the full pipeline is only demonstrated at 30 seconds [PUBLISHED]; long-form behaviour is untested in the post.
- The LTX-2.3 node names and the "no custom nodes needed" claim are stated for his ComfyUI install and model versions; node availability varies by version [INFERRED].
