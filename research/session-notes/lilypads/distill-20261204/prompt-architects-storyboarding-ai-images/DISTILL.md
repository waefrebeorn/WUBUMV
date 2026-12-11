# DISTILL — Prompt Architects: "Storyboarding with AI Images (Shot-by-Shot)"

Source: https://prompt-architects.com/blog/562-storyboarding-with-ai-images-shot-by-shot — blog post by Nafiul Hasan, founder of Prompt Architects, dated September 3, 2026 [PUBLISHED]. Vendor blog (the company sells a prompt-structuring tool), but the piece is unusually careful about separating what each image-model vendor actually documents from folklore.

## WHAT THIS IS

A method article on planning a sequence as AI-generated storyboard stills, one shot at a time, without the character, outfit, or grade drifting between panels. Its spine is a five-part shot prompt whose fixed parts are never reworded, plus an honest account of what the vendors themselves admit: OpenAI states the consistency limitation outright, Google publishes reference-image caps instead, and no tool promises an identical match. The fix it offers is a mitigation stack — fixed description, verbatim style tag, a reference image where the model accepts one, and a budgeted review pass — not a guarantee.

## THE USEFUL CONTENT

**The single shot prompt: five parts, fixed order, reused across every shot** [PUBLISHED]:

```
[Subject: fixed physical description, unchanged across every shot]
[Action: what is happening in this specific instant]
[Shot type + camera angle: wide / medium / close-up, eye-level / low-angle / high-angle]
[Setting: where this shot takes place]
[Style tag: identical across every shot in the project]
```

Worked example, verbatim: "A woman in her thirties with short auburn hair, wearing a grey wool coat, reaching for a door handle, medium shot, eye-level angle, rain-soaked city street at dusk, muted color grade with soft directional lighting, cinematic previz style."

Rules that come with the template:

- **Only two fields ever change between consecutive shots: the action and the camera framing.** Subject description and style tag are "the two fields most people accidentally reword slightly between shots, which is the single most common self-inflicted cause of a character or a color grade drifting." Treat the block as a template you fill in, not prose you rewrite from memory.
- **Write the subject description once, at sketch-artist detail** (hair colour, build, clothing), and never shorten it for a later shot "just because it feels repetitive to type."
- **The action line needs one single clear pose.** "Reaching for a door handle gives the model a single clear pose to draw, where arriving at the door leaves it guessing between several plausible poses" — and a guessed pose is where a regenerated version of the same shot drifts most.
- **Shot type and camera angle are a fixed vocabulary, not improvisation**: wide / medium / close-up paired with eye-level / low-angle / high-angle. Learn the small set and reuse the exact words.
- **Setting may tighten or widen inside one scene** (an establishing version of the same street vs. a tighter version) without breaking continuity, as long as the location description stays recognisably the same place.
- **The style tag allows zero variation across a whole project** — "even a synonym swap, cinematic one shot and filmic the next, gives the model two different targets to aim for."

**What the vendors actually document** [PUBLISHED, per-vendor docs checked 2026-09-03 by the author]:

- OpenAI's own guide, under its Limitations heading: the model "may occasionally struggle to maintain visual consistency for recurring characters or brand elements across multiple generations."
- Google's Gemini image guide makes **no** equivalent admission. What it publishes is caps: Gemini 3.1 Flash Image accepts "Up to 4 images of characters to maintain character consistency"; Gemini 3 Pro Image goes up to 5, with separate larger budgets for general object references. Its fastest tier, Nano Banana 2 Lite, is "Not optimized for multiple reference inputs or multi-turn sequential editing."
- Ideogram has a named **Character Reference** feature and describes consistent characters as something that "has long been a challenge in AI image generation."
- Midjourney's older `--cref` and `--oref` parameters have been superseded by an instruction-based Edit Model on current versions — check which version a tutorial was written for before copying its syntax.

**A whole storyboard page in one prompt — only for a few panels** [PUBLISHED]: Google's own guide documents this under "Sequential art (comic panel / storyboard)", with the template verbatim: "Make a 3 panel comic in a [style]. Put the character in a [type of scene]." One generation holds one shared context across its panels, which is why it works at small counts. Past a handful of panels, generate each shot as its own image against a shared reference and assemble in an editing pass.

**Never ask the image model to do the lettering** [PUBLISHED]: shot numbers, camera notes, and dialogue lines inside the generated image run into two limits that recur across every vendor checked — precise text placement and precise placement inside a layout-sensitive composition. The working pattern: "leave the space, add the text after" — generate the frame with a deliberately blank corner or plain caption bar reserved, then add the annotation as a separate text layer in the tool that assembles the storyboard.

**When the character still drifts** [PUBLISHED]: a repeated description is still text the model reinterprets fresh each time; it reduces wording drift but does not anchor anything. Where the tool accepts a reference image, "generate one clean version of the subject first, front-facing, plain background, and feed that same image alongside every later shot's text prompt." Even then, "treat a five- or six-image storyboard with one regenerated outlier as the normal outcome on today's models, not a sign the workflow failed, and budget a short review pass into the timeline."

**Storyboard → reusable shot list** [PUBLISHED]: store the subject description and style tag as saved values, filled in once, and per shot supply only action, angle, and setting. The same subject description, setting, and camera vocabulary then become the backbone of the video-generation prompts for the final sequence. (Vendor note: Prompt Architects' own video prompt generation sits on its Advanced/Team plans; the method above is plan-independent.)

## WHAT IT MEANS FOR MAKING

- This is the stills-first planning layer the Flick corpus keeps arriving at (#543–#548): settle the sequence as cheap stills before any video spend. The five-part template is a compact version of the same discipline — two locked fields (subject, style), two directing fields (action, shot/camera), one place field (setting).
- It independently confirms the corpus's central consistency rule from the vendor-documentation side: rewording is the self-inflicted drift. Castaly (#519) said never re-describe the character; this piece shows the same failure from the other direction — even a synonym swap in the style tag ("cinematic" → "filmic") gives the model a second target.
- The action-line rule (one pose, named exactly — "reaching for a door handle", not "arriving at the door") is the stills version of the one-action-per-shot rule in the video prompt guides (#525, #534, #538): a vague action is where regenerations diverge.
- "Leave the space, add the text after" matches the corpus's caption practice: lettering is a post layer (ASS/overlay), never something the generator is asked to render (#533, #549).
- The reference-image caps (4–5 character images on Gemini tiers) are a hard planning number when a storyboard leans on multi-character reference sets — worth setting beside the video-side reference limits collected at #519 and #552.

## FLAGS

- Vendor blog: Prompt Architects sells the prompt-structuring tool the article's workflow points toward, and plan/pricing details for its own product appear in the piece. The method content is separable from the pitch, but the source is not neutral [PUBLISHED context].
- All vendor claims (OpenAI's limitation sentence, Google's caps, Ideogram's and Midjourney's feature states) are quoted from the article's own reading of vendor documentation "checked September 3, 2026" — not independently re-verified here, and model versions move fast [INFERRED risk].
- The article is dated September 3, 2026 and names model versions (Gemini 3.1 Flash Image, Gemini 3 Pro Image, Nano Banana 2 Lite) whose documentation may already have changed [PUBLISHED date].
- Scope is stills storyboarding for planning/pitch; the transfer to video-generation prompts is the article's own closing claim, stated as a handoff, not demonstrated with a worked video example [PUBLISHED].
