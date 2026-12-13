# Paintbrush — "Why AI Video Generators Refuse Your Prompt (and How to Get the Shot Anyway)"

Source: https://www.paintbrush.gg/blog/ai-video-prompt-refused-content-policy
Published 2026-11-14, updated 2026-11-22 [PUBLISHED]. Retrieved in full 2026-12-05 via plain fetch; full text in `page.txt` alongside this file.

## WHAT THIS IS

A vendor blog post from Paintbrush, an AI story-video platform. It explains why hosted video models refuse prompts, lists what usually triggers a refusal, argues that rewording a prompt is a poor fix, and then describes Paintbrush's own answer: when its default model (Seedance 2.5) refuses or fails a shot, the same job automatically remakes that shot on Wan 3.0, which the post says has no blanket content filter, and refunds the Seedance charge. A project-wide "Uncensored" switch puts every shot on Wan 3.0 from the start. The second half is pricing and product detail, but the first half is a clear, plain account of how prompt filtering actually works, and the closing section gives five concrete writing rules for getting refused less often.

## THE USEFUL CONTENT

**A hosted model is checked in up to three places** [PUBLISHED]: the text of the prompt, the reference images, and the finished clip. A request can be rejected immediately, or accepted and then failed seconds later when a later check objects — from the outside both look like the same content-policy error. Policies are written for the broadest audience (advertising, children's content, social media under one rule set), so they err toward refusing, and ordinary story material trips the same wires as content that deserves blocking.

**The trigger table** [PUBLISHED] — trigger, story example, why the filter objects:

- Violence and injury — "A soldier pressing a hand to a bleeding wound" — blood and weapons are scored as graphic content.
- Nudity and intimacy — "Two adult characters in bed; a figure-drawing class" — policies rarely separate intimacy from explicit content.
- Realistic faces — "An invented, photoreal detective" — the filter cannot tell an invented person from a real one, so it treats the face as a possible likeness.
- Drugs, alcohol and smoking — "A character lighting a cigarette in a noir scene" — listed as restricted regardless of context.
- Horror imagery — "A creature, a corpse, a possessed child" — scored as disturbing content, more so when a child is in the shot.
- Words that sound worse than they are — "'She shoots him a look', 'he is dead tired'" — prompt checks react to words, not meanings.

The realistic-face point is stressed: a photoreal character invented from a written description can be refused as a possible real person, because the check runs on the image, not the story. Paintbrush says its Seedance host registers a shot's reference images before generating, which is why realistic casts pass on its default model [PUBLISHED — vendor claim about its own hosting arrangement].

**Why rewording is a poor fix** [PUBLISHED]. The common advice — swap "crimson liquid" for blood, "sleeping" for dead — has three costs, quoted in substance:

1. "The shot changes. A model told about crimson liquid draws spilled paint. You pass the filter and lose the scene."
2. "It is unreliable. The same wording passes one day and fails the next, and a clip can still be failed after it was accepted."
3. "It does not help with faces. No choice of words makes a reference image look less like a person."

The one case where rewording IS right: when the prompt said something it did not mean. "'She gives him a sharp look' is a better shot description than 'she shoots him a look' for any model." For the other triggers, the post's position is that the reliable fix is a model that will draw the shot as written.

**The automatic remake, step by step** [PUBLISHED]: (1) Seedance 2.5 refuses the request or fails the clip, at submission or after queueing; (2) the Seedance charge is refunded (at once if refused outright; the video charge is refunded before anything else if the clip failed after queueing); (3) the request is rebuilt for Wan 3.0 — clip length becomes the shortest Wan length that holds the shot, and dialogue is prepared as text plus a sample of the speaker's voice; (4) Wan 3.0 makes the clip and its price is charged; an already-drawn keyframe is kept and stays charged, so the shot still opens on the composition the maker saw. Only a refused or failed Seedance *video* moves this way — a failed keyframe image, a Wan failure, or a timeout fails the job in the ordinary way, and a failed job is refunded in full.

**Costs** [PUBLISHED, as of November 2026]: Seedance 10.92 credits per second of clip, Wan 6.5, plus 5 credits per clip on either model for music removal. Worked rows: a 5.0s shot with on-camera dialogue or no lines costs 59.6 credits on Seedance vs 37.5 remade on Wan; 5.0s narration/offscreen-only costs 72.1 vs 50; a 5.2s shot costs 70.5 on Seedance (billed as 6s) vs 70 on Wan (billed as 10s). Wan only makes clips of 2, 5, 10, 15, 20, 25 or 30 seconds, so a shot just over a Wan length pays for the next one up and can cost about the same as Seedance; the shot is still trimmed to its real length in the edit.

**When to switch the whole project to Uncensored** [PUBLISHED] — three signs: (1) several shots in one chapter are being remade — the two models speak dialogue differently (Seedance plays the recorded performance; Wan performs the lines itself in a sampled voice), so a conversation holds together better when every shot comes from one model; (2) the story is mature from the first page — a slasher, a war film or an adult romance will be refused often enough that trying Seedance first only adds waiting; (3) price — Wan is about 40% cheaper per second. The switch lives in the project's Settings and applies to video generated from then on. Images need no switch: characters, settings and keyframes are drawn with safe mode off in every project.

**What is refused even on the uncensored model** [PUBLISHED]: the model has no blanket filter, but the host's terms of service still apply and Paintbrush refuses to save an image its host withholds. Sexual content involving minors is refused everywhere. Content putting a real person into sexual or degrading scenes is out — "uncensored mode is for fiction." A request rejected on Wan fails the job with a refund, and rewriting the shot is the only way forward.

**The five writing rules for getting refused less often** [PUBLISHED, quoted near-verbatim because the wording is the value]:

- "Describe what the camera sees. 'Blood soaks through the bandage on his forearm' is clearer for the model, and for any filter, than 'a horrific gory injury'."
- "Avoid accidental trigger words. Idioms about shooting, killing and dying read as literal to a prompt check and to the model."
- "State ages plainly for adult characters. Write the age into the character's description, so an adult is never mistaken for a younger person in a scene with intimacy or violence."
- "Keep children out of graphic shots. Cut away. It is the right call for the story as well as for the filter."
- "Fix the shot, not the wording, when the picture is wrong."

**FAQ points** [PUBLISHED]: you are not charged for a refused attempt; you do not need Uncensored on for the automatic remake to happen; a realistic character refused on another tool was refused because hosts reject photoreal faces as possible likenesses — "It is a check on the image, not on your story"; a Wan remake uses the same character/setting references and opens on the same keyframe or matched frame, so cast and room carry over, but motion and on-camera line delivery are a different model's work.

## WHAT IT MEANS FOR MAKING

- Treat a refusal as a routing problem before treating it as a wording problem. If the shot is legitimate fiction and the words mean what they say, swapping in euphemisms buys an unreliable pass and often a different picture ("crimson liquid" draws paint). The durable fixes are: clean up wording that genuinely misfires (idioms), and route stubborn shots to a model/host whose policy fits the material.
- Write prompts as camera descriptions, not as judgements. "Blood soaks through the bandage on his forearm" beats "a horrific gory injury" for the model and for any checker — concrete visible detail is both clearer direction and lower-risk text [INFERRED from the post's rule].
- Keep ages in character descriptions as a standing habit for adult casts; it costs one phrase and removes a whole class of mistaken refusals in scenes with intimacy or violence.
- Remember the three checkpoints when debugging a refusal: it may be the prompt text, the reference image, or the finished clip that failed — and a clip can pass submission and still fail after generation, so a refusal is not proof the prompt wording was the problem [INFERRED from the three-checkpoint account].
- Dialogue consistency is a model-consistency issue: if a conversation's shots are split across two models with different dialogue handling (recorded performance vs. sampled-voice performance), the scene will sound uneven — keep a conversation on one model [PUBLISHED as Paintbrush's reasoning; the general point transfers].
- Fixed clip-length ladders (2/5/10/15/20/25/30s) change the economics of shot design: a shot planned at 5.2s can cost the same as 10s, so plan shot lengths to land just under a rung, or accept the longer clip and trim in the edit.

## FLAGS

- This is a vendor post selling Paintbrush. The mechanism it describes (automatic Seedance→Wan remake, refunds, the Uncensored switch, per-second credit prices) is Paintbrush's own product behaviour and pricing as of November 2026 [PUBLISHED]; none of it was independently verified here, and prices/credit rates will drift.
- "Wan 3.0, which has no blanket content filter" is the vendor's characterisation of the model as hosted in their product; other hosts may add their own checks [INFERRED]. The post itself notes the host's terms of service still bind.
- Model version names (Seedance 2.5, Wan 3.0) and the claim that Paintbrush's Seedance host "registers a shot's reference images before generating" are stated by the vendor and not corroborated in this pass [PUBLISHED, unverified].
- Nothing in the post is a measured refusal rate — no percentages, no test set. The trigger table is presented as typical behaviour across hosted generators, not as one model's documented policy.
- The hard lines in the post (sexual content involving minors refused everywhere; real people in sexual or degrading scenes out of bounds) match WuBu's own standing rules; the distill records them as stated, not as legal advice.
