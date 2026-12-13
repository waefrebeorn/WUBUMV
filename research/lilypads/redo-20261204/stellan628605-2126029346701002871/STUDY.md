# Study — @Stellan628605, status 2126029346701002871 — UNREACHABLE, documented

Redo queue item (2026-11-27 registry, redone to the current standard 2026-12-04). This post could not be studied because the post itself is gone. Nothing about its content, media, or counts is recoverable, and none is invented here. What follows is the full record of what was tried and what the evidence supports.

## Published numbers

None. No views, likes, bookmarks, retweets, replies, or quotes could be retrieved for this post from any source. No numbers are estimated or carried over from the account's other posts.

## What is known about the post

- The post existed. It was captured in the 2026-11-27 link registry with this exact URL: https://x.com/stellan628605/status/2126029346701002871 [PUBLISHED — registry record].
- The status ID is a Twitter snowflake. Decoded, it dates the post to **2026-11-26 at about 19:04:30 UTC** [MEASURED — decoded from the ID itself]. That is the post's creation time regardless of its later fate.
- It was posted about 33 minutes before the same account's next queued post (status 2126037604798025935, 2026-11-26 ~19:37 UTC), which is also gone — see the companion study. The two were a same-evening pair [MEASURED — both IDs decoded].
- Whether this post was a video, a photo, or text is **unknown**. The registry captured the link only, not the media. Nothing in any surviving record says what the post contained.

## What was tried (2026-12-04, about 22:19–22:22 EST)

1. **FxTwitter API** (`api.fxtwitter.com/status/2126029346701002871`) — returned `{"code":404,"message":"NOT_FOUND","tweet":null}` on **five separate attempts** spread across the study session. The raw response is saved in this folder as `fx.json`.
2. **Control check** — in the same minutes, the FxTwitter API returned a full 200 record for a known-good post from another account (@slopAMPapp, status 2122122905995587944). The API was working; the 404 is specific to this post, not a service outage [MEASURED].
3. **VxTwitter** (`api.vxtwitter.com/status/2126029346701002871`) — returned its failure page ("Failed to scan your link! This may be due to an incorrect link, private/suspended account, deleted tweet…"). No content recovered.
4. **X syndication API** (`cdn.syndication.twimg.com/tweet-result?id=2126029346701002871`) — returned an HTML error page on three attempts. It returned neither the post nor a tombstone notice, so this route is inconclusive on its own: it neither confirms the post nor states why it is unavailable.
5. **Direct x.com fetch** — not attempted through a browser in this study; the two API mirrors plus the syndication endpoint are the routes this protocol uses, and all three failed to return the post.

## The account is alive

The failure is in the post, not the account. The FxTwitter user lookup for @Stellan628605 returned a full 200 record twice during the same session (saved in this folder as `account.json`) [PUBLISHED via API]:

- @Stellan628605, display name "Stellan", account ID 2035054565406765056
- Joined Fri Mar 20 2026; verified (individual); not protected
- 36,040 followers, 812 following, 9,955 likes given, 9,705 tweets, 503 media posts
- Bio empty; no location or website listed

The account was studied successfully earlier the same evening — its "Sleep Counter" video (status 2125588279651357009, posted 2026-11-26 ~03:40 UTC, about 15 hours before this post) was fetched, downloaded, and analysed in full. So this account's posts from the same day were reachable hours earlier in the queue; this one is not.

## Reading of the evidence — flagged, not settled

- The post is **gone** as of 2026-12-04: five consistent FxTwitter 404s plus a VxTwitter failure, against a working API and a live account, leave no other reading of the retrieval facts [MEASURED].
- **Why** it is gone is not proven for this specific post. The companion post from the same evening (2126037604798025935) carries an X tombstone stating "This post was deleted by the post author" — deletion by the author is confirmed there. No tombstone was returned for this post, so extending the same explanation here is an inference from the pair pattern, not a fact about this post [INFERRED]. A platform removal would produce the same 404s and cannot be ruled out from the outside.
- The registry captured the link on 2026-11-27, one day after posting. The post was therefore alive (or at least linkable) at capture and gone by study time eight days later. High-volume accounts clean up posts; nothing here shows when between Nov 27 and Dec 4 it disappeared.

## The usable observation

This is the second account in this redo queue (after @Seb_254_Clark, four posts) where every queued post from an account vanished while the account itself stayed live and active. The pattern is consistent: **registries decay, and they decay at the level of individual posts, not accounts.** A link list is not an archive. Any future intake that wants the content studied later has to capture the media at intake time, because a week is long enough for a live, healthy account to delete exactly the posts someone wrote down.

## Folder contents

- `fx.json` — the FxTwitter 404 response.
- `account.json` — the full FxTwitter 200 record for @Stellan628605, captured during this study.
- No video, no frames, no transcript exist for this post. The shot-grid and speech steps of the protocol do not apply and were not run.
