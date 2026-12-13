# Distill — Rangy: "Image to Video AI Workflow (2026 Guide)"

Source: https://rangy.ai/blog/image-to-video-ai-workflow/ — published 2026-05-15, "updated for May 2026" [PUBLISHED]. Fetched in full on the plain route, 2026-12-05.

## WHAT THIS IS

A vendor blog guide (Rangy sells an image/video app) walking through the image-to-video workflow across five 2026 models: Luma Ray 3, Runway Gen-4.5, Veo 3.1, Kling 3.0, Pika 2.5. The spine is a 5-step method: pick a model, anchor the first frame, optionally lock the last frame, describe motion in plain specific verbs, generate at 5–10 seconds and stitch anything longer [PUBLISHED].

## THE USEFUL CONTENT

**The first frame is literal frame 0.** The model does not treat the uploaded photo as inspiration or reference — "it uses the exact pixels as the starting state of the video and generates motion outward from there" [PUBLISHED]. Three consequences the guide draws out:

- Source resolution: "A 1080px or 1024px source image is the floor. Below that, the model upscales internally before generating motion, which introduces blur and identity drift in the first 12 frames." Sweet spot "1536-2048px on the longest edge"; upscale the source first (Crystal, Magnific, Photoshop Preserve Details 2.0) rather than letting the model do it [PUBLISHED].
- Flaws bake in: "it is far easier to spot-heal a still than to ask the model to fix a recurring artifact across 120 frames" — clean the still before generating [PUBLISHED].

**Last-frame anchoring = predictable endings.** Only Luma Ray 3 and Kling 3.0 expose it [PUBLISHED]. Upload first frame + last frame; the model interpolates between them. Worked uses: product closed → product open; retouched portrait → final composite; subject looking left → looking right. For longer work: "Use the last frame of clip A as the first frame of clip B" — chain three or four 5-second clips into 15–20 seconds; stitching stays practical "up to roughly 60 seconds… before identity drift compounds" [PUBLISHED].

**Motion prompting — three rules, quoted:**

1. Specific verbs, not vague ones. Reliable verb list: "zoom in/out, pan left/right, tilt up/down, push in, pull back, dolly forward, dolly back, orbit, tracking shot, rack focus, hair blows in wind, fabric flutters, head turns, eyes blink, smoke rises, water flows." "Move" means nothing to the model [PUBLISHED].
2. One or two motions max. The guide's failing example: "the woman turns her head, the wind picks up, the leaves fall, the camera zooms in, the lighting shifts to sunset" — five motion vectors in five seconds, "the model will compromise on all of them." Pick one primary motion plus at most one secondary (e.g. subtle hair movement) — "That is the entire prompt budget" [PUBLISHED].
3. No physics violations: motion must obey conservation laws and fit one continuous take. Reversals ("drives away then comes back") and full exits ("runs across the frame and disappears") fight the model, which wants to preserve subject identity [PUBLISHED].

**Drift is a per-frame conditioning problem.** "Each frame is generated conditioned on the previous frame, not the source image — error accumulates." Fixes: cap clips at 5–6 seconds (identity "will drift by 6-7 seconds even with anchoring"), anchor both ends where supported, and shrink the verbs — instead of "character turns around", describe "character looks over their shoulder" [PUBLISHED].

**Model routing by job** [PUBLISHED]:

- Portraits / identity-critical: Luma Ray 3 (strongest first-frame preservation). Region-specific motion (eyes move, face still): Runway Gen-4.5 motion brush. Avoid Pika for portraits — effects warping distorts faces.
- Landscapes: Veo 3.1 when audio matters; Luma for pure visual fidelity; Kling as the cheap third.
- Products: Luma + last-frame anchoring (closed → open). Products with text/labels that must stay legible: Runway Gen-4.5 "holds typography slightly better than Luma during motion."
- Audio baked in: Veo 3.1 is "the only tool in the category that does it natively in 2026" (Pro tier).
- Effects clips (squish, melt, inflate, explode presets): Pika 2.5 "Pikaffects."

The guide's worked default (5-second portrait clip): source ≥1536px on the longest edge → Luma Ray 3 → first frame set → one specific motion verb, e.g. "subtle wind moves the hair, eyes blink once" → generate at 5 seconds [PUBLISHED].

## WHAT IT MEANS FOR MAKING

This is the stills-first method stated as a complete pipeline, and it matches what the corpus keeps arriving at from other directions: settle the frame as a still, then buy only motion. The two transferable disciplines are (1) the prompt budget — one primary motion, one secondary, nothing else — which is the same one-action-per-shot rule the Runway guides state for their own models, here with the failure mechanism named (the model compromises across all requested vectors); and (2) chaining by last-frame-to-first-frame, which turns the 5–6 second drift ceiling from a limit into an editing unit. The drift explanation (frames conditioned on frames, not on the source) is the reason first/last-frame chaining works at all: each new clip restarts conditioning from a known still. The resolution floor is also a production rule, not a nicety: generating from a sub-1024px still spends the first 12 frames on the model's own upscale.

## FLAGS

- Vendor page: Rangy sells access to Luma Ray 3 through its own app ("using your own Replicate API key"), so the Luma-first ranking is partly a sales position [INFERRED]. No test method, sample counts, or failure rates are given anywhere — every quality claim is assertion [PUBLISHED, as absence].
- Prices are the guide's May 2026 figures and conflict inside the page itself: the table lists Runway Gen-4.5 at $0.25–$0.50 per 5-second clip while the FAQ lists "$0.05-$0.10 per second" (= $0.25–$0.50 per 5s, consistent), but Veo appears as $2.00–$3.20 per 5s in the table and "about $0.40 per second" for "Veo 3.1 Standard" in the FAQ — Pro vs Standard tiers are mixed without warning. Treat all figures as dated vendor claims [PUBLISHED].
- "Only two models support last-frame anchoring" is a May 2026 snapshot of a fast-moving feature set; the guide itself says to verify on provider pages [PUBLISHED].
- The workflow assumes paid tiers — the guide states free tiers add watermarks and are not usable for client work [PUBLISHED].
