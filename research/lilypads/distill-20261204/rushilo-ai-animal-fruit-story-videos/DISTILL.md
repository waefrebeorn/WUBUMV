# DISTILL — Rushilo: How to Make AI Fruit and Animal Story Videos

Source: https://rushilo.com/blog/make-ai-animal-fruit-story-videos (published 2026-11-20) [PUBLISHED]

## WHAT THIS IS

A full production guide for the AI fruit/animal soap-opera format: short vertical episodes (usually 15–60 seconds) where cartoon fruit, vegetables, or animals act out one dramatic turn — cheating, betrayal, a revenge glow-up, a rescue, a family fight [PUBLISHED]. The guide covers the whole job: the four-tool stack, a nine-step workflow, per-episode cost, dialogue and pacing targets, and the platform rules that decide whether a copied series can earn. It is also a sales page for the author's paid "AI Videos pack," so the free text deliberately leaves some templates inside the pack — but the workflow, the numbers, and the rules are all stated in the open.

The format's origin as the guide tells it: it kicked off in late February 2026 with a TikTok of a strawberry who cheated on her strawberry husband with an eggplant (26M+ views, per the Daily Dot), then an account called Ai Cinema was created March 13, 2026, posted Love Island-style fruit episodes, and reportedly gained 3.1M followers in nine days at ~15M views per video; by March 30, The Decoder reported 21 episodes in about a week with viewers voting on what happened next [PUBLISHED].

## THE USEFUL CONTENT

**The stack is four tools, and one-click generators just wrap the same models** [PUBLISHED]: an image model for characters and reference angles (Nano Banana Pro, GPT Image, Midjourney), a video model (Kling, Seedance, Veo, often via Higgsfield), a voice (built-in model audio, ElevenLabs, CapCut voices), and an editor (CapCut, DaVinci Resolve). Music goes on in the editor, never in the generation.

**Model choice rule from a creator who worked through Runway, Pika, and Kling before Seedance** [PUBLISHED]: Seedance held a single character better across clips; Kling handled busy scenes better. For a two-character argument, consistency matters more than scene complexity.

**Prompt behaviour, not camera jargon, on Seedance** [PUBLISHED]: "The strawberry slowly turns to the eggplant, her face shifting from shock to fury" beat "cinematic medium shot, shallow depth of field". Write what the character does and feels.

**The nine-step workflow** [PUBLISHED]: (1) pick a repeatable story type and a lead; (2) generate the lead plus a four-angle reference sheet; (3) write a character bible; (4) write the story as beats with dialogue; (5) turn beats into a timed shot list; (6) generate in short clips; (7) fix what broke, one change at a time; (8) edit — stitch, caption, music; (9) check, post, record the numbers.

**The lead test** [PUBLISHED]: "whether someone scrolling recognises your lead in one frame, with no caption." A bruised banana works for an underdog; a smug pineapple works for a villain.

**The starting character prompt, verbatim** [PUBLISHED]:

> A cartoon strawberry woman, glossy red skin, small green leaf crown, large expressive brown eyes, thin dark eyebrows, wearing a cream cardigan and gold hoop earrings. 3D animated cartoon style, soft studio light, plain light grey background, full body, facing camera.

Then ask for the same character "from a three quarter angle, same outfit, same proportions", and so on — front, three-quarter, side, full body, all on a plain background, saved in one folder per character.

**The character bible** [PUBLISHED]: per character — name, role, one personality line, the exact appearance text pasted into every prompt, the reference image file names, and a voice description. A series creator quoted in the guide grew from ~200 views on episode one to ~2,800 subscribers by episode nine and said the single biggest change was documenting the lead "in obsessive detail" before generating a frame: colour codes, clothing, face structure, and the exact prompt wording that reliably produced the look.

**The eight-beat revenge shape for 30 seconds, verbatim** [PUBLISHED]:

> 1. Hook: the betrayal in the first second ("You're leaving me for HIM?")
> 2. The insult: why the villain thinks the hero is worthless
> 3. The memory: what the villain promised
> 4. The break: the hero alone
> 5. The grind: fast montage of work
> 6. Time jump: "One year later"
> 7. The return: the villain sees what the hero became
> 8. Payoff: the hero quotes the villain's insult back, then leaves

**Shot list discipline** [PUBLISHED]: plan each shot to the tenth of a second — who is in frame, what they do, the line they say. Many creators write it as JSON so the model treats every shot as its own instruction instead of one long paragraph it half reads. Fields per shot: start time, end time, character, action, line.

**Clip length and drift** [PUBLISHED]: anything over about six seconds in one generation introduced visible drift (eyes behaving differently, hair losing its logic). For 60 seconds, generate 12–15 clips of 4–5 seconds and cut between them, using a neutral-expression headshot and a 45-degree angle shot as anchor references. If the tool allows multi-shot generations, split the story into two halves (e.g. 15s + 14s) so each half can be redone alone, and generate the ending as its own clip so the payoff gets the model's full attention.

**The consistency rules, verbatim in substance** [PUBLISHED]:

- One image model, one video model. Do not switch models mid-series.
- Same reference images, same order — if the prompt calls the lead image one, the lead is always the first upload.
- Same appearance block, word for word. Do not rephrase "glossy red skin" as "shiny red" in episode four.
- Fewer characters per shot: two in frame is safe; four is where the model starts swapping faces and lines.
- Name who speaks and who listens: "The strawberry says to the eggplant" stops the model giving her line to him.
- Short clips: drift grows fast past about six seconds.
- Every new character gets their own four-angle sheet before they appear, even for one episode.

**Dialogue density targets** [PUBLISHED] — from the author's own three posted revenge videos, where views tracked the amount of talking (best: ~50,000 views, 26 written lines in the main clip; worst: ~7,000 views, best picture but only 4 of 9 lines actually heard and a 16.4-second stretch with no voice):

- About 20 lines in a 29-second main clip, about 5 in a 9-second ending.
- No more than about 2.5 seconds without a voice.
- Lines of two to seven words, each held at least 0.8 seconds. Everyday words only — voice models garble unusual words.
- About 40 cuts per 30 seconds: line shots of 0.8–1.5 seconds, reaction cutaways of 0.3–0.4 seconds between lines.
- Too many lines also fails: 27 lines in 29 seconds (speaker change every 0.6s) made the model hand the hero other characters' lines. Twenty is the target, not the floor.

Also [PUBLISHED]: good voice and music "will carry mediocre visuals"; bad audio ruins beautiful ones. And the retake rule: change one thing per retake and note what changed — change five things at once and you never learn which fix to keep.

**Cost shape** [PUBLISHED]: roughly $8–$50 of generation per 30-second episode, almost all of it video credits. Rates from Higgsfield's own cost test on its $49/month plan (1,000 credits), checked October 30, 2026: ~$1.35 per 10s Kling 4.0 clip at 720p, ~$1.96 at 1080p, ~$7.84 per 10s Seedance 2.5 clip at 1080p. A 30s Kling episode at 720p = 3 clips × 2 takes ≈ $8; the same on Seedance 1080p ≈ $47.

**The platform rule that shapes the writing** [PUBLISHED]: YouTube renamed its "repetitious content" policy to "inauthentic content" on July 15, 2025. Its not-allowed examples include "Videos where characters are put in the same situation over and over again with the same outcome." The allowed path on the same page: "using AI to visualize a unique character and narrative you invented." Reviewers judge the channel as a whole — main theme, most-viewed videos, newest videos, metadata. Disclosure: YouTube requires it only for AI content "that seems realistic"; a talking strawberry is not realistic, and disclosure alone does not limit reach or earning eligibility.

**Staying out of the copycat pile** [PUBLISHED]: change at least two of three variables — different characters (vegetables, kitchen appliances, farm animals), a different genre (family saga instead of dating show), or a different language audience. An October 2026 r/aitubers tracker counted 62 breakout vegetable soap operas from 50 channels that month; almost every breakout came from a channel under 100,000 subscribers and over a third from channels under three months old, with very few English channels doing it yet.

**The mistake list** [PUBLISHED]: copying a viral episode shot for shot; generating visuals first; no reference images; long single generations; silence; too many characters in frame; the same outcome every episode; one-click template sites for everything; judging the channel after five videos (patterns show at 30–50 uploads); expecting free tools to carry a series; ignoring music rights.

## WHAT IT MEANS FOR MAKING

- This is the fruit-drama production system written down end to end by an outside guide, and it lines up with what the corpus studies show from the finished videos: locked cast, word-for-word appearance text, dialogue doing the work, cliffhanger serial structure. The new hard numbers to design against are the dialogue targets — ~20 short lines per 30 seconds, never more than ~2.5 seconds without a voice, ~40 cuts per 30 seconds — and the warning that over-packing lines (27 in 29s) breaks speaker assignment.
- The six-second drift ceiling and the 12–15 short clips per minute are a concrete generation budget: plan shot lists at 4–5 second units, anchor with a neutral headshot plus a 45-degree shot, and always generate the ending as its own clip.
- The behavioural-prompt finding (does-and-feels beats camera jargon on Seedance) is a prompt-writing rule worth testing on any route: describe the turn and the face change, not the lens.
- The YouTube "same situation, same outcome" wording is the sharpest external statement of the serial-design constraint: a series can repeat its cast and world, but the outcome has to vary — sometimes the villain wins, sometimes a twist, sometimes a different kind of story entirely.
- The two-of-three-variables rule (characters / genre / language) is a clean way to enter a proven format without joining the copy pile.

## FLAGS

- The page is content marketing for the author's paid pack ($19; all 16 "Money Printer" packs $39) [PUBLISHED]. The free article gives the workflow and numbers but holds back the JSON shot-list template, the cast-lock rules document, and the prompt checker — the pack pitch appears repeatedly, including inside the workflow tips.
- Every effectiveness number is anecdotal: the dialogue targets rest on the author's own three videos (a sample of three, stated openly on the page) [PUBLISHED]; the creator stories (Seedance vs Kling, the bible-driven series growth, the October breakout tracker) are Reddit posts and surveys relayed second-hand, not verified measurements [INFERRED].
- View and follower figures for the format's origin (26M views, 3.1M followers in nine days) are attributed to the Daily Dot and The Decoder but were not independently checked here [PUBLISHED as attributed].
- Cost figures are one reseller's (Higgsfield) October 2026 plan pricing; the guide itself says numbers move with plan changes and retake counts [PUBLISHED].
- The guide's earning section (own offer, brand deals, services, payouts) is general channel-business advice, not specific to this format's results; no channel revenue is documented anywhere on the page [INFERRED].
- Nothing on the page was tested by us; all technique claims are [PUBLISHED] from the guide unless tagged otherwise.
