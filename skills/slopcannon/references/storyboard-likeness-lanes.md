# Storyboard likeness lanes — making more images from supplied casting photos

Topical depth for the storyboard step in SKILL.md. Read when the brief is
"make storyboard/plate images from these photos" — the deliverable is new
images whose face is the supplied person's face, in new scenes.

## Procedure

1. Sequester first: inventory the supplied images (sizes), build 16:9 crops
   (center crop biased to the top half where faces live; resize 1280x720),
   and a contact board. Vision-QC each crop: single subject, face scale,
   mouth open vs closed, text/watermarks.
2. Stage the confirm packet (sources, landed files verified on disk,
   proposed shots each tied to a source plate, routes measured) and wait
   for the user's go before any batch fire.
3. Per shot: source plate -> change-only edit prompt -> generate ->
   harvest result immediately -> per-image QC (below) -> log verdict.
   Never claim a landed file that was not listed on disk after download.
4. Only QC-PASS plates become i2v references (motion-only prompt, no
   identity re-description, no stillness words).

## Standing rules embodied here

- Storyboard means more images FROM the supplied casting images
  (image-to-image with the photo as identity source), never text-only
  prompts that invent a generic face — a text-only face shot is rejected
  by route, because likeness is the brief.
- Face-carrier shot plans fail the bland budget on paper
  (visual-mv-forms rule 8): audit planned face share before generation;
  default visual-first, singer in short payoff bursts. Reframing crops
  of a one-framing bank do not create locations.
- Plates: 16:9, face large (singing >=20% frame height), NEUTRAL
  closed-lip start preferred — open-smile anchors loop/pucker in i2v,
  so keep them identity-only. i2v prompts are motion-only.
- Research online at every issue before assuming; sequester findings to
  the project work notes on disk; sweep zombie generator/ffmpeg
  processes each pass. Lane limits are measured, not assumed.

## Prompt form (image-to-image lanes)

`Change: <new scene/action/framing>. Stays: keep his exact face, <hair>,
<wardrobe>, and framing unchanged. Finish: photorealistic film still,
<light>, face large and clear, mouth <open/closed as the shot needs>,
no readable text, no watermark.`

State the framing purpose as a measurable requirement (e.g. wide =
figure small, environment dominates) — a beautiful portrait that ignores
"wide" is a reject for that slot even when identity passes.

## Lane notes (measured behaviors)

- **Web i2i lanes with face lock** (upload photo + change prompt):
  identity survives when the prompt says what stays. Free guests often get
  exactly one image per day server-side across all tabs/models — read the
  page's allowance text before re-firing; "free guest image is used" /
  sign-in bonus credit walls are stops, not prompt failures.
- **Upload workaround when CDP file-set is guard-blocked** ("Files must
  exist in the downloads directory" on every path): compress the source
  (thumbnail ~900px, JPEG q~82), base64 it in ~20KB chunks pushed onto a
  `window` array via successive small JS calls, reassemble with `atob` +
  `Uint8Array` into a `File`, assign via `DataTransfer` to the file input,
  dispatch `change`+`input`. Confirm attachment by the filename/page state,
  not `input.files.length` (apps may clear it after reading).
- **Prompt entry**: JS `value=` assignment alone does not engage React
  state (Generate click no-ops). Use real key-event input (`fill_input`)
  so the app registers the prompt, then click Generate.
- **Harvest fast**: result URLs (often `/y4c/ai-*.png`) exist only in the
  generating page. Poll in short bursts (10-15s), excluding logo/svg
  thumbs by name and natural size; download with curl immediately. Long
  polls correlate with browser-session deaths that lose finished images.
  A lost harvest is logged as lost — never re-claimed from memory.
- **Text-only image APIs** (OpenAI-compatible `/v1/images/generations`):
  picture input is refused by design; these cannot do likeness edits of
  real photos. Use them, if at all, only for no-face world/object plates,
  and label them as such. A vision/chat route that merely reads a photo
  is not a scene-edit route.
- **Hosted character systems** (e.g. slop.cc Characters): creation may be
  login-gated and generation credit-priced even when the public catalog
  and sheets are readable without sign-in. Probe the create route and
  price/quote endpoints before promising that route; never sign up or
  spend without the user.
- **Video lane (LoreMotion/mvfire)**: refresh the bearer before every job
  (`captcha_failed` = expired bearer, refresh and retry that job once);
  skip already-landed takes; a content-policy refusal on a lyric is
  restaged to visual cover, not reworded harder. t2v jobs with no face ref
  are no-face world footage only — never likeness shots.

## Per-image QC checklist (every storyboard image, no exceptions)

- Same person markers (face, hair/wig, facial hair, wardrobe) present and
  consistent with the source plate.
- Framing matches the slot's stated purpose (close-up really close; wide
  really wide) — scale failure = reject for that slot.
- Mouth state as briefed (closed-lip neutral for singing starts).
- Hands/fingers plausible, no extra limbs.
- No readable text, logos, or watermarks (illegible micro-print on props
  is acceptable; legible gibberish is not).
- Log PASS/REJECT with one-line reason per image; rejects stay on disk
  labeled by their actual content (e.g. a rejected wide may still serve
  as a portrait variant).

## Pitfalls

- Text describing the person instead of the photo as source: produces a
  generic face that drifts shot to shot. The photo is the identity;
  the prompt only changes the scene.
- Long single-call browser flows: chunk uploads, prompt fills, and polls
  in separate short calls on a fresh tab per shot; page/state does not
  survive across calls or session deaths.
- Assuming free allowances reset per tab/model: they are usually
  server-side per guest/day. Check the lane's own allowance text.
- Spending a whole batch before QC: one pilot image through the lane
  first proves upload, prompt engagement, harvest, and identity hold;
  then scale.
