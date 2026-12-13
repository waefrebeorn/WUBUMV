# Lilypad Intake Pipeline v2 — what runs when a link or handle lands

Built only from routes graded **WORKING** in `ROUTES.md` (tested 2026-11-19).
Goal: one dropped link becomes a full aggregate record — profile, recent work,
cross-platform presence, and deltas against anything already banked — without
a human picking tools per step.

## Trigger
User drops any of: an X post URL, an X profile URL, a bare @handle, a YouTube
or TikTok link, or a topic phrase ("more like this one"). The pipeline branches
on what arrived; every branch ends in the same record shape (§5).

## Step 0 — Normalise (seconds)
- Post URL → extract `handle` + `status_id`. Profile URL / bare handle →
  `handle`. YouTube/TikTok link → resolve to that platform's handle and run
  Step 3 first, then hunt the X handle via Step 4's dorks.
- Check the banked lilypad index first: if this creator already has a study,
  the run is a **delta run** (Steps 1–3, compare, report changes only).

## Step 1 — X profile, dual-source (WORKING: FxTwitter + GraphQL guest)
1. `GET api.fxtwitter.com/<handle>` → followers, following, likes, media
   count, tweet count, bio, website, avatar/banner, joined, verified.
2. Guest-token cross-check: `POST api.twitter.com/1.1/guest/activate.json`
   (public web bearer) → `UserByScreenName` GraphQL → the same fields from
   X itself. If activate times out, retry once (observed: 30 s timeout, then
   0.65 s success). Disagreement between the two sources = flag staleness,
   trust GraphQL.
3. Record the bio's outbound links verbatim — they are the cross-platform
   seeds for Step 3 (this is how @im_goodvibez → TikTok @aifruit292 was
   established) and the website link for Step 4.

## Step 2 — X content (WORKING: FxTwitter status, vxTwitter, oEmbed, Wayback)
- For every known post id (from the dropped link, from quote/reply chains in
  fetched posts, or from prior studies): `api.fxtwitter.com/status/<id>` —
  full text, media, counts, quote target, and the `article` field when the
  post carries an X Article (fetch the *carrier* tweet, not the article id).
- If FxTwitter fails on an id: `api.vxtwitter.com/<handle>/status/<id>`,
  then oEmbed for author/embed metadata as the last resort.
- History beyond the live window: Wayback CDX
  `url=twitter.com/<handle>/status/*` → fetch the JSON snapshots that exist
  (retry a failed fetch once — retrieval is flaky, the index is not).
- NOT available unauthenticated (do not attempt, do not promise): the
  account's own timeline scroll, followers/following lists, X keyword
  search. New-post discovery for a known handle comes from Step 4 dorks and
  follower/status **count deltas** between runs.

## Step 3 — Cross-platform sweep (WORKING: yt-dlp, YouTube RSS; DDG-seeded)
For each platform identity found in the bio (Step 1) or via Step 4:
- **YouTube**: one curl of `youtube.com/@<h>` → `"externalId":"UC…"` →
  subscribe the monitor to `feeds/videos.xml?channel_id=<UC…>` (latest 15)
  and pull full history with
  `staging/venv/bin/yt-dlp --no-check-certificate --flat-playlist
  youtube.com/@<h>/videos`.
- **YouTube keyword spillover**: `yt-dlp --no-check-certificate
  "ytsearch10:<creator name or niche phrase>"` — catches the same operator
  under a different channel name.
- **TikTok**: no working direct route from this VM (tikwm/urlebird are
  Cloudflare-walled here). Record the TikTok handle from the bio, verify
  existence/counts only when a route revives, and seed any video-level work
  from DDG `site:tiktok.com` results. Mark the record `tiktok: HANDLE_KNOWN,
  ROUTE_WALLED` rather than guessing at numbers.
- **Instagram**: no working unauthenticated route. Record the handle from
  cross-links only; mark `instagram: HANDLE_KNOWN, ROUTE_WALLED`.

## Step 4 — Discovery snowball (WORKING: DDG dorks, paced)
All queries against `html.duckduckgo.com/html/` (fallback
`lite.duckduckgo.com/lite/`), **paced** — DDG answers HTTP 202 (throttle
page) after ~6 rapid queries; space queries out and vary wording.
1. `site:x.com <niche terms> creator` — new X handles + post-level hits.
2. `"<creator name>" site:x.com` and `site:x.com "<distinctive phrase from
   a known post>"` — the operator's other accounts and amplifiers.
3. `site:youtube.com <niche terms>` and `site:tiktok.com <niche terms>` —
   the cross-platform cluster (one such query surfaced five AI-fruit
   YouTube channels at once).
4. Every new handle found re-enters at Step 1. Two snowball rounds maximum
   per intake; log every query and its hit count (a 202 = stop, resume
   later, never hammer).

## Step 5 — The record (same shape every time)
Per creator, one folder under `research_notes/lilypads/<handle>-<date>/`:
- `profile.json` — both X sources, timestamped, with the delta vs the
  previous run when one exists.
- `posts/` — FxTwitter/vxTwitter JSON for every post read, id-named.
- `cross_platform.md` — YouTube (channel id, RSS url, latest titles),
  TikTok/Instagram handles with their route status.
- `COMPLETION.json` — paths + md5s, what was pulled, what was walled, gaps
  stated as gaps.

## Monitoring loop (after intake)
- YouTube: RSS poll per subscribed channel (free, unlimited-ish, latest 15).
- X: FxTwitter profile re-pull on the study cadence; a tweet/media count
  increase triggers Step 2 on ids surfaced by a paced Step 4 dork.
- Quarterly (or on any egress/proxy change): re-run the cheap revival tests
  — tikwm user/info, one Nitter instance, syndication timeline — before
  trusting their GATED/DEAD stamps.

## Hard rules carried over
- No logins, no cookies, no credentials — if a route asks, it is GATED and
  the intake records the gap instead of filling it.
- A 429/202 is a stop sign for that route in that run, never a retry loop.
- Claims in a study cite the JSON on disk; absent evidence is written as a
  gap (the clipcraft7 precedent: no line-level dialogue exists in the
  record, so none is invented).
