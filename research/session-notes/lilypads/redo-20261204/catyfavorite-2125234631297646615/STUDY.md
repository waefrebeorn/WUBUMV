# Study — @catyfavorite, the wooden statue that comes alive (status 2125234631297646615)

## The post

- [PUBLISHED] Posted by @catyfavorite ("American Hero") on Tue Nov 24, 2026, 14:26 UTC — thirteen seconds after the same account's peacock-handbag post. The post text is empty.
- [PUBLISHED] Counts at fetch time: 3,112,964 views, 7,073 likes, 1,677 bookmarks, 263 retweets. Roughly 5.4× the views of the peacock post made the same minute.
- [MEASURED] Video: 97.20 seconds, 720×1280 (vertical), 30 fps, with audio. File md5 `18866d0e2244bdf556e09e8f6767c20f`.
- [INFERRED] This is a repost. The video is watermarked "Cat Meow Animation" throughout, which is not the posting account.

## What the video is

An AI-animated animal fairytale. A life-size wooden statue of a cat woman in a gold dress, wearing a sapphire necklace, stands in a rich house with a "$1,000,000" sign beside her. A black panther man in a suit visits at night and sees the statue dance when the gramophone plays. A spotted cat woman hands him a blue potion; the statue wakes up glowing, thanks him, promises revenge on someone, and the film ends with her alive and a ring being put on her finger.

## How fast the premise and price land

The price lands almost immediately and it is printed, not spoken: a framed "$1,000,000" sign stands next to the statue in the opening shots (~10s). Before any plot, the viewer knows exactly what she is worth as an object — which is the whole tension, because she turns out to be a person.

The premise (the statue is alive) is withheld and then announced twice: first as panic — "Something is wrong. That statue. It moved. It was dancing. I saw it!" (~60s) — then as fact by the character who fixes it: "She is not just a statue. She is alive. Take this." (~65s).

## Beat by beat

1. **0–10s, the object.** The wooden cat woman in a gold dress and sapphire necklace; a hand taps her chest with a small hammer (testing the wood); the "$1,000,000" sign; a white cat man presents her. [INFERRED: he is the seller or owner showing her off.]
2. **~10–45s, the musical number.** The soundtrack turns into a song sung in meows while the scene moves to night: a black panther man in a white suit arrives, sits with a gramophone and a drink, and the statue dances on her pedestal behind sheer curtains.
3. **~43–47s, the first crack.** "What is that sound?" and a line ASR renders as "Why does it sound like we're moving?" (flagged below).
4. **~50–60s, the evidence.** Close-ups: the statue's wooden hand, cracked, set with gems and wearing a watch; the panther staring. A burned-in caption here reads "This, this can't be real" — a line the ASR never hears (see Caption check).
5. **~60–70s, the reveal and the tool.** The panther's report ("That statue. It moved. It was dancing. I saw it!") and the spotted cat woman's answer: "She is not just a statue. She is alive. Take this." — holding out a small blue bottle.
6. **~74–82s, the waking.** Blue light runs through the statue's body like veins. "Thank you so much for saving me. Now he will pay. Now it's your turn."
7. **~85–90s, the punishment.** A white cat man is struck by a burst of yellow lightning. [INFERRED: he is the "he" who will pay — possibly the owner who kept her as a statue.]
8. **~90–97s, the wedding.** The woman, alive, in a green dress, smiling; final shot is a ring being slid onto her finger. Revenge and marriage land back to back with no explanation of either.

## What carries the count

There is one number in the whole film — the "$1,000,000" sign — and it never changes. What changes, and what the viewer actually tracks, is the statue's state, in four visible steps: still wood → dancing wood → cracked, gem-set wood → glowing, then flesh. Her body is the scoreboard; each new state is readable from a single frame, and the gold dress stays the same throughout so the changes read against a constant.

## Speech

- [MEASURED] 73 words total in the ASR pass (Checkpoint B / distil-large-v3), but only about 60 are dialogue. Roughly 13 are a song sung in meows ("Miao Miao Miao…") that runs under the dancing scenes, in two long stretches (~10–19s and ~25–43s).
- [MEASURED] 45 words per minute across the whole video — very slow, because a third of the runtime is the meow song and long stretches are silent picture.
- The real dialogue is short and does heavy work: one question, one panicked report, one explanation with an instruction, one thank-you that turns into a threat ("Now he will pay"), and then the film stops explaining.

## Caption check

- [MEASURED] The video has burned-in captions, but in the second half they do not line up with the audio. Three problems, flagged, not fixed:
  1. A caption reading "This, this can't be real" appears on screen (~60s) and has **no matching line in the ASR at all** — either the recogniser dropped the line or the caption belongs to a different dub.
  2. The caption "That statue, it moved" appears at ~80s, but ASR hears those words at ~60.5s.
  3. The caption "Now he will pay" appears at ~90s, but ASR hears it at ~77s.
  So the captions drift roughly 15–20 seconds late against the audio in the back half, or the captions were written for a different cut. Anyone reusing this video's captions as a transcript would misplace every late line.
- **Flagged garble 1:** "Why does it sound like we're moving?" (~45s) is probably "Why does it sound like *she's* moving?" — the statue is the thing moving. Left as heard.
- **Flagged garble 2:** The last ASR segment, "I love me, want to go." (~85s), is garbled — it lands over the lightning strike and the wedding build-up and matches nothing on screen. Not relied on.

## Things worth copying

1. **Print the price on a sign in the opening shots.** "$1,000,000" next to the statue prices the premise instantly and makes everything after it a story about a person being treated as a priced object.
2. **Keep one thing constant so change is visible.** The gold dress never changes; wood, cracks, glow, and skin change around it. The audience can read progress off any single frame.
3. **Spend a third of the runtime on a wordless musical number.** The meow song carries no plot, but it is the stretch where the statue dances — the premise proving itself as entertainment before anyone says it out loud.
4. **Announce the twist twice, in two registers.** First as a frightened eyewitness report, then as a calm statement from the one character who already knew. The second announcement hands over the tool (the bottle) in the same breath.
5. **End on two unexplained payoffs.** "Now he will pay" is cashed as a lightning strike with no named crime, and the ring closes the film with no named groom. The gaps are left for the comments and the next episode.

## Scope — what I could not verify

- No character is named in the audio, and relationships (owner, buyer, rescuer, groom) are inferred from the pictures; the film itself never states them.
- Whether this is a standalone fairytale or one episode of a series was not checked; the ending (revenge done, wedding done) reads as closed, but earlier episodes may exist on the original account.
- The caption/audio mismatch is reported from one ASR pass plus the frame grid; I did not re-run a second recogniser, so I cannot say whether the missing caption line was dropped by ASR or never spoken.
- The repost claim rests on the "Cat Meow Animation" watermark inside the video; the original was not fetched for comparison.
- Counts are a single snapshot from the FxTwitter API at fetch time.
