# CapsAI blog — Veo 3 gibberish subtitles: Google's advice, and adding real captions

Source: https://capsai.co/blogs/veo-3-gibberish-subtitles (fetched 2026-12-05)

## WHAT THIS IS

A vendor blog post (CapsAI sells a captioning tool) that pulls together two things: the known Veo 3 problem of the model drawing garbled, made-up subtitles into clips that have dialogue, and what Google's own documentation said about it as of 11 November 2026. [PUBLISHED] The post is unusually honest for a vendor page: it says plainly that its authors did not generate test clips, so it cannot say how often current models still do this. [PUBLISHED]

The core fact pattern: MIT Technology Review reported on 15 July 2025 that Veo 3 "often adds nonsensical, garbled subtitles" to dialogue clips, including when the prompt explicitly asked for no captions. [PUBLISHED] Google has never published a statement that it is fixed. [PUBLISHED]

## THE USEFUL CONTENT

**Why it happens (best available explanation).** Google has not given a technical explanation and has not published its training data. A researcher quoted in the MIT Technology Review piece pointed out that online videos often have subtitles baked into the frames, so a model trained on them can learn that a video with speech should have text at the bottom. [PUBLISHED]

**How common it was.** One advertising creative director estimated up to 40% of her dialogue scenes were affected in summer 2025. That is one user's estimate, not a measured rate. [PUBLISHED]

**The prompt fix — this is the main reusable technique.** From Google Cloud's current video best-practices page (updated 10 November 2026), the only current Google guidance aimed at this problem:

1. Write the spoken line after a colon, with NO quotation marks. Google's own example marks this as not recommended: `A woman says: "My name is Clara."` — and this as recommended: `A woman says: My name is Clara.` [PUBLISHED]
2. In a negative prompt field, name the things themselves instead of giving orders. Google's prompt guide advises against words such as "no" or "don't" and recommends naming what to leave out. The post's suggested negative prompt — its own wording, untested by its authors — is: `subtitles, captions, on-screen text`. [PUBLISHED]
3. On Gemini Omni there is no separate negative prompt setting; short negatives go inside the main prompt. [PUBLISHED]
4. If you DO want words on screen, say exactly which words. Omni renders requested text readably, and it helps to spell out what any naturally occurring text in the scene should say. [PUBLISHED]
5. If text still appears, regenerate. That was Google's own advice in 2025 and it still costs a generation each time. [PUBLISHED]

**A conflict inside Google's own docs.** Google's Veo 3.1 prompting guide (16 October 2025) tells you to put dialogue in quotation marks — the opposite of the newer best-practices page. The post's rule: the best-practice page is newer, so if text keeps appearing, drop the quotes first. [PUBLISHED]

**There is no off switch and no caption file.** No Google page the authors read (Gemini app, Flow, Gemini API, Google Cloud) documents a subtitles switch or a caption/SRT/VTT output for generated video. [PUBLISHED] The drawn text is part of the picture, not a caption track, so it cannot be toggled off after the clip exists. [PUBLISHED]

**If the clip already has garbled subtitles baked in**, the options are the same as for any burned-in caption, in order of cleanliness: regenerate with the prompt changes above (cleanest, costs credits); crop above the text band (loses frame — a 9:16 clip may no longer fill a phone screen); cover or blur the band (quick, but it shows); AI text removal in an editor (quality depends on the footage). [PUBLISHED]

**Adding real captions afterwards.** Captions must come from the audio of the finished clip, not from the prompt, because the caption should show what the viewer actually hears — generated dialogue can differ from the scripted line. [PUBLISHED] Practical order: finish the edit first (Veo 3.1 clips are 4–8 s, Gemini Omni up to 15 s, so most work is stitched), then caption the stitched video once with any speech-transcription tool, then read the draft against the audio and fix names, unusual words, and early/late timing before export. [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- For any Veo-family generation with dialogue, the default prompt format should be speaker + colon + line, no quotation marks, plus a named-things negative (`subtitles, captions, on-screen text`) wherever a negative field exists. This matches the sound-in-video finding from an earlier distill in this series: the colon format is the dialogue syntax these models are documented around, and quotes are a text-rendering trigger.
- Treat "no captions" as a prompt line that does not work — the 2025 reports show explicit no-caption requests were ignored. Prevention is the colon format plus the negative list, and even then every dialogue clip needs a visual check for stray text before it ships.
- Budget for it: when a dialogue take comes back with baked-in gibberish, the only clean fix is a paid regeneration. Cropping a vertical clip breaks its phone-screen framing, so for 9:16 work regeneration is effectively the only real option.
- Captions belong to the edit stage, not the generation stage. Generate clean, caption once at the end from the actual audio of the assembled cut — never trust the prompt's script as the caption text.

## FLAGS

- The whole post is a CapsAI marketing page for its own caption tool; the workflow steps and prices for that tool (11 languages, no SRT/VTT export, burned-in captions only, export packs from $2) are vendor claims about its own product. [PUBLISHED as the vendor's own description; not independently verified]
- The authors state they generated no test clips, so nothing here measures how often Veo 3.1 or Gemini Omni still draws stray text today. [PUBLISHED]
- The suggested negative-prompt wording (`subtitles, captions, on-screen text`) is the post authors' own application of Google's guidance and is explicitly untested by them. [PUBLISHED]
- The 40% figure is a single user's estimate from July 2025, not a measured rate. [PUBLISHED]
- Whether the problem persists in current models is inferred from the fact that Google's November 2026 docs still explain how to prevent rendered text — suggestive, not proof. [INFERRED]
