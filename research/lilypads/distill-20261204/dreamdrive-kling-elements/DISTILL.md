# Distill — Kling Elements: Consistent Characters Across Clips (DreamDrive)

Source: https://www.dreamdrive.ai/learn/kling/kling-elements-consistent-characters/ — published 2026-10-05, updated 2026-10-15 [PUBLISHED]. Fetched in full on the plain route, 2026-12-05.

## WHAT THIS IS

A how-to guide for Kling's Elements feature: upload reference images of a subject (person, product, pet, vehicle), and Kling preserves that subject's identity when it generates video, so the same character can appear across many clips without the face, outfit, or object drifting between shots [PUBLISHED]. The guide covers what the feature can and cannot do, how to prepare references, how to prompt once a subject is anchored, a settings table, drift fixes, and a test recipe.

## THE USEFUL CONTENT

**What Elements actually is, and its limits** [PUBLISHED]

- It is a reference feature, not a trained model: "Elements steers the generation towards your references; it does not memorise every freckle or stitch. Expect strong resemblance rather than a pixel match."
- It preserves the subject, not the scene — background, lighting, and colour grade still come from the prompt.
- Extreme angles and occlusion weaken it: a face seen from behind, or half hidden by a hand, gives the model less to hold on to.
- Clothing is part of the identity: if the references show a red jacket, the model treats the jacket as part of the subject. Changing outfit between clips means new references or very explicit prompting.
- "Treat it as a strong steer that you back up with good prompting, not a lock you can rely on blindly."

**Preparing reference images — six rules** [PUBLISHED]

1. Use the same subject in the same outfit: identical character, hairstyle, clothing and accessories in every image. "Mixed references produce a blend."
2. Vary the angle, not the look: front view, three-quarter view, and profile; keep expression neutral or mild.
3. Keep backgrounds plain, so the model does not confuse scenery with subject.
4. Match the lighting: soft, even light in all references; dramatic shadows in one image and flat light in another weaken the identity.
5. Fill the frame: the subject large and sharp; a tiny figure in a wide shot gives the model almost nothing.
6. One subject per image: no other people, pets, or hero objects.

Where references come from: generate them in an image model "with a locked style and a consistent description, then pick the three or four that match best" — identical description, identical style settings, change only the angle. Three or four images is the working set: "More images do not help if they are inconsistent, and a single image gives the model too little information about the subject's shape."

**Prompting once the subject is anchored** [PUBLISHED]

- Describe the action, the scene, and the camera. Do NOT re-describe the character in detail: "the references already do that, and a long appearance description can pull the result away from them."
- Keep outfit words consistent: if the references show a yellow raincoat, say "in her yellow raincoat" rather than "in a coat". "Consistency in words supports consistency in pixels."
- One subject per clip to begin with; two elements in one shot is possible but harder.
- Favour moderate motion: "Slow turns, walking, gestures and expressions preserve identity better than running, spinning or fast head movements."
- Name the camera: "Medium shot, static camera" keeps the face at a readable size; very wide shots shrink the subject and reduce resemblance.
- The exact way of naming or inserting an element in the prompt differs between versions — follow the on-screen hint in the current interface.

**Settings table (verbatim "Start with" column)** [PUBLISHED]

| Setting | Start with |
| --- | --- |
| Element references | Three or four clean images, same outfit, different angles |
| Model version | The latest version that offers Elements in the current interface |
| Mode | Standard to test the subject, Professional for keeper clips |
| Duration | 5 s; identity drifts more over longer clips |
| Negative prompt | blur, distortion, deformed face, extra limbs, different person, text |
| Camera movement | Static or a slow push-in |

Duration ranges by model: 5 or 10 s on 2.x models; 3 to 15 s on VIDEO 3.0; 3 to 30 s on Kling 4.0. Professional mode "holds faces and detail more steadily" than Standard.

**The worked example (verbatim)** [PUBLISHED]

```
Element: [your character, three or four reference images, same outfit]

Prompt: She walks slowly through a sunlit market, glancing at a stall of oranges and smiling. Medium shot, slow tracking shot from the side, warm morning light, shallow depth of field, natural colours.

Negative prompt: blur, distortion, deformed face, extra limbs, different person, text.

Mode: Standard. Duration: 5 s.
```

The acceptance test: "Generate the same prompt three times and compare the faces. If they match, change the scene to an evening street and run again; if the identity holds across both, your references are good enough to build a series on."

**Fixing drift — five named failures and fixes** [PUBLISHED]

- Face changes mid-clip: shorten to 5 seconds, slow the motion, keep the face larger in frame, switch to Professional mode.
- Outfit colour shifts: name the colour in the prompt and add the wrong colour to the negative prompt.
- Proportions look off: the references probably mix lens types or angles too aggressively — replace the outlier image.
- Two subjects swap features: generate each subject in its own clip, or give each a distinct silhouette and colour so the model can tell them apart.
- Elements not enough for a hero shot: generate a still of the character in the exact pose needed, then use it as the start frame in image-to-video.

## WHAT IT MEANS FOR MAKING

- This is the Kling-side counterpart to the character-sheet method already in the corpus (#552 GenMagic, #566 InVideo): one canonical reference set, built once, reused everywhere. The new detail here is the angle set (front / three-quarter / profile) shot as separate plain-background images rather than one combined sheet — which lines up with the Luma guide's warning at #579 against combining angles into one sheet.
- The prompt discipline is the same rule the corpus keeps landing on: once a reference carries the look, the prompt carries only action, scene, and camera. Re-describing the character in words actively fights the reference. Compare #519 (Castaly's "keep" sentence) and #537 (EasyVid: point at references, never re-describe).
- "Clothing is part of the identity" is a planning constraint, not a footnote: a costume change is a new reference set. Series design has to decide outfits before the first clip, the same way the fruit-drama guides lock an appearance block (#530, #591).
- The three-generations-same-prompt test is a cheap acceptance gate for any reference set, on any tool: if identity does not hold on a repeated identical prompt, it will not hold across a series.

## FLAGS

- Third-party tutorial site (DreamDrive), not Kling's own documentation. Durations per model version (including "Kling 4.0"), mode behaviour, and feature availability are the site's claims, not verified against Kling's interface here; the guide itself says "Elements may not be available on every model version or plan. Check the current interface and pricing page." [PUBLISHED]
- No measurements anywhere: no consistency scores, no failure rates, no A/B comparisons. Every rule is stated practice. [MEASURED — absence noted from the fetched page]
- The guide deliberately does not give the exact syntax for invoking an element in a prompt ("may differ between versions"), so the one mechanical detail a working pipeline needs most is left to the live interface.
