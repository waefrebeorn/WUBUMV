# Study — @clipcraft7, "Saxquitto's son wanted a mom… so Dad started a billionaire bidding war"

Post: https://x.com/clipcraft7/status/2128741538649735539
Studied 2026-12-05 from the FxTwitter record (fx.json) and the downloaded video file.

## What this post is

A 73-second AI-generated cartoon skit about mosquito-like insect characters in a gold-and-marble palace. A small boy mosquito in a white-and-gold suit cries that he wants a mother; his father — a huge muscular mosquito called Saxquitto, wearing a gold chain — takes him to a "Royal Matchmaking Auction" where brides are sold to billionaires, and outbids a rival in a bidding war of made-up money amounts until the rival is ruined and the bride is sold to Saxquitto. The post text is the whole premise in one line: "Saxquitto's son wanted a mom… so Dad started a billionaire bidding war 😂" [PUBLISHED].

## Published numbers

Posted Fri Dec 04, 2026, 06:41:47 UTC [PUBLISHED]. Counts captured about 19 hours later, so they are early numbers, not final [MEASURED from capture time]:

- Views: 24,268 [PUBLISHED]
- Likes: 59 — 0.24% of views
- Bookmarks: 18 — 0.07% of views; 30.5% of likes
- Retweets: 7 — 0.03% of views
- Replies: 4 — 0.02% of views
- Quotes: 1 — 0.004% of views

The account has 182,190 followers [PUBLISHED], so this post's views equal about 13% of the follower count. The account had made 1,557 media posts since joining on Jan 31, 2026 [PUBLISHED] — roughly five a day — so small per-post numbers fit a high-volume posting pattern [INFERRED].

## The file

73.42s, 720×1280 (9:16), 30fps, H.264 video + AAC stereo audio, 12,685,167 bytes, md5 `657f19bf2f4c4e26c0b3b84410a1583c` [MEASURED]. The container carries X's "X-Qaptuur muxer" tag, which is X's own re-encode of the upload, not a maker mark [MEASURED].

## Shots — detector undercounts, frame check gives ~25

The shot detector reported 22 shots, average 3.34s, median 3.04s, first cut at 2.27s. Frame verification shows that count is low:

- Inside the detector's second shot (2.27–5.13s, Dad in the pool), frames 0.3s apart at about 3.0s show Dad flipping from side profile to straight-on frontal — two setups, so a cut the detector missed.
- In the 48.9–61.5s stretch (Dad's closing bid), the detector reports 2 shots, but frames show 4 setups: side close-up at ~50s, wide hall shot at ~54–56s, frontal close-up at ~58–59.5s, side wide shot at ~60.3s. Its boundary at 55.57s falls inside the wide setup — a false split as well as a miss.

Frame-based estimate: about 25 shots, average about 2.9s [MEASURED from frames]. Other sampled boundaries checked out, including the final 7.9s shot, one continuous closing tableau.

## Speech

One ASR pass (Checkpoint B, distil-large-v3), run in four chunks in fresh processes because full runs were repeatedly killed under box load; chunking is noted in asr_B.json. Totals: 28 segments, 168 words, 50.0s of speech in 73.42s — a 68% speech share — at 202 words per minute over speech time [MEASURED]. Language: English (probability 0.92–0.98 per chunk).

The dialogue, with what each line does in the plot:

- Son, wailing (captions only; ASR missed the cries): "Daddy! Daaaddyyy!" — summons the father; opens the story.
- Dad, in the pool: "What's wrong, son?" — asks for the want.
- Son: "I need a mom! Literally all my friends have a mom, but you're just a lonely single bachelor dad." — states the demand and insults the father's status in the same line. (ASR garbled this to "Private school have a mom, but you're just a lonely single bachelor dad"; the burned-in captions carry "I need a mom!" and "Literally all my friends," so the wording above is rebuilt from captions plus ASR and the exact middle words are not certain.)
- Dad: "Is that all?" — dismisses it, which sets up the reversal.
- Dad: "Pack your bags, kid. We're going shopping for one right now. Stop crying." — decides and commands; the want becomes a shopping trip.
- A voice at the auction hall: "Hey Saxquitto!" — greeting; shows the father is known here. (ASR heard "Hey, Saks Quito, forget it"; the "forget it" tail is unverified.)
- Rival: "That bride is coming home with me." — claims the prize first; blocks the father.
- Dad: "We'll see about that. Show me your bank balance before you run your mouth." — challenges; demands proof of wealth.
- Rival, to the auctioneer: "Mr. Auctioneer, put me down for 500 gazillion, octillion, quintillion, nonillion dollars, and pure assets." — opens the bidding with nonsense numbers. (ASR heard "non-billion"; the caption highlights "Nonillion Dollars.")
- The bidding war, alternating short bids: "500 trillion." — "500 trillion Skibidi-Billion" (ASR: "skibbity business"; caption: "Skibidi-Billion") — "Wall Street zillion liquid Federal Reserve dollars." — "Multi-Zillion!" — "Gigabillion." — "Tera trillion." — "Crypto-Billion!" — "Multi centillion dollars." Each bid is a move that raises the price; none of the amounts mean anything, and the joke is that both men treat them as real. Captions and frames pin "Skibidi-Billion" to Dad and "Multi-Zillion" and "Crypto-Billion" to the rival (he is clutching his head in both shots); the speaker of the other short bids cannot be pinned down from ASR alone.
- Dad, on a throne chair: "You can't match me. You can't beat me!" — taunts; declares the outcome before it lands.
- Dad, standing, as one long closing bid: "Billion on trillion on quadrillion, cash, gold, Silicon Valley, Manhattan real estate, buying your company, shorting your stock, buying the entire auction hall, all in cash — dollars!" — the winning bid; the number dissolves into a list of everything he owns, ending with buying the auction hall itself.
- Rival, kneeling with his hands on his head: "I'm doomed! I'm really going to stay a broke, lonely bachelor for the rest of my miserable life." — confesses defeat. The son's opening insult, "lonely bachelor," lands on the loser: the label transfers.
- Auctioneer, beside the bride, with Dad and son in front: "Ladies and gentlemen, she is officially sold to Saxquitto! As of tonight, he is officially off the market." — closes the sale and the story. (ASR heard "sold to Saxeto," a mis-hearing of Saxquitto. ASR's pronoun in the last line is "he," which would mean Saxquitto is off the market; the caption shows only "off the market!", so who the line names is not fully verified.)

Two story facts worth stating plainly. The bride never speaks and is never named; she is a prize handed over at the end, described by the hall's sign as "The Most Expensive Bride on Earth." And the son is a child character whose only role is wanting a mother; the auction and marriage involve the adults only.

ASR limits: it missed the opening wails entirely (first segment starts at 2.61s) and garbled several lines, listed above; where the maker's burned-in captions exist they are the better source, so the transcript is a floor, not the full text. Per-segment confidence values repeat identically inside each chunk (every segment in the last chunk: no_speech_prob 0.267, avg_logprob −0.1695) — a tool artifact, not relied on.

## Maker vs poster

The poster is the maker, as far as the record shows [INFERRED]. The account is "ClipCraft AI" (@clipcraft7), bio "Not Filmed • Prompted • Welcome To The Future," verified, linking to its own YouTube channel (@clip_craft7) [PUBLISHED]. The in-video greeting "Hey Saxquitto!" treats the father as an already-known character, which fits an ongoing series on the maker's own account [INFERRED]. No foreign watermark or platform mark appears in the sampled frames; a small round shape at the left edge of the early pool shots is the son standing in the background of the scene, verified by cropping the frame, not a logo [MEASURED].

## Flags kept open

1. Shot count is a frame-based estimate (~25), not an exact count; the detector's 22 is a verified undercount at the points listed, but other small misses inside long shots cannot be ruled out.
2. The son's key line is rebuilt from captions plus ASR; its exact middle wording is uncertain.
3. Speaker attribution for most of the short mid-war bids is undetermined.
4. The "forget it" tail on the greeting line and the "he" in the auctioneer's last line are ASR-only readings, unverified against captions.
5. Engagement counts are a ~19-hour snapshot, not final numbers.
6. No watermark was found in sampled frames; that does not prove no frame anywhere carries one.
