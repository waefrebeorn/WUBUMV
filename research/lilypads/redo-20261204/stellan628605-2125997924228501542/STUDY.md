# Study — @Stellan628605, "the forbidden name"

Post: https://x.com/Stellan628605/status/2125997924228501542
Studied: 2026-12-04 (redo queue). Sources: fx.json (FxTwitter API), video.mp4 as downloaded, shot_grid.py output verified against frames, ASR Checkpoint B (distil-large-v3), chunked.

## What the post is

A 146-second narrated story video made in a Roblox-style blocky 3D world [MEASURED from frames]. The post text is only the title: "the forbidden name" [PUBLISHED]. One narrator tells a first-person story over the animation, and the narration is captioned one word at a time in burned-in subtitles [MEASURED from frames]. The narrator is a kid in a town with one strange rule, and the story is a mystery that explains the rule at the end.

## Published numbers [PUBLISHED, from fx.json]

- Posted Thu Nov 26, 2026, 16:59:38 UTC.
- Views: 281,543
- Likes: 4,134 — 1.47% of views
- Bookmarks: 1,088 — 0.39% of views, 26.3% of likes
- Retweets: 139 — 0.05% of views
- Replies: 24 — 0.009% of views
- Quotes: 15 — 0.005% of views
- Author: "Stellan" (@Stellan628605), 36,042 followers, so views are about 7.8x the follower count. Account joined Mar 20, 2026; verified (individual); bio is empty; 503 media posts.

## The file [MEASURED]

- video.mp4: 146.31s, 1080x1920 (9:16), ~60fps, H.264 + AAC, 88.0 MB, md5 `a734d3e17148d5b48483b69392462a21`.
- The API lists the same top variant (1080x1920, ~10.37 Mbps); the downloaded file's overall bit rate is ~4.8 Mbps, so the served file is a re-encode of the listed variant. Numbers below come from the downloaded file.

## Shots

Detector output (shots.json): 97 shots, average shot length 1.51s, median 1.47s, first cut at 1.88s.

Verification: the 48-frame grid shows a new camera setup in nearly every sampled frame, which fits very fast cutting. A targeted frame check at 85.8–91.0s (a dense detector cluster) confirmed real cuts at roughly the claimed density — the subject or angle changes every ~0.4–1.2s there (Diane front, Diane from behind, Diane close, a second character, then the man in the fedora). Verdict: the detector's count is broadly credible for this video. Caveat: a handful of sub-0.4s "shots" (boundaries near 6.6s, 63.4s, 86.7s, 90.4s, 90.8s, 99.6s, 107.1s, 139.4s) may be effect flashes rather than true cuts, so read 97 as approximate — the true count is plausibly in the 90–100 range, and the cutting pace (about 1.5s per shot) is real either way.

## Speech (ASR Checkpoint B, chunked)

The video is longer than 45s, so ASR ran in five 35s chunks in fresh processes, merged with offsets into asr_B.json (chunking noted there). Several chunks were OOM-killed on first attempts because other jobs were using the machine's memory; all five chunks were recovered on retries and the merged file is complete.

- 55 segments, 663 words [MEASURED from merged ASR].
- Speech time 137.34s of 146.31s — 93.9% speech share. The narration runs almost wall to wall.
- Pace: 289.6 words per minute over speech time only. That is far above normal speaking pace; combined with the perfectly even delivery this points to a synthetic or sped-up voice [INFERRED]. ASR language: English, probability 0.97–0.99 on the chunks inspected. Per-segment confidence fields are stored in asr_B.json and were not used as evidence.
- The transcript is clean and matches the burned-in word-by-word captions visible in the frames (e.g. "town", "nobody", "briefcase", "names", "tradition"), so the transcript can be trusted as the story text. Two chunk seams cut sentences in half (the 105s chunk opens mid-sentence on "...credit." and the 140s chunk opens mid-sentence on "out my name, letter by letter"); the joins are marked in asr_B.json and the sense is recoverable from context.

## The story, beat by beat (from the transcript)

1. **The rule (0–35s).** In this town, everyone must change their first and last name on the first day of every year. Name tags are written in pencil so they can be erased. Neighbors of 20 years re-introduce themselves every New Year's morning. City Hall keeps a giant book of every name anyone has ever used. The mayor has been Robert, Walter, and Frank; this year he is "Muffin," and last year he was "Sir Pickles." In the town square stands a statue of the founder — with the name on the plaque scratched out.
2. **The visitor (35–52s).** Every January 2nd, a man in a gray suit carrying a black briefcase and an old notebook knocks on every door asking one question: "Any Smiths living here?" Every family shakes their head and closes the door a little faster than normal.
3. **The kid breaks the rule (49–70s).** The narrator, a boy named Noah after his great-grandpa, refuses to give his name up. This year he skips the City Hall name-picking, hides his old name tag in his pocket, and lies to his mother that his new name is "Gerald." It works for one night.
4. **The trap closes (70–105s).** The next morning the gray-suit man knocks, opens his notebook, runs his finger down pages of names, and reads one line: "Noah Smith." The mother runs from the kitchen too late — the boy has already said "That's me!" The man says he has been looking for someone with that name for 100 years, and reads from a yellowed paper: 100 years ago Noah Smith, the town's founder, bought every house, every street, the square, and the school — on credit, promising to pay the next year.
5. **The reveal (105–140s).** The next year the founder changed his name, and made the whole town change theirs too. The "tradition" was never a tradition or a curse: the whole town has been hiding from a debt collector for 100 years. The collector does the math: with 100 years of interest, the boy now owes "the entire town. Twice." The boy takes his old name tag from his pocket and starts rubbing his name out with the eraser on his pencil.
6. **The out (140–146s).** He rubs the name out letter by letter, looks up, and smiles: "Sorry, sir, you must have the wrong house. My name is Gerald." He closes the door. End.

The plot is built so every early detail (pencil tags, the book, the scratched plaque, doors closing "a little faster") is re-explained by the debt reveal, and the escape uses the same tool the rule runs on — an eraser.

## Maker vs poster

Everything in the file points to the poster being the maker [INFERRED]: the account posts this exact format at volume (503 media posts), the video carries no watermark, no other channel's bug, and no credits in any sampled frame, and a second video in the identical format and voice went up on the same account about 98 minutes later the same day (see the companion study, status 2126022560299303320). The empty bio gives no outside channel to credit. Flag: absence of a watermark does not prove authorship — an account can repost unmarked work — but nothing in either file points to a different maker.

## Flags and uncertainties

- Detector shot count (97) is approximate for the reason given above; the ~1.5s cutting pace is verified, the exact count is not.
- The narrator's voice being synthetic is an inference from pace and evenness, not a measurement.
- ASR chunk seams at 105s and 140s cut two sentences; the merged transcript marks them and no words are invented at the joins.
- Views/likes/etc. are the counts at study time (Dec 4, 2026), about 8 days after posting.
