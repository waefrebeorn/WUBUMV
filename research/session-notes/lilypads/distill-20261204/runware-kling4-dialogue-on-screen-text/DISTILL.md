# Item 79 — Runware Docs: "Dialogue and on-screen text" (Kling VIDEO 4.0)

URL: https://runware.ai/docs/models/klingai-video-4-0/guides/dialogue-and-on-screen-text
Published 2026-10-22, updated 2026-10-23 [PUBLISHED]. Retrieved in full on the plain-fetch route, 2026-12-05.

## WHAT THIS IS

Runware's official API guide for Kling VIDEO 4.0, covering the two things the model takes from the prompt alone: spoken lines with lip sync, and readable text drawn inside the frame (signs, packaging, burned-in subtitles). There is no separate speech parameter — everything rides in the `positivePrompt` string next to the shot description (model ID `klingai:kling-video@4.0`) [PUBLISHED].

## THE USEFUL CONTENT

**A spoken line = quotes + who + how.** Whatever sits between the quotation marks is "what the character says, word for word" [PUBLISHED]. The guide says a line works best when the prompt answers three questions: who says it (named by role or position, e.g. "the founder", "the woman on the left"), the exact words (in quotes), and how it sounds — the delivery note carries age, tone, pace and emotion. The worked example, verbatim:

> "She looks into the lens and says in warm, natural American English, at a relaxed pace: 'We make every batch in small runs, so it's always fresh when it reaches you.' She smiles at the end. … Audio: her voice clear and close, quiet room tone, no music, no subtitles."

Note the trailing `Audio:` clause — it specs the voice's closeness, the room tone, and explicitly excludes music and subtitles [PUBLISHED].

**Match line length to clip length.** "An eight-second clip comfortably holds one or two short sentences." A speaker who has to rush a paragraph "loses the natural pauses that make the delivery believable", and a line much shorter than the clip "can be padded with invented words to fill the time". For longer copy, raise `duration` rather than packing more words in [PUBLISHED].

**Language and accent live in the delivery note.** To get speech in another language, "write the line in that language and name the language in the sentence that introduces it". Accents go in the same place: English takes American, British and Indian accents; Chinese takes regional accents and dialects such as Cantonese. Supported speech languages: Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French and Hindi [PUBLISHED].

**One presenter across languages:** text-to-video regenerates the person every take, so pass the presenter as a reference image or save her as an element, and change only the line [PUBLISHED].

**Conversations need a schedule.** Assign every line to an identifiable speaker, put each turn in a time slot, and write the camera cut into the same slot — "the camera is on whoever is talking". Two sentences must be stated outright because they "keep lines from overlapping and voices from blending": "Only one person speaks at a time" and "each person has a distinct voice". The worked example runs three lines across 0–4 s / 4–8 s / 8–12 s slots, each slot opening with the shot description, then the speaker, then the quoted line [PUBLISHED].

**Burned-in subtitles need a full spec.** Position, style, and a time range per line, with each subtitle matching its spoken line word for word. The worked example, verbatim:

> "Burn in English subtitles at the bottom center inside the title-safe area, 12% above the bottom edge, in bold white sans-serif text on a rounded black panel, one line at a time, each subtitle appearing and disappearing in sync with its spoken line."

The per-line timestamps do double duty: they schedule the speech and tell the model when each subtitle appears. Keep the panel inside the title-safe area and to one or two lines. This is the deliberate opposite of the "no subtitles" exclusion used when subtitles are not wanted [PUBLISHED].

**In-scene text (signs, packaging): spell it exactly, in quotes, and pin it to its surface.** If the camera moves, ask for the text to stay fixed to its surface. Worked example, verbatim:

> "A large hand-painted sign on its side reads 'TACO LIBRE' in bold yellow letters, and a chalkboard menu by the window reads '3 TACOS $9'. The text stays sharp, correctly spelled, and fixed to the truck as the camera moves."

The guide's rule: "Keep in-scene text to strings that short, and add longer copy in post." A store name and a price are the demonstrated ceiling [PUBLISHED].

The guide's own six-point summary: (1) Quote every line exactly. (2) Describe the voice, not just the words. (3) Write the line in its own language; name the language and accent in the same sentence. (4) Schedule conversations — speaker + time slot + one-at-a-time stated. (5) Ask for subtitles with a full spec. (6) Keep in-scene text short [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- Dialogue prompting is a three-part habit — speaker, quoted words, delivery note — and the delivery note is where character lives (age, tone, pace, emotion). Skipping it leaves the performance to chance.
- The clip-length rule is a budgeting rule: count the words against the seconds before generating, and lengthen the clip instead of cramming. A too-short line is not safe either — the model may invent words to fill the time, which is a real failure mode for scripted work.
- Multi-speaker scenes are written like a shooting script: time slots, cuts written into the prompt, and the two anti-overlap sentences stated plainly. The overlap problem is solved by saying so, not by hoping.
- Burned-in subtitles and signage are promptable, but only at short-string scale with an explicit style/position/timing spec. Anything longer belongs in post — the same split the corpus already uses (generate the picture, typeset the words afterwards).
- The `Audio:` tail clause (voice closeness, room tone, "no music, no subtitles") is a reusable closing block for any dialogue shot on this model.

## FLAGS

- This is Runware's documentation for its own API hosting of Kling VIDEO 4.0 [PUBLISHED]; the prompting behaviour described is the vendor's claim, not independently measured here. No success rates, failure rates, or test counts are given anywhere on the page — every claim is stated as how the model works, with one worked example each.
- Kling VIDEO 4.0 postdates the Kling 2.6 / 3.0 guides already in this corpus (#573, #574, #580); the quote-the-line convention matches those, but the explicit "short line gets padded with invented words" warning and the subtitle-spec method are new here and are this guide's claims, not cross-checked against Kling's own quickstart.
- The four-language greeting examples are referenced on the page but their prompt text was not fully captured in the fetch; the method (line in its own language + language named in the introducing sentence) is stated in the body text and is what the distill relies on.
