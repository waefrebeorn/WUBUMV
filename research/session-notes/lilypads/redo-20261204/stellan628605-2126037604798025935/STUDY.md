# Study — @Stellan628605, status 2126037604798025935 — UNREACHABLE, deleted by the author (confirmed by X)

Redo queue item (2026-11-27 registry, redone to the current standard 2026-12-04). This post could not be studied because the post itself no longer exists — and in this case X's own API says why: the syndication endpoint returns a tombstone stating the post was deleted by its author. Nothing about its content, media, or counts is recoverable, and none is invented here. What follows is the full record of what was tried and what the evidence supports.

## Published numbers

None. No views, likes, bookmarks, retweets, replies, or quotes could be retrieved for this post from any source. No numbers are estimated or carried over from the account's other posts.

## What is known about the post

- The post existed. It was captured in the 2026-11-27 link registry with this exact URL: https://x.com/stellan628605/status/2126037604798025935 [PUBLISHED — registry record].
- The status ID is a Twitter snowflake. Decoded, it dates the post to **2026-11-26 at about 19:37:19 UTC** [MEASURED — decoded from the ID itself].
- It was posted about 33 minutes after the same account's previous queued post (status 2126029346701002871, 2026-11-26 ~19:04 UTC), which is also gone — see the companion study. The two were a same-evening pair [MEASURED — both IDs decoded].
- **The post was deleted by the post author.** X's syndication API returns, for this ID, a `TweetTombstone` whose text reads: "This post was deleted by the post author." [PUBLISHED via X's syndication API — the raw response is saved in this folder as `syndication_tombstone.json`.] This is X's own statement about the post, not an inference.
- Whether the post was a video, a photo, or text is **unknown**. The registry captured the link only, not the media, and the tombstone carries no content. Nothing in any surviving record says what the post contained.

## What was tried (2026-12-04, about 22:19–22:22 EST)

1. **FxTwitter API** (`api.fxtwitter.com/status/2126037604798025935`) — returned `{"code":404,"message":"NOT_FOUND","tweet":null}` on **five separate attempts** spread across the study session. The raw response is saved in this folder as `fx.json`.
2. **Control check** — in the same minutes, the FxTwitter API returned a full 200 record for a known-good post from another account (@slopAMPapp, status 2122122905995587944). The API was working; the 404 is specific to this post, not a service outage [MEASURED].
3. **VxTwitter** (`api.vxtwitter.com/status/2126037604798025935`) — returned its failure page ("Failed to scan your link! This may be due to an incorrect link, private/suspended account, deleted tweet…"). No content recovered.
4. **X syndication API** (`cdn.syndication.twimg.com/tweet-result?id=2126037604798025935`) — returned the TweetTombstone quoted above. Unlike the companion post (whose syndication lookups returned only an HTML error page), this route gave a definite answer here: author deletion.

## The account is alive

The deletion is the author's own cleanup, not an account event. The FxTwitter user lookup for @Stellan628605 returned a full 200 record twice during the same session (saved in this folder as `account.json`) [PUBLISHED via API]:

- @Stellan628605, display name "Stellan", account ID 2035054565406765056
- Joined Fri Mar 20 2026; verified (individual); not protected
- 36,040 followers, 812 following, 9,955 likes given, 9,705 tweets, 503 media posts
- Bio empty; no location or website listed

The account was studied successfully earlier the same evening — its "Sleep Counter" video (status 2125588279651357009, posted 2026-11-26 ~03:40 UTC, about 16 hours before this post) was fetched, downloaded, and analysed in full. A live, verified, high-volume account (9,705 tweets) deleted this post itself, sometime between the registry capture on 2026-11-27 and this study on 2026-12-04. Nothing in the record shows when, or why, and no reason is guessed here.

## Reading of the evidence

- Post gone: **confirmed** — five FxTwitter 404s, a VxTwitter failure, and X's own tombstone all agree [MEASURED / PUBLISHED via API].
- Cause: **author deletion, confirmed by X's tombstone** — this is the strongest form of evidence available for a missing post, stronger than the inference-only cases elsewhere in this queue (the four @Seb_254_Clark posts, and this post's same-evening companion, where deletion is the supported reading but no tombstone was returned).
- The pair pattern is worth one plain sentence: two posts from the same evening, 33 minutes apart, both gone within eight days, while a third post from earlier the same day survived and was studied. Whatever the author was cleaning up, it was selective, not a wipe [INFERRED from the three posts' fates].

## The usable observation

Same lesson as the companion study, now with proof instead of inference: **registries decay at the level of individual posts, and the author is the one decaying them.** A link list is not an archive. Any intake that wants content studied later has to capture the media at intake time — a week is long enough for the maker themselves to delete exactly the posts someone wrote down.

## Folder contents

- `fx.json` — the FxTwitter 404 response.
- `syndication_tombstone.json` — X's syndication response: the TweetTombstone stating the post was deleted by the post author.
- `account.json` — the full FxTwitter 200 record for @Stellan628605, captured during this study.
- No video, no frames, no transcript exist for this post. The shot-grid and speech steps of the protocol do not apply and were not run.
