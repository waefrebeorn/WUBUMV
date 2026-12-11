# Distill — Runway Gen-4 References: Consistent Characters Guide (DreamDrive)

Source: https://www.dreamdrive.ai/learn/runway/runway-gen-4-references-consistent-characters/ — published 2026-11-11 [PUBLISHED]. Fetched in full on the plain route, 2026-12-05.

## WHAT THIS IS

A how-to guide for Runway's Gen-4 References: an image-generation mode where you upload up to three reference images (a character, an object, or a location), name each one with an @ tag, and use the tags inside a prompt so the model composes new stills that keep those people, props, and places recognisable [PUBLISHED]. The stills then go through image-to-video to become the actual shots. The guide covers picking references, the @ tag method, a settings table, a shot-list workflow, and common problems.

## THE USEFUL CONTENT

**How it works** [PUBLISHED]

- Up to three reference images; each stands for one thing you want to keep: a character, an object such as a car or a product, or a location.
- The output is a still image, not video: "References generates still images that keep your referenced elements consistent. You then use those stills as start images in Runway's image-to-video mode to produce the moving shots."
- "The important shift is that consistency comes from the pictures rather than from ever-longer text descriptions." A written description is still useful, "but the reference image is what the model actually leans on."
- Three is a hard maximum, so prioritise: "usually the character and the location matter most, and small props can be described in words." One slot may be left empty.

**Choosing reference images — five rules** [PUBLISHED]

- One subject per image: the character alone against a plain or quiet background; in a busy group shot "the model has to guess which person you mean."
- Front-facing, evenly lit: neutral expression and soft light give the model the most information; dramatic side lighting "hides half the face."
- Show the distinctive details: a signature jacket or bag visible and in focus.
- Locations need the layout, not the mood: "A wide, clear shot of the room or street works better than an atmospheric close-up of one corner."
- Keep style consistent across the set: "A photographic character next to an illustrated location will pull the output in two directions."

**The @ tag method — five rules** [PUBLISHED]

1. Name references clearly: "@mara, @redcar, @kitchen rather than @image1, @image2."
2. Place each tag where the noun would go: "@mara sits at the table in @kitchen, morning light through the window, medium shot."
3. Describe the new elements, not the referenced ones: "You do not need to re-describe Mara's hair; describe what she is doing, the framing and the light."
4. Specify the shot type: close-up, medium, wide, over-the-shoulder — "Consistency across a sequence comes partly from coherent framing choices."
5. Use the same tags across every shot in the scene: "Reuse the identical reference set for the whole sequence; swapping one image mid-scene is where drift creeps in."

**Settings table (verbatim "Start with" column)** [PUBLISHED]

| Setting | Start with |
| --- | --- |
| Reference images | One clean image per element, consistent style |
| @ tags | Short, memorable nouns |
| Prompt | One sentence with every tag used once |
| Aspect ratio | Your final delivery ratio |
| Fixed seed | On once you have a good composition |

**The shot-list workflow — five steps** [PUBLISHED]

1. Create or choose the three references and save them in a project folder with their names.
2. Write the shot list in plain language, one line per shot, each using the tags.
3. Generate each still with References, keeping the same reference set and aspect ratio throughout.
4. Send each approved still through image-to-video with a short motion prompt.
5. "Record the prompt, seed and reference files for each shot so you can regenerate a single shot later without redoing the scene."

Order of work: "Generate stills in order of difficulty, starting with the simplest framing. If the character holds together in a wide shot and a medium shot, close-ups will usually follow. If the face is already wrong in the first still, fix the reference image before generating more."

**The worked example (verbatim)** [PUBLISHED]

```
@mara leans against the doorway of @kitchen holding a mug, looking out of the window, soft morning light, medium shot at eye level, 35mm film look
```

And the cutting rule that goes with it: "keep the lighting phrase identical across the scene so the shots cut together."

**Common problems — four named failures and fixes** [PUBLISHED]

- Character looks like a cousin, not a twin: replace the reference with a sharper, front-on image, and reduce how much the prompt asks the character to change (new outfit, new hairstyle).
- Two references merge into one: make the references visually distinct and name them unambiguously in the prompt.
- Location is right but the layout flips: add a clear spatial cue — "window on the left, door behind her".
- Still is consistent but the video drifts: use smaller movements and 5-second clips in image-to-video; "consistency in the still does not guarantee it through large motion."

## WHAT IT MEANS FOR MAKING

- The @ tag is the same device as Seedance's @Image binding (#521) and Kling's coreference labels (#574), but Runway's version is the most noun-like: the tag sits in the sentence exactly where the thing's name would go, and the prompt stays an ordinary scene description. One sentence, every tag used once, is the stated prompt budget.
- The three-slot ceiling forces a casting decision the other tools hide: character and location get pictures, props get words. That matches the corpus's recurring finding that words alone are weak carriers for identity but fine for small objects.
- "Locations need the layout, not the mood" is a set-design rule worth keeping separate from character rules: a set reference is a floor plan in picture form, and a flipped layout is fixed with a spatial sentence, not a new image.
- The workflow is stills-first end to end — references → stills → image-to-video — the same shape as the Flick method (#543, #544) and the Rangy workflow (#581): settle every frame as a still, spend video generations only on approved frames, and log prompt + seed + reference files per shot so one bad shot can be redone alone.

## FLAGS

- Third-party tutorial site (DreamDrive), not Runway's own documentation. The three-reference limit, the @ tag behaviour, and the panel layout are the site's claims; the guide itself warns "the exact labels and layout of the References panel change from time to time," so interface details may already have moved. [PUBLISHED]
- No measurements anywhere: no consistency scores, no failure rates, no side-by-side tests. Every rule is stated practice. [MEASURED — absence noted from the fetched page]
- Scope is the stills stage only: the guide hands off to image-to-video in one paragraph and gives no motion-prompt detail beyond "short" and "smaller movements," so the video half of the pipeline is asserted, not covered.
