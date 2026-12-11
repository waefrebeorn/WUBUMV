# DISTILL — OpenAI Sora 2 Prompting Guide (official)

Source: https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide — OpenAI's own developer cookbook guide [PUBLISHED]. This is the primary source for how Sora 2 prompting is meant to work.

## WHAT THIS IS

OpenAI's official guide to prompting Sora 2. Its core framing, verbatim: "Think of prompting like briefing a cinematographer who has never seen your storyboard. If you leave out details, they'll improvise – and you may not get what you envisioned." Detailed prompts give control and consistency; lighter prompts give the model creative freedom; both are valid. The same prompt run multiple times gives different results — "this is a feature, not a bug" [PUBLISHED].

## THE USEFUL CONTENT

**What prose cannot control — API parameters only** [PUBLISHED]. These "will not change based on prose like 'make it longer'"; set them in the API call:

- `model`: `sora-2` or `sora-2-pro`
- `size`: `sora-2` supports 720x1280, 1280x720; `sora-2-pro` adds 1024x1792, 1792x1024, 1080x1920, 1920x1080
- `seconds`: "4", "8", "12", "16", "20" (default "4")
- `characters` (optional): up to two uploaded characters, by ID from the Characters API

Endpoints: create video `POST /v1/videos`; create character `POST /v1/videos/characters`; extend `POST /v1/videos/extensions`; edit `POST /v1/videos/{video_id}/edits` [PUBLISHED].

**Length rule:** the model follows instructions more reliably in shorter clips; "you may see better results by stitching together two 4 second clips in editing instead of generating a single 8 second clip" [PUBLISHED].

**The prompt anatomy — OpenAI's Descriptive Prompt Template, verbatim:**

```
[Prose scene description in plain language. Describe characters, costumes, scenery, weather and other details. Be as descriptive to generate a video that matches your vision.]

Cinematography:
Camera shot: [framing and angle, e.g. wide establishing shot, eye level]
Mood: [overall tone, e.g. cinematic and tense, playful and suspenseful, luxurious anticipation]

Actions:
- [Action 1: a clear, specific beat or gesture]
- [Action 2: another distinct beat within the clip]
- [Action 3: another action or dialogue line]

Dialogue:
[If the shot has dialogue, add short natural lines here or as part of the actions list. Keep them brief so they match the clip length.]
```

(The guide presents the template as a framework, "not a one-size-fits-all recipe"; leave out what doesn't matter for the shot [PUBLISHED]. Its worked examples also put a `Style:` block first and a `Background Sound:` block last.)

**Style first.** "Style is one of the most powerful levers" — set the overall aesthetic early ("1970s film", "epic, IMAX-scale scene", "16mm black-and-white film") so the model carries it through; then layer shot, action, and light [PUBLISHED].

**Clarity rule, with the guide's own weak → strong pairs** [PUBLISHED]:

- "A beautiful street" → "wet asphalt, zebra crosswalk, neon sign reflection" / table version: "Wet asphalt, zebra crosswalk, neon signs reflecting in puddles"
- "moves quickly" → "jogs three steps and stops at the curb" / "Cyclist pedals three times, brakes, and stops at crosswalk"
- "Cinematic look" → "Anamorphic 2.0x lens, shallow DOF, volumetric light"

**Camera block format (guide's strong example, verbatim):**

```
Camera shot: wide shot, low angle
Depth of field: shallow (sharp on subject, blurred background)
Lighting + palette: warm backlight with soft rim
```

Good framing phrases it lists: "wide establishing shot, eye level", "wide shot, tracking left to right with the charge", "aerial wide shot, slight downward angle", "medium close-up shot, slight angle from behind". Camera motion phrases: "slowly tilting camera", "handheld eng camera" [PUBLISHED].

**One move, one action.** "Each shot should have one clear camera move and one clear subject action." Actions in beats or counts: not "Actor walks across the room" but "Actor takes four steps to the window, pauses, and pulls the curtain in the final second" [PUBLISHED]. Multiple shots in one prompt are allowed if each shot block stays distinct: "one camera setup, one subject action, and one lighting recipe at a time" [PUBLISHED].

**Lighting and palette.** Describe the quality of the light AND name colour anchors: not "brightly lit room" but (verbatim strong example):

```
Lighting + palette: soft window light with warm lamp fill, cool rim from hallway
Palette anchors: amber, cream, walnut brown
```

"Naming three to five colors helps keep the palette stable across shots," and consistent lighting logic across clips is what makes cuts together seamless [PUBLISHED].

**Character consistency in prose.** "Keep descriptions consistent across shots, reuse phrasing for continuity, and avoid mixing traits that may compete" — small phrasing changes can alter identity, pose, or scene focus [PUBLISHED].

**Image reference (first-frame anchor).** Pass an image as the `input_reference` parameter of the POST /videos request; the model uses it "as an anchor for the first frame, while your text prompt defines what happens next." The image must match the target video's resolution; formats `image/jpeg`, `image/png`, `image/webp` [PUBLISHED].

**Dialogue rules.** "Dialogue must be described directly in your prompt. Place it in a block below your prose description" so the model separates visuals from spoken lines. Label speakers consistently, use alternating turns. Timing: "a 4-second shot will usually accommodate one or two short exchanges, while an 8-second clip can support a few more. Long, complex speeches are unlikely to sync well." For a silent shot, one small sound ("distant traffic hiss", "a crisp snap") works as a rhythm cue. The guide's dialogue block format (verbatim):

```
Dialogue:
- Detective: "You're lying. I can hear it in your silence."
- Suspect: "Or maybe I'm just tired of talking."
- Detective: "Either way, you'll talk before the night's over."
```

**Editing and fixing.** "Editing is for nudging, not gambling" — one controlled change at a time, stated plainly: "same shot, switch to 85 mm", "same lighting, new palette: teal, sand, rust". When a result is close, pin it as a reference and describe only the tweak. If a shot keeps misfiring: "freeze the camera, simplify the action, clear the background", get it working, then layer complexity back step by step [PUBLISHED].

**Characters API (reusable characters from video).** Create from a short reference clip: MP4, 2–4 seconds, 720p–1080p, 16:9 or 9:16. Works for animals and objects too. In generation, include the character ID and refer to the character by name in the prompt; no more than 2 per generation recommended [PUBLISHED]. Request shape (verbatim):

```json
{
  "model": "sora-2",
  "prompt": "A cinematic shot of Alfie running through wet grass at sunrise",
  "size": "720x1280",
  "seconds": "4",
  "characters": [
    { "id": "char_123" }
  ]
}
```

**Extension.** Extend uses the full original clip as context (not just the last frame); each extension up to 20 s; a video can be extended up to 6 times, 120 s total [PUBLISHED].

**Ultra-detailed mode.** For cinematic shots the guide shows a full production brief with headed sections: Format & Look (e.g. "Duration 4s; 180° shutter; digital capture emulating 65 mm photochemical contrast; fine grain; subtle halation on speculars; no gate weave"), Lenses & Filtration, Grade / Palette (highlights/mids/blacks separately), Lighting & Atmosphere, Location & Framing (foreground/midground/background layers), Wardrobe / Props / Extras, Sound (diegetic only, with levels), a timed shot list ("0.00–2.40 — 'Arrival Drift' (32 mm, shoulder-mounted slow dolly left)" plus a stated Purpose per shot), Camera Notes, and Finishing (grain overlay, LUT, mix priorities, poster frame) [PUBLISHED].

## WHAT IT MEANS FOR MAKING

The transferable core is the shot grammar, not the API: style stated first; one camera move and one counted action per shot; lighting described as sources plus 3–5 named palette colours; dialogue in its own labelled block, sized to the clip length; the same character wording reused word-for-word across shots. Those rules apply to any text-to-video generator, and the weak→strong pairs are a ready-made prompt-editing checklist [INFERRED]. The API-specific parts (characters by ID, full-clip extension, first-frame image anchor at matching resolution) describe a workflow where consistency is carried by uploaded references rather than by prose alone — the same anchor-to-a-fixed-reference pattern the colourisation research in this programme keeps arriving at [INFERRED].

## FLAGS

- This is the vendor's own guide: every recommendation is OpenAI's claim about its own model [PUBLISHED], not independently measured here. The guide itself warns results vary between runs of the same prompt.
- Sora 2 is a paid API; nothing in the guide is a free route. The value for a no-spend workflow is the prompt anatomy, which transfers [INFERRED].
- The guide's header notes it was updated for newer capabilities (character references, 1920×1080 exports, 20 s maximum, extension, Batch API) — parameter lists may change again; treat the size/seconds lists as current-at-capture, not permanent [PUBLISHED/INFERRED].
