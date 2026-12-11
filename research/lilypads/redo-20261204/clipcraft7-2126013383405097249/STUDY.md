# Study — clipcraft7, "Greedy is cursed." (the eye transplant)

Post: https://x.com/clipcraft7/status/2126013383405097249
Posted: Thu Nov 26, 2026, 18:01 UTC [PUBLISHED]
Post text: "Greedy is cursed." [PUBLISHED]
Redo study, 2026-12-04 (2026-11-27 registry, redone to the current standard).

## What it is

A three-minute fruit-people melodrama about a father who sells his own baby's eyes. A big tattooed eggplant man takes the eyes from his peach baby son and carries them in a jar to an old banana doctor, who transplants them into the man's wealthy cherry girlfriend. The deal, stated out loud by the man himself: in exchange for the eyes, the girlfriend will marry him and give him a share of her property, because "wealth is more important to me than family." The peach mother gives one of her own eyes to save the baby. The girlfriend then has her broccoli-headed guards take both of the eggplant man's eyes, and the film ends with him blind and begging in an alley while the mother and baby — each with one eye, each wearing an eyepatch — hold each other and smile.

## The numbers

- Views 472,180 / likes 3,415 / bookmarks 1,124 / retweets 164 [PUBLISHED]
- Likes per view: 0.72%. Bookmarks per view: 0.24%. Bookmarks are 33% of likes. [MEASURED from published counts]
- Video: 185.46 seconds, 720×1310, 30 fps, md5 `8f53cf2bcbc197541b816bd76e47ba0c` [MEASURED]
- Same account, same day: the rambutan post studied alongside this one (posted about three hours later) reached 199,030 views at a 0.57% like rate, so this post did about 2.4 times its views at a slightly warmer like rate. Against the other clipcraft7 posts redone in this wave (127,556 to 917,768 views), this one is the second biggest; its 0.72% like rate sits in the middle of that set — well under the pastry-prison season's 1.9%, well over the golden banana film's 0.2%. The account's reach swings by hundreds of thousands between posts on the same day, so the view count says more about distribution than about this film. [MEASURED / INFERRED]

## Shot sampling

The shot detector found only 5 shots: average shot length 37.1 seconds, median 32.2 seconds, first detected cut at 39.3 seconds [MEASURED]. That count is misleading and the study says so plainly: these are long, morphing generated takes, and the detector misses scene changes that happen inside them. The final detected "shot" runs 81 to 185 seconds but actually contains at least seven clear scene changes (hospital corridor, mansion front, hospital reception, a dining room, an alley, a street), verified on extra frames pulled every 10 seconds across that stretch. So: treat the 5-shot figure as a detector limit, not as the film's real cutting pattern. The opening take is genuinely long — the whole eye-taking scene at home plays in one unbroken stretch of about 39 seconds.

## What happens

- At home, the eggplant man leans over the peach baby on a bed; the baby cries streams of green tears while the man holds a large syringe. His errand, in his own words: "My wealthy girlfriend, I am coming to you" and, at ~19s, "Doctor, I brought the eyes." [MEASURED from frames + ASR]
- In a hospital corridor he hands the banana doctor a glass jar holding two eyeballs and reminds him: "Just remember my payment. Don't forget our deal."
- The banana doctor operates on a red round patient (the cherry girlfriend) and declares the transplant a success.
- The mother phones the father; he shouts her down: "You and your son can both go to hell!" She rushes the baby to hospital herself: "Someone took our son's eyes out!"
- The recovered girlfriend greets him happily, then the mother arrives and confronts him in the corridor: "Look at your son's condition. You are with another woman. You took my child's eye." The girlfriend dismisses the mother: "Who is this woman? She must be some beggar."
- He collects anyway — a house, marriage, a share of the property, all recited back as the terms of the deal.
- The mother signs a form at reception: "I am ready to give one of my eyes to my son." The doctor performs her procedure, then the baby's.
- The girlfriend, leaving for abroad, orders her two broccoli-headed men: "Just get rid of that useless egg plantino behind us," and points out that each of them has only one eye while he has two — "so take them from him."
- The broccoli men hold him down in an alley. He crawls on wet pavement, face streaked dark, saying "I can't see. I've ruined my home. Someone please help me."
- Final picture: the peach mother, wearing an eyepatch, holds the baby, who also wears an eyepatch. Both are smiling. Last line, over that picture: the two of them will "spend our whole lives together."

## How the speech works

- 359 words over 99.0 seconds of actual speech — about 218 words per minute of speech time; speech fills 53% of the runtime [MEASURED]. All of it is dialogue between characters; there is no narrator.
- Every line does something in the plot: demands payment, refuses help, accuses, dismisses, donates, orders a punishment. The villain explains his own motive in plain words early ("wealth is more important to me than family"), so no later scene needs to explain him.
- The moral bookkeeping is done by the lines themselves: the promise ("in exchange for the eye, you would marry me and give me a share in the property") is spoken when the deal is made and spoken again when it is collected, word for word.
- There are no burned-in captions in any sampled frame of this film — nothing to cross-check the ASR against; a muted viewer gets none of the dialogue [MEASURED from frames].
- Confidence notes: all segments have low no-speech probability (0.04–0.26) and healthy logprobs, so the transcript is solid overall. Two spots are flagged, not fixed: the girlfriend's name is heard as "Chorina" (~83s) and is not settled; and the girlfriend's order about the guards' eyes (150–152s, the highest no-speech probability in the file at 0.26) is run together with the line before it across a chunk seam — the sense is clear from the pictures (the guards then take his eyes) but the exact wording is approximate. The final line (180–182s) is also merged across a chunk seam; its placement over the mother-and-baby picture is certain, its speaker is not.
- Process note: the full-file ASR pass was OOM-killed on this box; the transcript is one Checkpoint-B pass run in 30-second chunks, merged with offsets (noted in asr_B.json).

## What this one does that is new or notable

- The crime is priced in the first act, in the criminal's own words, and the price is a body part. The audience never has to guess what was traded: eyes for a marriage and a property share, stated twice.
- The punishment is the crime reversed, exactly. He took two eyes to get rich; the rich woman takes his two eyes and leaves him with nothing. The girlfriend even does the arithmetic out loud before it happens (they each have one, he has two).
- The score is carried on faces: two eyes, one eye, no eyes. Every character's standing can be read off their head in any frame — the baby's eyepatch, the mother's eyepatch, the father's ruined face — and the final frame puts the two one-eyed survivors together as the happy ending.
- The mother answers the theft with the opposite trade: she gives an eye away for free, on paper, in one line. The film sets the two transactions side by side — a sale and a gift of the same thing — and lets the endings judge them.
- The villain's helpers are given his motive's leftovers: the guards who take his eyes are themselves one-eyed, so the order sounds like redistribution, not just cruelty.
- The post text is the whole moral in three words ("Greedy is cursed."), and the film never says it again — the pictures and the price tags carry it.

## Maker or reposter

Reposter, on clear evidence: a watermark reading "Bananito Vibes" sits at the bottom of the frame throughout the film (corridor, hospital bed, dining room, and final street scenes all show it) [MEASURED from frames]. That is another maker's channel name, not clipcraft7's. So the 472,180 views measure clipcraft7's distribution of someone else's film, not the film's own channel performance — one more case where the count belongs to the repost.

## Honest limits

- The 5-shot detector output badly undercounts this film's real scene changes; the scene list above rests on the mid-shot frames plus the extra 10-second-interval frames pulled for the long final stretch, not on the detector alone.
- With no burned-in captions, dialogue wording rests on a single ASR pass; names ("Chorina") and the two chunk-seam lines flagged above should not be quoted as exact.
- Eye counts per character are read from frames (eyepatches, the jar, the surgery); the film never states a running total, so "two eyes / one eye / none" is a frame-based reading [INFERRED], though a consistent one.
