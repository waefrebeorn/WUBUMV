# MiniMax H3 Prompt Guide (minimax-h3.ai blog) — DISTILL

Source: https://minimax-h3.ai/blog/minimax-h3-prompt-guide — fetched in full, plain route.

## WHAT THIS IS

A prompt-writing guide for MiniMax H3 (also called Hailuo 3), a video model that generates sound together with the picture, published Oct 23, 2026 (updated Oct 24, 2026) on minimax-h3.ai [PUBLISHED]. The page presents two layers: its own simple five-part prompt structure, and what it describes as MiniMax's official three-field prompt format from MiniMax's prompting guide on GitHub, including a shortened official example, the camera-move vocabulary, and dialogue syntax. Note the flag at the end: this is a third-party commercial site, not MiniMax's own domain.

## THE USEFUL CONTENT

**The five-part prompt (the site's simple structure)** [PUBLISHED]. Write one or two sentences covering, in this order:

1. **Subject** — who or what is on screen: "a golden retriever in a tiny yellow raincoat".
2. **Action** — what happens, with a verb: "splashes through puddles on a city street".
3. **Camera** — how it is filmed: "slow motion", "the camera circles her", "drone shot gliding over".
4. **Light and mood** — "at dusk", "warm morning light", "neon reflections".
5. **Sound** — "cheerful ukulele music", "birdsong and a gentle breeze", "sizzling kitchen sounds".

Worked example: "A street dancer spins on a rooftop at dusk, the camera circles her, city lights flicker on below, a punchy hip-hop beat." H3 "follows plain, specific sentences better than lists of keywords," and because it generates sound with the picture, "a good prompt describes what you should hear, not only what you should see" [PUBLISHED].

**One moment or a short sequence** [PUBLISHED]: H3 can render several shots in one clip (up to 15 seconds), but each extra shot needs room. For a 5-second video, describe one moment. For 10–15 seconds, add a second beat with "then": "…mist rolling between the hills, then a slow tilt up to the glowing sky."

**The official three-field format** [PUBLISHED as MiniMax's own guide, via this page]. For text-to-video, the prompt splits into three fields, in this order:

- **integrated_multimodal_description** — everything that happens on screen along the timeline: shots, action, camera moves, who speaks and what they say.
- **overall_soundscape** — one to four sentences of ambience and physical sounds across the whole clip (rain, footsteps, fabric, breathing). Dialogue and singing stay in the first field.
- **non_diegetic_music** — one to three sentences about background music only the audience hears: instruments, tempo, rhythm, dynamics. **No mood words**; write N/A for none.

MiniMax's own example, shortened on the page:

> integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot frames a baker opening the shutters of a small street bakery before sunrise. The camera pushes in with small amplitude at slow speed as the middle-aged baker with a calm, slightly raspy voice (S1) places a fresh loaf on the wooden counter and says: <d>[English] First batch of the morning.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of steam rising from the sliced bread while the baker's final words carry over from the previous shot.
>
> overall_soundscape: Wooden shutters scrape open over a quiet street as trays clink softly inside the bakery. The doorbell rings once, followed by light footsteps and the crisp sound of bread being sliced.
>
> non_diegetic_music: A soft acoustic-guitar pattern at a moderate tempo, joined by sparse upright-bass notes and a gentle fade at the end.

Plain sentences also work; the fields "just make long, multi-shot or dialogue-heavy prompts more reliable" [PUBLISHED].

**Shots and timing** [PUBLISHED]:

- The first shot has no timestamp. Each later shot starts with its cut time, increasing and inside the video length: "[Shot 2] At 00:03.500, the camera cuts to…"
- Cut only when something new appears — a new place, subject, viewpoint or moment. If you only want to get closer, use a camera move instead.

**Dialogue** [PUBLISHED]:

- Give each speaker a stable ID, like (S1), and put only the spoken words inside `<d>…</d>`, with a language tag: `<d>[English] First batch of the morning.</d>`
- Keep the words exactly as you want them said; do not paraphrase them elsewhere in the prompt.
- For a voiceover, write that the character "says in an off-screen voiceover" and that their lips stay closed.

**Camera moves H3 understands** [PUBLISHED]. A move is described with a type, and optionally an amplitude and a speed, written as a normal sentence: "The camera pushes in with small amplitude at slow speed toward the folded letter in her hands."

- Push in / Pull out — camera moves toward or away from the subject
- Zoom in / Zoom out — the lens zooms; the camera stays put
- Pan left / right — camera turns horizontally in place
- Tilt up / down — camera tilts vertically in place
- Truck left / right — camera slides sideways
- Pedestal up / down — the whole camera rises or lowers
- Arc shot — camera circles the subject
- Tracking shot — camera follows a moving subject
- Static shot — nothing moves
- Also: Shake slightly / strongly, POV, Roll (rotation around the lens)
- Amplitude: "with small amplitude" or "with large amplitude". Speed: "at slow speed" or "at fast speed". Leave both out for a normal move.

**Starting from your own image** [PUBLISHED]: in Image mode the picture becomes the first frame, so do not describe what it already shows. Suggested order: first frame → action starts → continuous development → result. With a last frame too, describe the path between them: first frame → visible changes → closing in → last frame. "The video takes the shape of your first image."

**Using references** [PUBLISHED]: in Reference mode, uploads guide character, style, motion or voice without becoming frames. Each upload gets a name in order — Image 1, Image 2, Video 1, Audio 1 — and the prompt should say which file does what: "Image 1 is the main character; follow the camera move in Video 1; Audio 1 is her voice." Type @ in the prompt box to insert a name. Limits: up to 9 images, 3 clips and 3 audio files, 12 files in total; audio needs at least one image or clip with it.

**Common mistakes** [PUBLISHED]:

- Keyword soup — "4k, cinematic, masterpiece, epic" adds little; one concrete detail adds more.
- Too many subjects — two or three people or objects is the comfortable maximum for a short clip.
- Forgetting sound — without a sound cue you get a generic soundtrack; name the music or ambience you want.
- Asking for real people or brands — prompts and images of public figures or copyrighted characters are rejected by the content check.

**Workflow tip** [PUBLISHED]: "Start with H3 Max at 480P to test ideas cheaply, then render the one you like on H3 at 2K."

## WHAT IT MEANS FOR MAKING

- H3 prompting is a sentence discipline, not a tag discipline: one or two plain sentences in subject → action → camera → light → sound order, with sound treated as a required part of every prompt because the model scores the clip.
- For anything multi-shot or dialogue-heavy, the three-field format is the reliable shape: picture-and-speech timeline in field one, physical sound in field two, audience-only music in field three with mood words banned — music is specified as instruments, tempo, rhythm, dynamics.
- Dialogue is a markup problem with an exact solution: stable speaker IDs, the line verbatim inside `<d>[Language] …</d>`, and voiceover explicitly marked with lips closed.
- Camera language is a closed vocabulary with two modifiers (amplitude, speed) written as ordinary sentences — worth copying word-for-word into any H3 prompt rather than inventing move descriptions.
- In image mode the prompt is a change description only: what moves, in what order, ending where. Describing the still again wastes the prompt.

## FLAGS

- minimax-h3.ai is a third-party commercial site, not MiniMax's official domain — its own footer states "MiniMax H3 AI is an independent creative tool," and the site sells pay-per-second generation. The three-field format and example are presented as quoted from "MiniMax's own prompting guide for H3 on GitHub," but that source was not fetched for this distill; the attribution is [PUBLISHED] by this page, unverified against the GitHub original [INFERRED caution].
- The worked example is explicitly "shortened" by the page, so the field format is faithfully reported but the example is not the complete official text.
- Specs stated on the page (15-second clips, 9/3/3 reference limits, H3 Max 480P / H3 2K tiers) are the site's claims as of Oct 2026, not independently checked [PUBLISHED].
- No failure data, no test results, no comparisons — the guide states what the model "understands" without evidence. Treat the camera vocabulary and field format as a vendor-stated grammar to be tested, not measured behaviour.
