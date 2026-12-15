# LoreMotion backend transport (measured, not assumed)

Every endpoint on this backend is fingerprinted. There is no plain HTTP API, and each
failure mode disguises itself as a different problem. Check these in order before
theorising about headers, TLS or user-agent strings.

## Submit a job (POST /api/jobs)

- A bare request with only `Authorization: Bearer <token>` is refused once the session
  cools. The refusal body is `403 {"error":"Captcha verification failed...",
  "code":"captcha_failed"}` — it reads like a bot gate and is not one.
- **The gate wants the browser's cookie jar.** Export cookies over CDP and send them as a
  `Cookie` header on the same request: `201` on the first attempt, same token, same body.
  Export with a small node script that connects to a page target and calls
  `Network.getCookies` for `https://loremotion.com` and the API host; write the joined
  `name=value; ...` string to a file and keep it out of git.
- **Two hosts, two different answers — prefer the Railway origin for submit.** The public
  site edge (`https://loremotion.com/api/jobs`) can answer `503 Service temporarily
  unavailable` while the API origin (`https://loremotion-production.up.railway.app/api/jobs`)
  accepts the byte-identical body and returns `201`. `mvfire` has `API_HOST` compiled to the
  site host, so a wrapper built on it inherits the 503; a plain `urllib` POST to the Railway
  origin needs only `Authorization: Bearer`, `X-Anon-Id`, `Origin`/`Referer: loremotion.com`
  and a browser UA — no cookie jar. `/api/upload/image` answers `200` on both hosts and
  returns `https://videos.loremotion.com/i2v/<stamp>-<id>.<ext>`, so a plate uploaded through
  either host can be submitted to either. Test both hosts with one control job before
  declaring the lane down.
- **An expired bearer token is also reported as `403 captcha_failed`, not 401.** Prove it by
  decoding the JWT payload and comparing `exp` with now before blaming headers; identical
  body + headers + reference with a fresh token returns 201 while the cached one 403s.
- **Refresh with a Supabase `refresh_token` grant — no browser clicking.** The auth token in
  localStorage (`sb-<ref>-auth-token`) is a Supabase session holding `access_token`,
  `refresh_token`, `expires_at`. Take the project origin from the JWT `iss` claim
  (`https://<ref>.supabase.co/auth/v1`), take the `apikey` from the site bundle's embedded
  anon JWT (`role: anon`, same `ref`), then
  `POST https://<ref>.supabase.co/auth/v1/token?grant_type=refresh_token` with
  `{"refresh_token": ...}`, `apikey` and `Authorization: Bearer <anon>`:
  the response carries a new `access_token`. Write it back to localStorage AND to the creds
  file, then prove it with `GET /api/me` (`plan`, `credits_balance`, `email`, `user_id`)
  before firing anything.
- **Refresh per job, not per volley.** Bearer lifetime is short (~1h); a
  volley-level refresh loses every job after the token dies mid-volley.
  Run each job as its own process that refreshes immediately before its
  submit (`refresh -> single-job fire`): a dead bearer then costs one job
  instead of the tail of the batch. A parallel firer that only refreshes
  on 403 spends its retry budget re-presenting the same dead cookie and
  finishes `landed 1/6`; the same jobs in the refresh-per-job shape land
  nearly whole.
  Before any fire, decode the JWT `exp` and compare with now. Verify a
  refresh actually changed the token (exp/length), not just exit 0 — a
  rewritten expired token passes file checks and fails at submit.
  Native Windows python needs `C:/...` args, not MSYS `~/` or `/c/` paths
  — a path existing in bash can be not-found for the exe.
- Submitting from inside the page (CDP `fetch` from the page context) also returns 201 and
  is the documented fallback — but it hangs when the tab is parked on an ad interstitial
  and it can go silent after one submit. Prefer HTTP + cookie jar; use the page path only
  as a fallback.
- Upload references with `POST /api/upload/image` (multipart field `file`), sending
  Bearer + `X-Anon-Id` + browser UA + Origin/Referer, then HEAD the returned URL for 200.
  Hosted references expire; re-upload rather than reusing a stale URL.

## CDP 9222 relaunch (after any full Edge close)

- The poster/creds refresh rides CDP on `127.0.0.1:9222`. Closing Edge
  for a browser refresh kills it, and refresh then fails
  `ECONNREFUSED 127.0.0.1:9222` — a local transport failure, NOT the
  server `Service temporarily unavailable` 503. Diagnose the two
  separately: curl `/json/version` first.
- Relaunch recipe (non-default user-data-dir is mandatory on Edge, or
  the debugging endpoint never opens):
  `msedge.exe --remote-debugging-port=9222 --user-data-dir=C:/Users/<user>/lomo-edge --no-first-run --disable-gpu`
  Verify `GET http://127.0.0.1:9222/json/version` returns a Browser
  string before re-firing any job that needs a token refresh.

## Download the finished clip

- The CDN rejects default library user-agents: `urllib` on
  `https://videos.loremotion.com/videos/<job>.mp4` returns **403**, while `curl` with a
  browser UA on the identical URL returns **200**. Always set a browser UA.
- **Send a `Referer` too, and verify the byte count — not the status code.** A request can
  answer `200` and still stream zero bytes (silent empty file), so a wrapper that checks
  only `r.status` writes a 0-byte take and reports success. Use one download helper that
  sets `User-Agent` plus `Referer: https://loremotion.com/`, reads the body, writes it,
  and returns `len(data)`; treat any size under ~10 KB as a failed take. A finished job's
  `video_url` stays readable from `GET /api/jobs/<id>` indefinitely, so a take whose
  download failed is recovered by re-reading the job id and downloading again — never by
  re-firing the job.

## Free tier

- 480p, 5 s per generation. `GET /api/config` is the live policy feed: `h3_short_only`,
  `h3_free_720p`, `ltx_load_shedding`, `premium_free_users_disabled`, `maintenance_models`.
  Read it before planning a volley instead of inferring capacity from a refusal.
- **Two concurrent H3 jobs is a hard cap, and the refusal is a 429 with the reason in the
  body** (`You already have 2 MiniMax H3 videos generating (limit 2)`). It is not an outage:
  free the slot with `POST /api/jobs/<id>/cancel` (returns `204`) or wait for a finish, then
  resubmit. Design the firer to keep exactly two slots busy (two workers over one job list)
  rather than firing sequentially and wasting half the throughput.
- **The cap tightens to ONE job when the queue is deep**, and the body says so
  (`... (limit 1 while the queue is over 100)`). A two-worker firer then spends its retry budget on
  429s and can outlive its bearer, losing the tail of the batch; parse the limit out of the message
  and run that many workers, or one.
- Queue wait dominates render time at peak: a job can sit `pending` 5-10 min and then render
  in ~20 s. Poll for an hour, not 15 minutes — a waiter that gives up early leaves a finished
  clip stranded on the server. `GET /api/jobs/<id>` keeps `video_url` after completion, so a
  timed-out wrapper recovers by re-reading the job id, not by re-firing.
- A free signed-in account is unlimited on LTX/H3; `credits_balance: 0` is normal and only
  affects premium models. An anonymous session (`user_id: null`) is a different, one-shot
  tier — check `/api/me` before assuming which one you are on.

## Hygiene

- A firer that writes a headers file writes the bearer token to disk. Delete every temp
  artifact (headers, body, response, request dump) at exit, and check the output directory
  for stray `.h.json`/`body.json` files after a run.

## Policy refusal is not a transport failure

- Submit-time content-policy rejection means transport passed (auth,
  cookies, host good; the job reached the policy check). Do not debug
  headers for it. Bisect with a control scene: same plate/block/vehicle
  with the suspect element removed. Control lands + element variants
  refuse => the element is the fault. One named-axis reword maximum,
  then retire the slot to a cutaway/wordless cover; never a third
  attempt into the same wall.
- **`Service temporarily unavailable` on submit is a transient server
  class, not a policy refusal and not a prompt fault.** When every job
  in a volley refuses with that exact error, the backend is briefly
  down/overloaded: no job was created. Do not reword prompts, do not
  debug auth/cookies/headers — wait with backoff (tens of seconds to a
  few minutes), then re-fire **one probe job first**; only re-fire the
  full vehicle file once the probe lands. Verify landed
  mp4s on disk before reporting. A single isolated refusal with a
  different error body is handled by its own class above, not this one.
- A take landing on disk is not a pass: gate it (ASR + mouth sheet) in
  the same pass that reports it, or say plainly it is uninspected.
- **A volley that exits having fired nothing is a silent failure.**
  A wrapper that prints done but wrote no landed files and no ledger
  rows fired zero jobs (wrong interpreter path, bad argument order,
  refused first job with no retries). Before reporting any volley
  result, verify on disk: landed mp4s exist and are non-zero, ledger
  rows were appended, and the log tail names each job's outcome.
  Build the per-project wrapper to print per-job FIRE/FAILED lines
  and continue past a failed job instead of aborting the batch.
- **Refiring after a timeout duplicates work.** A foreground command
  killed at its timeout can leave `mvfire` orphaned and still
  rendering; the landed-file skip-guard cannot see it. Before any
  refire, sweep the process list; if an orphan is rendering the same
  job name, kill the duplicate wrapper, never the orphan mid-render,
  and let the single server job finish.

## Fire-run hygiene

- 5s jobs can take 15-25 min on a slow queue. Foreground timeouts kill
  the wrapper but orphan `mvfire` keeps rendering: run long volleys as
  tracked background processes, and before re-firing check ledger +
  log mtime + process list, or orphan + fresh wrapper duplicates the
  fire. If duplicated, kill the wrapper that would re-fire, never the
  orphan mid-render. Verify a landed mp4 is non-zero with ffprobe
  duration matching the job.
- Sweep `mvfire`/`ffmpeg` zombies at fire start and end; on git-bash
  `taskkill //F` is mangled by MSYS path conversion — invoke it via
  python `subprocess.run(['taskkill','/F','/PID',str(pid)])` (or
  `/IM <exe>` for a full browser close), which passes slashes intact.
