# Study — @munnaqpj, the puppy who pushed the boulder (repost of a narrated AI animal story)

Post: https://x.com/munnaqpj/status/2125729723171156305 — posted Wed Nov 25, 2026, 23:13 UTC.
Redo study, 2026-12-04. Sources: FxTwitter API record (fx.json), the video file itself, shot-grid sampling, one Checkpoint-B ASR pass (run in two ~49s chunks, merged with offsets).

## What this is

A 98-second AI-generated animal story video with full voice narration and word-by-word captions burned into the picture. The post itself has **no text at all** — no caption, no hashtags, nothing. The poster added nothing to the video.

The story: a puppy on a cliff pushes a huge boulder down onto a mountain road, right in front of police cars. Officers climb up, catch the puppy, and question him. The puppy bites an officer's hand, escapes, and opens the door of a parked police car — revealing four bank robbers hiding inside it. A flashback explains: the robbers had robbed a bank, shot at an officer, and stolen his patrol car, and the puppy had seen everything. The boulder was his way of stopping them. The officers arrest the robbers, uncuff the puppy, hug him, pin a police badge on his little uniform, and salute him. He salutes back. The video ends on a black card reading "LIKE COMMENT AND SHARE," and the narration's last line asks for the same three things out loud.

## The numbers [PUBLISHED]

- Views: 373 — Likes: 7 — Bookmarks: 0 — Retweets: 2 — Replies: 0 — Quotes: 0
- Account: @munnaqpj ("munna"), 124 followers, following 122. Bio is generic attitude quotes ("Born to Rule, Not to Follow…"); nothing about making videos.
- Likes/views: **1.88%**. Bookmarks/views: **0%**. Retweets/views: **0.54%**.
- Views are about 3× the follower count, so the post travelled a little past the account's own audience and then stopped. The like rate among the few who saw it is not embarrassing, but with 373 views the sample is too small to read as approval or rejection of the video itself. What the numbers mainly say: this account has almost no distribution. A video built to be shared (it literally ends by asking) was shared twice.

## The artifact [MEASURED]

- Duration 98.15s, 720×1280 vertical, 30 fps, H.264 + AAC. File size 18.7 MB.
- md5: `94b9531d843624dd79e1b5ae7a3e3cb7`
- Shots: detector found **20 shots, average shot length 4.91s, median 3.32s, first cut at 6.27s**. Spot-checked against the shot grid: the mid-shot frames match the shot boundaries (boulder sequence, police on the road, the climb, the bite, the car door, the black-and-white robbery, the ceremony), so these numbers are usable.
- The first shot is a single 6.3-second take of the puppy pushing the boulder — the hook is one continuous action, not a montage.

## Speech [MEASURED]

- ASR (Checkpoint B, distil-large-v3, vad_filter on): **318 words, 21 segments, speech time 93.9s of 98.2s — 95.7% speech share, ≈203 words per minute over speech time.** Confidence is very high throughout (avg_logprob −0.08 to −0.04, language probability 1.000), which fits a clean synthetic narration voice rather than a recorded room performance [INFERRED: the voice is text-to-speech; nothing in the post says so].
- The narration carries the entire story. The pictures illustrate it beat by beat. Burned-in captions show one or two words at a time in sync with the voice, so the video also plays muted.
- ASR artifact kept, not fixed: the transcript opens "The puppy pushed a massive boulders." — the grammar slip is in the transcript as produced; whether it is in the spoken line or is a recogniser error is not settled.

## How the film is built

- **Hook (0–6s):** one shot, a puppy straining against a boulder at a cliff edge above a road. The boulder falls across the next two shots and lands in front of police cars. Danger + animal + question ("why did he do that?") inside ten seconds.
- **Middle:** police procedural beats, each one a clean shot — point, climb, grab, question, bite, run, open the door. The reveal of the robbers inside the police car lands at ~39s, and the narration asks the retention question out loud: "But how did they end up there?"
- **Flashback:** the robbery backstory is shown in **black and white** while the present-day story is in colour. It is a cheap, instantly readable time marker — no text or narration needed to tell the viewer "this happened earlier." The flashback covers the bank robbery, the shooting, and the stolen patrol car, then cuts back to colour for the arrests.
- **Payoff:** handcuffs off, hug, badge pinned on, mutual salute — the puppy's status change (suspect → hero) is shown on his body: he ends the film wearing a police uniform and cap.
- **Close:** spoken call to action plus a full-screen "LIKE COMMENT AND SHARE" end card. The ask is inside the fiction's narration, not pasted on by the poster.

## Maker or reposter

Reposter, on strong evidence:

- Every frame carries a circular channel logo in the bottom-right corner: two cartoon animals (a cat and a husky-type dog) over lettering that is garbled/mirrored in the render and appears to be a "Zootopia AI"-style animal-story channel brand [MEASURED: logo present throughout; INFERRED: it belongs to a different channel than the poster]. The logo is not the poster's name or handle.
- The poster wrote no post text, gave no credit, and the account (124 followers, attitude-quote bio) shows no sign of producing video.
- The end card and the spoken "like, comment and share" line are the original channel's engagement furniture, left in the repost untouched.

## What this one does that is new or notable

1. **The flashback is colour-coded.** Black-and-white for the past, colour for the present. In a feed of AI animal stories that usually run one flat look, this is a real piece of film grammar doing real work: the viewer always knows which time they are in.
2. **The twist is a question asked out loud.** "But how did they end up there?" at ~39 seconds turns the reveal into a promise and holds the viewer through a 20-second flashback. The narration is not just describing pictures; it is managing attention.
3. **Status change worn on the body.** The puppy starts as a suspect in handcuffs and ends in a police uniform being saluted. The whole arc can be read off the character's costume in any late frame.
4. As a data point: a video engineered end-to-end for sharing (hook, twist, spoken CTA, end card) got 373 views and 2 retweets on this account. The machinery was fine; there was simply no distribution behind the post. Views measure the account, not the video.

## Flags and uncertainties

- The corner logo's lettering is garbled/mirrored in the frames; the reading "Zootopia AI" is approximate. The logo's presence and its mismatch with the poster are certain; its exact name is not.
- The narration voice is judged synthetic from its evenness and the ASR's near-perfect confidence — inference, not stated anywhere in the post.
- "A massive boulders" is kept as the ASR produced it; not corrected.
- With 373 views, all rates on this post are small-sample numbers and are reported for the record, not as verdicts.
