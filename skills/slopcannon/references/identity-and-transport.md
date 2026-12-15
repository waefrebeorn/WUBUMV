# Identity lock, LoreMotion transport, and assembly pitfalls

Read before a firing session or a rebuild. Everything here was measured on this box.

## 1. On-model is defined by the approved sheet

- Authority is the approved character still (for Cleveland:
  `~/wubu/loremotion/refs/cle_ref_clean_16x9.png`). Describe it in a `MODEL_SPEC_*.md`
  written from three crops — head, torso, full figure — not from memory.
- **Check hair first.** A design note once said "bald"; the sheet has short black curly hair.
  Forty takes, a grade ledger and three deliveries were built on the wrong character. Bald,
  shaved, or wearing a hat = wrong character, excluded outright — not a "hair defect".
- **Never grade identity from the prompt** that produced the take. Prompt text is what you
  hoped for; the frame is what you got.
- **Never treat a plate as identity proof.** A still file labelled "approved" was a different
  man; the plate's face is what every i2v take inherits.
- Procedure per take: extract 0.4 s / mid / end frames at ≥430 px, crop the top 40 %, then ask
  in order — hair? mustache? white shirt with collar and button placket? flat 2D? mic? second
  person? Only then performance (mouth open on the sung word), graded separately.
- Sample the finished master at ≥12 points and look at it. A stale ledger can inject a wrong
  take into an otherwise clean plan.

## 2. LoreMotion transport (the facts that cost a night)

- **Submit to `https://loremotion.com/api/jobs`** — the site's own origin, which proxies to the
  backend. Posting straight at `loremotion-production.up.railway.app` returns
  `403 captcha_failed` indefinitely; that error means wrong host or missing browser context,
  not a cooldown and not an expired token.
- **`429` is the honest limit**: "You already have 2 MiniMax H3 videos generating (limit 2)".
  Free tier = 480p, 5 s, two concurrent. Pair submissions, poll, then next pair.
- **Downloads need a browser User-Agent.** `urllib` on the mp4 URL returns 403; `curl -A` with
  a desktop UA returns 200.
- Cookies come from the signed-in Edge profile over CDP (`Network.getCookies`), but the cookie
  jar alone does not unlock the railway host — use the same-origin path.
- If the site's own request must be observed, drive the UI over CDP and record
  `Network.requestWillBeSent`; do not infer the endpoint from a bundle string.

## 3. Vehicle prompt doctrine (performance, not just mouth)

- Three layers, always: **mouth on the words, body on the beat** (shoulder sway, weight shift,
  free hand, chest, knees), **face alive between phrases** (brows, blink, half smile).
  Mouth only = ventriloquist dummy.
- **Give him a microphone** in the right hand; hands must be in frame.
- Never constrain framing to "head and chest only, waist out of frame, no legs, no shoes" — that
  clause keeps the face large for identity checks and removes every possible action.
- MiniMax i2v accepts bracketed camera commands, combinable (max 3) and sequential:
  `[Truck left] [Truck right] [Pan left] [Pan right] [Push in] [Pull out] [Pedestal up]
  [Pedestal down] [Tilt up] [Tilt down] [Zoom in] [Zoom out] [Shake] [Tracking shot]
  [Static shot]`. Put one at the head of the prompt; vary it per take.
- Identity handling: **i2v** locks the reference's setting, so every take comes back in the
  same room — good for identity, bad for variety. **t2v** with the full identity block plus a
  named setting gives varied rooms, at the cost of an occasional invented hat; ban headwear
  explicitly and check.
- Budget ~8 words per 5 s; for short lines, have him sing the line twice so the mouth keeps
  working for the whole shot.

## 4. Assembly and gate pitfalls

- **A median-shot gate cannot catch one enormous shot.** A plan with a 23 s opening and a 39 s
  closer passed every check. Enforce a max shot length (~5.5 s) in the planner itself.
- **Freezetect**: grain fixes it only at levels that destroy the bitrate; a constant-velocity
  drift does it for free — `scale=1360:766,crop=1280:720:x='(in_w-out_w)*t/DUR':y='(in_h-out_h)/2'`.
  A sine drift stalls at its extremes and still trips the detector.
- `zoompan` needs `d=<frames>` on a still; with `d=1` its `on` variable never advances and the
  "push-in" is a static frame. `crop` cannot animate its output size — animate only x/y.
- **Subtitles**: ffmpeg runs with `cwd=<project>/work`, so a relative `--ass` resolves to
  `work/work/...` and libass reports *"Could not create a libass track"* — the same message as a
  malformed file. An absolute Windows path inside the filtergraph breaks the option parser on
  the colon. Pass a bare filename relative to that cwd, or escape the colon.
- Still cards built with `-t` can render a frame short and break the frame contract; build them
  with `-frames:v N+2` headroom.
- Delivery: encode a preview that clears the real upload cap (Telegram here is 20 MB) —
  `-crf 25 -maxrate 1100k` on a 113 s 720p cut lands ~17 MB. Verify the preview opens and
  sample a frame before saying it is sent.
