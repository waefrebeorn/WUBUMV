# Item 80 — Runware Docs: "Generating video from text and images" (Luma Ray 3.2)

URL: https://runware.ai/docs/models/luma-ray3-2/guides/generating-video
Published 2026-06-09, updated 2026-11-04 [PUBLISHED]. Retrieved in full on the plain-fetch route, 2026-12-05.

## WHAT THIS IS

Runware's official API guide for Luma Ray 3.2 (model ID `luma:ray@3.2`): text-to-video and image-to-video generation, frame-level keyframes, and the resolution / duration / HDR / loop controls. Ray 3.2 is silent — "Ray 3.2 generates no audio. The output is a silent MP4, so plan to add sound in post or with a separate audio model" [PUBLISHED]. Output runs up to 1080p.

## THE USEFUL CONTENT

**Prompt like a camera brief.** "Ray reads cinematic language well, so describe the shot the way you'd brief a camera operator: subject, motion, camera move, and light." The guide's opening example, verbatim:

> "A lone astronaut in a weathered white suit walks slowly across a windswept red Martian dune at dawn, long blue shadow stretching behind, fine dust streaming off the crest in the wind, the small bright sun low on the horizon. Slow cinematic tracking shot from the side, epic scale, photoreal, warm-to-cool color grade."

And its first summary rule: "Describe the camera, not just the subject. Ray responds to shot language like 'slow tracking shot' or 'macro push-in'. Naming the move gives you a cinematic result instead of a static one." [PUBLISHED]

**Hard limits of the controls.** `resolution` accepts `360p`, `540p`, `720p`, or `1080p`; `duration` is either `5` or `10` seconds — no other lengths. Set aspect ratio either through `resolution` or through an explicit `width`/`height` pair, "but not both in the same request" [PUBLISHED].

**Image-to-video: the still is frame 0.** Pass the image as the first frame through `inputs.frameImages`; "Ray treats it as the opening of the clip and generates motion forward from there, holding the subject and composition you gave it." The guide's framing of why: "Starting from a still anchors the subject and composition, so the motion is the only variable the model decides." Match the input image's aspect to the output's, or the frame gets cropped or letterboxed [PUBLISHED].

**Keyframes: pin any frame, not just the ends.** Each `frameImages` entry takes an `image` and a `frame` position — a name (`first` / `last`) or a zero-based index, with `-1` as the last frame. First + last pinning makes the model generate the motion that connects two directed endpoints (the guide's example: a wizard with an unlit staff as first frame, the same wizard with the crystal blazing as last frame, producing "a directed reveal"). Intermediate keyframes "choreograph beats across a single clip, not just its ends": a 10-second clip at 24fps runs 240 frames, so an image can be pinned at any frame from `0` to `240`; the guide's example carries a single oak tree through four seasons in one continuous shot on four keyframes [PUBLISHED].

**HDR + EXR for grading pipelines.** By default Ray writes a standard-range MP4. `hdr` renders high dynamic range; `exrExport` adds an OpenEXR frame sequence alongside the MP4 (returned in `outputs.files`, tagged `type: "exr"`). Constraints: HDR needs `720p` or `1080p` and runs at the 5-second duration only; `exrExport` requires `hdr`. Settings shape: `"settings": { "hdr": true, "exrExport": true }` [PUBLISHED].

**Loop for backgrounds.** `loop` "makes the clip return to its first frame with no visible cut, which suits backgrounds and ambient textures". It runs at the 5-second duration and applies to generated clips, not to an input video. Looping and HDR are mutually exclusive, and neither runs at the 10-second duration — "Use one or the other on a 5-second clip." [PUBLISHED]

The guide's own five-point summary: (1) Describe the camera, not just the subject. (2) Use image-to-video when you have a look locked. (3) Reach for keyframes to control timing — pin first/last frames rather than describing the change in words. (4) Match the input image to your output aspect. (5) Turn on HDR and EXR for grading pipelines [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- The keyframe system is the transferable idea, whatever the host: directing a shot by pinning its start and end frames (and beats in between) replaces describing a transformation in words. First/last-frame chaining is already the corpus's frame-cohesion method; Ray 3.2 exposes it as numbered frames, so a multi-beat change (the four-seasons tree) can be planned as a stills problem first — make the keyframe stills, then let the model connect them.
- Duration is a hard either/or (5s or 10s) and the premium features (HDR, loop) only exist at 5s. Shot planning has to be done in 5-second units if those features matter — a real constraint on how a sequence is broken up.
- Silent output means Ray slots into a pipeline as picture only: sound design, dialogue and music are separate steps by design, not an afterthought.
- The camera-brief prompt shape (subject, motion, camera move, light — in that order) matches the prompt grammars elsewhere in the corpus; the guide adds nothing about characters, dialogue or consistency beyond the frame-0 anchor.

## FLAGS

- Vendor documentation for Runware's hosting of the model [PUBLISHED]; capability claims are the vendor's, with one example clip per feature and no failure rates, consistency tests, or comparisons. Nothing here is measured.
- The guide is about the Runware API surface (`inputs.frameImages`, `settings.hdr`); parameter names and the exact keyframe indexing are this host's interface and may differ on Luma's own platform [INFERRED].
- HDR/EXR and loop constraints (5s only, mutually exclusive) are stated as of the page's 2026-11-04 update; model tiers change often, so re-check before relying on them.
- No audio, no dialogue, no character-consistency tooling is covered — the page does not claim any, so none should be assumed.
