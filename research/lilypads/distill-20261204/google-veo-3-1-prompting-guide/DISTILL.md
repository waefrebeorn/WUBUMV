# DISTILL — Google's official Veo 3.1 prompting guide

Source: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
Full page text saved as page.txt in this folder.

## WHAT THIS IS

Google's own prompting guide for Veo 3.1, published on the Google Cloud Blog on 2025-10-16 [PUBLISHED]. It is a primary source: this is the vendor prescribing how its video model should be prompted on Vertex AI. It covers the model's stated capabilities, a five-part prompt formula, a cinematography vocabulary, sound direction syntax, negative-prompt phrasing, and three multi-step workflows that combine Veo 3.1 with Gemini 2.5 Flash Image (which the guide also calls "Nano Banana").

Stated capabilities [PUBLISHED]: video at 720p or 1080p; aspect ratio 16:9 or 9:16; clip lengths of 4, 6, or 8 seconds; generated audio including multi-person dialogue and timed sound effects; all outputs carry a SynthID digital watermark. Google says the advanced features are "experimental and actively improving."

## THE USEFUL CONTENT

**The five-part formula** — the guide's core prescription, verbatim:

> [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]

- Cinematography: "Define the camera work and shot composition."
- Subject: "Identify the main character or focal point."
- Action: "Describe what the subject is doing."
- Context: "Detail the environment and background elements."
- Style & ambiance: "Specify the overall aesthetic, mood, and lighting."

Worked example, verbatim: "Medium shot, a tired corporate worker, rubbing his temples in exhaustion, in front of a bulky 1980s computer in a cluttered office late at night. The scene is lit by the harsh fluorescent overhead lights and the green glow of the monochrome monitor. Retro aesthetic, shot as if on 1980s color film, slightly grainy."

**Cinematography vocabulary.** Google calls this element "the most powerful tool for conveying tone and emotion" [PUBLISHED]. The word lists it gives:

- Camera movement: "Dolly shot, tracking shot, crane shot, aerial view, slow pan, POV shot."
- Composition: "Wide shot, close-up, extreme close-up, low angle, two-shot."
- Lens & focus: "Shallow depth of field, wide-angle lens, soft focus, macro lens, deep focus."

**Sound direction syntax.** Three distinct forms:

- Dialogue goes in quotation marks: `A woman says, "We have to leave now."`
- Sound effects take an SFX label: `SFX: thunder cracks in the distance`
- Ambient sound takes its own label: `Ambient noise: the quiet hum of a starship bridge`

**Negative prompts: describe the absence positively.** Instead of writing "no man-made structures," write the scene as if the unwanted thing was never there: "a desolate landscape with no buildings or roads" [PUBLISHED]. The exclusion is folded into a positive description of what IS in frame.

**Ingredients to video.** Provide reference images of "a scene, character, object, or style" and the model holds that look across multiple shots; the guide notes this feature "now includes audio generation" [PUBLISHED]. The dialogue-scene workflow builds reference images for each character and the setting first, then prompts each shot by naming the ingredients: "Using the provided images for the detective, the woman, and the office setting, create a medium shot of the detective behind his desk. He looks up at the woman and says in a weary voice, 'Of all the offices in this town, you had to walk into mine.'"

**First and last frame.** Generate a start image and an end image (the guide uses Gemini 2.5 Flash Image for both), feed both to Veo, and prompt the transition plus the audio. Its example Veo prompt: "The camera performs a smooth 180-degree arc shot, starting with the front-facing view of the singer and circling around her to seamlessly end on the POV shot from behind her on stage. The singer sings 'when you look me in the eyes, I can see a million stars.'"

**Timestamp prompting.** One generation can hold a whole multi-shot sequence if each shot gets a time bracket. The guide's example runs four 2-second shots inside one 8-second clip:

- `[00:00-00:02]` medium shot from behind the explorer as she pushes aside a jungle vine
- `[00:02-00:04]` reverse shot of her face, with an `SFX:` line for leaves and bird calls
- `[00:04-00:06]` tracking shot, with an `Emotion: Wonder and reverence.` line
- `[00:06-00:08]` wide high-angle crane shot, with an `SFX:` line for the orchestral score starting

So the timestamp blocks can each carry their own camera, action, SFX, and emotion lines.

**Prompt enhancement.** If a prompt is thin, the guide suggests using Gemini to "analyze and enrich a simple prompt with more descriptive and cinematic language" [PUBLISHED] — an LLM expansion pass before generation.

## WHAT IT MEANS FOR MAKING

- The slot order is the discipline: camera first, then who, then what they do, then where, then look and light. A prompt written in this order is also easier to debug — when a shot fails, you know which slot to change.
- Dialogue syntax is confirmed by the vendor: the spoken line goes in quotation marks inside the prompt, with the speaker named. Sound is not an afterthought; SFX and ambient lines are separate, labelled slots.
- Timestamp prompting is the biggest workflow find: a single 8-second generation can be directed as four planned shots with consistent character and setting, instead of four separate generations that each need consistency repair.
- Ingredients-to-video is the vendor-official version of the character-bank method: fix the character and set as reference images once, then re-inject them into every shot prompt. Consistency is built before the first video generation, not patched after.
- First-and-last-frame turns transitions into a design task: make two stills you are happy with, then only direct the movement and sound between them.
- The negative-prompt rule is counterintuitive and worth testing on other models too: state the clean scene positively rather than listing what to exclude.

## FLAGS

- All capabilities are Google's claims [PUBLISHED], not independently measured here. Quality claims ("state-of-the-art," customer retention uplifts of "30-40%") are marketing and testimonials, not evidence.
- The guide was published 2025-10-16 [PUBLISHED] and says the features are experimental and improving, so details may have moved since.
- The guide contradicts itself slightly on availability: the intro says Veo 3.1 is "stable and generally available for production on Vertex AI," while the closing section says it is "available in preview on Vertex AI via the API." Treat the exact availability tier as unsettled from this page alone.
- Add/remove object is the exception in the feature list: the guide notes it "currently utilizes the Veo 2 model and does not generate audio" [PUBLISHED] — do not plan sound around it.
