# Study — @yuisansuk456 2125929474835493275: two laughing emojis and a link to a video that has since been deleted

REDO (2026-11-27 registry, redone to the current standard 2026-12-04, content-first brief). This post has no media of its own, and the video it points to is gone — this study documents the post as it stands and what happened to its target. Nothing about the deleted video's content or counts is claimed.

**Numbers [PUBLISHED]:** 1,810 views / 47 likes (2.60% of views) / 7 bookmarks (0.39% of views; 14.9% of likes) / 2 retweets / 6 replies / 0 quotes. Posted Thu Nov 26, 2026, 12:27:39 UTC — about 97 minutes after the same account's cat-video share studied alongside this one. Poster @yuisansuk456 (display name literally "NAME"), 4,385 followers at fetch time — views are about 0.41× the follower count.

## The post itself

The entire text is: "🤣🤣" followed by a link to https://x.com/AKTRESS2/status/2125817709569167762/video/1. That is the whole post — two laughing-crying emojis as the complete commentary, and a bare link as the payload. FxTwitter returns no media for the post and its card type is "tweet", not "player": the poster did not embed or quote the video, they pasted its raw /video/1 URL. On X this renders as a link, not as a playable in-feed video, so the post asks the reader to click away to see the thing being laughed at.

As writing, the post is a reaction with the reacted-to object removed. The emoji pair does one job — it tells you the linked video is funny — and nothing else: no description, no quote, no still, no hint of what the video shows. While the link lived, the post was a finger pointing; the laugh was the caption and the video was the content.

## The linked post: deleted by its author

The link target, @AKTRESS2's post 2125817709569167762, no longer exists:

- FxTwitter returned 404 (NOT_FOUND) for it.
- X's syndication endpoint returned a TweetTombstone stating "This post was deleted by the post author." — saved in this folder as linked_tombstone.json. Author deletion is confirmed by X itself, not inferred.
- The linked post's snowflake date is 2026-11-26 05:03:32 UTC — it was posted about 7.4 hours before @yuisansuk456 pointed at it, was alive when the 2026-11-27 registry captured the pointing post, and was deleted at some unknown point between then and this study (2026-12-04).

What the linked video showed, who was in it, and what its counts were are all unrecoverable through these routes, and none of it is guessed here. The laughing emojis are the only surviving evidence of what the poster thought of it.

## Craft notes (on the pointing post as a form)

- **Emoji as the entire caption.** Two identical emojis, no words. Compared with the same account's other share studied alongside this one — a full written sentence over an embedded video — this is the minimum-effort form of the same amplifier move: react, point, move on.
- **A raw /video/1 URL instead of a quote post.** Quoting would have embedded the video in this post and preserved a copy of the framing; the raw link keeps nothing. When the target died, this post became a laugh aimed at an empty space — the difference between the two sharing forms is exactly the difference between a post that survives its source and one that does not.
- **Registry decay, again.** This is the same lesson the deleted Stellan and seb_254_clark posts taught: links captured in a registry rot at the level of individual posts, by the author's own hand. Capture media at intake time, not study time.

## Flags kept open

- The linked video's content, maker, and counts are unknown and unrecoverable from the routes tried (FxTwitter 404, syndication tombstone, VxTwitter Cloudflare-blocked). No description of it is offered anywhere in this study.
- When exactly the linked post was deleted is unknown — only the window (after 2026-11-27 registry capture, before 2026-12-04 study) is established.
- Whether @AKTRESS2 deleted the post as part of a wider cleanup or as a one-off is not determinable from this single tombstone.
- Shot analysis and ASR are not applicable: this post carries no media, and the linked media is deleted. No asr_B.json or shots.json exists for this folder, by design.

Artifacts in folder: fx.json, linked_fx.json (the 404 record), linked_tombstone.json.
