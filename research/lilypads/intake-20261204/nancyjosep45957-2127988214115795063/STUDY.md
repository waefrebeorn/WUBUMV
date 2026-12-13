# Study — nancyjosep45957, status 2127988214115795063 — UNREACHABLE

- Post: https://x.com/nancyjosep45957/status/2127988214115795063
- Checked: 2026-12-04, as a completion pass after an earlier study agent ended without leaving any work in this folder (the folder was empty)

## What happened

The post could not be fetched at all. No video, no text, and no engagement numbers were obtained, so there is nothing to study. This file records the failure and the evidence for it, and nothing about the post's content is claimed anywhere in it.

## Evidence

1. **FxTwitter API, first attempt** — `https://api.fxtwitter.com/status/2127988214115795063` returned:
   `{"code":404,"message":"NOT_FOUND","tweet":null}`
2. **FxTwitter API, second attempt** — the same request, repeated minutes later, returned the identical 404 body. The raw response is saved in this folder as `fxtwitter.json`.
3. **vxTwitter mirror** — `https://api.vxtwitter.com/Twitter/status/2127988214115795063` also failed to resolve the post, returning its error page: "Failed to scan your link! This may be due to an incorrect link, private/suspended account, deleted tweet, or recent changes to Twitter's API."

Two independent mirrors agree the post is not publicly reachable. The likely causes are the ones vxTwitter lists: the post was deleted, the account is private or suspended, or the status ID no longer resolves [INFERRED — the mirrors do not say which].

## Scope note

Everything above is [MEASURED] from the two API responses, which are preserved on disk. No claim is made about what the video showed, who posted it beyond the handle in the URL, or how it performed. If the post becomes reachable again, the full lean protocol (metadata, download, frame grid, one Checkpoint-B ASR pass, study) can be run into this same folder.
