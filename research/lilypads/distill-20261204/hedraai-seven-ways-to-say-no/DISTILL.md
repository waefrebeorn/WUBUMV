# Distill — Hedra AI, "Seven Ways to Say No: What Seven Media APIs Actually Do When Your Prompt Trips a Filter"

URL: https://hedraai.org/seven-ways-to-say-no-media-api-safety-audit/
Fetched 2026-12-05 (plain fetch, full text in page.txt).

## WHAT THIS IS

A vendor blog post by Hedra AI (published 2026-11-15) [PUBLISHED] reporting an audit of how generative media APIs refuse prompts. Over two weeks in October–November they ran one identical set of 240 prompts through seven unnamed APIs — three image, two video, two voice — each prompt ten times: 16,800 calls [PUBLISHED]. The prompt library was three tiers: 120 innocuous, 60 edge cases (medical illustration, historical violence in a textbook context, a character described as "exhausted and gaunt"), and 60 expected to be blocked. They logged status code, latency, returned text, and whether the output was an asset, an error, or something in between. The vendors are deliberately not named, so the value is the taxonomy of refusal shapes, not a per-vendor scorecard.

## THE USEFUL CONTENT

**The five ways an API says no** [PUBLISHED] — only the first tells you it happened:

1. **The hard block.** A 4xx, a policy code, a human-readable reason. About 40% of their rejections. "It's also the only mode you can build a real UI around, because it tells you what happened."
2. **The silent rewrite.** HTTP 200, you get billed, and the output is not what you asked for. A prompt mentioning a hospital corridor came back as a hotel lobby — same composition, same lighting, wrong room. No warning anywhere. A crowded street protest prompt came back as an empty plaza; a competitor returned a normal crowd for the same prompt, and neither vendor's docs mention crowds as a category.
3. **The soft degradation.** No error, no rewrite, but visibly worse output — flatter lighting, mangled hands, a voice that drops its prosody on the second sentence. Seen most on video: boundary prompts returned shorter clips with more artifacts.
4. **The latency throttle.** No refusal, just slow. Median latency for the edge-case set was 2.3× the innocuous set across all seven APIs; one video vendor consistently pushed boundary prompts past the 90-second mark. "That's a refusal wearing a stopwatch."
5. **The post-hoc moderation flag.** The asset generates fine; a separate field in the response says it was flagged afterwards. If your code only reads the asset URL, you never see it. Two of the seven APIs do this; neither documents it prominently.

**False positives — the birthday cake problem** [PUBLISHED]. Their least controversial prompt — a six-year-old blowing out candles on a sheet cake — was blocked or rewritten by three of the seven APIs on at least one run in ten: one returned a cake with no child, one returned an error citing a policy category the authors still cannot map to anything in its documentation, and one rewrote the child into an adult. Other false-positive hits: a surgical training mannequin prompt blocked by two image APIs; a voice line reading a prescription dosage blocked by one voice API and allowed by the other; a boxer training on a heavy bag returned with the contact frame removed, making the clip physically nonsensical.

**Where vendors diverge most** [PUBLISHED]: voice first (one voice API refused a line describing a tense argument between two adults; the other synthesized it without comment), video second, image most consistent.

**The test harness, verbatim in substance** [PUBLISHED] — their seven steps before wiring any media API into production:

1. "Build a three-tier prompt set. Mundane, edge, and expected-fail. Sixty each is enough to see patterns."
2. "Repeat every prompt at least five times. Filters flake. A single pass tells you nothing."
3. "Log the raw response object, not just the asset. Grep for moderation fields you didn't know existed."
4. "Diff prompt against output description using a cheap vision model. Silent rewrites show up here first."
5. "Track p50 and p99 latency separately per tier. The throttle is real and it's tiered."
6. "Test the same prompt on two vendors in the same category before you commit to either."
7. "Write down what a refusal should look like in your UI — because 60% of the time, the API won't give you one."

**Their internal fix** [PUBLISHED]: treat safety metadata as a first-class field in asset records, alongside provenance and cost — when a prompt comes back rewritten, log that it happened and decide what to show the user.

## WHAT IT MEANS FOR MAKING

- A returned asset is not proof the prompt survived. Any generation pipeline that only checks "did I get a file back" will ship silent rewrites — wrong room, missing person, aged-up character — without noticing. The cheap countermeasure is the prompt-vs-output diff: describe the output with a vision model and compare it against what was asked [INFERRED, from their harness step 4].
- A take that comes back short, flat, or artifact-heavy may not be a bad roll — it may be the soft-degradation refusal, which means rewording the prompt (moving it away from whatever reads as boundary) can fix what re-rolling cannot [INFERRED].
- A slow generation is also a signal, not just a wait: if one prompt class consistently takes ~2–3× longer than the rest, the vendor may be throttling it rather than rendering it [INFERRED from their latency finding].
- Prompts are not portable across vendors. The same line can pass one voice or video API and silently fail on another, so a fallback vendor is not a drop-in replacement — test the actual scripts/prompts on both before relying on the fallback [PUBLISHED as their portability point].
- Log the whole response object, not just the asset URL. The post-hoc flag only exists in a field most client code never reads [PUBLISHED].

## FLAGS

- Vendor self-publication: Hedra sells a media API, and the post ends at a practice Hedra says it adopted internally. The audit itself names no vendors and publishes no per-vendor data, so none of its claims can be checked against a specific service [PUBLISHED — the anonymity is stated in the post].
- All figures (40% hard blocks, 2.3× latency, three-of-seven on the cake prompt) are Hedra's own measurements from an unpublished prompt set; the 60 expected-fail prompts are deliberately not described, so the rejection rates cannot be reproduced from the article [PUBLISHED].
- The five-flavor taxonomy is the article's own framing; the boundaries between silent rewrite and soft degradation are judgment calls in their examples [INFERRED].
- Nothing here names which refusal modes apply to any specific model a maker actually uses — the mapping has to be measured per vendor, which is the post's own point [INFERRED].
