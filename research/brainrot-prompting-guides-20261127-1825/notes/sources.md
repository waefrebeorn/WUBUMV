# Source notes — read 2026-11-27 (index + live opens)

Official:
- Google Cloud Veo 3.1 prompting guide https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 — 5-part formula, dialogue quotes, SFX:/Ambient noise:, Ingredients, first/last frame, timestamp prompting. OPENED live.
- Runway Gen-4 guide https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide — simplicity, positive phrasing, motion-only in I2V, general terms, multi-subject positional language. OPENED.
- Google Veo Responsible AI https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/responsible-ai-and-usage-guidelines — safety codes: Celebrity 29310472/15236754, Violence, Sexual, Third-party, Child.
- PixVerse docs https://docs.pixverse.ai/PixVerse-Prompt-Tips-Basic-Edition-e8770d46349e4536930d5a4fadecf9ad — subject+description+action+environment, emotional atmosphere; V6 guide facial emotion examples.
- MiniMax/Hailuo: eachlabs/prompt-architects summarising MiniMax docs — 15 bracketed camera commands, 2000 char cap; minimax-h3.ai summarising GitHub H3 guide — integrated_multimodal_description / overall_soundscape / non_diegetic_music, <d>[English] line</d>, (S1) speaker IDs.

Genre-specific (Q5 core):
- Frutti Prompt Book 2026 PDF https://frutti.ai/ai-video-prompt-book-2026.pdf — 698 prompts, 16 formats, 78 chars, rule: one subject/one conflict/one action/one payoff, long prompts drift. OPENED pp.
- Rushilo https://rushilo.com/blog/make-ai-animal-fruit-story-videos — 9-step workflow, 4-angle sheet, character bible, 2-7 word lines, ~20 lines/29s, <=6s clips, Seedance behavioural > camera jargon (r/aitubers creator). OPENED full.
- KreatorFlow https://kreatorflow.ai/guides/ai-fruit-drama-video — Seedance 2.5, @handles, braces {} dialogue with (tone), timed beats, verbatim smoothie prompt. OPENED.
- Atlas Cloud https://www.atlascloud.ai/blog/tips/ai-fruit-drama — 3-ep series, verbatim 15s wedding prompt, repeat outfit next to name, same images same order. OPENED.
- Hook Studio https://www.hookstudio.ai/guides/fruit-love-island — verbatim cast/recoupling/confessional prompts; KEY: original @ai.cinema021 creator NEVER named tools, only said scripts/scenes/redoing (BBC). OPENED.
- MakeViral https://www.makeviral.ai/templates/ai-fruit-story — publishes FULL Seedance 2.5 Glow-up (2978 chars) and Couple (2791 chars) prompts incl. moderation-safe framing: adults only, modest clothes, original characters, no brands/logos/readable text, hugs only. OPENED.
- Brainrot Shorts https://www.brainrotshorts.com/blog/ai-fruit-videos-generative-media-brainrot-shorts — workflow, cast-before-scenes, one moment/speaker/action per scene. OPENED.
- Hollywood Record https://hollywoodrecord.com/the-rise-of-ai-fruit-dramas-and-the-evolution-of-short-form-digital-content/ — ONLY source claiming Fruit Paternity Court creator shared strawberry prompt; dates internally inconsistent (2024 vs 2026 trend), treat LOW confidence/unverified.
- Dawnwood (vertical drama studio, not fruit) https://dawnwood.ai/guides/seedance-2-0-prompt-guide/ — full template, anti-clone rule, FACE as muscles, fix table. OPENED full.
- Higgsfield Seedance 2.5 guide https://higgsfield.ai/blog/seedance-2-5-prompting-guide — labeled sections GLOBAL STYLE...AUDIO last, up to 50 refs.
- Higgsfield @mrnobodyy https://higgsfield.ai/@mrnobodyy/blogs/consistent-characters-higgsfield-8-tricks — numbered refs, scale words, chain last frame.

Dialogue:
- VIDEOAI.ME Kling 3.0 https://videoai.me/blog/kling-ai-dialogue-lip-sync — [Character: role, tone]: format, word limits table 5s=8-12w, 10s=25-30w, Immediately connector, fixes.
- Runware Kling 4.0 docs https://runware.ai/docs/models/klingai-video-4-0/guides/dialogue-and-on-screen-text — line in quotes in positivePrompt, who/exact words/how it sounds, 8s = 1-2 short sentences, padding risk.
- Sound guide https://aipromptgeneer.com/craft/sound-in-ai-video/ — NOTE conflict: newest Google guide says colon, NO quotes (quotes may render as on-screen text) vs older/Google Cloud blog quotes.
- EasyVid Seedance https://easyvid.app/blog/seedance-2-5-prompts — spoken line LAST in quotes, else following instructions get spoken.
- Phonetic: Velora https://velorastudio.in/guide (phonetic in parentheses, <20w sentences, punctuation pauses, spell numbers); KursVideoAI https://www.kursvideoai.pl/en/kurs-prompt-engineering-video/ (phonetic acronyms/numbers/names, explicit language line); practitioner social posts Erik Rokeach Veyra->VAY-ruh (low authority, mention as practitioner report only).

Consistency:
- Kling Elements: Layer3 https://www.layer3labs.io/guides/make-an-ai-series-with-character-photos ; DreamDrive https://www.dreamdrive.ai/learn/kling/kling-elements-consistent-characters/ ; MagicHour https://magichour.ai/blog/kling-30-reference-guide — 2-4 images, front main + supplements, @tag, clothing is identity, extreme angle/occlusion weakens.
- Runway References: DreamDrive https://www.dreamdrive.ai/learn/runway/runway-gen-4-references-consistent-characters/ — up to 3 refs, @name as noun, don't re-describe.
- Veo Ingredients (Google above).
- Character sheets: InVideo https://invideo.io/blog/ai-character-consistency/ — front/3-4/profile/back + face close-ups 4K, lock before video, per-state sheet, props in hands drift.
- Seedance multi-char https://www.seedance.tv/blog/seedance-2-5-multi-character-dialogue — one single-person ref per character, repeat anchor phrase verbatim, don't synonym-swap labels, 2 chars controllable, 3 max, split groups.

Moderation:
- VdoBloom Veo refusals https://vdobloom.com/blog/why-veo-3-refuses-prompts/ — literal rewrites table, mood words, names, dialogue triggers, stop after 2 tries, explicitly NOT bypass. OPENED.
- Grok guide https://jullypoco.com/how-to-fix-grok-video-moderated-error/ — stylize, fictional, no real-person/CCTV realism stacking.
- Seedance real-face: Brioi https://brioi.com/en/articles/seedance-real-face/ + RuAPI https://docs.ruapi.ai/en/seedance-real-person-error — direct real-face refs refused, compliant routes: verification/authorization, preset virtual chars, Seedance/Seedream-generated faces same account 30d; rewording prompt does NOT help (image checked); 3D/drawn pass.
- Sora: OpenAI community quoting API guardrails https://community.openai.com/t/sora-2-api-are-the-cameo-features-coming-to-the-api/1361267/2 — copyright chars/music rejected, real people cannot be generated, input faces rejected; Cameo = verified consent only.
- Evasion post exists (Facebook Yik Chan Seedance "Canva X trick") — flag as evasion hack circulating, NOT legitimate technique, do not detail/recommend.
