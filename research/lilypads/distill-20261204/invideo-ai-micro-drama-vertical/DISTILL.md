# Invideo — "Generating Vertical Shots for AI Micro-Drama"

Source: https://invideo.io/blog/ai-micro-drama-vertical-shot-generation/ (blog post by Invideo, dated July 15, 2026 [PUBLISHED]). Fetched in full 2026-12-05; text saved as page.txt in this folder.

## WHAT THIS IS

A vendor how-to on generating 9:16 shots for phone-first micro-drama series inside the invideo agent. The core argument: video models are trained mostly on horizontal footage, so setting 9:16 as an output parameter only changes the canvas shape — the model still composes like a landscape shot (face mid-screen, dead space above the head, action pushed out both sides). Vertical composition has to be written into the prompt and the project setup, shot by shot [PUBLISHED]. The invideo-specific part is that the vertical format is set once at project level and the storyboard and DOP agents inherit it for every shot [PUBLISHED — vendor claim about their own tool].

## THE USEFUL CONTENT

**Composition rules for the vertical frame** [PUBLISHED]:

- **Face in the top third, negative space at the bottom for captions.** Eyeline near the top-third line; the bottom third stays visually quiet so burned-in dialogue text and platform captions never cover a performance.
- **Respect the UI safe zones.** Keep critical action away from the bottom caption band, the right-edge engagement buttons, and the top status bar — "a reaction staged behind a like button is a wasted generation."
- **One subject per frame.** A 9:16 frame has no width for a conventional two-shot; stage dialogue as alternating singles and let the cut carry the exchange.
- **Layer depth vertically.** Landscape spreads foreground/background left to right; vertical stacks them: foreground element low in frame, subject above it, environment behind.

**Prompt in the delivery format from the first line** [PUBLISHED]. Specify the orientation, then describe what occupies the top, middle, and bottom of the frame. Their example pair: "vertical 9:16 frame, close-up, her face in the top third, rain-streaked window filling the lower two thirds" produces a phone-native composition; "close-up of her face" produces a landscape close-up that happens to be tall. The framing language — subject position, headroom, what fills the negative space — is what overrides the model's horizontal training bias.

**Two generation habits for dialogue scenes** [PUBLISHED]:

1. Don't cram a full exchange into a single 15-second generation — it breaks pacing and reduces the editor's control. Split the scene into single-beat shots and let the cut set the rhythm.
2. Generate 3–4 options per shot so the edit has coverage to choose from rather than one take to accept.

**Storyboard first for high-stakes scenes** [PUBLISHED]. Lay out the key frames as a single vertical composite image (they use GPT-Image-2), approve the framing on stills where corrections are cheap, then attach the storyboard to Seedance 2.0 and animate from it. Quoted from invideo's production guidance: "For high-stakes scenes - Storyboard first. Lay out the key frames as one vertical image. The Agent attaches it to Seedance and animates from it. Lower credits spent, higher control."

**Model routing by shot type** [PUBLISHED]:

- **Veo — close-ups.** Strongest on facial performance in the tight vertical single, the dominant shot in phone-first micro-drama.
- **Kling — multi-shot dialogue.** Generates multi-shot sequences natively, suiting the alternating-singles structure; connected coverage of an exchange instead of stitched unrelated generations.
- **Seedance 2.0 reference-to-video — continuity shots.** Attach a previous shot or a vertical storyboard frame as a spatial layout reference; the generation keeps the same space, lighting, and character position.

**Sequencing a whole scene** [PUBLISHED]: start every sequence with a wide establishing shot, then have each subsequent shot reference the last through Seedance 2.0 — "The Agent holds the spatial layout. Every shot after references the last - same space, same lighting, same character position." For insert shots and passing montage beats, skip the reference machinery and prompt directly from the script description; continuity control isn't worth the credits on a two-second cutaway.

**Fixing a generation that comes back horizontal**, in ascending order of cost [PUBLISHED]:

1. **Crop a vertical slice** out of the horizontal frame around the subject. Works when the subject holds one zone for the whole clip; fails when action traverses the width. Discards resolution — budget an upscale pass.
2. **Extend the frame vertically.** Pull the best frame, extend the canvas top and bottom in GPT-Image-2 so the composition becomes natively vertical, then animate the extended frame through Seedance 2.0. Keeps the performance and lighting you liked.
3. **Regenerate with a vertical reference** attached (storyboard frame or an approved vertical shot) through Seedance 2.0 reference-to-video — the reference forces vertical composition from the start and is usually cheaper than repeatedly cropping and repairing. If a shot type keeps coming back horizontal, move it to the storyboard-first path permanently.

**Scale claim** [PUBLISHED — vendor's own documented case]: one 3-person team shipped a 10-episode vertical micro-drama series in 3 days at $1,000 per episode using this per-shot routing inside the invideo agent.

## WHAT IT MEANS FOR MAKING

- The single transferable rule: **aspect ratio is a parameter, composition is a prompt.** Any 9:16 work — on any tool — needs the frame described in words: where the face sits, what fills the bottom, what stacks where. This matches what the redo-queue studies keep showing: vertical factory dramas hold faces high and keep the caption band clear.
- The alternating-singles rule is the vertical answer to dialogue coverage: never ask one tall frame to hold two speakers; shoot singles and let the cut do the exchange. Combined with "one beat per generation, 3–4 options per shot," it is a complete shot discipline for dialogue scenes.
- The scene-sequencing method (establishing shot, then each shot referencing the last) is the same anchor-and-chain idea seen in the colorization distills (#507/#509) and the Seedance guides (#521/#527/#537), here applied to space and lighting instead of a character's look.
- The three fixes for horizontal outputs are ordered by cost and are tool-agnostic: crop, extend-and-reanimate, regenerate-from-reference. The extend trick — fix the frame as a still, then animate — is the cheapest way to rescue a good performance.
- The model routing (Veo faces, Kling dialogue sequences, Seedance reference continuity) agrees with the routing other guides in this queue describe independently, which makes it more credible than a single-vendor claim usually is.

## FLAGS

- Vendor page: the workflow is written around the invideo agent (project-level format enforcement, storyboard/DOP agents). The composition and prompting rules transfer to any stack; the "set it once and the agents enforce it" part does not.
- The $1,000-per-episode / 3-day series figure is invideo's own documented case, not independently verified [PUBLISHED as their claim].
- The page names models as of its July 2026 date (Seedance 2.0, Kling, Veo, GPT-Image-2); model versions and routing strengths will date.
- No prompt was run and no generation was tested for this distill; all technique claims rest on the page's text.
