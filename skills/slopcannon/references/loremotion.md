# LoreMotion as the firing backend — measured 2026-12-03

LoreMotion (loremotion.com) is the cannon's generator from 2026-12-03 (user:
"LOREMOTION IS THE ROUTE", free-to-play only). Firing goes through its own HTTP
API — `POST /api/jobs` with the Supabase bearer token, poll `GET /api/jobs/{id}`,
pull `video_url`; the recipe and the exact body are in
`references/loremotion-api.md` and the client is `lomo_api.py`. The browser rig
described lower down is the fallback for UI-only actions (attaching an image
before the upload endpoint was traced, or refreshing a stale token). Both drive
the same account; prefer the API because it never sees an ad creative and never
shows a download button. This file records what was measured, so no later build
re-discovers it or invents equivalent behavior.

## Standing rules for every fire (user law)

- **Free tier only.** No credit plans, no packs, no premium models. MiniMax H3
  and LTX 2.5 only, whatever the queue does to the resolution.
- **Never generate media through the agent harness.** No `image_generate`, no
  connector video models, no vendor APIs — that spends paid credit for
  something the free backend does. Every still and every take comes from
  LoreMotion or from existing footage.
- **No probe fires.** The first fire is real content, staged for a real slot
  with the real cast; a throwaway test clip is a wasted queue slot and a wasted
  ad. When the take misses, reroll on one named axis (G4 delivery, staging,
  framing) and keep the failed take on disk as the record.
- **Cast comes from the lock, not from prose.** Read
  `references/cast-locks.md` before writing any vehicle; identity is the
  character's canonical string plus its reference stills.
- Pull every take into the project's `takes/` as
  `<slug>_s<nn>_t<n>.mp4`, md5 it, then QC it. A URL in a browser is not a take
  in the project.

## Free tier (no credits, no card)

- Free models: **MiniMax H3** and **LTX 2.5**. Everything else (Wan 3.0,
  Seedance 2.5, Kling 4.0, Veo 3.1, Grok) is credits — out of scope.
- H3 free: **720p up to 5s** and **480p up to 15s** in a light queue. When more
  than ~20 H3 jobs are waiting the UI silently **drops free H3 to 480p / 5s**;
  the model blurb changes and the render is 480p even if you set 720p first.
- Two free jobs run concurrently; a 720p clip (or 480p over 10s) runs alone and
  blocks others.
- Aspect: 16:9 / 9:16 / 1:1 / 4:3. House master is 16:9, 1280x720.
- H3 supports **start frame AND end frame** (two-image calls) and generates
  sound (always dropped in assembly — never a soundtrack, never a timing source).
- Ads: one "rewarded ad" interstitial per generation, shown before the job
  starts. Close it with `button[aria-label="Close rewarded ad"]`; it reopens on
  every Generate, so the automation closes it *after* firing too.
- Anonymous = 1 generation, no library, no /history route, and everything dies
  with the browser profile. **A free account is required for real work** (Google
  OAuth or email + password ≥6 chars, "unlimited LTX generations", 48h library).
  Never create the account or type a password; the user does that in the
  automation window.

## Measured mechanics

- Prompt box is a React-controlled `<textarea>`. `fill_input()` leaves it empty
  (reads back length 0). Set it with the native setter, then dispatch `input`:
  `Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta, text)`
  `ta.dispatchEvent(new Event('input',{bubbles:true}))`. Verify the length and the
  `540 / 2500` counter before firing.
- Generate button text is `Generate` + `Free` (matches `/^Generate/i`).
- Job panel shows `MINIMAX H3 · 480P · 5S`, elapsed `00:NN`, `N ahead`,
  "Your slot is held", and the stages QUEUED / RENDERING / READY. **Those three
  words are static labels** — presence of "READY" is NOT success. Watch for
  `N ahead` falling to zero and a new `<video>` src, or the result panel.
- Ad creatives also sit in `<video>` elements, and the gallery/showcase clips are
  `<video>` too. Completion detection: snapshot existing srcs first, then wait
  for a *new* `videos.loremotion.com/videos/<uuid>.mp4` src.
- Output files: `https://videos.loremotion.com/videos/<uuid>.mp4` — public
  HTTP 200, no auth, `Cache-Control: public, max-age=2592000, immutable`.
  Pull with curl into `takes/` the moment the URL appears (30-day cache, but
  never rely on it). The URL is derivable from the job id —
  `https://videos.loremotion.com/videos/<job-id>.mp4` — so a take whose download
  was lost (a directory moved or deleted mid-render) is recovered by curl, never
  by re-firing the job. Never delete or restructure a project directory while a
  fire is in flight.
- Session fragility: the harness daemon can drop mid-queue (`1001 going away`,
  then `PermissionError: bu-default.port` on restart). Recover with a named
  session (`session="lomo"`) instead of killing processes; the old daemon's port
  file stays locked.
- A separate named session has its own profile/cookies — an anonymous job in
  session A is invisible to session B. One session per project run.

## API surface, measured by probing (do not re-probe)

- **`mode` accepts exactly four values: `t2v`, `i2v`, `t2i`, `i2i`.** Send an
  invalid one and the 400 lists the enum. There is **no audio-to-video mode** on
  this host: H3 itself supports reference audio upstream (2–15 s clips, voice
  cloning by description), but LoreMotion's job schema exposes no audio field, so
  speech here comes only from a `<d>[English] …</d>` dialogue tag in the prompt.
- **A 429 is not proof that a request broke a documented cap.** The queue check
  runs *before* schema validation, so while any long job is in flight every
  over-cap attempt (11 s, 15 s, 16 s, 720p) returns the same "runs by itself"
  message. Duration and resolution limits can only be probed with an empty
  queue; otherwise read the 429 as "wait", not as "rejected".
- Free H3 also generates the spoken audio for a dialogue tag, which is what makes
  verification possible: transcribe the take's own track and the words come back.

## The firing rig: a visible browser on CDP

The harness's own browser is not the user's browser: it is a separate profile
with its own cookie jar, usually with no window on screen, and a fresh profile
is signed into nothing. Telling the user to sign in "in their Edge" therefore
does not work — their cookies never reach the automation session.

What works: launch Edge once with a dedicated profile and CDP, let the user
sign in *in that window*, then drive it from Node (Node >=22 has a global
`WebSocket`, so no dependencies):

```bash
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
  --remote-debugging-port=9222 --user-data-dir="C:/Users/<user>/lomo-edge" \
  --no-first-run --no-default-browser-check "https://loremotion.com/auth"
curl -s http://127.0.0.1:9222/json/version   # confirm the endpoint
```

- `cdp.mjs` — `eval <expr>`, `open <url>`, `shot <png>`, `tabs`; picks the tab
  whose URL matches `loremotion.com`.
- `fire.mjs "<prompt>" [wait_s]` — sets the textarea, clicks Generate, closes
  rewarded-ad overlays, polls for a new `videos.loremotion.com` src, prints
  `RESULT_URL`. Snapshot existing `<video>` srcs first: ad creatives and the
  showcase gallery are `<video>` elements too.
- A CDP `--user-data-dir` window is the only place a login persists; keep one
  profile per project run and never share it across concurrent jobs.

**Ad-blocker flag.** The site caps free use to 480p / 5s / one job at a time
when it believes a blocker is running. Diagnose before "fixing" anything: insert
an off-screen bait `div.adsbox` and read `navigator.webdriver`. Bait visible and
`webdriver` false means the flag is site-side and no browser setting clears it —
plan the slot at 480p (disclosed upscale) or wait for a light queue instead.

## Singing delivery on a 5s slot (measured, G4)

A 5s slot has no room for a before-and-after beat: the whole clip IS the
performance window. Two takes staged from the same vehicle, differing only in
delivery wording, split exactly there:

- "…sings to camera, then settles back as the curtain ripples" → mouth closed at
  every sampled frame. G4 DELIVERY fail (faces camera, mouth never opens). The
  settle ate the window the mouth needed.
- "…sings straight to camera for the whole shot, mouth wide open with a visible
  jaw drop and teeth on every syllable, chest rising with the breath" → open on
  3 of 4 samples, identity held, mic in hand. G4 pass.

Rules that follow:

- Never write a settle, exit, or second beat into a 5s vehicle. No "then". One
  continuous sung state for the full clip is the only shape that survives.
- Name the mouth mechanics, not the mood: jaw drop, teeth, open on every
  syllable, chest rising. "Sings" alone does not open the mouth.
- Quote the exact line being sung, verbatim, at least twice — the hook's own
  words, not a paraphrase ("gonna be, gonna be golden"). A vehicle that names
  the hook and the mouth mechanics is the shape that passes G4.
- A delivery miss is rerolled on the delivery axis only, and both takes stay on
  disk: the failed one is the record of what the wording cost.

**Two corrections to the paragraph above, measured later on the same backend:**

- **Stillness vocabulary freezes the mouth.** "stands still", "static", "camera
  completely still", "holds still" suppress the performance itself, so a take can say
  the line in its own audio and keep a nearly shut mouth. Write head and shoulders
  moving with the line and a camera on a slow drift instead.
- **A singing slot binds a clean, face-forward, MOUTH-CLOSED plate.** An open-mouth
  reference tends to freeze half-open. The prompt opens the mouth; the plate should not
  pre-open it. Keep the mouth mechanics lines (jaw drop, teeth, chest) — they help — but
  the plate and the stillness words decide more than the adjectives do.
- Budget **~8 words per 5 s**, and end the line with "after the last word his mouth
  settles closed" or it keeps working after the speech ends. Mechanism and citations:
  `references/h3-dialogue-syntax.md`.

## Firing a volley unattended (when it is more than two takes)

The account runs two H3 jobs at a time and refuses the third with a 429. A volley of
20+ scenes therefore needs a queue, not a loop of independent fires:

- Point the runner at the track it is filling: `MV_PROJECT=<project dir> python fire_queue.py
  <project>/work/jobs.json --gap 45`. Without it the runner writes into the project it was
  first written for, and a second track's takes land in the first track's folder.
- Keep a `jobs.json` (id, prompt, ref URL, duration) and a runner that walks it
  **serially**: try to submit, on a 429 sleep ~45 s and retry the same entry, poll the
  job to done, curl the mp4 into `takes/`, md5 it, and append a per-job entry to a
  `fire_progress.json` **after every take**.
- The progress file is what makes an interrupted run resumable: restart the runner with a
  `--start N` index and it skips what already has a file and a digest. A job that was
  submitted but never downloaded is recoverable by its id, since the mp4 URL is
  `<job-id>.mp4` — check the id in the log before re-firing anything.
- **Never pipe a long-running background fire through `tail`.** The pipe buffers until
  the process exits, so the live job log reads as empty and progress looks stalled while
  twenty takes are landing. Run the runner unpiped and read the workspace progress file
  instead.
- **`403 captcha_failed` is almost always a stale bearer token, not a bot gate.** An expired
  Supabase access token is answered with `403 captcha_failed`, never 401, so a runner that loads
  credentials once at startup works for about an hour and then looks exactly like a blocked
  account. Refresh the token per volley (`lomo_api.creds()` on every call is why it never hits
  this). Second cause: a client that does not send `User-Agent`, `Accept`, `Accept-Language`,
  `Sec-Fetch-*`, `Origin`, `Referer` at all. Header tweaking beyond that set, the UA version
  string, and the TLS stack all made **no** difference when tested one variable at a time — do
  not spend a volley on them. Pace submissions ~40–75 s apart for real back-pressure, do not
  build backoff machinery for this error, and never conclude the account is blocked before the
  token is proven fresh. Submitting from inside the page (`cdp_submit.mjs <body.json>`, a `fetch`
  in the signed-in tab) also works and stays a useful fallback — the fallback, not the fix.
- **A volley runs once; a job list is not idempotent.** Running the same prompts file twice
  with overlapping `--start` — or once without `--limit` and again with it — re-fires every
  slot, and the second download silently overwrites the first mp4 under the same name. Before
  firing, list `takes/` and skip any slot whose take already exists; always pass an explicit
  `--start`/`--limit` pair so a retry cannot re-consume the head of the list. A duplicate
  volley costs real generations and leaves the ledger looking clean, because the ledger row is
  keyed by take name.
- **A single read timeout must never end the queue.** Polling over a home link throws
  `TimeoutError`/`URLError` now and then; a runner that lets it propagate dies mid-volley
  with a traceback and leaves the remaining scenes unfired. Wrap the poll in
  `try/except Exception: sleep; continue` and keep going until the job reports a terminal
  status or the wall-clock budget runs out.
- **Reference uploads are ephemeral; a saved URL is not a reference.** A job submitted
  against a ref URL from a previous session fails with `Failed to download ref image
  <url>` and produces no mp4 at all — the upload host has dropped it. Keep the PNG on disk
  as the source of truth and re-upload before each volley: `POST /api/upload/image`
  (multipart `file@`), then `curl -sI <returned url>` and require `200` before the body is
  built. Refresh the URL per run, never once per project.
- **A diagnostic fire is cancelled and verified, never left running.**When a submit
  failure blocks a whole volley, one real submission may be needed to prove the fix; cancel
  it immediately (`DELETE /api/jobs/{id}`) and confirm `GET` returns `404 Job not found`.
  A DELETE that answers `{}` is not evidence — an empty body often means the route accepted
  it and sometimes means it did nothing.
- **Log what the code did, not what it used to do.** A stale print string ("submitting (via
  page)") sitting next to a call that now goes direct HTTP makes the run's own log contradict
  the report you give from it — and the log is the only evidence either side can check after
  the fact. Derive the label from the branch actually taken, and when log and claim disagree,
  fix the label before quoting the result.

## What the model obeys, and what it ignores (measured)

- **Obeys: lens and camera move.** "85mm, locked tripod, slow push-in from 1.5 m
  to 0.35 m over the shot" came back as a real push-in, full body to face.
- **Ignores: framing adjectives.** "50mm lens, medium close-up" on a singing
  take came back as a full-body wide, twice, across different vehicles. Do not
  spend a reroll re-asking for the same framing words.
- To actually get a close shot, either (a) state it as exclusion — "head and
  chest only, waist out of frame, no legs, no shoes" — or (b) i2v from a still
  already framed the way you want.
- **i2v re-composes.** A take started from an exact mouth-open frame came back
  with the face re-staged: same identity and set, different pose and framing.
  Use i2v for identity and world continuity, never as a frame lock.
- Take economics at 20–30 queued: ~4–6 minutes pending per clip, 480p, 124
  frames. Budget a volley as an hour, not a minute.

## Planning consequences (this backend, this tier)

- **5s is the free slot unit.** A 10s slot becomes two 5s takes chained
  (last-frame → first-frame), or a 5s take plus montage/kinetic coverage.
  H3's end-frame support is the sanctioned way to land a planned pose.
  A "5s" request returns **5.28 s / 124 frames at 24 fps** — always probe the
  take and trim to the slot; never assume the requested length came back.
- 480p drops mean upscale-or-refuse: a 480p take does not enter a 1280x720
  master without a disclosed scale pass; prefer queueing when the depth is low,
  or plan the slot as LTX 2.5 at 720p.
- Queue latency is the real cost: 15–26 deep means minutes per take, and a
  6-video volley is a long operation. State the manifest, fire, then poll —
  never fire blind twice.
- QC is unchanged (G1–G7). G4 performance-window sampling at 2s/5s is now
  compressed: a 5s take gives roughly 1.0s / 2.5s / 4.0s samples.
