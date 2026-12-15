# LoreMotion API — the free route, measured

Found 2026-12-04 by capturing the site's own XHR (no guessing). This is the
firing path: **no page, no ads, no download buttons, no fake-download traps.**
The site's own UI is full of ad creatives that imitate download buttons — the
API sidesteps every one of them. Never click a "Download" on that page; the real
file is `job.video_url` served from `videos.loremotion.com`.

Client: `~/wubu/loremotion/lomo_api.py` (`fire`, `job`, `me`, `config`).

## Auth

- Supabase JWT lives in `localStorage["sb-fimkggchtjzudtarfqai-auth-token"]`
  (JSON: `access_token`, `refresh_token`, `expires_at`, `user`).
- Send `Authorization: Bearer <access_token>` and `X-Anon-Id: <novaframe_anon_id>`.
- Tokens expire (~1 h). The client re-reads them from the live Edge window on
  every run, so it never holds a stale JWT. Signed-in account:
  waefrebeorn@gmail.com, plan **free**, 0 credits.
- API base: `https://loremotion-production.up.railway.app` (the UI calls it via
  same-origin `/api/*`; direct calls work).

## Endpoints that matter

| Method | Path | Use |
|---|---|---|
| POST | `/api/jobs` | create a generation |
| GET | `/api/jobs/{id}` | status, `queue_position`, `video_url`, `error` |
| POST | `/api/jobs/{id}/cancel` | cancel |
| PATCH | `/api/jobs/{id}/visibility` | publish/hide |
| GET | `/api/me` | plan, credits, policy flags |
| GET | `/api/config` | global flags (see below) |
| GET | `/api/me/recovered-jobs` | jobs that finished while the tab was gone |
| POST | `/api/ai/enhance-prompt` | prompt expander |
| — | `/api/frames/best`, `/api/videos/{id}`, `/api/storyboards*`, `/api/director/*`, `/api/renders*` | frame picking, storyboards, AI Director, timeline renders |

## POST /api/jobs — body (captured verbatim)

```json
{"prompt": "...", "negative_prompt": null, "mode": "t2v",
 "ref_image_url": null, "last_ref_image_url": null, "ref_video_url": null,
 "resolution": 480, "aspect_ratio": "16:9", "duration": 5,
 "model": "minimax-h3", "user_email": null, "adblock_suspected": false}
```

- `mode`: `t2v` (text), `i2v` (start image), first+last frame (`ref_image_url` +
  `last_ref_image_url`), video edit (`ref_video_url`).
- `resolution`: `480` or `720`. `duration`: 5 on free H3 (15 at 480p when the
  queue is light), `aspect_ratio`: `16:9 | 9:16 | 1:1 | 4:3`.
- `model`: `minimax-h3` (free), `ltx-2-5` (free). Everything else is credits.
- `adblock_suspected: false` is what the site itself sends even while showing its
  ad-block notice; the server still enforces the cap (see 429 below).

## The 429 that matters (measured)

```
{"error":"While the H3 queue is over 15, a 720p MiniMax H3 clip or a 480p clip
 longer than 10 seconds runs by itself. Wait for it to finish before starting
 another video."}
```

So **720p is available on the free plan once the queue is ≤ 15** — the quality
drop seen in the UI is the queue, not the plan. Check `queue_position`/`/api/config`
(`h3_free_720p`, `h3_short_only`, `h3_extend_enabled`, `h3_extend_free_open`),
then fire 720p when the queue is light. One 720p job runs alone.

## The other 429: hard concurrency (measured)

```
{"error":"You already have 2 MiniMax H3 videos generating (limit 2). Track them
 in your Dashboard — once one finishes you can start another."}
```

**Two H3 jobs are the ceiling on the free plan, at any resolution.** Firing a
third while two are in flight is not queued — it is refused, and the refusal
looks exactly like a queue error if you only read the status code. Work the
cadence: fire two, poll both `GET /api/jobs/{id}`, download each `video_url` the
moment it lands, then fire the next pair. A volley of six is three sequential
pairs, ~10–20 min each on a deep queue — budget the build that way instead of
expecting parallel throughput.

## Job object (GET /api/jobs/{id})

`status` (`pending` → running → `done`/`failed`), `queue_position`,
`video_url` (the real file, `videos.loremotion.com/videos/<uuid>.mp4`),
`error`, `moderation_stage`, `generation_time_seconds`, `download_count`,
`expires_at` (≈48 h — pull the file the moment it lands).

## Image upload (traced 2026-12-04) — i2v and chaining

`POST /api/upload/image`, multipart, one part named `file` (PNG/JPG), same Bearer +
`X-Anon-Id` headers. Returns `{"url": "https://videos.loremotion.com/i2v/<ts>-<rand>.png"}`.
Put that URL in `ref_image_url` (start frame) or `last_ref_image_url` (end frame)
with `mode:"i2v"`. So the whole CONTINUITY METHOD is API-drivable: extract the
take's mouth-open frame with ffmpeg → upload → fire the next take from it.

Working form:

```
curl -X POST $API/api/upload/image -H "Authorization: Bearer $TOK" -H "X-Anon-Id: $ANON" \
     -F "file=@frame.png"
# -> {"url": "https://videos.loremotion.com/i2v/....png"}
```

Then `POST /api/jobs` with `mode:"i2v"`, `ref_image_url:<that url>`.

**Hosted refs expire.** A ref URL that worked yesterday can return 404, and the job then
dies with `Failed to download ref image` — after the queue wait, so it costs the slot. HEAD
the URL (expect 200) or re-upload the still at the start of every volley; verifying takes
seconds, a dead ref costs a render.

## Input class decides identity (measured)

- **`i2v` inherits the reference's contradictions.** If the pack shows hair while the
  identity block says bald, every take comes back with hair: the image outranks the words
  silently, and it reads as model drift rather than a pack problem.
- **`t2v` with the full identity block rebuilds a drifted character.** Fired with no
  reference image, it returned an on-model character on the first try — correct grooming,
  wardrobe, mouth open on the word — where image-conditioned takes had drifted for a whole
  production. Use text-only to repair the pack (take the approved frame from that take),
  then condition on the repaired still to hold it.
- Text-only is a better bet, not a guarantee: across a volley it still drifts on roughly a
  third of fires while singing well, so every take passes identity **and** mouth QC before
  it enters a plan.

## Plans, and what paying changes about API access (read 2026-12-04)

There is **no public API, no key, no OAuth**: `/api` 404s, `/docs` is a generic
page, and `llms.txt` documents only the site. What we drive is the app's own
interface, so a paid plan changes the ACCOUNT, never the sign-in:

- Same Supabase session token, same headers. `/api/me` simply starts returning a
  paid `plan` and a non-zero `credits_balance`; `POST /api/jobs` starts accepting
  premium `model` ids and their longer durations / higher resolutions. Token
  refresh already re-reads localStorage, so paid needs no code change.
- **Credit plans buy premium models only** (Starter $5/600, Pro $10/1,400, Max
  $14.99/2,200) — they do NOT remove ads and do NOT add queue priority.
- **Clean $9.99/mo** removes the ad interstitial, which is what lifts the
  ad-blocker cap: free H3 returns to **720p / 10 s, two at a time**, plus 4-day
  storage (free is 48 h). Executive $19.99 adds a priority queue. These are
  separate purchases from credits.
- Packs: $1–$100 at 110 credits per dollar, never expire.
- **Free credits without paying**: the daily check-in pays 3 credits/day, +3 for
  one ad, +10/week and +50/month streak bonuses — roughly 90–180 a month, enough
  to trial Veo/Wan on hero shots.
- Per-model 720p rates for planning: Wan 3.0 12 credits/s (a 5 s clip = 60),
  Kling 4.0 24/s, Seedance 2.5 44/s, Veo 3.1 Fast/Lite 6 per clip. Wan 3.0 takes
  up to 10 reference photos and 5 reference clips — the strongest identity lock
  on the platform, and the only reason to buy credits for this work.

Standing user rule: free-to-play. Do not propose a paid plan as the fix for a
queue or a quality miss; report the option once, factually, and keep working the
free path.

## Fire through the API, not the page (measured)

Submission through `POST /api/jobs` is **0.2–0.5 s**. Driving the page costs
**5–15 s** of automation (navigate, wait, set the React textarea through the native
value setter, click Generate, close the rewarded ad) and adds failure modes that
cost whole renders:

- the automation tab can land on a different route (`/pricing`) and the generator's
  textarea simply is not there — the click then does nothing;
- the ad overlay **reopens after Generate** and swallows the click;
- the page publishes no structured status: `READY` is a static stage label, so
  completion has to be inferred by diffing `<video>` srcs, which produces false
  positives;
- if the browser session drops mid-queue the job is orphaned and the render is lost.

So: use the browser **only to sign in** (and to read something that exists nowhere
in the API), and fire, poll, cancel and download over HTTP. Both paths share the
same queue, so the API is not faster end to end — it is the same pictures with
minutes less babysitting and no lost takes.

Pitfall for any Python media script here: spawning the bundled `ffmpeg` from Python
raises `PermissionError [WinError 5]`. Copy `ffmpeg`/`ffprobe` once to a local bin
and call that absolute path from `subprocess`; the shell can use the PATH one.

## Open questions (not invented)

- First+last-frame mode (`ref_image_url` + `last_ref_image_url`) is untested on the
  free tier; H3 advertises it. Test on one slot before planning a build around it.
- No public/partner API is documented; this is the app's own interface, so it can
  change. Re-capture with `capture_job.mjs` / `capture_upload.mjs` if a shape stops
  matching.

## Elsewhere (checked, no free video API)

- HF Inference Providers: free video credits are gone for free accounts (2026);
  video models bill through fal/Replicate/WaveSpeedAI per second.
- LTX API (`api.ltx.io/v2/text-to-video`) is real and clean, but paid ($0.09/s+).
- Viddo MCP exposes 76 models over MCP, but bills credits.
- Conclusion: LoreMotion's own free tier remains the only zero-cost video backend.
