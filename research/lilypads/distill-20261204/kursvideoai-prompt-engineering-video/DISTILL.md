# KursVideoAI — "Prompt Engineering for AI Video" (course sales page)

## WHAT THIS IS

A sales page for a paid prompt-engineering course by Łukasz Kowalski (KursVideoAI, Poland; "November 2026 Edition"). The course itself (a 168-page PDF, workbook, and a 48-page bank of 150 prompts) is paywalled, so this page is a detailed table of contents plus one fully worked example — not the course. Everything below is what the page itself gives away: the prompt formula, the prompt anatomy, the lip-sync rules as summarised on the page, the prompt-language rule, and one complete filled-in Veo 3 prompt quoted verbatim. The templates' exact wording, the phonetic tables, the 10-point checklist, and the phrase dictionary are named and described but not reproduced on the page — those stay behind the paywall and are flagged as gaps, not filled in.

The course is built around Veo 3 (used via Kie.ai) for spoken dialogue, with LTX 2.3 locally and sample prompts for Runway Gen-4 and Kling covered for other work.

## THE USEFUL CONTENT

**The prompt formula** [PUBLISHED]. Every dialogue prompt is built from the same elements in the same order:

> [9:16 format] + [person] + [location] + [setup without timestamps] + [dialogue] + [style] + [DISPLAY NO TEXT]

The page's reasoning: "AI video prompts are highly repetitive: most of every prompt is the same elements in the same order (format, person, location, setup, dialogue, style, closing instructions)... Fill in, paste, generate."

**The 7-element prompt anatomy** [PUBLISHED], each element as the page defines it:

1. **Format** — "'Vertical 9:16 video' at the start, because the videos go to TikTok, Reels and Shorts."
2. **Person** — "Age, clothing, hair. Specific, not 'a young woman'."
3. **Location** — "Clinic, garage, office, described concretely, e.g. 'professional clinic, white walls'."
4. **Setup** — "Still first, eye contact, then speech. No timestamps."
5. **Dialogue** — "Under the language line, in quotes, about 80-120 characters, phonetically spelled."
6. **Style** — "Energy, gestures between phrases, light and camera shot. Phrases come from the dictionary."
7. **Closing instructions** — "'Actor speaks directly to camera throughout' and 'DISPLAY NO TEXT'."

And one routing rule: the script's call to action does NOT go into the spoken dialogue — "It goes into the captions you add in CapCut."

**The worked example, verbatim** [PUBLISHED]. Chapter 7 turns a 3-sentence script (hook + provocation + CTA, under 200 characters) into a prompt in 5 steps: write the script; shorten the dialogue so only hook and provocation remain (the CTA moves to captions) so speech fits about 8 seconds; apply phonetic spelling (keep the original spelling for captions, the phonetic version for the prompt); fill the template; run the checklist, generate image-to-video with the avatar photo, then "listen to the audio without captions: do acronyms, numbers and names sound natural? If not, fix the phonetic spelling and generate again." The finished prompt:

> Vertical 9:16 video. Male physiotherapist (30s) in white polo, professional clinic background, natural lighting. He begins still, makes eye contact with camera, then speaks.
>
> AKTOR MÓWI PO POLSKU:
>
> "Ten ruch boli was co rano? To siedzenie 8h, nie wiek. W FizjoRuch Kraków pomożemy."
>
> Confident energy, animated gestures between phrases. Actor speaks directly to camera throughout. DISPLAY NO TEXT. No captions, no subtitles.

**The explicit language line** [PUBLISHED]. Dialogue in quotes alone is not enough — the model guesses the language and the accent. Put an instruction line directly before the quote: "for example ACTOR SPEAKS IN ENGLISH:, and the same works for other languages." In the worked example the line is in the target language itself ("AKTOR MÓWI PO POLSKU:" = "the actor speaks in Polish").

**The prompt-language rule** [PUBLISHED]. "For English-language content you write the prompt in English. For videos with dialogue in another language, you write the whole prompt in that language, because the model then renders the local context of the scene better and the dialogue sounds more natural. You do not mix languages in one prompt." (Note: the worked example itself keeps the scene description in English and only the language line and dialogue in Polish — see Flags.)

**Phonetic spelling** [PUBLISHED]. Video models read dialogue literally, so acronyms and numbers come out letter by letter ("'B2B' or 'AI'"). Write dialogue the way people say it. The course's tables cover 5 categories: English acronyms (AI, API, B2B, SEO, CEO, ROI and more), numbers, dates and years, hard proper names, local abbreviations, currencies and symbols — plus a list of what does not need phonetic spelling, and a note on when to keep diacritics vs. use ASCII transliteration as a workaround for Veo 3 Fast. The tables themselves are not on the page.

**The 10 lip-sync rules** [PUBLISHED, as summarised on the page; the full WRONG/RIGHT pairs are in the course]. The page lists them in two slightly different orders; merged, they are: setup before dialogue; dialogue under the language line; max 8 seconds of speech; phrases with pauses; close-up or medium shot; speaking to camera throughout; DISPLAY NO TEXT; emotional context; phonetic spelling; portrait 9:16. The page adds the shot reasoning elsewhere: the lip-sync rules "tell you which shots keep the mouth readable (close-up or medium shot, not a wide shot)."

**Multi-clip workflow** [PUBLISHED]. "One actor, one location, one shot per clip." A longer video (15–30 s) is 2–4 separate 8-second clips: split the script into scenes, generate separately, join in CapCut, add captions. Worked example: physiotherapy, 3 clips of 8 seconds = a 24-second video. This is also the stated workaround for Veo 3's 8-second limit — and the contrast case in the page's comparison table: "3 scenes in one prompt, artefacts" vs. "One scene per clip, joined in CapCut."

**Four templates** [PUBLISHED as a list; contents paywalled]: Talking Head; Product Showcase (image-to-video from a real photo); Before/after in a single scene with an in-frame transformation; Silent video (no person, no dialogue). Each comes as an empty fill-in version and a filled-in example.

**Model routing and generation modes** [PUBLISHED]. Chapter 6: "3 generation modes: T2V, I2V, lip-sync, and the rule of using I2V in 90% of cases." On cross-model use: "lip-sync in languages other than English is weak in Runway and Kling, so it uses Veo 3 for spoken dialogue and keeps Runway and Kling for English content and dynamic scenes without speech." The prompt structure itself "carries over between models." Chapter 6 also covers moving Sora 2 prompts to Veo 3 (Sora 2 shut down 24.09.2026, per the page).

**Camera phrases** [PUBLISHED]. The phrase dictionary's camera moves and shot types named on the page: "slow dolly forward, gentle pan, close-up, medium shot, overhead, handheld, tracking shot." The pre-generation checklist includes a "camera move described" item. There is no separate module on frame composition.

**Troubleshooting shape** [PUBLISHED]. A table of the 5 most common problems — mouth out of sync, distorted face, blurry image, text appearing in the frame, static avatar — each with cause and fix; plus 5 safety-filter refusal categories with rephrasing examples, and a 10-point pre-generation checklist. The table's contents are not on the page. The page's own framing of the template's value: "The template and checklist remove the mistakes that most often ruin a clip before you spend credits on it."

**Prompt bank conventions** [PUBLISHED]. The separate 48-page bank holds 150 prompts across 35 industries: 10 universal prompts, 5 in-depth industries (physiotherapy, car detailing, beauty, online courses, food service) with 10 prompts each plus safety-filter notes and CTA variants, and 3 prompts for each of the remaining 30 industries. The workbook's end-of-chapter task: "generate 5 clips from Template 1 with the same avatar and pick one reference prompt you reuse in later projects."

## WHAT IT MEANS FOR MAKING

- The load-bearing idea is slot order as a contract: format first, person, location, setup, dialogue, style, closing bans last — the same discipline the corpus keeps arriving at from other tools (compare the Dawnwood and Higgsfield structures already distilled). A fixed order means a failed clip tells you which slot to fix.
- Two rules here are new to the corpus in this exact form: (1) the language line sits directly before the quote and names the spoken language, instead of relying on the quote's own language; (2) dialogue gets a hard size — about 80–120 characters, roughly 8 seconds — with everything else (the CTA) pushed out of the spoken track into captions added in the edit.
- Phonetic spelling is treated as a dialogue-prep step, not a fix after failure: two versions of every line are kept, spelled normally for captions and spelled as spoken for the prompt. That pairs with the corpus's existing rule that captions come from the finished audio, never from the prompt script.
- The multi-clip rule (one actor, one location, one shot per clip; assemble in the editor) matches the corpus's short-clip discipline from the fruit-drama guides, stated here for talking-head ads: the model gets one scene per generation, and length is an editing problem.
- "Still first, eye contact, then speech" in the setup slot is a concrete opening beat for a speaking clip: the character settles and looks at camera before the line starts, rather than talking from frame one.

## FLAGS

- This is a sales page. Its problem list ("you generate the same clip 30 times") is written to sell the course, and its only number — "352K views" across the author's own TikTok and YouTube reels — is the author's own claim [PUBLISHED], not independently checked. The page itself is unusually honest in one place: its comparison table carries the note "These are not measurements and not a promise of a specific number of attempts."
- The actual course content is paywalled. The phonetic tables, the 10-point checklist, the phrase dictionary, the troubleshooting table, the four templates' exact fields, and the 150-prompt bank are described, not shown. Only the formula, the anatomy definitions, the lip-sync rule list, and one filled example are on the page; anything more specific would have to be invented, and none of it is filled in here.
- Internal tension: the stated rule says write the whole prompt in the dialogue's language and never mix languages, but the page's own worked example writes the scene description in English with only the language line and dialogue in Polish. Which version the course actually teaches is not resolved on the page [INFERRED: the example likely reflects practice — English scene text, local-language line + dialogue — but the page does not say so].
- Scope is narrow: talking-head and product ads for local businesses, one speaker to camera. Nothing here covers multi-character scenes, narrative dialogue, or characters who do anything besides present to camera.
- Tool specifics are the page's claims about Kie.ai access to Veo 3 and about Runway/Kling lip-sync weakness in non-English languages [PUBLISHED as the author's position]; they are one practitioner's routing choice, not benchmarked comparisons.
