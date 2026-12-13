# Study — @seb_254_clark post 2125912727306862974 — UNREACHABLE

Redo-queue study, attempted 2026-12-05 ~00:34–00:37 UTC. This post could not be studied because it cannot be retrieved. This file is the record of what was tried and what little can honestly be said. Nothing below invents content for a post nobody could read.

## The post

- URL: https://x.com/seb_254_clark/status/2125912727306862974 [PUBLISHED — the link as handed to the study queue]
- Post date: the status ID itself encodes a creation time of 2026-11-26 ~11:21:06 UTC [MEASURED — decoded from the snowflake ID]. That is a property of the ID number, not a read of the post. It puts this post about 2 hours 17 minutes after the same account's other queued post (2125878139310190766, ~09:03:40 UTC the same morning) — a same-morning pair, both now gone.
- Post text, media, and every engagement number (views, likes, bookmarks, retweets, replies, quotes): NOT RECOVERED. No rate can be computed. Any study that quoted numbers for this post would be making them up.

## What was tried

1. FxTwitter API, direct form — `https://api.fxtwitter.com/status/2125912727306862974` — returned `{"code":404,"message":"NOT_FOUND","tweet":null}`. The raw response is saved in this folder as `fx.json`. [MEASURED]
2. Same call retried with a browser user-agent — same 404. [MEASURED]
3. FxTwitter API, alternate path form — `https://api.fxtwitter.com/seb_254_clark/status/2125912727306862974` — same 404. [MEASURED]
4. Same direct call repeated after a pause — same 404. Four attempts in total, all 404. [MEASURED]
5. Control test: in the same minutes, the same API returned a full 200 OK record for another queue post (@renproton 2118392436863201677). The API was working; this post specifically is not there. [MEASURED]

Because no post record came back, there was no video to download, nothing to run the shot detector on, and nothing to transcribe. The video, shot-grid and ASR steps do not apply — not because the post is text-only, but because the post is gone from the only route this study is allowed to use.

## The account

The account itself could be read — some of the time:

- Two account lookups (`api.fxtwitter.com/seb_254_clark`) succeeded during the attempt window. They returned: screen name `Seb_254_Clark`, display name "Clara Belle", account ID 2071549594404843520, joined Mon Jun 29 2026 (11:02:38 UTC), not protected, not verified, 1,424 following, 128 media posts, 6,550 tweets, bio "Living softly, dreaming royally". [PUBLISHED — as returned by the successful reads]
- The two successful reads, minutes apart, do not quite agree: the first showed 13,387 followers and 6,883 likes given; the second showed 13,386 followers and 6,910 likes given. The likes-given count rising by 27 between reads means the account was alive and active during the very window its posts would not load. [MEASURED]
- Two other account lookups in the same window returned `{"code":404,"message":"User not found"}` — the account endpoint alternated success, 404, success, 404. The saved `account.json` in this folder holds one of the full 200 profile records; the companion post's folder holds one of the 404 responses. [MEASURED]
- The account was created 2026-06-29 — about five months before this post. [PUBLISHED — the record's own joined field]

## Flags — all kept, none smoothed over

- FLAG: The post returns 404 on every one of its attempts while a control post returns 200 in the same window and the account itself answers half the time. The plainest reading is that this post was deleted while the account lives on. An account suspension does not fit an account whose like counter is still moving — but the intermittent profile 404s are unexplained, so the deletion reading is stated as a reading, not a fact. [INFERRED]
- FLAG: Both of this account's queued posts fail the same way, on every attempt, while the account behind them is demonstrably active. Two deletions from the same morning, or some per-post block this study cannot see — either way the pair is unreachable together, and the reason is not proven. Unsettled, and stated as unsettled. [INFERRED]
- FLAG: The account endpoint flip-flopping between 200 and 404 within minutes is itself an anomaly, recorded here because it is part of what the attempts actually looked like.
- FLAG: Whether this post was a video, a photo, or text is unknown. Nothing about its content, craft, or maker-versus-reposter status can be said, and this study does not guess.
- FLAG: This is the same failure shape as the earlier documented unreachable post in this queue (adi_8xx, 404 twice). The queue's handling there — document the attempts, register the post as unreachable, move on — is the handling followed here.

## What is notable

Only one thing, and it is about the queue rather than the post: a link in a research registry is not a permanent record. This post was captured into the registry on 2026-11-27 while it presumably still existed; nine days later it is unrecoverable through the house route, together with its same-morning companion post — while the account behind both is still there, still active, its counters still moving. Whatever these two posts were, the registry's one-line link is now the whole surviving trace of them. Studies that are not done promptly, on material that can be deleted at any time, are studies that may never be done at all.
