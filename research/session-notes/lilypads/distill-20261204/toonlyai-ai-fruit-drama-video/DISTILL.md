# ToonlyAI — "AI Fruit Drama: Make a Full Episode + Prompts" (distill)

Source: https://www.toonlyai.com/blog/ai-fruit-drama-video

## WHAT THIS IS

A complete worked example of the AI fruit-drama format: a 30-second episode taken from cast sheet to four copy-paste clip prompts, with the model picked per shot and a posting checklist. The format itself: cartoon fruit characters act out soap-opera storylines (dates, rivalries, betrayals) in episodes under a minute, posted as a numbered series [PUBLISHED]. The guide says the format took off on TikTok in late February 2026 with strawberry/husband/eggplant clips, and that a mid-March dating-show parody, Fruit Love Island, was reported drawing millions of views per video [PUBLISHED, citing Daily Dot coverage]. The reasoning given for why it works: a fruit character is readable in half a second ("nervous avocado," "glamorous peach"), and because nobody mistakes a peach for a person, the melodrama can play bigger than in a live-action skit [PUBLISHED].

## THE USEFUL CONTENT

**Cast sheet discipline.** Keep the cast to two or three characters for a 30-second episode; more and nobody gets a real line [PUBLISHED]. Each character gets a name, a look, a voice, and a want. The look text is pasted unchanged into every clip prompt — the guide's example cast sheet:

- Avery Avocado — "a small avocado character with glossy dark-green skin, a pale-green face, big brown eyes, a black bow tie and a bouquet of red roses" — voice "nervous, fast, slightly high" — wants to impress Penny and save his rooftop restaurant [PUBLISHED]
- Penny Peach — "a round peach character with soft orange-pink skin, one green leaf on top, long eyelashes, a red evening gown and a small red notebook" — voice "calm, low, amused" [PUBLISHED]
- Stella Strawberry — "a bright red strawberry character with yellow seeds, a leafy green crown, a white chef's hat and a white apron" — voice "loud, cheerful, fast" [PUBLISHED]

Before any video, generate one full-body reference portrait per character on a plain background, so the design is locked before spending on clips; a matching still can also be animated directly with Image to Video [PUBLISHED]. Portrait prompt, verbatim:

> "A cute 3D cartoon avocado character with glossy dark-green skin, a pale-green face, big brown eyes and a black bow tie, holding a bouquet of red roses, standing and facing the camera, full body, plain soft cream background, polished 3D animation style, soft studio lighting." [PUBLISHED]

The consistency rule, attributed to Google's Veo guidance: name each character, give them a voice style, and repeat the full description unchanged in every prompt [PUBLISHED].

**Five-beat structure for 30 seconds.** The episode must work for a viewer who lands on episode three first, so it needs a shape that works without context [PUBLISHED]:

1. Hook (0–3s) — an image or line that raises a question instantly (Avery rehearses his opening line in a spoon's reflection)
2. Setup (3–10s) — who wants what, and where (Penny arrives; Avery offers roses)
3. Twist (10–17s) — the reveal that flips the situation (Penny opens a notebook: this isn't a date, it's a review)
4. Clash (17–24s) — the emotional peak, or chaos (Stella bursts out: the toast is on fire)
5. Cliffhanger (24–30s) — an open question that earns a follow (Penny will be back tomorrow, with a guest)

Two rules: one spoken line per clip, ideally from one character, so the model isn't juggling voices; and end on an unanswered question — "a punchline gets a laugh, but a question gets a follow" [PUBLISHED].

**Clip prompt anatomy.** Each prompt opens with shot type and camera ("Close-up with a slow push-in," "Medium two-shot, static camera," "Medium shot, handheld camera"), then the scene, then each character introduced by name with the full look description pasted in, then the action, then the dialogue, then sound in its own sentences, then style words and format at the end ("Polished 3D animation, warm candlelight, vertical 9:16") [PUBLISHED]. Dialogue follows the format: speaker name + "says in a [voice description] voice:" + the words, with **no quotation marks**, because the guidance warns quotes can produce on-screen text [PUBLISHED]. Example, verbatim from clip 1:

> "Avery Avocado says in a nervous, fast, slightly high voice: Okay. Be cool. It's just dinner with Penny." [PUBLISHED]

Sound is written as its own beats, not decoration: "Sound effect: a pen click, then soft violin music stops abruptly" lands the twist; "Sound effect: a single dramatic piano chord" lands the cliffhanger [PUBLISHED].

**Line-length and voice rules.** Speech runs at about 2.5 words per second, so an 8-second clip holds 20 words at most; aim for 8–15 words so the character has time to react [PUBLISHED]. One speaker per clip where possible; if two characters talk, each line gets its own speaker name and voice description [PUBLISHED]. Describe each voice the same way every time — "'Calm, low, amused' in episode one should still be 'calm, low, amused' in episode ten" [PUBLISHED]. If a line comes out garbled, re-roll first; if it fails twice, shorten it or simplify the words [PUBLISHED].

**Model per shot.** Veo 3.1 Lite as the default for dialogue clips (native audio, 9:16, lowest cost); Kling 3.0 (5 or 10s) for the busiest action beat, since 10 seconds gives slapstick room to land; Veo 3.1 Fast (1080p) for one hero shot reused as a series opener; Veo 3.1 Lite with sound off for silent reaction shots [PUBLISHED].

**Posting checklist.** Trim a few frames at each cut when stitching; burn in captions (sound-off scrollers, and captions cover any word the model slurred); put the series tag on screen in the first second ("Table for Two, Ep. 1") in the same format every time; end with a question matching the cliffhanger ("Who is Penny bringing?"); post on a schedule and open later episodes with a one-line recap [PUBLISHED]. Open with the most dramatic frame — the episode "lives on its first two seconds" [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- The cast sheet is the whole consistency system: one fixed look string and one fixed voice string per character, pasted word-for-word into every prompt, plus a locked portrait still before any video spend. Nothing here depends on a special consistency feature.
- The five beats map onto four clips, not five: hook+setup share clip 1, setup+twist share clip 2. The beat grid is a story shape, and the clip grid is a budget shape; they don't have to line up one-to-one [INFERRED].
- Dialogue craft is mostly arithmetic: ~2.5 words/second, 8–15 words per line, one speaker per clip. The reaction time is budgeted into the line length, not added after.
- Sound effects are doing plot work (pen click = the twist, piano chord = the cliffhanger), so they belong in the prompt as separate named sentences, not as a general "dramatic music" instruction.
- The cliffhanger is a question, not a reveal: the follow comes from the unanswered question, and the on-screen end question repeats it.

## FLAGS

- This is a vendor guide for ToonlyAI; the model recommendations route to models sold inside its own studio, and all costs are in its own "stars" currency (star prices stated as of October 2026). Treat cost figures as the vendor's pricing, not market prices [PUBLISHED].
- The guide attributes the no-quotation-marks dialogue format and the repeat-the-description rule to "Google's current format" / "Google's Veo guidance" with a link to Google Cloud docs; the wording is the guide's summary, not a verbatim quote from Google [PUBLISHED].
- The guide itself flags that the format drew criticism: the OECD's AI incident monitor logged reports of fruit videos spreading sexist and racist stereotypes, and copycat content recycles the same cheating-and-revenge plot. Its own advice: original characters, no demeaning stereotypes, vary locations/conflicts/beats between episodes (it cites YouTube's inauthentic content policy excluding mass-produced templated video from monetization) [PUBLISHED].
- Nothing here is measured: no view counts, retention figures, or success rates are given for the example episode; the "millions of views" claim for Fruit Love Island is attributed to news coverage, not shown [PUBLISHED].
- Whether the four example prompts produce the episode as described was not tested in this pass [INFERRED].
