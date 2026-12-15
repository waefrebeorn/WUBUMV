# Holding one face across a whole MV (H3, researched 2026-12-04)

## What the model actually offers

MiniMax H3's platform has a **Reference-to-Video** mode: 1–5 reference images, 4–15 s,
2K, identity pinned by the images while the prompt drives only action/camera/light.
Community consensus on the workflow ("master character method"):

- 2–3 identity refs minimum: front portrait, three-quarter, profile, plus one full body
  for build and wardrobe. One photo forces the model to invent every unseen angle, and
  that invention is where the face drifts.
- **Never describe appearance in the prompt.** The references pin identity; repeating
  "curly crop, mustache" invites the model to re-render it and drift.
- Plain background, even light, sharpest image first, no text in refs.
- Subject-reference strength ~0.65–0.75; raise it when the face drifts, lower it when
  motion stiffens.
- Shots that turn the head or show the back need a profile/back reference; without it
  the model invents one.
- Judge identity across the whole clip, not the first frame.

## What LoreMotion exposes (probed, not assumed)

- Job schema modes: **t2v / i2v / t2i / i2i only** — there is no reference-to-video mode.
- `ref_image_urls` is a recognised field but rejected: *"This model does not support
  multiple reference images."*
- So on this host H3 is **first-frame conditioning**: the ref is frame 1, and every
  later frame is free to drift. That is the mechanism behind "wrong face" — not a
  prompting failure.

## Consequences for our pipeline

1. Keep singing clips short and the line inside them short; drift grows with length.
2. Fire every shot from a plate cut out of an approved take — a plate is a frame the
   model already produced correctly, so frame 1 is right.
3. Prefer shots that do not turn the head. When a shot must turn, spend a take to
   create the profile, then bind that profile plate for later shots — build the
   missing angle instead of asking the prompt for it.
4. Reject on site: sample 3 frames, ask "same man?", reroll. A numeric gate was tried
   and does not separate good from bad takes on cel art (see qc.md).
5. **The plate usually carries the location, and the prompt sometimes overrides it — assume
   neither.** Measured both ways on the same host, same plate: a street plate with the text
   asking for a cracked wall came back on the street, while the same plate with the text
   asking for "a hallway of closed doors close behind him" came back in a hallway with the
   face intact. So the plate reliably pins the FACE and only usually pins the PLACE: read the
   background on every take, and when a room must be guaranteed, build a plate in it — fire a
   short text-only take with the setting written as a backdrop close behind him, pass it on
   identity and mouth, cut frame 1, and bind that plate for every shot in that location. Keep
   one plate per location and name the file for the location.
6. Choose the plate's frame deliberately — cut it at a moment when the **mouth is already
   closed** and the face is large. A mouth-closed plate gives the vehicle room to open the
   mouth; an open-mouth plate freezes the mouth half-open, and the take reads as mumbling no
   matter how good the prompt is. (This replaces the earlier "mouth open" advice, which was
   backwards.)
7. A single location plate is not a pack. Since the reference pins both face and place,
   a production with one plate can only ever shoot one room; plan the plate list against
   the scene list before the first volley.
8. **For singing takes, use ONE hero plate for the whole production — do not rotate the
   location plates between vocal shots.** Rotating approved plates is the largest single
   cause of identity drift: a changed room reads as a changed person, so the same actor
   gains a hairline on the kitchen plate and loses it on the wall plate. Pick the plate with
   the plainest background, verify it, and fire every singing take from it; the other
   location plates serve non-singing cutaways, where a drifting background costs nothing.
   Measured on one production: bare wall 3/3 takes held identity, cluttered kitchen 1/4.
