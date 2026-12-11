# Brioi — Seedance Real Face Blocked

Source: Brioi. URL: https://brioi.com/en/articles/seedance-real-face/

## WHAT THIS IS

This vendor guide explains why Seedance 2.0 and 2.5 reject direct uploads containing real faces, and the routes Brioi says are available for authorized material [PUBLISHED — Brioi]. It draws on ByteDance Seed, BytePlus ModelArk, CapCut, ComfyUI, and Brioi docs checked in November 2026 [PUBLISHED — Brioi]. There is no setting that turns the face check off: a real face must move from “blocked” to “authorized” through verification or prior likeness authorization [PUBLISHED — Brioi].

## THE USEFUL CONTENT

### Why uploads fail and what to use instead

Seedance 2.0 and 2.5 do not accept directly uploaded references containing real human faces [PUBLISHED — Brioi, citing BytePlus ModelArk]. The BytePlus image error is `InputImageSensitiveContentDetected.PrivacyInformation`, with a video equivalent; Brioi says the rule also applies in Dreamina, CapCut, and ComfyUI’s Seedance nodes [PUBLISHED — Brioi].

- **Your own face:** complete self-verification where offered [PUBLISHED — Brioi].
- **Another person’s face:** get written authorization first, then use the BytePlus real-human asset library or ComfyUI’s Real Human workflow, where the person completes a liveness check [PUBLISHED — Brioi].
- **Through Brioi:** provide likeness authorization; Brioi says real-person footage is activated through sales [PUBLISHED — Brioi].
- **No specific identity needed:** use a virtual or AI-generated character, but test it first because a photorealistic generated face can still be flagged [PUBLISHED — Brioi].

### BytePlus real-human asset workflow

Brioi summarizes the BytePlus process as follows [PUBLISHED — Brioi, citing BytePlus ModelArk]:

1. The asset user creates an asset group and invitation QR code in ModelArk: My assets → Real-human → Add real-human assets → Create an asset group. The account needs real-human or enterprise authentication, and the user sets the authorization period.
2. The authorized person scans the code, signs in, confirms the person and use, agrees to the facial-information rules, completes verification, and uploads their own image, video, or audio.
3. The asset user accepts the asset and acknowledges the risk notice. Once active, it is referenced as `asset://<asset_id>`.

One asset group covers one actor, though it can hold different looks for that actor [PUBLISHED — Brioi]. Uploads are checked for face consistency; side profiles and multi-person clips often fail [PUBLISHED — Brioi]. BytePlus recommends a portrait, front-facing full-body image and a front-facing close-up with a neutral expression, face filling about two-thirds of the frame [PUBLISHED — Brioi]. Limits: images under 30 MB and 300–6000 px per side; video 2–30 seconds, up to 200 MB, 24–60 FPS; audio 2–30 seconds, up to 15 MB [PUBLISHED — Brioi].

BytePlus “trusted model outputs” can be reused as references if they are original, unedited outputs from the same account, created within the previous 30 days by Seedance 2.5, the Seedance 2.0 series, or Seedream 5.0 text-to-image [PUBLISHED — Brioi]. This is the clearest route for continuing a generated character.

### Authorization checklist

An authorization should identify the person and company; state likeness, voice, and name separately; describe the AI-video use, project, episode count, platforms, and advertising; give dates and post-term status; name territories, platforms, contractors, and API providers; list prohibited uses; and state payment plus withdrawal consequences [PUBLISHED — Brioi]. Keep the authorization, ID copy, original footage, and project list together [PUBLISHED — Brioi].

### Shooting and editing around weak points

Brioi repeats ByteDance Seed’s claim that Seedance 2.0 handles subtle micro-expressions, while noting weaker multi-subject consistency and occasional audio distortion [PUBLISHED — Brioi]. Its advice: keep emotional close-ups to one person facing camera; split dialogue into single-person shots; keep close-ups around 4–6 seconds; render key emotional shots at 1080p and others at 720p [PUBLISHED — Brioi]. For a hybrid series, film key performances and generate establishing shots/effects, matching color and aspect ratio [PUBLISHED — Brioi]. Anime or 3D character sheets usually avoid the real-face rule; photorealistic styles need a test batch [PUBLISHED — Brioi].

## WHAT IT MEANS FOR MAKING

- **Cast before you generate.** Authorization and verification are pre-production work, not a post-failure fix [INFERRED].
- **Design references for the checker.** Front-facing, single-person, neutral material is more likely to pass than profiles or group clips [INFERRED].
- **Write dialogue as singles when the face matters.** Generate or film each side separately and let editing create the conversation [INFERRED].
- **Keep emotional shots short.** A 4–6 second close-up limits the cost of a failed expression [INFERRED].
- **Use generated characters when identity is not the point.** A virtual lead avoids the real-person path, but still needs a test because a realistic generated face can be flagged [INFERRED].
- **Keep a rights file with the project.** Be able to find the authorization, source footage, and every use [INFERRED].

## FLAGS

- Brioi sells API access and sales-activated real-person footage. Its prices, availability, and activation process are vendor claims [PUBLISHED — Brioi], not verified here.
- The article is not legal advice and says so [PUBLISHED — Brioi]. Likeness, voice, disclosure, privacy, and performer-replica rules vary by place and contract.
- Rules are time-sensitive; Brioi’s sources were checked in November 2026 and it warns readers to check official pages [PUBLISHED — Brioi].
- The article gives no controlled test of success rates, activation time, or micro-expression quality [PUBLISHED — Brioi, by absence].
- “Authorized” does not mean unrestricted: content safety still applies, and AI labeling duties remain when publishing [PUBLISHED — Brioi].
