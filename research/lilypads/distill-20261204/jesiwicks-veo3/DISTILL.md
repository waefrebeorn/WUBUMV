# Jesi Wicks — Veo 3 Guide: Prompts, Audio & Google Flow

Source: https://jesiwicks.com/veo3/ (last updated June 2026, per the page) [PUBLISHED]

## WHAT THIS IS

A single long-form guide to Google DeepMind's Veo 3 / Veo 3.1 video model, written for creators. It covers how the model thinks, the four Google Flow generation modes, access routes and pricing, three skill levels of copy-paste prompts, and a "reality check" section of common mistakes and hard limits. Veo 3.1's selling point in the guide: it is the first model to generate dialogue, sound effects, and ambient audio in the same pass as the visuals, at 48kHz, with strong lip-sync [PUBLISHED]. Every clip is capped at 8 seconds; longer work is chained in Flow's Scenebuilder [PUBLISHED].

## THE USEFUL CONTENT

**The official prompt formula — five parts, in this order** [PUBLISHED]:

> Cinematography + Subject + Action + Context + Style & Ambiance

"Cinematography first. It sets tone and emotion for everything that follows." Audio lives in Style & Ambiance: describe sounds in plain language, dialogue after a colon. "One camera move per prompt. Be specific about speed: 'slow dolly' not 'dramatic.'"

**Directed vs. vague prompting** [PUBLISHED]. The guide's worked pair:

- Vague: "A person walking in a rainy city at night. Cinematic."
- Directed: "Medium shot. A tired office worker, shoulders hunched, walking slowly under a neon sign. Cold rain. Camera holds steady, then slow push-in. Audio: rain on concrete, distant traffic. No subtitles."

**Dialogue rules** [PUBLISHED]:

- Write dialogue after a colon, not in quotes: `She says: Your line here.` Quotes tell Veo 3 to render on-screen text; a colon tells it to generate spoken audio.
- Always add `No subtitles.` at the end of any prompt with speech. If subtitles persist, write it twice — once after the dialogue line, once at the very end. Even one set of quotes anywhere in the prompt can trigger captions.
- Keep lines to 20 words or fewer — a clip is 8 seconds, and more means the character rushes.

**Audio rules** [PUBLISHED]:

- There is no audio upload field; audio is generated from words in the prompt. Name sounds by label — "rain on concrete," "espresso machine hiss," "soft lo-fi instrumental." Mood adjectives ("atmospheric," "cinematic") do not generate audio; the clip comes back silent.
- Keep audio cues sparse: one ambient description and one music or dialogue cue maximum. A full sound-design brief in the prompt makes the model prioritize audio over visual coherence.
- Audio is marked experimental by Google and "may not always return sound"; Ingredients to Video and Scenebuilder are especially prone to dropping it. Confirm audio is in the preview before upscaling or extending.

**Camera rule** [PUBLISHED]: one camera movement per prompt, written as its own sentence at the start ("Slow dolly-in." / "Static tripod." / "Gentle pan left."). Stacked moves ("pan left while zooming in as the camera tracks") produce jitter. If the camera move is wrong, put it first — "the model executes the first instruction most reliably."

**The four Flow modes** [PUBLISHED]:

1. **Text to Video** — default; test prompts here first.
2. **Ingredients to Video** — up to 3 reference images (character, object, location) to anchor continuity.
3. **Frames to Video** — supply a start frame, end frame, or both; the model only generates the motion between them.
4. **Extend** — chain clips in Scenebuilder, ~7 seconds per hop, up to 148 seconds total. Warning: the Extend button directly under a generated clip uses Veo 2 Fast (no audio, lower quality); only the Scenebuilder Extend keeps Veo 3 quality and audio.

**Character consistency — the verbatim rule** [PUBLISHED]:

- Write a character block once and paste it word-for-word into every prompt: "a single sentence describing your character's age, hair color and length, skin tone, and what they're wearing." Example given: "Maya: early 30s, short dark hair, olive skin, cream linen shirt. Keep all features unchanged." The guide claims verbatim reuse vs. simplified descriptions "can improve consistency by up to 40%."
- Use 2–3 reference images from different angles with the same lighting temperature across all of them; mixed warm/cool references make the model alternate interpretations. If the character drifts, swap the weakest reference first.
- State camera movement explicitly, or the model improvises — an unspecified camera also destabilizes identity.
- One dominant action per clip; walking + speaking + gesturing in one clip produces less stable identity than chaining single-action clips.
- Frames to Video with both endpoints pinned reduces mid-clip reinterpretation the most.

**Multi-shot workflow (Level 3)** [PUBLISHED]: draft Shot 1 on Veo 3 Fast (20 credits/gen) until the look is right, changing one thing per run; save Shot 1's last frame (hover, click +) as an asset; generate Shot 2 in Frames to Video with that frame as the start, prompt = character block + new action only + "Match color grade and lighting from start frame. No subtitles."; repeat; re-render each shot on Veo 3 Quality (100 credits/gen) only at the end, one shot at a time.

**Copy-paste templates** [PUBLISHED] — two examples showing the shape:

- B-roll: "Slow tracking shot following from behind. A man in a dark coat walks out of a glass office building onto a rain-soaked street at night. Neon signs reflect in puddles ahead of him. Film noir atmosphere, high contrast, 35mm grain. Audio: rain on concrete, distant traffic, no dialogue. No subtitles."
- Talking head: "Medium close-up, static tripod. A woman in her early 30s, dark hair, olive skin, wearing a cream linen shirt, seated at a minimal desk with soft window light from the left. She looks directly into camera. She says: This changed how I think about the whole thing. Quiet room ambience, no music. No subtitles."

**Hard limits** [PUBLISHED]: 8s per generation on all plans; no character memory between generations; 720p or 1080p (1080p added Sept 2025), ~24fps fixed; 16:9 or 9:16; max 3 reference images; SynthID watermark on all outputs (plus a visible "veo" mark on Free/Pro tiers); image input (Ingredients, Frames) blocked in the EEA, Switzerland, and UK; on-screen text in-frame is unreliable — add text in post. Pricing as of June 2026 [PUBLISHED]: API Fast $0.15/sec, Standard $0.40/sec; Flow Fast 20 credits/clip vs. Quality 100. Failed generations due to low-quality audio are auto-refunded; policy blocks are not.

**Failure triage** [PUBLISHED]: a policy refusal fails immediately with a specific message — rephrase in neutral, professional language, replace names with appearance descriptions, drop trademarks. A technical failure ("Something went wrong") takes the full generation time first — wait 5–10 minutes and regenerate the same prompt unchanged.

## WHAT IT MEANS FOR MAKING

- The colon rule and `No subtitles.` are the two highest-value habits for any talking-character work in Veo: dialogue formatting is a rendering instruction, not punctuation style.
- The verbatim character block is the same discipline as a fixed "look line" pasted word-for-word into every prompt in other models' workflows — the guide quantifies the payoff (up to 40%) and adds the reference-lighting rule: consistency of the references matters as much as their content.
- "Name sounds, not moods" generalizes: Veo generates what is concretely named. Sparse audio direction (one ambience + one cue) is a budget rule — prompt words spent on sound design are taken from visual coherence.
- The two-Extend trap is a concrete workflow hazard worth writing into any Flow-based pipeline checklist: the obvious button silently downgrades the model and drops the audio.
- Draft-on-Fast / final-on-Quality with one-variable changes per run is a clean iteration protocol: Shot 1 is the template, everything downstream inherits its grade.

## FLAGS

- Single-author guide on the author's own education site; the "up to 40%" consistency figure is attributed to "practitioner testing" with no source, sample, or method given [PUBLISHED as a claim, unverified].
- Pricing, plan tiers, credit costs, and the model-comparison table are dated June 2026 and will drift; the guide itself says to confirm current pricing [PUBLISHED].
- The comparison table's claims about rival models (e.g., Seedance lip-sync "best-in-class," Grok sample rates) are the author's presentation, not benchmark citations [PUBLISHED].
- The guide treats Veo 3 and Veo 3.1 techniques as identical ("this guide applies fully to Veo 3.1") — version-specific behaviour differences are asserted to be nil by the author, not demonstrated [PUBLISHED].
- That Gemini's in-chat video "now defaults to Omni" and Sora's app shutdown date (April 26, 2026) are stated as current facts on the page; not independently verified here [PUBLISHED].
