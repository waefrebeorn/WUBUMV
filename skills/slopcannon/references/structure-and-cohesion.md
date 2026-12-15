# Structure first: a music video is one action, not a cut list

Learned the hard way on MV-22 "Golden": a 45 s cut with 22 slots, five takes recycled
across a street, was rejected outright — "three segments jumbled with random montage
moments... this is not a music video". The takes were fine. The plan was wrong.

## Rules

- **Decide the action before the shots.** One line: who, where, doing what, and what
  changes by the end. For Golden: Cleveland walks down Spooner Street while the street
  turns to gold behind him, and he ends up singing into the lens.
- **One location, one direction of travel.** Every shot continues the same action in the
  same geography. If a shot needs a new place or a new time of day, it is a different
  video.
- **Cuts happen because the camera changes, never to decorate a bar.** No beat-matching
  montage. 9 shots for 45 s is a music video; 22 is a slideshow with better lighting.
- **Give every shot a different job in the same action:** wide/behind, tracking waist-up,
  low on the ground, passing the lens, the turn, the face, the aftermath, empty street.
- **Escalation is the through-line.** One element must progress across the cut — here the
  gold goes from veins to pools to a flooded street to an empty gold street.
- **Two choruses must not be the same picture.** If hook 1 is an MCU, shoot hook 2 from a
  three-quarter side or from behind; identical framing reads as a stutter.

## Why the shot list and the reference fight each other

The reference image binds the framing, so "wide" or "profile" in prose does nothing if
an MCU frame is bound. Cut a reference frame *of the shot size and angle you want* out of
an approved take, upload it, bind that. Anything in the reference (a shoulder, a rail)
repeats in every frame — crop refs clean first.

## Delivery is part of the job

A 47 MB master sent in chat arrived as nothing at all. Always encode a delivery copy
(CRF 25-28, ~8-12 MB for 45 s), check the size, and send that file; keep the master for
the archive. Never announce a video that was not actually attached.

## Use the repo's tools

Before writing any helper, look in `tools/`: `visual-forms/kinetic_ass.py` for type,
`tempo-energy` for BPM, `lyrics` for word grids, `MV-*/work/assembly_build.py` for PCHIP
assembly. A hand-rolled ASS or montage script is a worse copy of something that already
ships with the repo.
