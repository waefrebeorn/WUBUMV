# Study — @realharderonke, "Part 10 (The final)": the pastry-prison finale

**Post:** https://x.com/realharderonke/status/2125974895456661629 — posted Thu Nov 26, 2026, 15:28 UTC [PUBLISHED]
**Author:** @realharderonke ("ADERONKE"), bio: hospitality, digital influencing, "Storyteller", brand promos by DM; 70,031 followers, 7,202 media posts [PUBLISHED]
**Post text:** "Part 10 (The final) — Choupons finally died in the way he was most familiar with!!!." [PUBLISHED]
**Structure:** the post quote-posts the same account's Part 9 (posted Nov 25), so the previous episode sits one tap under the finale [PUBLISHED]

## The numbers

- Views: 75,086 — about 1.07× the author's 70,031 followers [MEASURED from PUBLISHED counts]
- Likes: 881 — 1.17% of views
- Bookmarks: 563 — 0.75% of views, 63.9% of likes, a high bookmark share for a story video [MEASURED]
- Retweets: 65 (0.087% of views) / Replies: 40 / Quotes: 16 [PUBLISHED]
- Against its own Part 9 (same capture moment): Part 9 had 204,841 views, 1,947 likes, 1,246 bookmarks. The finale reached roughly a third of that; Part 9's extra ~20 hours explain part of the gap, not all of it [MEASURED]

## The artifact

232.55 s (about 3 min 53 s), 720×720 square, 30 fps, H.264 + AAC, 26.3 MB, md5 `95ae4e97b118e3a363aa9414e899f393` [MEASURED]. Audio is a full dialogue track (mean volume −19.4 dB, peaks at 0.0 dB) [MEASURED].

## What the film is

A 3D-animated action drama in which every character is a baked good: a pretzel-headed police chief, a tall baguette-headed officer, bread-loaf soldiers, and two women at the centre of it — a croissant-haired woman and a scarred, cracked round-bread woman. The settings are a heavy industrial factory, then a prison [MEASURED from frames].

The story, as the frames and the dialogue together tell it [INFERRED from MEASURED frames and transcript]:

1. Armed pastry police raid the factory. A door too thick to breach by hand gets blown. Battle-stations shouting, gunfire, men down.
2. A phone call turns the raid sour: the chief demands an explanation — "Did the police find a run-down house and trace it all the way to the factory?" The croissant woman is accused on the spot.
3. Her partners abandon a man: "We're not saving the warden?" — "He's a dead man. Why would I put myself in danger for a dead man?" She is arrested and put in prison clothes.
4. Inside, the scarred woman confronts her and tells the whole backstory as an accusation: "You framed me. You had them drag me away. Then you peeled my skin off, piece by piece, and left me to die. But I didn't die… I've waited every single day." The croissant woman's answer is a refusal, not a defence: "Then you should have stayed dead. It's safer."
5. A knife fight follows (a pink-frosting cupcake inmate joins in), and the film ends with the scarred woman holding a blade at the croissant woman's face: "…making a business out of peeling people's skin for their dresses. Well, today, let me return the favor. Let's see how the little croissant likes being peeled."

Nearly every spoken line does something — orders, threats, refusals, accusations. The plot is never narrated; it is argued out loud between the people it happened to [MEASURED from the transcript].

## Shots

- The detector reported 151 shots, average 1.54 s, median 1.17 s, first cut at 0.57 s. The count's size is believable; its individual boundaries are not — flagged unreliable at the fine grain [MEASURED]:
  - The claimed first cut at 0.57 s is disproven — frames at 0.3 s and 0.9 s are the same continuous gantry shot with the camera moving; all that changes at that moment is the CapCut watermark finishing its fade-in in the corner.
  - In the door sequence (about 11–13 s), some claimed cuts are real framing changes and some are one camera move sliced in two.
- Frame-based check: sampling every 5 seconds (46 frames) almost never lands twice in the same setup, so shots are plainly much shorter than 5 s throughout. Estimate: true cut count plausibly 100–150, average shot roughly 1.5–2.3 s, first real cut at about 2 s [MEASURED].
- One sampled frame (about 132 s) is a full white flash — a flash frame sits inside the film; transition or explosion beat could not be settled from samples [MEASURED, interpretation open].

## Speech

- One Checkpoint B ASR pass (distil-large-v3, vad_filter on), run in 7 chunks of about 38 s in fresh processes and merged with offsets, because of the film's length; per-chunk files in `asr_chunks/`, merged result in `asr_B.json` [MEASURED].
- 47 segments, 331 words, speech time 115.07 s of 232.55 s — speech share 49.5%. Pace over speech time only: about 173 words per minute [MEASURED].
- Half the film is wordless: a roughly 24-second fighting stretch with no transcribed speech (about 37–60 s), a roughly 16-second wordless struggle before the final threat (about 196–212 s), and a silent final 7 seconds — the killing the post announces happens after the talking stops [MEASURED].
- The same threat line opens the film at 4.4 s and returns word for word at about 96 s: "You'd better pray I die right here, or I'll make you pay." Flash-forward or repeated scene was not settled [MEASURED; interpretation open].
- Per-segment confidence values repeat in blocks (8 distinct avg_logprob values across 47 segments, driven by the chunking) — noted, not relied on.
- ASR errors kept verbatim, not fixed: "Rye?" (113.4 s); "This is yourself." (150.5 s); "Fresh, ash meat, look at that little one." (129.2 s — the burned-in caption for this beat reads "LOOK AT THAT LITTLE ONE."); "Too bad death-death wouldn't take me, so I came back, Oint, to be yours." (184.6 s). The heroine's name comes out three ways — "Cro-San", "Croissant", "little Cresson" — one spoken name heard three ways, not three characters [MEASURED].

## Captions and watermark

- Burned-in captions light the currently spoken word up in purple, word by word [MEASURED from frames].
- The captions are shortened rewrites of the spoken lines, not transcripts: on screen, "BREACH BY HAND." — spoken, "Too thick to breach by hand, blow it." On screen, "THEY'RE AT THE DOOR." — spoken, "Now, all of you, positions, they're at the door!" Every line is compressed to its punch [MEASURED, ASR against frame captions].
- A CapCut watermark sits in the bottom-left corner for the whole film (the wordmark fades in over the first second; the logo mark stays) — the editing app's own watermark, evidence of the tool used to cut the film, not another channel's bug [MEASURED from frames].

## Maker or reposter?

The poster is the series' publisher and, on the evidence available, its maker [INFERRED]. The account posts the parts in order under its own name, Part 10 quote-posts its own Part 9, the bio advertises storytelling, and the cast, look, and caption style are consistent within the film. The only watermark in the frames is the CapCut editor mark, which points to production, not theft. Whether ADERONKE personally generated every clip or works with a team cannot be settled from the post.

## Flags kept

- The post text names the dead character "Choupons" and calls him "he". No name like that is spoken in the film, and the character the frames show at the blade's end is the croissant woman. Who "Choupons" is could not be settled from the post, the frames, or the transcript [flag].
- The announced death is not isolated in the sampled frames: the last sample shows the blade at her face, and the final seconds were sampled, not watched frame by frame [flag].

## What this film does that is worth stealing

The finale pays off a method, not just a feud. The villain's crime is named in plain words mid-film — she peeled people's skin off, piece by piece, for their dresses — and the ending is that exact method turned back on her, announced in the same plain words: "let me return the favor." No narration explains any of it: the backstory arrives as an accusation, and the score is kept entirely in dialogue. Around the talk, the film trusts silence — long wordless stretches for the raid, the fight, and the killing itself. The serial mechanics are sound: the finale quote-posts the previous part so the story is one tap deep, and the post text gives away the death on purpose — "finally died" is the hook, not a spoiler, because the audience came to watch it happen.
