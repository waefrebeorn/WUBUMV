# Study — @eatsimple_x, "(7) Anak itu seketika menjadi monster yang gila 😭"

**Post:** https://x.com/eatsimple_x/status/2125803592837890403 — posted Thu Nov 26, 2026, 04:07 UTC [PUBLISHED]. Post text is Indonesian: "(7) That child instantly became a crazy monster 😭" — the "(7)" marks this as part 7 of a serial. The video's dialogue and burned-in captions are in English.

## The numbers

- Views 108,870; likes 243; bookmarks 178; retweets 16; replies 2; quotes 2 [PUBLISHED].
- Likes/views 0.22%. Bookmarks/views 0.16%. Retweets/views 0.015% [MEASURED from published counts].
- Bookmarks are 73% of likes — a very high save rate next to the like count. For a numbered serial episode, saving is how viewers keep their place in the series; here the bookmark looks like a follow-the-serial tool, not just approval [INFERRED].

## What it is

A 100.9-second episode of a 3D-animated fruit-and-plant people melodrama [MEASURED: 720×720 square, 25 fps, h264; file md5 `ca3471b33eb41f49fa9ee21132e831ad`]. The cast: a young sugarcane-stalk boy, his mother (an aloe vera woman — aloe heals, and her leaf is the prize in the story), a dragon-fruit police detective, a lemon officer, and a withered old stalk man. The setting is a dark industrial room and a back alley at night. The render is polished 3D in a Pixar-like style, gritty and wet-looking, all bruised skin, sweat and dirt on the clothes.

## The story, beat by beat

Reconstructed from the shot grid, the burned-in captions and one ASR pass; dialogue lines are [MEASURED] from ASR and cross-checked against captions where noted.

1. **Cold open, mid-argument.** The boy shouts "Everything I gave you!" straight at camera (0s). A knife slices into green plant flesh; his mother screams "No!" The episode explains nothing — part 7 assumes you already follow the serial.
2. **The transformation.** The boy bites and chews at a stalk on the ground, then his face cracks open with glowing green lightning and he comes up spiky, glowing, changed — the "monster" of the post text. The change is shown as a body change, readable in a single frame.
3. **The standoff (roughly 22–51s).** Police surround him. The boy holds a knife and keeps his mother close. The whole scene is built from very short lines with long pauses between them: "Drop it, talk to me." / "Stay back, don't come any closer." / "Kid, you're surrounded." / "Baby, please." / "Mom, I still need you." (caption cross-check: exact match). The detective states the stakes out loud: "That leaf is her last chance to heal anyone." The boy taunts back — "Don't psychoanalyze me, detective" (the burned-in caption spells it "psychoanalyse"), "You're leaking, too" — and the detective gives the ultimatum: "Last chance, let her go." The mother: "Son, don't."
4. **The break (roughly 51–79s).** The scene turns into action: a crowd of poor fruit townsfolk in the alley, a scuffle, an officer down, the detective hurt ("Detective, hang on!" is visible as a caption in this stretch). The boy's cut stalk-top is seen on the ground in his mother's hands. The dialogue here is shouted fragments under action and music — ASR could not separate it cleanly (see Flags).
5. **The escape and the hook (roughly 79–101s).** The mother holds the old man: "We're still in this." Then, of the boy: "He's not himself anymore" / "He's not the same kid anymore." The glowing transformed boy stands alone in the alley. Final line, from the detective: "Seal the block, find him now." The episode ends on a manhunt order — a straight cliffhanger into part 8.

## How it is made

- **Cutting:** 43 shots, average shot length 2.34s, median 1.96s, first cut at 3.36s [MEASURED, PySceneDetect]. The cutting is dialogue-driven shot/reverse-shot in the standoff and faster fragments in the action half. The shot list matches the grid frames well; no supplement was needed.
- **Speech:** English dialogue, one Checkpoint-B ASR pass (distil-large-v3, VAD on, full-file pass, no chunking). 112 words total in the raw transcript, but the honest count is lower: the reliable dialogue is 17 short lines (about 66 words) in the first ~51 seconds, each line delivered at a normal pace with long tense pauses between lines. The tool reports 94 wpm over speech time, but that figure is diluted by two long low-confidence segments over the action half (see Flags) — the real device is sparse talk: roughly two-thirds of a word per second of runtime in the talk half, then almost none.
- **Captions:** plain white bold line subtitles at the bottom of the frame, one line at a time, matching the spoken lines (spot-checked at several points against ASR: agreement, apart from the analyse/analyze spelling difference) [MEASURED].
- **Sound design of the writing:** every line does a job — demand, refuse, warn, plead, threaten. There is no narration and no line that only describes feelings; the feelings are carried in reaction shots between the lines [INFERRED from the transcript and grid].

## Maker or reposter?

The account is "Eat Simple" (@eatsimple_x, 71,882 followers), with an Indonesian bio that translates as "Find food treasures on this account" and a business-inquiries DM line, and 5,416 media posts [PUBLISHED]. That is the profile of a high-volume food-content aggregator, not a single animation studio. Neither this video nor the companion post studied alongside it carries any watermark, logo or maker credit in the frames checked [MEASURED]. The two videos also differ from each other in caption system, frame rate and story world (see the bread-girl study), which points to the account collecting serials from more than one source [INFERRED]. Whoever made the film, the English dialogue under an Indonesian caption post says it was made for the global English-language short-drama audience and is being distributed to an Indonesian feed [INFERRED].

## What is new or notable here

- **A standoff carried by silence.** The talk half runs on 2-to-9-word lines separated by long pauses and reaction shots. Tension comes from what is not said and from who is holding the knife, not from fast talk — the opposite of the dense-dialogue serials in this same wave.
- **The stakes are a body part, stated once.** One line ("That leaf is her last chance to heal anyone") prices the whole scene: the mother's leaf is medicine, the knife threatens it, and injury in this world is "leaking." The plant-body logic does all the work — no exposition dump.
- **The transformation is a visible state change.** Green lightning cracks and spikes: any single frame after the change tells you the kid is no longer the kid. The mother's closing lines ("He's not himself anymore") only confirm what the picture already showed.
- **Bookmarks at 73% of likes.** On a mid-serial episode, the save button is being used as a series bookmark. Approval (likes) is weak at 0.22% of views; the save rate is the number that shows the serial is being followed.

## Flags — kept, not fixed

- ASR segments 50.7–78.7s and 78.7–97.7s are single smeared segments (no_speech_prob 0.30, lower confidence) over the action half; their text recycles earlier lines ("after everything i gave you same taste always") and is **not** reliable as a transcript. Shouted dialogue does exist in that stretch (captions "Don't let him." and "Detective, hang on!" are visible in frames), but the exact words could not be recovered by this pass.
- "Same taste, always" (6.3s) and "Dinner's is" (50.2s) are probable ASR mis-hears; no caption cross-check was available at those points. Left as heard.
- The old stalk man's role (victim? father? earlier-episode character) is not explained inside this episode; any reading of him is inference from the serial format, not from this video.
- Whether the mother or the boy cut the leaf in the opening seconds is ambiguous in the sampled frames; the knife, the cut flesh and her scream are clear, the hand is not.
