# Search & Scrape Routes — tested 2026-11-19 (unauthenticated, from this VM)

User order (msg 695): find more ways to search and scrape the links and lilypads —
more aggregate information to make the workflow better. Every route below was
**live-tested** from this VM with no login and no credentials; raw evidence in
`evidence/` (start with `evidence/TEST_LOG.md`). Grades: **WORKING** (usable now),
**GATED** (exists but needs a login/cookie/account, a browser that passes
Cloudflare, or is throttled from this IP), **DEAD** (gone, broken, or returns
nothing usable).

Environment fact that shapes everything: the egress proxy MITMs TLS. `curl`
(system CA store) works everywhere; Python tools using the certifi bundle fail
with `CERTIFICATE_VERIFY_FAILED` until given `--no-check-certificate` (yt-dlp)
or the system CA bundle. Budget for that flag in every Python route.

## The three wins (new capability, not just backups)

1. **DuckDuckGo HTML endpoint + `site:` dorks = the first working X *discovery*
   route.** `https://html.duckduckgo.com/html/?q=site:x.com+<terms>` returns
   real, post-level X results with no key and no login. One query
   (`"AI video" creator site:x.com`) returned 7 creator profile URLs; another
   (`site:youtube.com AI fruit story channel`) returned a 5-channel cluster of
   AI-fruit YouTube channels (@AIfruitstoryYT, @Aifruitstories16,
   @FruitLifeStories-d8b, @FruitsStories4you, @aifruitstories-333). This closes
   the "we can only read accounts we already know" gap.
2. **yt-dlp (keyless) + YouTube RSS = full YouTube discovery and monitoring.**
   `ytsearchN:<terms>` finds unknown channels (surfaced Fruvella Ai, mini
   munchkins, RICHLEV for "AI fruit video"); channel `/videos` listings pull a
   known channel's latest uploads; and the plain RSS feed
   `youtube.com/feeds/videos.xml?channel_id=<id>` gives the latest 15 videos
   with zero tooling — the cheapest monitor we now own. The channel id comes
   from one curl of the channel page (`"externalId":"UC…"`).
3. **X GraphQL guest token still answers profile lookups.** The public web
   bearer + `POST api.twitter.com/1.1/guest/activate.json` mints a guest token
   (free, no account), and `UserByScreenName` returns the full profile object
   (followers, statuses, media count, bio, links) — an independent second
   profile source beside FxTwitter. Search/timelines/followers stay
   login-gated (below), but profile deltas no longer depend on one provider.

## Route table

### X / Twitter

| Route | Grade | What it yields | Batch shape / limits |
|---|---|---|---|
| FxTwitter API `api.fxtwitter.com/status/<id>`, `/<handle>` | WORKING (baseline, re-verified) | Full tweet JSON incl. quotes, media, and the `article` field (full X Article text); profile object | One object per call; ~6 calls in the session, no limiting seen |
| vxTwitter API `api.vxtwitter.com/<user>/status/<id>` | WORKING | Full tweet JSON (text, media URLs, counts) — independent second source for a known tweet | One tweet per call |
| oEmbed `publish.twitter.com/oembed?url=…` (redirects to publish.x.com; use `curl -L`) | WORKING | Author name/url + embed HTML for a known tweet | One tweet per call; metadata only, no discovery |
| GraphQL guest token → `UserByScreenName` | WORKING | Full profile: followers/following, statuses, media count, bio, website, joined, verification | One profile per call; token mint is free — re-mint on failure (first activate attempt timed out at 30 s, retry answered in 0.65 s — flaky, retry once) |
| GraphQL guest token → `SearchTimeline` | GATED | Nothing: 404 empty body with both the stale and the current (twscrape-sourced) query IDs — search refuses guest tokens | Needs a logged-in account token |
| GraphQL guest token → `UserTweets` | GATED | HTTP 200 but an empty "profileBestHighlights" timeline with `TimelineTerminateTimeline` — zero tweets returned | Needs a logged-in account token |
| GraphQL guest token → `Followers` | GATED | 404 empty body | Needs a logged-in account token |
| Syndication widget `syndication.twitter.com/srv/timeline-profile/screen-name/<h>` | GATED | **429 "Rate limit exceeded" on the very first hit** — endpoint alive but refuses this client/IP without a widget context | Not usable as-is |
| Syndication legacy `cdn.syndication.twimg.com/timeline/profile` | DEAD | HTTP 200 with a 0-byte body | — |
| Adaptive search REST `twitter.com/i/api/2/search/adaptive.json` | DEAD | 404 `{"code":34,"message":"Sorry, that page does not exist"}` | Endpoint removed |
| Nitter (nitter.net, nitter.poast.org, nitter.privacydev.net) | DEAD | nitter.net serves a page stating "nitter.net is offline"; the other instances don't connect | — |
| xcancel.com | DEAD | HTTP 451, page title "XCancel service is suspended." | — |
| TwStalker | GATED | 403 + truncated transfer (Cloudflare bot wall) | Would need a real browser session |
| RSSHub — official instance twitter route | DEAD | `rsshub.app/twitter/user/<h>` 302-redirects to a Google 404 — the route is gone from the official instance | — |
| RSSHub — public mirror (rsshub.rssforever.com) | GATED | Instance up ("Welcome to RSSHub!") but the twitter route returns 503; current RSSHub twitter routes need X cookies server-side anyway | Self-hosting RSSHub doesn't remove the cookie requirement |
| Wayback Machine CDX + snapshots | WORKING | CDX index finds archived `twitter.com/<h>/status/*` captures; snapshots of those are **raw tweet JSON** (author_id, media_keys, full text fields). Coverage is spotty (only posts that got archived; profile pages under x.com had zero captures) and retrieval is flaky (first fetch 000, retry 200) | CDX query = batch discovery of what exists; one snapshot per fetch; best as historical backfill, not a monitor |
| gallery-dl (twitter extractor) | GATED | Obtains a guest token itself, then: `AuthRequired: authenticated cookies needed to access this timeline` — independent confirmation that guest tokens can't read timelines | Needs account cookies |
| snscrape | DEAD | Crashes on import under Python 3.12: `AttributeError: 'FileFinder' object has no attribute 'find_module'`; unmaintained, and its endpoints are the same guest routes now refused | — |
| twscrape | GATED | By design "runs on your own account pool" with cookie-based login (README, in evidence) — it is the maintained client for the GraphQL surface, but every operation needs real X accounts | Out of scope under the no-login rule; this is the upgrade path if accounts ever exist |

### Search engines (the discovery layer)

| Route | Grade | What it yields | Limits |
|---|---|---|---|
| **DDG HTML** `html.duckduckgo.com/html/?q=…` | WORKING | ~10 results/page; `site:x.com` dorks surface **post-level** links (`x.com/<h>/status/<id>`) and profile URLs; works for `site:youtube.com`, `site:tiktok.com` style queries too | **Throttles fast**: after ~6 rapid queries it answers HTTP 202 (anomaly page, no results). Pace queries (seconds apart, vary wording); treat 202 as "slow down", not death |
| DDG Lite `lite.duckduckgo.com/lite/?q=…` | WORKING | Same index, lighter page, 10 x.com links on the test query — the fallback when the HTML endpoint throttles | Same throttling family |
| browser.search tool with `site:` dork | DEAD (for this job) | "No results found" for the exact query DDG answered with 10 results — the built-in search does not honour dorks usefully | Still fine for general web questions; never for X discovery |
| Bing via curl | DEAD | 132 KB SERP loads, but zero extractable x.com organic links (results not present in usable form) | — |
| Brave via curl | GATED | HTTP 429 on the first hit from this IP | Might work at very low volume; not dependable |
| Mojeek | DEAD (for X) | 200 but zero x.com links for an X-discovery query | Independent index too thin on X |

### YouTube

| Route | Grade | What it yields | Limits |
|---|---|---|---|
| yt-dlp `ytsearchN:<terms>` | WORKING | Keyword search across YouTube, keyless — titles, channel names, ids | Needs `--no-check-certificate` on this VM (proxy MITM); installed at `staging/venv/bin/yt-dlp` (2026.10.26) |
| yt-dlp channel listing `youtube.com/@<h>/videos` | WORKING | A known channel's uploads (id + title), paginated with `--playlist-end` | Same cert flag |
| Channel RSS `youtube.com/feeds/videos.xml?channel_id=<UC…>` | WORKING | Latest 15 videos (title, link, published) — plain XML, no tooling, no key | Latest-15 window only; get the UC id once from the channel page |
| Channel page scrape | WORKING | curl 200; `"externalId":"UC…"` in the page gives the RSS channel id | One page per channel, once |

### TikTok

| Route | Grade | What it yields | Limits |
|---|---|---|---|
| tikwm.com public API (`/api/user/info`, `/api/user/posts`, `/api/feed/search`) | DEAD (from this VM) | Empty replies (curl 52) and 403 with a Cloudflare "Just a moment…" page on every endpoint, both host forms | The API is alive for ordinary IPs; this egress IP is bot-walled. Re-test if egress changes |
| urlebird.com | GATED | 403 + truncated transfer (Cloudflare) | Needs a real browser |
| yt-dlp TikTok user listing | DEAD (as tested) | "Unable to extract secondary user ID" from a profile URL — user listing is broken upstream; single-video extraction was not tested (no known video URL was reachable to test with) | Workaround if ever needed: seed from a video URL found via DDG `site:tiktok.com` |
| DDG `site:tiktok.com` dork | UNVERIFIED | The one TikTok dork test hit DDG's 202 throttle before returning results — the mechanism is identical to the proven YouTube dork, but no TikTok result set was captured | Re-run paced to confirm |

### Instagram

| Route | Grade | What it yields | Limits |
|---|---|---|---|
| yt-dlp instagram extractor | DEAD | Self-declares "marked as broken" and fails on the profile page | — |
| picuki.me | DEAD | Site unreachable (connection fails, root and profile) | — |
| imginn.com | GATED | Root answers 200 but profile pages 403 (Cloudflare) | — |
| dumpor.io | DEAD | 308 redirect away; no usable profile render | — |

Instagram remains the one platform with **no** working unauthenticated route —
consistent with everything we knew; discovery there still has to arrive via
cross-links from X/YouTube/TikTok bios.

## Fallback ladders

### Job 1 — Find unknown creators/posts on a topic
1. **DDG HTML dorks** (paced): `site:x.com <topic> creator`, `"<niche phrase>" site:x.com`, then the same topic against `site:youtube.com` and `site:tiktok.com`.
2. **yt-dlp `ytsearchN:`** for the YouTube side of the same topic.
3. Snowball: every new handle's bio links and quote/reply neighbourhood via FxTwitter (known-object reads) — the following-list route is login-gated, so snowballing runs on bios, quotes, and DDG `"@<handle>" site:x.com` queries.
4. Wayback CDX for handles that have gone quiet — archived status JSON shows what they posted.

### Job 2 — Read a known profile deeply
1. **FxTwitter profile** (fast, compact) + **GraphQL `UserByScreenName`** (independent cross-check; catches FxTwitter staleness — the two agreed within 18 followers on clipcraft7 minutes apart).
2. Known tweet ids → **FxTwitter status** (article text included); **vxTwitter** as the second source if FxTwitter fails.
3. Their YouTube (yt-dlp listing + RSS) and any TikTok link in bio (DDG-seeded).
4. Wayback CDX for history older than the live window.
   (Timelines/followers on X itself stay login-gated — no unauthenticated route exists; do not burn time re-testing Nitter-class mirrors, they are gone.)

### Job 3 — Monitor a known account
1. **YouTube RSS** per channel (latest 15, zero cost, poll freely).
2. **FxTwitter profile deltas** (follower/status/media counts) on a schedule — a count change says "something new posted" even without timeline access; pair with DDG `site:x.com/<handle>` … (DDG indexes by URL, so use `"<handle>" site:x.com` sparingly, paced).
3. yt-dlp channel listing for full YouTube upload history beyond the RSS window.

## Standing cautions
- **Pace DDG.** The 202 page is a throttle, not a block — but hammering converts
  throttles into walls (Brave's instant 429 is the cautionary example).
- **Guest tokens are for profiles only.** Three independent probes (raw
  GraphQL, gallery-dl, twscrape docs) agree: X search, user timelines, and
  follower lists require a logged-in account. Any future route claiming
  otherwise needs a live test before it enters this ladder.
- **Re-test on egress change.** tikwm and TwStalker are Cloudflare verdicts on
  *this* IP, not global deaths — if the egress proxy changes, re-run the cheap
  tests before trusting the DEAD/GATED stamps.
