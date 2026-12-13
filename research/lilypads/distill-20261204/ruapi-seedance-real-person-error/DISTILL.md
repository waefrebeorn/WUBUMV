# RuAPI doc: Seedance "input image may contain real person" error

Source: https://docs.ruapi.ai/en/seedance-real-person-error (RuAPI documentation, updated 2026-11-17) [PUBLISHED]

## WHAT THIS IS

A troubleshooting page from RuAPI, a company that resells access to ByteDance's Seedance video models (served through BytePlus ModelArk). It explains one specific rejection: the error `InputImageSensitiveContentDetected.PrivacyInformation`, whose message reads "The request failed because the input image may contain real person." The page states plainly that the rejection comes from the Seedance model itself, not from RuAPI's layer — the model looked at the input image or video, decided it shows a real person's face, and refused the job as a guard against deepfakes [PUBLISHED].

## THE USEFUL CONTENT

**What the error looks like.** In ModelArk the error is an HTTP 400. On RuAPI there are two shapes: if the job is rejected at submission you get a 400 response with the code `input_contains_real_person`; if it is rejected later, during generation, the task ends with status `failed` and one of the official ModelArk codes in the `error` field. Either way, the prepayment is refunded in full [PUBLISHED].

**What triggers it.**

- The input photo or video shows a real person's face. The model cannot know whether that person consented, so it checks strictly [PUBLISHED].
- The check errs on the side of caution — the message says *may* contain. Very realistic AI-generated portraits can be rejected too [PUBLISHED].
- The check looks at the image or video itself, not the text. Rewording the prompt, changing the duration, or resending the same picture changes nothing [PUBLISHED].

**What passes without any fix.** Photos of ordinary people (not celebrities) usually pass as-is on `doubao-seedance-2.0` and `doubao-seedance-2.5` — as a first frame, as reference images, and as first-and-last frames. On `doubao-seedance-2.0-mini` and `-fast`, an ordinary person's photo usually passes only as a first frame through the `/v1/videos` endpoint [PUBLISHED].

**The documented fix for photos: `auto_create_assets`.** Add `"auto_create_assets": true` to the request and the photo goes through a separate one-off review for that one video. With `/v1/videos` the field goes inside `metadata`; with the ModelArk request format it goes at the top level. Conditions [PUBLISHED]:

- Images by public URL only (`http`/`https`) — no base64, no videos.
- The photo must not show a public figure. A celebrity, influencer, or other public figure will not pass even with this flag; that case falls under a different error family (PolicyViolation / SensitiveContentDetected).
- The review itself is free; you pay only for the video. It may add 1–2 minutes of waiting, and the photo may still fail the review — in which case the task ends in error and the prepayment is refunded.

**A real person in a reference video.** Switch the model to `doubao-seedance-2.0` or `doubao-seedance-2.5` — these usually accept it; `-mini` and `-fast` usually do not. `auto_create_assets` works with photos only, not videos. One extra route: if the reference video was itself generated on RuAPI within the last 23 hours, you can reference it by task ID in a new task for the same model — set `reference_video_task_id` (ModelArk format) and also pass the video itself in `content` with `"role": "reference_video"`. The page warns that not every video works this way [PUBLISHED].

**The no-person route.** If the shot does not actually need a real person, replace the photo with an illustration, your own character, an object, or a landscape — or describe the scene in text only [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- When a Seedance job dies with this error, do not burn retries on prompt wording — the prompt is not being read by this check at all. Change the input image, change the model variant, or add the review flag.
- Model choice is part of likeness handling: the full 2.0/2.5 models are the permissive route for ordinary people's photos and for reference videos; the mini/fast variants are stricter and, for most input types, need the extra review step.
- The `auto_create_assets` review is the documented path for using a photo of a real, consenting, non-famous person when the plain request is rejected — but budget the extra 1–2 minutes and the chance it still fails.
- Realistic AI portraits are not a safe workaround: the check fires on how real a face looks, not on whether a real person was photographed [INFERRED from the "may contain" caution note].

## FLAGS

- This is one reseller's documentation for its own API. Every "usually passes / usually accepts" statement is RuAPI's claim about model behaviour [PUBLISHED], not independently measured here.
- `auto_create_assets` is a RuAPI extension field. The page itself says it is not in the official ModelArk docs, so it should not be expected to exist on other Seedance access routes [PUBLISHED].
- The page links to a sibling doc on PolicyViolation and SensitiveContentDetected for the public-figure case; that page was not fetched for this distill, so nothing here describes what that route allows.
