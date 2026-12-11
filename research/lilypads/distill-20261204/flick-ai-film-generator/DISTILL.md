# Flick — AI Movie and Film Generator (tool page)

Source: https://flick.art/tools/ai-film-generator
Fetched: 2026-12-05, first route (live page). Full text, including all quoted prompts, in `page.txt` in this folder.

## WHAT THIS IS

A vendor tool page for Flick, but its substance is a prompt-level teardown of two real shorts from Flick's Summer 2026 Filmmaker Residency: *Tusk Hunters* (Alan Xiao, 10:44, 161 generated clips) and *Lifeguard* (Owen Doerr, 4:35, 69 generated clips), with supporting material from Jaime Yao's *A Proper Introduction* (5:45) and an unnamed sandstorm film (the Benji/Joe clips). Flick says it read every prompt on both films' canvases and prints several full prompts verbatim — *Tusk Hunters*' in the original Chinese with Russian dialogue, each with a one-line English gloss. [PUBLISHED]

## THE USEFUL CONTENT

**The workflow is three steps** [PUBLISHED]: (1) describe each shot — what moves and where the camera stays; chat can break a concept into a shot-by-shot storyboard first; (2) pick one look for the whole film so every scene shares light, grain and colour; (3) lock the lead with a reference sheet, generate scene by scene, trim the best takes on one timeline.

**The measured habits across the two films** (Flick's counts from the canvases) [PUBLISHED]:

- 130 of *Tusk Hunters*' 161 shot prompts cite a reference image by name.
- 96 of its 161 prompts give shot size (景别) and camera move (镜头运动) their own heading.
- All 69 of *Lifeguard*'s prompts open with the duration and rule out background music; 68 of 69 fix the colour grade with hex codes; 62 of 69 lock the camera.
- 173 of *A Proper Introduction*'s 217 prompts include `No background music`; 253 of its 897 images use a sketch of the shot as the composition reference.

**What a full shot prompt actually looks like.** The *Tusk Hunters* prompts are written like shot-list pages: scene heading, shot size, lens, camera move, then the action timed in beats (0–4s: silent stare; 5–10s: one action, one look), then a layered sound design (bottom layer engine hum, middle layer waves, top layer wind; "no score, no dialogue"). One prompt covers four shots in sequence, each with its own focal length, lighting source, performance and sound, ending in a cave-in. Reference material is cited inline by canvas name — character sheets, a prop sheet for the flare gun (`SPSh-44 信号枪 参考表`), even a voice reference per speaker ("Ivan Reference 2", "Dalan Reference 2") so two men can exchange Russian lines in one generation.

**The *Lifeguard* prompt shape** is a fixed template [PUBLISHED]:

- Header: `Duration: 6s. Aspect ratio: 16:9. No background music, no score. Ambient sound effects only —` followed by the named sounds for that shot.
- Start frame: `@image1 is the start frame — … Preserve it exactly.` A second reference can pin a later pose (`@image2 sets his hand's position gripping the red bar`).
- Camera line, usually `locked-off and completely static — no drift, no pan, no tilt, no push.`
- Colour grade as a **strict hex palette with named roles** — e.g. sea `#5FC6C2`, highlights `#E8A87C`, whites `#F0E6C8` — plus "No colors outside this palette."
- `MOTION (0–6s):` a paragraph of second-by-second action, ending by restating that the camera never moves.

**Character consistency method** [PUBLISHED]: one reference sheet per character — front, both profiles, back, close headshot, plain white background, even flat light — cited by name in every prompt that shows them (15 of *Lifeguard*'s 69; *Tusk Hunters* cites its sheet by its Chinese canvas name). Sheets are edited by regeneration prompts that say what stays identical and name the only changes ("TWO changes only: 1) Remove ALL text… 2) Have her HOLD…"), including variant sheets (the hunter's sheet regenerated with the machete removed, so an unarmed version exists to cite).

**Dialogue handling:** one *Lifeguard* prompt feeds a pre-recorded combined audio line with a built-in one-second gap of silence between the two lines and instructs "sync mouth to it precisely" — the pause is in the audio, and the prompt scripts the actor's stillness during it.

**Model mixing** [PUBLISHED]: shots of one film come from different models on the same canvas — *Tusk Hunters*: 110 Seedance 2.0, 19 Seedance 2.5, 18 Kling 3.0 4K; *A Proper Introduction*: 156 of 217 clips on Kling O3 Pro. Longest clips per the page's table: Seedance 2.5 30s, Kling O3 Pro / Seedance 2.0 / MiniMax H3 Max 15s, Veo 3.1 8s.

## WHAT IT MEANS FOR MAKING

- **Fixed prompt furniture works**: duration first, no-music rule, named ambient sounds, camera line, hex palette, timed motion. Both films independently converged on nearly the same template — that is the strongest signal on the page.
- **Hex codes are a colour-grade lock**, not decoration: naming each colour's job ("for the sea") and forbidding colours outside the palette is how a grade survives dozens of separate generations.
- **"No background music" is a deliberate, near-universal habit** (69/69 and 173/217 prompts) — keep the score out of generation so it can be added whole in the edit.
- **Locked-off cameras are the default, not the exception** (62/69) — movement is spent only where it means something, and a still frame makes the action carry the shot.
- **References are cited like cast members**: characters, props, locations and even voices each get a named sheet, and the prompt calls them by name. Variant sheets (armed/unarmed) are made in advance instead of fought over in shot prompts.
- A whole scene can be **blocked in one long prompt with internal shot headings and second-marks**, instead of one generation per line — but the prompt has to carry lens, light, performance and sound for every sub-shot.

## FLAGS

- Vendor page: all counts (161 clips, 130 citations, 68 of 69, etc.) are Flick's own counts of its own users' canvases [PUBLISHED], not independently verified, and the films shown are residency works — a best-case sample, not typical user output. [INFERRED]
- Plan and pricing claims (Standard plan $20/month, free-plan credit amounts, which models sit on which plan) are vendor statements as of the fetch date.
- The *Tusk Hunters* prompts are printed in Chinese; the English "Meaning:" lines are Flick's own one-line glosses and compress a lot — the full prompts in `page.txt` carry far more direction than the glosses suggest.
- The page is a snapshot: it references a "Summer 2026 Filmmaker Residency" and model versions (Kling O3 Pro, Seedance 2.5, GPT Image 2.5) that date it to late 2026.
