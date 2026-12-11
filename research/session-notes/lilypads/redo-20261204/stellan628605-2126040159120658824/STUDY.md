# @Stellan628605 — post 2126040159120658824 — UNREACHABLE: deleted by the author

Redo-queue study, attempted 2026-12-04. This post cannot be studied because it no longer exists, and unlike a plain API failure, the deletion is proven by X's own record (see below). No content, counts, or media were recoverable, and none are invented here.

## Numbers

None. The post is gone, so there are no views, likes, bookmarks, retweets, replies, or quotes to report [MEASURED — by absence]. Any numbers for this post that appear anywhere else were not measured in this study.

## What is known

- The post was published on 2026-11-26 at about 19:47:28 UTC [MEASURED — decoded from the status ID's snowflake timestamp: (2126040159120658824 >> 22) + 1288834974657 ms].
- It sat in the 2026-11-27 link registry, so it was alive and readable on 2026-11-27 when the registry was captured [PUBLISHED — registry record].
- By the study attempt on 2026-12-04 it was gone.

## How the unreachability was established

- FxTwitter API (`api.fxtwitter.com/status/2126040159120658824`): 404 NOT_FOUND on five separate attempts across the study window. The 404 response body is saved in this folder as `fx.json`.
- VxTwitter API: failed to scan the link on both URL forms tried, returning its generic failure page ("private/suspended account, deleted tweet, or recent changes to Twitter's API").
- X's own syndication endpoint (`cdn.syndication.twimg.com/tweet-result?id=2126040159120658824`) returned a TweetTombstone whose text reads, verbatim: "This post was deleted by the post author." The full response is saved in this folder as `tombstone.json`. This is the decisive evidence: the author deleted the post [PUBLISHED — X's own tombstone record]. It was not a suspension, a protection change, or an API outage.
- Control check: in the same minutes, FxTwitter returned a full 200 record for another queued post (@thatchaosgirl9, studied alongside this one), so the 404s are specific to this post, not a service failure.
- The account itself is alive. A user lookup succeeded on retry (the first attempt returned "User not found," then a later attempt returned a full 200 record — the account endpoint flip-flopping is noted, not explained). Account record [PUBLISHED via API, saved as `account.json` in this folder]: @Stellan628605, display name "Stellan," account ID 2035054565406765056, 36,040 followers, 812 following, 9,705 tweets, 503 media posts, empty bio. The follower count matches the 36,042 recorded days earlier for the same account's studied "Sleep Counter" post, with counters moving slightly between reads — the account is active while this one post is deleted.

## What kind of post it was

Unknown. Whether it was a video, a photo, or text cannot be told from anything that survives, and this study does not guess. The account's other studied posts are narrated Roblox-style story animations, but that is a fact about the account, not about this post, and no story, character, set, or device is attributed to this item.

## The usable observation

Registries decay even when the account survives. This post was captured in a registry on 2026-11-27 and deleted by its author within about a week — the fastest confirmed deletion in this part of the queue, and the first one where X's tombstone record proves the author did it (the four seb_254_clark posts documented earlier the same day were inferred deletions; this one is confirmed). The working lesson stands: capture the media at intake time, not at study time, because a live account is no guarantee that any given post will still be there.

## Files in this folder

- `fx.json` — the FxTwitter 404 response.
- `tombstone.json` — X syndication endpoint's TweetTombstone ("deleted by the post author").
- `account.json` — the account's 200 user record from the successful retry.

No video, shot grid, or ASR steps were possible; there was nothing to download.
