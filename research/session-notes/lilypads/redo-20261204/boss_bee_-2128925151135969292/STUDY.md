# Study — @Boss_Bee_ "The crush of SpongeBob" (2128925151135969292)

## Identity

- Post: https://x.com/Boss_Bee_/status/2128925151135969292 — text is only the title "The crush of SpongeBob" plus the video [PUBLISHED].
- Posted Fri 2026-12-04 18:51:24 UTC [PUBLISHED]. Counts below were captured from the FxTwitter API about 7 hours after posting, so they are early numbers, not final.
- Poster: @Boss_Bee_, display name "Boss Baby 🌚🌝", verified (individual), joined Apr 2021, 93,282 followers, 9,152 following, 8,654 media posts, bio: "Social Media Manager | Content Creator & Digital Storyteller ✨ | DM for collabs/business only | Canva Designer | KOL" [PUBLISHED].
- The video is an AI-generated comedy skit: photoreal 3D-style SpongeBob characters in a high-school story, fully voiced dialogue, with the maker's own word-by-word captions burned in. A muscular SpongeBob with dreadlocks has the name PATRICK shaved/tattooed into the side of his head for his "girl" — and the whole school, then Patrick himself, tells him what that actually looks like.

## Published numbers and rates

- Views 92,290 [PUBLISHED] — about 0.99× the account's 93,282 followers.
- Likes 807 — 0.87% of views.
- Bookmarks 347 — 0.38% of views, 43.0% of likes. That save share is high for a comedy clip: people keep it to rewatch or send later.
- Retweets 48 — 0.05% of views. Replies 7 — 0.01%. Quotes 0.
- Pattern: approval is private (likes + saves) rather than public (almost no retweets, quotes, or replies). The clip is being kept, not discussed.

## The file

- 99.43s, 720×1280, 30fps, H.264 + AAC stereo [MEASURED]. 19,027,352 bytes, md5 `f912db74a869281779e2312b37223e38`. Container tag "X-Qaptuur muxer" — X's own re-encode, so this is the served copy, not a production master [MEASURED].
- The media URL is an `amplify_video` asset [PUBLISHED].

## Shots

Detector output (shots.json): 14 shots, average shot length 7.1s, median 6.25s, first cut 6.23s.

Frame verification against the actual video:

- First cut 6.23s confirmed (barber chair → barber mirror). The 11.70s boundary confirmed (mirror → car interior; frames at 11.0s and 12.5s).
- The long schoolyard group shot (30.67–42.53s) sampled at 8 points (33.0–40.0s): one continuous shot, no missed cut.
- The hallway walk (20.93–30.67s) and the school-steps confrontation (42.53–55.03s) also check out at sampled frames.
- One real error: the segment the detector calls one shot at 84.40–90.60s is two shots — Patrick hugging the barber in the hallway, then a cut (around 86.5–87s) to SpongeBob alone at door 67 (frames at 87.0, 88.0, 89.0, 90.3s are all the door shot). The detector missed that cut.
- The 0.67s segment at 90.60–91.27s is real (a brief classroom hug insert, frame at 90.9s), but it sits inside the classroom sequence, not where the detector's neighbours imply.
- The last third reuses setups (door 67, the hug, the classroom) more than once, so scene order there is montage-like rather than strictly linear; boundaries in that stretch are approximate.
- Frame-based estimate: 15 shots, average ≈6.6s. Detector count is close; its back-half boundaries are not reliable. Detector numbers above are reported as measured, with this correction attached — not repeated as clean fact.

## Speech

Checkpoint B ASR (distil-large-v3), run in five chunks in fresh processes (0–33s, 33–49.5s, 49.5–66s, 66–82.7s, 82.7–end) after several attempts were OOM-killed under box load; merged with offsets into asr_B.json. Chunk boundaries were cut on keyframes, so segment times are approximate within ~0.5s at the seams. Language: English, per-chunk probability 0.972–0.994.

- 33 segments, 264 words, speech time 75.52s of 99.43s — a 76.0% speech share. Pace: 209.7 words per minute over speech time. This is a dialogue skit, not a song: talk carries almost the whole runtime.
- Per-segment confidence values (no_speech_prob, avg_logprob) come out identical for every segment inside a chunk — a known artifact of this setup. Noted, not relied on.
- The burned-in captions show one word at a time and track the dialogue (YO / SURE / NAME / GOD / HOPEY / RIGHT / SPELLED / SECRET / LOCKING / LIFE / FINNA / FADE / TATTED / WHY / TODAY / INTO / DOOR / CATCH). They corroborate the ASR on the words that matter.

What the lines do, beat by beat:

1. Barbershop — the friends challenge, SpongeBob insists. "Yo, you dead-ass sure your girl's name is Patrick, Cuh?" / "Yeah, cah, on God, that's her government, cah." He declares the point of the haircut: "Patrick, I'm keeping your name right here on my dome forever, cah." Every line is a claim or a defence; nothing is decoration.
2. Hallway — the mockery names the real problem. "Bro spelled Patricia mad wrong." / "That's bro's secret boyfriend tatted on his scalp, dead ass." The crowd is telling him the tattoo reads as a man's name and a boyfriend, not a girlfriend named Patricia.
3. Schoolyard — SpongeBob confesses to back the claim up: "I'm locking in with Patrick for life, cah… I got it done because I love you, cuck [almost certainly 'cuh', see flags]. We made out one time behind the bleachers, cah."
4. The steps — Patrick rejects him in public: "Stop claiming me, get out my face, Cah." / "I was just playing with bro, all right, Cah." / "But getting my name tatted on his scalp, that is doing way too much, Cah." / "Bro don't even feel me like that, Cuh."
5. Regret — SpongeBob talks himself into undoing it: "Why did I play myself like this, dead ass?" and decides to have the barber shave the whole thing bald.
6. The twist — the barber, now at the school, greets Patrick as his own partner: "Missed you crazy today, Bay [bae]. Weird thing happened, though, Cah. I shaved Patrick into some goofy kid's hair this morning." SpongeBob, outside door 67, hears Patrick's voice inside: "Wait, that's Patrick's voice, Cah. He finna catch us lacking, Cah." Last line, the barber to Patrick: "It was your name I carved into that boy's head, Cah." The barber carved his own boyfriend's name into the customer's head — the crush, the tattoo, and the betrayal are the same fact seen three ways.

Every spoken line performs an action — challenge, insist, mock, confess, reject, regret, reveal. There is no filler narration; the plot is entirely in what people say to each other, and the final line re-frames the opening scene.

## Maker vs poster

- The characters are unlicensed cartoon likenesses (SpongeBob, Patrick, a Mr. Krabs-like crab, a clownfish) restyled as photoreal people [MEASURED from frames]. A small four-point sparkle mark sits in the corner of several frames, consistent with Google Gemini's generated-image mark [INFERRED].
- No account name or handle is watermarked anywhere in the frames checked [MEASURED].
- Whether Boss_Bee_ made this video or reposted it cannot be proven from the post or the file: there is no third-party credit to point to, and no claim of authorship in the text. The account's volume (8,654 media posts) and its manager/KOL bio fit a high-volume aggregation model [INFERRED], but that is a pattern, not proof for this item. Maker: unknown. Poster: Boss_Bee_ [PUBLISHED].

## Flags (kept, not fixed)

- ASR wording uncertainties, kept verbatim in asr_B.json: "I got it done because I love you, cuck" (43.7s) is almost certainly the address term "cuh" mis-heard; "Hopi, ah, she rock with it, cah" (9.0s) is unclear — the burned-in caption at that moment reads "HOPEY"; "Bay" (74.8s) is presumably "bae". None of these change the plot, but the exact words are not certain.
- One ASR segment (30.28–32.98s) trails off mid-sentence ("bro got zero…") at a chunk seam; the thought is not recoverable from ASR alone.
- Detector shot boundaries in the final third are approximate (see Shots). The 15-shot estimate is frame-based, not a fresh detector run.
- Counts are a snapshot ~7 hours after posting [PUBLISHED capture time]; the video was still new.
- Maker attribution is open (see above). Nothing about who generated the video is claimed beyond the visible sparkle mark.
