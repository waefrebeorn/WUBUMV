# Distill — Segmind: The Official Seedance 2.5 Prompt Guide (ByteDance's Six-Part Formula)

Source: https://blog.segmind.com/the-official-seedance-2-5-prompt-guide-bytedances-six-part-formula-explained-with-examples/
Published 2026-08-05, updated 12 August 2026. [PUBLISHED]

## WHAT THIS IS

A syntax reference for ByteDance's Seedance 2.5 video model, published on Segmind's blog (Segmind sells API access to the model). Its claim is that ByteDance published an actual prompt grammar for 2.5 rather than leaving prompting to trial and error: a fixed six-slot prompt order, a numbered tagging system for reference files, four bracket types that route music, sound effects, dialogue, and subtitles, a staged structure for 30-second clips, and a set of parameter locks that change what you are allowed to set depending on the task type. Seedance 2.5's headline numbers per the post: single clips up to 30 seconds, up to 50 reference files per request, 480p or 720p only. [PUBLISHED]

## THE USEFUL CONTENT

**The six-part formula — fixed slot order** [PUBLISHED]:

> Subject + Action or Event + Scene and Environment + Visual Style + Camera Movement or Cut + Audio

Only Subject and Action are required; the other four slots are optional and should be left empty unless you actually want to control them. The author's working rule: "fill the slots you actually care about and leave the rest empty. Two or three sentences is the sweet spot. Clearer beats longer." Overfilling hurts — contradictory instructions in one prompt ("handheld documentary" plus "locked-off symmetrical composition") produce mush.

The worked example, with slots marked [PUBLISHED]:

> "A ceramicist in a linen apron [SUBJECT] lifts a finished bowl from the wheel and turns it slowly in the light [ACTION], in a cluttered studio at golden hour with clay dust in the air [SCENE], warm 35mm film look with soft halation [STYLE], slow push in that settles on her hands [CAMERA], (sparse piano) <wheel slowing, clay scraping> [AUDIO]."

**Reference binding with `@` tags.** [PUBLISHED] Every uploaded file gets a numbered tag used inside the prompt: `@Image 1`, `@Video 1`, `@Audio 1`. You assign each file a job in words instead of hoping the model guesses what the reference is for.

Limits and the range the author says actually stays stable [PUBLISHED]:

| Type | Hard limit | Stable range |
|---|---|---|
| Images | Up to 30, each under 4K | 1–8 distinct subjects |
| Video | Up to 10 clips, 30s combined | 1–5 subjects, 5–10s each |
| Audio | Up to 10 clips, 30s combined | Only what you need |

**Exclusions — the second half of binding.** [PUBLISHED] A reference carries its whole frame: background, lighting, bystanders. State what NOT to take. Verbatim example:

> "@Image 1 defines the cream stone facade, balconies and roofline of the building. Do not use its sky or the parked cars.
>
> @Image 2 defines the courier's face and hair only. Do not use her clothing or the background.
>
> @Video 1 defines the camera rhythm: one slow lateral track, no cuts."

Rule: name every character, product, and prop, and tie each one to exactly one file. If two images could both define "the jacket," the model flips a coin.

**The four brackets — sound and text are routed by bracket type, not described in prose** [PUBLISHED]:

| Bracket | Routes to | Example |
|---|---|---|
| `()` | Music and ambient beds | `(low cello drone)` |
| `< >` | Sound effects | `<door latch, rain on glass>` |
| `{}` | Spoken dialogue | `{We should go.}` |
| `` | On-screen subtitles | `` |

Two rules that matter:
- Declare dialogue language and delivery BEFORE the line, outside the braces: state "Dialogue language: British English, warm and low", then put only the spoken words inside `{}`.
- Dialogue and subtitles are separate channels. A line in `{}` is spoken only; it will not appear as text. Repeat it in `` if you want it heard and seen.
- Keep sound effects short and physical: two or three concrete sounds beat a paragraph of foley.

**Structuring a 30-second clip in stages.** [PUBLISHED] A flat description falls apart at 30 seconds. Use this template verbatim:

> [Generation Goal] Video type and the central event.
> [Stage 1] Initial state, one primary event, end state.
> [Stage 2] Continue from the previous end state, new event, new end state.
> [Stage 3] Closing event and final state.
> [Maintain Consistency] What must not change across stages.

The discipline: **one main change and one clear end state per stage.** Two events in one stage forces the model to choose which one gets the motion, and stage transitions go soft. The `[Maintain Consistency]` block is where you pin character count, clothing, who holds which prop, and spacing — the things that drift over a long generation.

**Parameter locks — what you lose control of, by task** [PUBLISHED]:

| Task | Aspect ratio | Duration |
|---|---|---|
| Video editing | Locked to the input | Locked to input length, ± ~0.3s |
| First frame / first + last frame | Locked to the first image | Free to set |
| Video extension | Locked to the input | Free to set |

Consequences: you cannot reframe 16:9 to 9:16 through an edit pass, and you cannot stretch a clip to a target length with an edit. Generate in the ratio you need, or crop outside the model. Extended clips may come back with audio levels that don't match the source — plan a level pass in the edit.

**Pre-generation checklist** [PUBLISHED]: subject and main action named in plain words; every reference says what to use AND what to leave out; every character/product/prop tied to exactly one file; references introduced scene by scene, not all forced into frame at once; each stage has one main change and one clear end state; character count, clothing, prop ownership, spacing consistent throughout; for edits, the prompt names the master video, the exact scope of the change, and what to keep.

**Access and price, as published** [PUBLISHED]: live on Segmind at `https://api.segmind.com/v1/seedance-2.5`, model ID `seedance-2.5`; duration 4–30s in one-second steps (plus `-1` for video edits); request fields `reference_images`, `reference_videos`, `reference_audios`, `first_frame_url`, `last_frame_url`; `generate_audio` flag switches on native audio at no extra cost. Token pricing: $10.97 per million output tokens (text/image input), $6.56 per million with a reference video, inputs free. Per clip at 720p 16:9: $1.19 for 5s, $2.39 for 10s, $7.17 for 30s; 5s at 480p is $0.53. Seedance 2.0 remains the pick for 1080p/4K (clips capped at 15s, $7.00 per million output tokens) and prompts written in slot order transfer between 2.0 and 2.5 unchanged.

## WHAT IT MEANS FOR MAKING

The portable part is the grammar, not the model. Slot order (subject → action → scene → style → camera → audio), one job per reference, explicit exclusions, and one event per stage are prompt-writing disciplines that make intent readable to any reference-driven video model — and the post itself notes the same prompts run on Seedance 2.0 unchanged.

Concrete uses for a maker:

1. **Character work:** bind a character to exactly one image and write the exclusion line for everything else in that frame. This is the direct fix for the most common reference failure — the model importing a reference's background, outfit, or bystanders along with the face.
2. **Dialogue scenes:** the bracket split means a singing or speaking shot is specified in three separate channels — delivery declared in prose, the exact line in `{}`, the caption in ``. Writing all three stops the usual accident where a line meant to be spoken shows up as burned-in text, or the reverse.
3. **Long clips:** the stage template turns a 30-second generation from one vague paragraph into three chained beats with stated end states, plus an explicit consistency block. That is the same one-beat-per-unit discipline used in short-form work, applied inside a single generation.
4. **Planning around the locks:** aspect ratio is decided by the first frame or the input video, not by a settings field. Pick the frame in the delivery ratio from the start; do not budget an edit pass to fix framing or length, because the model will not let you.

The author's own caution is worth keeping: the 50-file ceiling "reads like an invitation and behaves like a cliff" — treat 8 distinct subjects as the real limit.

## FLAGS

- Segmind sells access to this model; the post is vendor content marketing as well as documentation. Pricing, availability, endpoint details, and the per-clip dollar figures are Segmind's published claims, not independently verified here. [PUBLISHED]
- The post calls the grammar "official" and ByteDance-published, but links no ByteDance source document in the fetched text; the grammar's origin rests on the author's say-so. The author also states his slot-filling rule comes from "testing the same structure on 2.0 for months" — 2.0 experience, applied to 2.5. [PUBLISHED]
- The author's own honest-assessment section undercuts any guarantee: "a formula is not a guarantee. Slot order makes your intent legible, it does not make the model obey, and long generations still drift." [PUBLISHED]
- 2.5 is not a strict upgrade over 2.0: it tops out at 720p and costs more per output token ($10.97 vs $7.00 per million). It buys clip length, reference binding, and native audio — not resolution. [PUBLISHED]
- A 30-second 720p miss costs $7.17 at the published rates, so the checklist is a cost control, not a nicety. [PUBLISHED]
- Nothing in this distill was tested against the live endpoint; all claims are the page's own. [MEASURED — fetch only]
