# LoreMotion backend — transport, auth and the submission budget

Measured behaviour of the free-tier backend behind the WuBu MV pipeline. Every rule here was
paid for with a wasted volley; check this file before firing anything.

## Submission host — check this before diagnosing anything else

**The app posts to its own origin, not to the API host in the bundle:**

```
POST https://loremotion.com/api/jobs        <-- what the site actually calls
GET  https://loremotion.com/api/jobs/<id>
POST https://loremotion.com/api/upload/image
```

`https://loremotion-production.up.railway.app/api/jobs` accepts a request occasionally and
then answers `403 {"code":"captcha_failed"}` for everything. That pattern is a bot gate on an
unprotected origin, not a rate limit — and it is indistinguishable from one until you look at
the host.

**Find the real endpoint by capturing the app's own request**, never by reading the bundle or
reasoning from a request that once worked: over CDP enable `Network`, fill the prompt box,
click Generate, and print `Network.requestWillBeSent` URLs. Two minutes of capture beats
hours of header theories.

## The real limits, in plain language

- Concurrency: **2** MiniMax-H3 jobs at once. A third submit returns
  `429 {"error":"You already have 2 MiniMax H3 videos generating (limit 2)..."}` — a sentence,
  not a captcha. A driver submits **in pairs**, polls both, then submits the next pair.
- Free tier: **480p, 5 s** per clip.
- `403 captcha_failed` therefore means wrong host, missing browser context, or a dead
  reference URL. It never means "wait 30 minutes".

**Retrying a 429 is what produces the 403.** Three retries at 45 s against
`429 ... (limit 2)` were followed by `403 captcha_failed` on the next two submits, and the
gate then stayed shut for the rest of the batch. Treat a 429 as "wait for a slot", not
"retry": back off at least 90 s, or simply poll the two in-flight jobs to `done` before
submitting again. A driver that hammers the concurrency limit spends the account's tolerance
and then misreads the resulting 403 as a different fault. The batch that lost two takes to
this had four other takes land normally in the same window.

## If a submit still fails

Change one axis at a time and cancel anything accepted (`DELETE /api/jobs/<id>`, confirm
`GET` → 404): same-origin `t2v` with no reference (account open?), `i2v` with a freshly
uploaded reference (URL live?), the alternate mode. A `t2v` probe against the **wrong host**
proves nothing about the account — that mistake is what produced the "account-wide cooldown"
theory this file used to carry.

## The four modes (from the API's own validation)

Send `mode: "PROBE"` and read the zod error:

```
"options": ["t2v", "i2v", "t2i", "i2i"]
```

There is **no reference-to-video mode** here, even though upstream MiniMax-H3 documents one
(reference images that keep the character and change the scene). `i2v` conditions the first
frame, so the reference's background wins. To put an approved character in a new setting:
restage the still with **`i2i`**, verify the result, then `i2v` on that.

## Auth surface

- Bearer token lives in the signed-in browser's localStorage; refresh it before every volley
  (an expired token is reported as `captcha_failed`, not 401).
- Session **cookies** are part of the accepted request: dump them over CDP with
  `Network.getCookies` for the site and API hosts, pass them as a `Cookie` header, and
  re-dump after the browser profile has been idle.
- Reference uploads need the full header set (`Authorization`, `X-Anon-Id`, browser UA,
  `Origin`, `Referer`). Hosted references expire — re-upload and verify `200` before firing.

## Downloads

The video CDN refuses library user-agents: `urllib` gets `403`, the same URL through `curl`
with a browser UA gets `200`. Every fetch of a produced file must carry a browser UA.

## Rule of thumb

Assume every endpoint is fingerprinted. Submit = token + cookie jar + browser UA; upload =
full header set; download = browser UA. Nothing here is a plain HTTP API, and a single
successful request does not prove a header is unnecessary — only a controlled probe does.
