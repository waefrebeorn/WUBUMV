# Study — @Seb_254_Clark post 2125268036366250480 — UNREACHABLE (post deleted)

Redo-queue study, 2026-12-04. This post could not be studied because the post itself no longer exists. Everything below is the evidence for that, plus the few account facts that could still be verified. Nothing about the post's text, media, or counts is claimed anywhere in this study, because none of it could be retrieved. This is the pair of post 2124915443274318138, studied the same session with the same result.

## The post

- URL: https://x.com/seb_254_clark/status/2125268036366250480
- Post date, derived from the status ID itself (X snowflake IDs encode their creation time): 2026-11-24 16:39 UTC [MEASURED — computed from the ID, not read from the post]. That is about 23 hours after its pair post (2124915443274318138, 2026-11-23 17:18 UTC).
- The link was captured in the 2026-11-27 link registry, so the post existed on 2026-11-27. It is gone now.

## What was tried

- FxTwitter API (`api.fxtwitter.com/status/2125268036366250480`): returned `{"code":404,"message":"NOT_FOUND","tweet":null}` on six separate attempts spread across the study session. The raw 404 response is saved as `fx.json` in this folder.
- VxTwitter mirror: also failed to scan the link; its own error text lists a deleted tweet, a private/suspended account, or an incorrect link as the possible causes.
- Direct fetch of the x.com page: blocked by this environment's policy, not retried.

## The account is alive — the post is not

In the same time windows where the post lookups kept returning 404, the FxTwitter user lookup for the account succeeded twice with a full profile [PUBLISHED, via the API; saved as `fx_user.json` in this folder]:

- Handle: @Seb_254_Clark; display name "Clara Belle"; account ID 2071549594404843520.
- Bio: "Living softly, dreaming royally".
- 13,386 followers; 1,424 following; 6,550 tweets; 128 media posts; 6,910 likes given.

So this is not a suspended or deleted account. The account is up and the API can serve it — these two specific posts (this one and its pair, 2124915443274318138) are individually gone. The plain reading is that the posts were deleted after the registry captured them [INFERRED — deletion is the only cause consistent with a live account plus a persistent per-post 404].

One caution kept on the record: the FxTwitter API was visibly flaky during this session — the user lookup itself alternated between a full 200 response and a false "User not found" 404. The post 404s, though, never varied across six attempts, including attempts made seconds after a successful user lookup, so the flakiness does not explain them away [MEASURED].

## What cannot be done

- No post text, no view/like/bookmark/retweet/reply/quote counts, no rates — none of it exists to record.
- The video steps of the study protocol (download, ffprobe, shot grid, ASR) do not apply: there is no media to download, and it is not known whether the post ever had media. The account has 128 media posts, so a video or photo was possible, but that is all that can be said [INFERRED].
- Maker-vs-reposter cannot be judged for a post that cannot be seen.

## Flags

- FLAG: post deleted between the 2026-11-27 registry capture and this study (2026-12-04). The registry preserves the link; the content behind it is lost.
- FLAG: both of this account's posts in this study pair are gone, while two more of its posts sit further down the redo queue (2125878139310190766, 2125912727306862974). Whether those survive until their turn is an open question this study cannot answer.
- FLAG: FxTwitter API flakiness observed during the session (user endpoint alternating 200/404). Post-level 404s were consistent enough to stand, but any single future 404 from this API should be retried before it is believed.
- FLAG: everything a normal study would report — text, media, counts, craft — is unrecoverable for this post unless an archive copy surfaces elsewhere. Not attempted here: archive.org or other mirrors were outside this study's routes.

## The one usable observation

A link registry decays, and it decays unevenly: this account deleted both of the posts the queue sent to this study, posted a day apart, while the account itself carries on posting. For accounts that post and delete at volume — this one shows 6,550 tweets on a recent account ID — a study queue that waits days will keep finding holes where posts used to be. The craft lesson is about the research itself: capture the media at intake time, not at study time, or the fastest-deleting accounts will be the least studied.
