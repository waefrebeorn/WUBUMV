# Dawnwood — Seedance 2.0 Prompt Guide for Story and Drama Shots

Source: https://dawnwood.ai/guides/seedance-2-0-prompt-guide/ — published 2026-11-21 [PUBLISHED].

## WHAT THIS IS

A prompt-writing guide for ByteDance's Seedance 2.0 video model, written by Dawnwood, a studio that makes AI vertical dramas (9:16 short series) and sells a console that automates the same pipeline. Every rule in it comes from prompts their builder writes for their own released series, corrected shot by shot as renders broke. The guide itself labels each rule either "General" (how Seedance prompting works for anyone) or "Our observation" (one studio's render experience, not a ByteDance rule) [PUBLISHED]. That labelling is kept in this distill: anything marked as their observation below is a claim from their productions, not a verified fact about the model.

## THE USEFUL CONTENT

### The prompt template, in their exact order

```
CORE: photorealistic live-action | cinematic | fine film grain | 9:16 vertical short.

SCENE (@Image1): [the location, one or two sentences].

CHARACTERS: @Image2 is [Name A, short look: age, hair, outfit]. @Image3 is [Name B, short look].

IN THE PICTURE: only [A] and [B]. Nobody else appears.

TIME OF DAY: [night]. WEATHER: [light rain, if outdoors].

This is ONE continuous [N]-second segment with [K] hard cuts, in this order:

Cut 1 ([shot size]): [action, one direction]. FACE: [physical expression].

  [A] speaks this line to [B]: "[line]". Only [A]'s lips move.

Cut 2 ([shot size]): ...

CONTINUITY: each character matches their reference sheet in every cut.

With several characters in frame, each appears exactly once per cut; left/right placement stays the same.

CAMERA: [one move per cut].

DIALOGUE: every spoken line is lip-synced to its speaker.

Audio: only the spoken dialogue and natural ambience. No background music.

No on-screen text, subtitles or watermark.
```

The `@Image` tokens are the uploaded reference images in order — scene first, then people — and the same token always means the same person everywhere in the prompt [PUBLISHED].

### The anti-clone line, verbatim

Added to every shot with two or more characters, because Seedance sometimes renders two copies of one reference or bleeds one person's hair or outfit onto another [PUBLISHED as their observation]:

> With several characters in frame, each listed character appears exactly once per cut, matching only their own reference sheet, never two people with the same face or outfit; left/right placement stays consistent across cuts.

Each person also gets a short distinct description next to their token (age, hair colour, outfit), especially when two characters share a gender.

### Speaker lines: name the speaker AND the listener

Their builder's form is: "[Name] speaks this line: ... only [Name]'s lips move; everyone else keeps their mouth closed and listens," plus the speaker's short look so the model cannot swap people [PUBLISHED]. Every line also needs an addressee written into the action ("she says it to Daniel, eyes on him"); without one, the speaker tends to talk to the lens or to whoever is nearest. A single speaker's eyes go past the frame edge, not on the lens, unless direct address is wanted.

For a phone call, the caller is marked off-screen and every mouth on screen stays closed for that line; if you write "they speak," the person on screen lip-syncs the caller's words. When the on-screen character talks into the phone, they report Seedance sometimes renders her mouth closed anyway, so they add lip sync to that shot in post rather than fight it in the prompt [PUBLISHED as their observation].

### Size limits per generation (their observed numbers)

- At most **7 beats** per generation; past that the engine drops the last ones.
- Dialogue groups: at most **4 spoken lines** and at most **2 speakers**; with three or more speakers, lines get dropped or improvised.
- A dialogue group longer than about **20 seconds** drifts in its back half.
- Never put the most important line or hit on the last beat of a long group — the tail is where the model compresses.

All [PUBLISHED as their observation].

### Motion, faces, and wording rules

- **One camera move per cut, one direction of motion per cut.** They attribute the one-move rule to BytePlus's ModelArk guidance for Seedance 2.0 [PUBLISHED as their attribution]. Within a cut, chain two or three same-direction actions; no advance-then-retreat, no nod-then-shake; let the camera land on a definite end frame.
- **Faces as muscles, not adjectives.** Their example recipe for a smile: "mouth corners lift a few millimetres without showing teeth, cheeks rise slightly, the eye ring tightens so the smile reaches the eyes." Emotion words like "sad" produce a generic face.
- **Describe only what is present.** Negations still name the object: "She is not wearing her cloak" can put the cloak back on. Write the positive state ("her shoulders are bare, the cloak hangs on the chair") or leave the object out. The exception is general failure lines like "No on-screen text, subtitles or watermark," which they do use.
- **Reference sheets control the look; the cut controls the expression.** State that face, build and costume come from the sheet, but each cut's expression comes from that cut's direction — otherwise characters hold the sheet's blank face.
- **Names in dialogue get drawn.** If a line says "Your father knows," a father may appear in the doorway. The cast list ("IN THE PICTURE: only...") plus a statement that named people are talked about, not present, is the fix. Crowds, when wanted, are unnamed, out of focus, never speaking.
- **Audio: dialogue and ambience only, no music** (score is added in the edit; a generated soundtrack differs per clip). In a no-dialogue group, state explicitly that nobody speaks, shouts or calls out, or a silent fight gets invented shouting.
- **Fights:** state full real-time speed ("a real fight at full speed: fast strikes that land hard, bodies react instantly. No slow motion, no posed holds"), keep to seven beats or fewer, and give the hero a setback rather than a clean sweep. For longer fights, use a motion reference instead of asking the model to invent choreography.
- **Time of day on every group, weather on every outdoor group.** The scene image is treated as geometry only; those two lines decide the light, and without them sky, light and wet ground drift between clips.
- **Paperwork shots fail twice:** text on contracts, letters, maps and screens comes out unreadable, and the model turns the page toward the camera to "show" it. Keep paper as a prop; put the information in a spoken line.
- **Cut-off lines:** a line ending in a dash can trail into a stray syllable; instead say the voice stops dead after the last word and the lips close.
- **Joining clips:** when the next clip restarts the action, describe the end state of the previous clip and continue from it.

## WHAT IT MEANS FOR MAKING

This is a complete, copy-ready structure for any multi-shot dialogue generation, not just Seedance: look line first, cast pinned to reference tokens, an explicit in-frame list, then numbered cuts each carrying shot size, one action, a physical face recipe, and a named speaker with a named listener. The size limits are the practical part: they tell you how to chunk a script before prompting — scenes must be broken into groups of seven beats or fewer, dialogue groups capped at four lines and two speakers, and the strongest line of a group placed early rather than last. The two failure modes worth stealing for any model are the negation trap (never name an object you don't want drawn) and the named-person trap (anyone mentioned in dialogue may be drawn into frame). The muscle-recipe approach to faces matches what works elsewhere: physical descriptions render, emotion labels don't.

## FLAGS

- This is a vendor page. Dawnwood sells a console and API access that automate exactly this method ("Skip the prompt writing" is the closing sales section, with free credits to start). The guide is genuinely detailed, but it is also marketing for their pipeline [PUBLISHED].
- Every performance number (7 beats, 4 lines, 2 speakers, ~20 seconds) is one studio's production experience, self-labelled "our observation." None of it was independently tested for this distill [INFERRED].
- The one-camera-move rule is attributed to BytePlus ModelArk guidance, but the guide links no source document for it; treat the attribution as unverified [PUBLISHED as their claim].
- The guide assumes Seedance 2.0 accepts multi-cut, multi-line prompts with reference-image tokens in this form; that capability claim comes from the vendor's own examples, not from a render run for this study.
