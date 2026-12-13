# Test session log — 2026-11-19 ~04:35–04:55Z (VM egress via proxy, unauthenticated)

Environment: Python 3.12.3, curl 8.5.0. NOTE: the egress proxy MITMs TLS — Python
ssl with the certifi bundle fails `CERTIFICATE_VERIFY_FAILED` against google/tiktok
hosts; curl (system CA store) works; yt-dlp needs `--no-check-certificate` here.

| # | Route | Test | Result |
|---|-------|------|--------|
| 1 | FxTwitter status | GET api.fxtwitter.com/status/2122939676780548494 | 200, full tweet JSON incl. `article` field (53 KB) |
| 2 | FxTwitter profile | GET api.fxtwitter.com/clipcraft7 | 200, user object (followers 158215) |
| 3 | oEmbed | publish.twitter.com/oembed (no -L) | 301 → publish.x.com; with -L: 200 JSON embed |
| 4 | Syndication srv | syndication.twitter.com/srv/timeline-profile/screen-name/clipcraft7 | **429 "Rate limit exceeded" on first hit** |
| 5 | Syndication legacy | cdn.syndication.twimg.com/timeline/profile?screen_name=clipcraft7 | 200 with **0 bytes** (empty) |
| 6 | Wayback CDX | url=x.com/clipcraft7 | `[]` (no profile captures) |
| 7 | Wayback CDX | url=twitter.com/clipcraft7/status/* | captures exist (application/json snapshots, 2026-07) |
| 8 | Wayback snapshot | web/20260706171642id_/twitter.com/clipcraft7/status/2074180753877762342 | 1st try 000 (conn fail), retry **200, 3242 B raw tweet JSON** |
| 9 | Guest activate | POST api.twitter.com/1.1/guest/activate.json (public bearer) | 1st try timeout 30 s; retry **200 in 0.65 s, guest_token issued** |
| 10 | GraphQL UserByScreenName | queryId Yka-W8dz7RaEuQNkroPkYw + guest token | **200 — clipcraft7 followers 158233, statuses 2099** |
| 11 | GraphQL SearchTimeline | stale ID UN1i3zUiCWa-2rYtLPByHQ | 404 empty body |
| 12 | GraphQL SearchTimeline | current ID vLHjqbDv7TPFMBkIIO1nOA (from twscrape src) | **404 empty body (guest-blocked)** |
| 13 | GraphQL UserTweets | current ID D6z-FJI2pKuwEeYYxVIGbg + guest | 200 but timeline = "profileBestHighlights" + TimelineTerminateTimeline → **zero tweets** |
| 14 | GraphQL Followers | current ID Xe3y9_ndZ9-RtWz8zd_wpg + guest | 404 empty body |
| 15 | Adaptive search REST | twitter.com/i/api/2/search/adaptive.json + guest | 404 `{"errors":[{"message":"Sorry, that page does not exist","code":34}]}` |
| 16 | vxTwitter | api.vxtwitter.com/miles_mazy/status/2122939676780548494 | 200, full tweet JSON |
| 17 | Nitter | nitter.poast.org, nitter.privacydev.net | connection fail (000) |
| 18 | Nitter | nitter.net/clipcraft7 | 200 but page says **"nitter.net is offline"** |
| 19 | xcancel | xcancel.com/clipcraft7 | 451, page title **"XCancel service is suspended."** |
| 20 | TwStalker | twstalker.com/clipcraft7 | 403 + truncated transfer (Cloudflare) |
| 21 | RSSHub official | rsshub.app/twitter/user/clipcraft7 | 302 → google.com/404 (route gone) |
| 22 | RSSHub mirror | rsshub.rssforever.com/twitter/user/clipcraft7 | 503 (instance up, route failing) |
| 23 | DDG HTML | html.duckduckgo.com/html/?q=site:x.com+AI+fruit+video+creator | **200, 10 results incl. post-level x.com links** |
| 24 | DDG HTML | q="AI video" creator site:x.com | **200, 7 profile URLs (handle discovery)** |
| 25 | DDG HTML | q=site:youtube.com AI fruit story channel | **200, 5 AI-fruit YT channels discovered** |
| 26 | DDG HTML | q=site:tiktok.com AI fruit drama (6th rapid query) | **202 (DDG anomaly/throttle page), no results** |
| 27 | DDG Lite | lite.duckduckgo.com/lite/?q=site:x.com+AI+fruit+video | 200, 10 x.com links |
| 28 | browser.search | site:x.com AI fruit video creator | **"No results found"** |
| 29 | Bing curl | bing.com/search?q=site:x.com "fruit" AI video creator | 200, 132 KB SERP, **0 extractable x.com organic links** |
| 30 | Brave curl | search.brave.com/search?q=site:x.com... | **429 on first hit** |
| 31 | Mojeek | mojeek.com/search?q=site:x.com AI fruit video | 200, **0 x.com links** |
| 32 | tikwm userinfo | tikwm.com/api/user/info?unique_id=aifruit292 (+ www host) | 000 empty reply / 403 |
| 33 | tikwm posts+search | /api/user/posts, /api/feed/search | 000 / 403 **Cloudflare "Just a moment..."** |
| 34 | urlebird | urlebird.com/user/aifruit292/ | 403 + truncated (Cloudflare) |
| 35 | yt-dlp ytsearch | ytsearch5:AI fruit video (needs --no-check-certificate) | **exit 0, 5 results (Fruvella Ai, mini munchkins, RICHLEV…)** |
| 36 | yt-dlp channel | youtube.com/@clip_craft7/videos --playlist-end 3 | **exit 0, latest 3 FULL STORY videos (matches vault census)** |
| 37 | YouTube RSS | feeds/videos.xml?channel_id=UCLVqN4VLbnlvVrsf5zFymJw | **200, 15 entries, latest titles correct** |
| 38 | YT channel page | youtube.com/@clip_craft7 via curl | 200, `"externalId":"UCLVqN4VLbnlvVrsf5zFymJw"` in page → RSS id |
| 39 | yt-dlp TikTok user | tiktok.com/@aifruit292 | FAIL "Unable to extract secondary user ID" (user listing broken; single-video untested) |
| 40 | yt-dlp Instagram | instagram.com/niceaunties | FAIL — extractor self-declares "marked as broken" + cert/login wall |
| 41 | gallery-dl twitter | gallery-dl -s twitter.com/clipcraft7 | `AuthRequired: authenticated cookies needed to access this timeline` (guest token obtained, timeline refused) |
| 42 | snscrape | snscrape twitter-user clipcraft7 (py3.12 venv) | **crashes**: AttributeError 'FileFinder' object has no attribute 'find_module' |
| 43 | twscrape | source/README review (no accounts per rules) | "runs on your own account pool", cookie-based setup → login-gated by design |
| 44 | Instagram viewers | picuki.me / imginn.com / dumpor.io profile pages | 000 unreachable / 403 / 308 — none usable |
