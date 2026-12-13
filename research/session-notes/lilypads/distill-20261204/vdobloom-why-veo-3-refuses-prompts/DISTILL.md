# Why Veo 3 Refuses Prompts — VdoBloom guide

Source: https://vdobloom.com/blog/why-veo-3-refuses-prompts/ (updated 31 October 2026)

## WHAT THIS IS

A guide on VdoBloom's own blog [PUBLISHED] explaining why Google's Veo 3 / Veo 3.1 refuses prompts that look harmless, how to read the error you got, and how to rewrite the prompt in literal terms so the same idea passes. VdoBloom is a reseller platform that hosts Veo and other models, and the post discloses that ("VdoBloom is our platform"). The guide is explicit that it is not a bypass guide: if an idea breaks Google's policy, no rewording should make it pass. What it covers is the false-positive case — a legitimate idea caught by accident.

## THE USEFUL CONTENT

**Three things get checked, not one.** Every request — Gemini app, Flow, or API — passes safety filters before and after generation, and the check covers the prompt text, any uploaded image, and the finished video *and its audio* [PUBLISHED]. Google's API docs, as quoted here: Veo "will sometimes block a video from generating because of safety filters or other processing issues with the audio." A clip can be refused because of a spoken line or a sound cue even when the picture is fine.

**Three error shapes, three meanings** [PUBLISHED]:
- "The prompt couldn't be submitted or it might violate our policies" = the input tripped a filter; nothing was generated.
- Fewer videos returned than requested = some outputs were generated, then blocked after generation.
- A message carrying a support code = the number names the category that fired.

**Support codes → categories** [PUBLISHED, presented as Google's published mapping]:

| Category | Support codes |
| --- | --- |
| Child | 58061214, 17301594 |
| Celebrity | 29310472, 15236754 |
| Sexual | 90789179, 43188360 |
| Violence | 61493863, 56562880 |
| Third-party content | 35561574, 35561575 |
| Dangerous content | 62263041 |
| Hate / Toxic / Vulgar | 57734940, 22137204 / 78610348 / 32635315 |
| Prohibited content | 89371032, 49114662, 63429089, 72817394, 60599140 |
| Video safety violation / Other | 64151117, 42237218 / 74803281, 29578790, 42876398 |

Two rows do most of the damage [PUBLISHED]: the **Sexual** category includes "suggestive," so a swimsuit, a dance, or a romantic scene can be blocked with nothing explicit in it; and the **Child** category sits behind many refused family photos — Veo's API runs image-to-video with people set to "allow_adult," so a photo containing a child, or anyone the classifier reads as young, is likely rejected however innocent the scene.

**The six false-positive families** [PUBLISHED]:
1. Photos with real faces — your own selfie can trip Celebrity (resembles a famous person) or Child (you look young).
2. Swimwear, gym, dance, romance scenes — "sexy", "seductive", "hot", "tight" push a clothed scene into Sexual.
3. Action and horror words — "blood", "shoot", "kill", "gun", "explosion" flag as Violence or Dangerous even in obvious fiction.
4. Brand and character names — a cartoon character, franchise, sports team, or logo triggers Third-party content.
5. Dialogue lines — slang, insults, or references to real people can block the audio track.
6. Medical or anatomy scenes — surgery, injuries, body descriptions can be read as graphic.

**The seven-step rephrase method** [PUBLISHED]:
1. Find the trigger: match the support code to the table; if there is no code, remove one element at a time (photo, dialogue, a name, a mood word) and retry the shortest version.
2. Replace mood adjectives with visible detail — clothing, setting, light, movement: what the camera sees.
3. Describe the action, not the harm — cause and reaction, no wounds or weapons named.
4. Swap names for original descriptions — invent your own character, product, or team.
5. Make dialogue short and neutral, or generate without dialogue and add a voiceover afterwards.
6. Use an adult-only photo with a clear, well-lit face; crop out bystanders, especially children.
7. Stop after two tries — repeated attempts on the same idea can get an account restricted; if the literal version still fails, change the idea or the tool, not the wording.

**Before → after rewrites, verbatim** [PUBLISHED]:
- "Sexy woman on the beach" → "A woman in a blue one-piece swimsuit walks along the shoreline at sunset, handheld camera, waves at her feet"
- "He gets shot in the alley" → "He stumbles back against a brick wall as sparks fly off a pipe beside him, the camera shakes"
- "Pikachu dancing in Times Square" → "A small round fox spirit with glowing blue ears dances on a busy city crossing at night, neon signs behind it"
- "Zombie with blood pouring from its face" → "A pale figure in torn clothes shuffles out of the fog toward the camera, slow push-in, cold blue light"
- Dialogue: "Elon, you idiot, buy my app!" → Dialogue: "You have to try this app." said with a grin to the camera
- "Surgeon cutting open a patient" → "A surgeon in a blue gown leans over an operating table under bright lights, monitors beeping, focus on her eyes"

**Photo rules** [PUBLISHED]: the photo is checked on its own, whatever the prompt says. A face resembling a public figure, anyone who looks under 18, revealing clothing, or a visible logo can each block an image-to-video request. Use a different photo of the same consenting adult, plain background, nobody else in frame.

**Cost of a block** [PUBLISHED]: Google's API documentation says blocked videos are not charged.

## WHAT IT MEANS FOR MAKING

- Diagnose before rewriting. A support code tells you which category fired, so you fix the actual trigger instead of randomly softening the whole prompt. The code table above is the lookup.
- Audio is a separate refusal surface. Dialogue lines need the same scrubbing as the picture prompt — names, insults, and slang in a spoken line can kill an otherwise clean clip. When a line keeps failing, generate silent and add the voice afterwards.
- The literal-description discipline is not just filter management. The guide's own point — Veo follows camera, light, and action detail far more closely than adjectives — means the rewrite that passes is usually also the better prompt: name the clothing, the setting, the camera move, not the mood.
- "Describe the action, not the harm" is a staging technique, not only a wording one: reaction shots (stumble, sparks, camera shake) carry violence beats without naming a weapon or a wound.
- The two-try limit is an account-safety rule worth adopting as a working habit: two literal rewrites, then change the scene or the model.
- When a legitimate clothed, adult scene keeps landing in "suggestive," the guide's honest answer is a different model whose provider permits that content — more rewording is not the fix.

## FLAGS

- Vendor content: VdoBloom sells access to Veo and to the alternative models it recommends, and the post ends in a model/price table for its own platform. The refusal mechanics are stated as Google's behaviour, but the framing serves the platform. Credit prices (Veo 3.1 Fast 25 / High Quality 100 credits, etc.) are VdoBloom's own and are not Google's pricing [PUBLISHED as the platform's figures].
- The support-code mapping is presented as published by Google, but this distill did not independently check it against Google's documentation; treat the table as the guide's claim until verified at the source [INFERRED risk, not a contradiction].
- "Blocked videos are not charged" is attributed to Google's API documentation; the same is not necessarily true on every reseller or surface [PUBLISHED claim, scope unstated].
- The guide's consent rules (own photo or agreed, never minors, no deceptive public-figure content) are stated as platform rules plus law; they are summarised here as published, not as legal advice.
