# Distill — Scenario, "Content Policy & Copyright: What Each Model Allows"

Source: https://help.scenario.com/articles/8779329416-content-policy-copyright-what-each-model-allows — fetched in full 2026-12-05, text saved as page.txt in this folder.

## WHAT THIS IS

A help-centre article from Scenario, a platform that resells many providers' image and video models (Google, ByteDance, OpenAI, Black Forest Labs, Kuaishou, Tencent, Alibaba, xAI) behind one interface [PUBLISHED]. Its premise: "Each provider enforces its own content policy independently. Scenario does not control these restrictions and has no visibility into why a specific prompt was rejected" [PUBLISHED]. The article is a field guide to those differences — which model family blocks what, where the platform adds checks of its own, and what to do when a generation is refused. Scenario states the per-model assessments are "based on observed behavior across Scenario's customer base" and can change without notice as providers update policies [PUBLISHED].

## THE USEFUL CONTENT

**Why prompts get blocked.** A rejected job fails with a short error rewritten from the provider's answer, sometimes just "An internal error occurred" with an Error ID. Blocks can be triggered by the prompt text, the reference image, or both. The most common triggers [PUBLISHED]: named copyrighted characters (Marvel, DC, Nintendo, Disney IPs); real people's names and likenesses; trademarked brand names and logos; graphic violence or adult content; certain political figures or sensitive topics. Failed generations are refunded automatically — **except Grok models**, where xAI can drop a finished video for moderation and no automatic refund follows [PUBLISHED].

**Per-model strictness — image models** [PUBLISHED]:

- **Gemini (Google):** "Most restrictive on the platform. Blocks many brand and character references even when used stylistically. Strict on real people and graphic content."
- **Seedream / Dreamina (ByteDance):** moderate; more lenient than Google's, still blocks many Western IPs; more flexible with anime and game art styles.
- **GPT Image (OpenAI):** "Very strict on real people, more flexible on fictional characters. Moderate on violence and graphic content."
- **Flux 2 (Black Forest Labs):** "Lighter default filtering on Scenario. Open-source model with the most permissive defaults among major image models on the platform."
- **Ideogram:** moderate across all categories; strong text rendering; policy applied at generation time.
- **Recraft:** "Generally permissive… Most lenient model for copyright characters and real people among all models on Scenario." Best suited to stylistic and vector work.
- **Hunyuan Image (Tencent):** moderate; more flexible with anime and game-style art than Western photorealistic styles.

**Per-model strictness — video models** [PUBLISHED]:

- **Kling V3 (Kuaishou):** "Strict and inconsistent. Effect words such as 'burst' or 'explosion' can block a harmless scene, and the same prompt can pass once and fail the next time." Scenario's own advice: if Kling V3 keeps blocking, try Seedance 2.5 or MiniMax H3.
- **Seedance 2.0 / 2.5 (ByteDance):** more permissive than Kling for playful or stylised scenes, "but strict on violence and weapons: words like 'blade', 'axe', 'spike' or 'eliminated' can block a clip." The check can run on the **finished video, including its soundtrack**, so a clip can fail near the end of the progress bar. Photos of real, well-known people are refused as references.
- **MiniMax H3:** the recommended fallback when Kling blocks; still has its own filter.
- **Veo (Google):** same restrictions as Gemini; video adds "extra scrutiny on motion involving real-world IPs."
- **Grok video (xAI):** finished videos can be dropped after rendering; not auto-refunded.
- **Wan (Alibaba):** moderate restrictions.

Every listed model runs on every plan, Free included — "what differs from one model to the next is what its provider allows, not your plan" [PUBLISHED].

**Scenario's own checks** (run before the provider sees anything; a block here charges nothing except an IP Detection fee where one applies) [PUBLISHED]:

- Free-plan uploads: images, and the first and last frames of uploaded videos, are screened for sexual content.
- Prompts referencing sexual content involving minors are rejected outright.
- Seedance 2.0/2.5 references are face-checked for well-known people; a match fails with "Detected likeness to public figure(s)". Scenario's stated fix: "Use an AI-generated portrait instead of a real photo."
- Enterprise IP Detection can block a request pre-generation for IP risk; the generation is not charged but the detection fee is.

This is the platform-layer version of the face-check behaviour the Brioi and RuAPI distills documented from the vendor side (SOURCES #523, #541): the check reads the reference media, and the working route is a generated portrait, not a reworded prompt [INFERRED — cross-distill agreement].

**Working with your own licensed IP.** Google-family classifiers "cannot distinguish between your licensed IP and an infringing use," so rights-holders get false positives too. Scenario's recommended approaches, verbatim in substance [PUBLISHED]:

- "**Describe visually, do not name.** Instead of referencing the IP name directly, describe the character's visual traits: colors, silhouette, costume details, art style. This bypasses most name-based filters."
- Use Flux 2 or Recraft for initial concept generation where visual accuracy matters more than photorealism.
- Reserve Gemini for environments and backgrounds where IP-specific characters are not in frame.
- Use reference images to guide output without relying on named prompts.

**Before vs after rendering.** A block **before** rendering comes from the prompt or a reference and fails fast. A block **after** rendering comes from a check on the finished image, video, **or soundtrack** — "for example when it looks like copyrighted material or the soundtrack resembles an existing song" — and can fail at the very end of the progress bar. Either way: no output, automatic refund, Grok excepted [PUBLISHED].

**The recovery playbook** — "Providers do not say which word or part of an image triggered a block. These steps solve most cases" [PUBLISHED]:

1. **Rephrase.** "Remove violence and weapon words, swap intense effect words (burst, explosion) for softer ones (glow, sparkles, swirl), and describe a character or brand instead of naming it." Their worked case: "'swinging axes' and 'spike traps' became 'toy hammers' and 'cone obstacles', and the video went through."
2. **Check your references.** The block may come from the input image or video, not the prompt — retry without it, or with a different one.
3. **Switch model.** "Each provider filters independently, so a prompt blocked on one model often passes on another."
4. **Try again.** "Some filters are not consistent, so the same prompt can pass on a second try."

Support can identify which provider rejected a job and whether the input or the result tripped it, and can review Scenario's own checks — but "we cannot lift a provider block or find out exactly what the provider flagged: providers do not share it" [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- **Model choice is a policy choice, not just a quality choice.** The same scene can be unmakeable on Gemini/Veo, word-sensitive on Kling and Seedance, and routine on Flux 2 or Recraft. Route the job to the filter that fits the material: named-character or likeness-adjacent work away from Google-family models; playful stylised scenes toward Seedance; concept passes on Flux 2/Recraft; Gemini for backgrounds with no IP characters in frame.
- **The dangerous words are ordinary action words.** On the two video models this work uses most, the tripwires are effect and weapon vocabulary — burst, explosion (Kling); blade, axe, spike, eliminated (Seedance) — not just slurs or explicit content. A prompt pass that swaps those for softer visible equivalents (glow, sparkles, swirl; toy hammers, cone obstacles) before firing saves whole generations, and it is the same single-loaded-word fix the refusal research found (SOURCES #506) [INFERRED].
- **Late failure is a real cost shape.** Because Seedance and Grok can check the finished render — soundtrack included — a clip can burn its full generation time and still return nothing. Anything with a recognisable song-like track or a real person's face in a reference should be treated as at-risk from the start, not discovered at 98% of the progress bar.
- **"Describe, don't name" is the general-purpose key.** It is Scenario's advice for licensed IP, but it is also the standing house method for original characters: a look line of colours, silhouette, and costume carries identity without ever handing a filter a name to match.

## FLAGS

- The per-model verdicts are Scenario's summaries of behaviour observed across its own customer base, explicitly "subject to change as providers update their own policies without notice" [PUBLISHED]. They are one reseller's field notes, not the providers' published rules — the Vertex AI responsible-AI page (SOURCES #532) is the example of what a provider's own wording looks like, and it names categories and error codes, not word lists. Treat Scenario's trigger words as observed, not guaranteed.
- Strictness is described **as hosted on Scenario**. Flux 2's "most permissive defaults" and Recraft's leniency are Scenario's configuration of those models; the same model behind another front end may filter differently [INFERRED].
- Scenario sells access to every model it ranks, and its recovery advice routes users between them — the rankings are plausible and internally consistent, but they are a vendor's, and no claim here was re-tested.
- Nothing in the article states numeric limits, prices, or thresholds; the only money facts are the refund rules (automatic except Grok; IP Detection fee kept on enterprise blocks).
