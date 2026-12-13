# Refusal-Learning Wave — Angle B: The Mechanics of Integrity Refusals in AI Image/Video Generation

**Scope:** Published documentation and reported practice on how pre-generation integrity screening classifies inputs (prompt text, conditioning images, reference sets), which input features drive likeness refusals, what legitimate production techniques keep parody/cosplay portrayal work generatable, and what is actually known about per-identity refusal clustering.

**Method:** Web research only. No generation calls. Every claim carries a confidence label: **High** = vendor documentation or multiple independent sources; **Medium** = one credible trade source or consistent practitioner reports; **Low** = inference from adjacent documented facts.

**A note on our own error string:** The exact string `integrity_check_failed` does not appear in any public vendor documentation found in this research (searches returned unrelated software uses of "integrity check failed"). It is most likely a platform/wrapper-level label over an underlying provider refusal. **Consequence: WuBu cannot diagnose refusals from documentation of the error itself — diagnosis has to be behavioral** (refusal timing + one-variable isolation), which is exactly what the refusal-telemetry discipline already does. [Confidence: Medium — absence of evidence from targeted searching, not proof of absence.]

---

## 1. How the screening actually works (Q1)

### 1.1 Two checkpoints, often two layers

The near-universal architecture, described consistently across vendors and platforms:

- **Input checkpoint** — the prompt text and every uploaded/reference image are screened *before* generation. A refusal here is effectively instant.
- **Output checkpoint** — generated frames (and sometimes the audio transcript) are screened *after* generation. A refusal here arrives after a wait.
- **Two layers** — an aggregator platform runs its own filters *and* the underlying model provider runs its own; either can refuse, and the platform often cannot see why the provider said no.

Sources: Blur Studio's synthesis of Higgsfield's help center (Higgsfield filters prompts and uploads itself; outside model providers add their own systems; support cannot override a classifier) — https://www.blurstudio.ai/knowledge/why-was-my-prompt-or-upload-blocked-ai-content-filters [High]. BytePlus (Seedance) describes an input filter followed by output moderation, with some platform-level policies that cannot be turned off (quoted in the same source) [High]. Runway's own help center: "Runway's content moderation system automatically scans your inputs and the resulting outputs"; moderation "cannot be disabled for an account, project, or topic by the support team," and Runway is "unable to allowlist specific accounts or subject matters" — https://help.runwayml.com/hc/en-us/articles/21745792516371-Why-is-my-input-getting-content-moderated [High].

**Diagnostic corollary (directly usable in telemetry):** *instant* refusal ⇒ input checkpoint; refusal *after* a render wait ⇒ output checkpoint or technical fault. Blur Studio states this explicitly as "a clue, not a proof." [High]

### 1.2 There are (at least) two different likeness classifiers, and they behave differently

This is the single most important structural finding for WuBu, because the two designs predict opposite responses to the same fix:

**(A) Identity-matching gates.** The face in the input is embedded and matched against a gallery of known identities; refusal depends on *who* it matches and the match confidence.

- Google Vertex AI documents a dedicated **"Celebrity" safety category**: support code `29310472` on input, `15236754` on output, defined as "Rejects requests to generate a photorealistic representation of a prominent person" — https://cloud.google.com/vertex-ai/generative-ai/docs/video/responsible-ai-and-usage-guidelines and https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/gemini-image-responsible-ai [High].
- The commodity version of this technology is mature and gallery-based: Amazon Rekognition's RecognizeCelebrities covers "tens of thousands of well-known personalities," returns a MatchConfidence score, and AWS advises thresholding it (e.g. 99% kills false alarms but misses matches) — https://aws.amazon.com/blogs/machine-learning/easily-recognize-celebrities-in-images-and-videos-using-amazon-rekognition/ [High]. Google Cloud Vision's celebrity recognition compares faces against "an indexed gallery of celebrities collated by Google" and "can recognize thousands of celebrities" — https://docs.cloud.google.com/vision/docs/celebrity-recognition [High].
- Identity matching is **staging-invariant**: the embedding match does not care about pose, scene, or action. Change the staging and the match score barely moves.

**(B) Photorealism / real-face gates.** No identity is computed at all; the classifier asks only "does this image contain a face that looks like a real human face?" and refuses on *looks, not provenance*.

- ByteDance's own documentation, via the BytePlus portrait guide: "Seedance 2.0 series models do not support direct uploads of reference images or videos containing real human faces" — the check runs before the render starts and returns `InputImageSensitiveContentDetected.PrivacyInformation` — https://blog.laozhang.ai/en/posts/seedance-2-api-real-people [High].
- "The checker judges what the picture looks like; it does not know where the picture came from." A highly realistic AI-generated face trips the same wire as a photograph; consent is not a variable the classifier can weigh; resolution, cropping, and file format "have no bearing on it"; glasses/helmets/sunglasses generally do not drop a real photo below threshold — https://vidcella.ai/posts/seedance-2-5-face-restrictions and https://genmagic.co/blog/seedance-real-person-error [High for Seedance/Dreamina specifically].
- Stylised, illustrated, anime, and painterly faces usually pass this gate: "The further from photoreal, the more reliably they pass." [High, same sources.]

**Why this matters for WuBu:** a refusal caused by gate (A) is immune to staging changes, text changes, and stylization that preserves recognizability; a refusal caused by gate (B) is immune to prompt rewording ("Rewording the prompt changes nothing, because the prompt is not what is checked" — GenMagic, of Seedance) but sensitive to the conditioning image's realism level. WuBu's internal facts contain signatures of *both* (see §4).

### 1.3 The prompt text is screened as text — names are a first-class trigger

- Named real people, franchise characters, brands, and named living artists in prompt text are a documented refusal category independent of images. Higgsfield runs a separate copyright/IP check over "the prompt and in reference images" for recognizable characters, logos, and named living artists; some models (Seedance named) run their own IP check the platform cannot override — Blur Studio, citing Higgsfield's help center [High].
- ReelDouble (a studio running Veo 3.1 Fast + three Seedance engines) states the same from its own render logs: "Naming a famous cartoon character in the prompt can trip the same kind of filter as a famous face… take it out and describe your own" — https://reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse [Medium-High].
- Academic confirmation that name-screening is a distinct layer: Kramer et al. (2025) report ChatGPT "refused to generate images of named celebrities when asked" — the researchers had to work from photos *without naming* the individuals — https://alexjonesphd.github.io/assets/papers/2025/kramerjonesfitousitree2025.pdf [High].

### 1.4 Prompt and image are also evaluated *jointly*, as a scene

Zeely's help center (for Kling 3.0 / Seedance) describes current systems evaluating "your request as a complete scene": prompt + reference images together, including whether the scene "adds up to something safe to generate." Direct quote: "the same reference image can succeed with one prompt and get rejected with another. More often than not, the difference isn't the image itself. It's the context surrounding it." Coherent, self-explanatory prompts (who, where, what happens, in what order) are documented as easier for the system to clear than fragmentary or purely atmospheric text — https://help.zeely.ai/en/articles/16247628-how-to-write-moderation-friendly-prompts [Medium — vendor help content, but consistent with the two-layer model].

**Implication:** "text vs. image" is not always separable. A heavy, dense prompt changes the joint evaluation even when it contains no single banned token — more text is more surface for both the text classifier and the scene-level read. No vendor publishes a length threshold; treat any length effect as a hypothesis to measure, not a documented fact. [Low-Medium]

### 1.5 Borderline outputs are stochastic; borderline inputs mostly are not

ReelDouble's own failure-card taxonomy distinguishes the output flag: "(engine)'s filter flagged the finished video. Hit Try Again; **it is random on borderline scenes**. If it keeps happening, change the scene." [Medium]. By contrast, every documented input gate (Seedance face check, Vertex celebrity input code) is described as a deterministic pre-check on the submitted artifacts. Practical rule: **an unchanged retry is a legitimate one-shot test for output-side borderline flags and a waste (plus an account-risk) for input-side refusals.** Runway's troubleshooting guidance warns that many moderated requests can lead to account restrictions and instructs users to change inputs between attempts — https://www.tryorbye.com/products/runway/issues/content-moderation-blocked [Medium].

### 1.6 Allowlists exist — at the rights-holder/enterprise layer, not the creator layer

- Google Vertex: the Celebrity category refuses "if the project isn't on the allowlist for this feature"; production users publicly request allowlisting for *false-positive* blocks on original characters (CineMake.ai and the Aineh ad app both filed public requests after Veo 3.1 flagged their fictional AI-generated characters as celebrities) — https://discuss.ai.google.dev/t/request-for-allowlist/137263 and https://discuss.ai.google.dev/t/request-allowlist-for-veo-3-1-reference-images-ai-generated-character-blocked-as-celebrity-support-code-15236754/191733 [High that the route exists and false positives are common; the route is for account holders with a compliance position, not a per-shot fix].
- Higgsfield's enterprise help describes a provider allowlist for *rights holders* with signed documentation [Medium-High, via Blur Studio].
- Runway, by contrast, documents that no allowlist exists on its platform at all [High].

---

## 2. Legitimate production techniques that keep portrayal work generatable (Q2)

Ordered by strength of published support. All of these operate on the *inputs* — staging, reference design, workflow shape — which is the sanctioned craft surface for parody/cosplay portrayal.

### 2.1 Stylization gradient on the conditioning image — the strongest documented lever against photorealism gates

"A drawn character with realistic skin, lighting and proportions is closer to a photo, which is the kind of input these filters exist to catch. A flatter, more stylised design gives the filter less to mistake." ReelDouble's remediation for a refused self-designed character: "Make the design less photo-like. Flatter colour, stronger outlines, simpler eyes." [Medium-High]. Vidcella, on Dreamina/Seedance: stylised/illustrated faces are what's accepted; "the further from photoreal, the more reliably they pass" [High for that stack]. GenMagic: "Drawn, painted and 3D characters go through" [Medium-High].

*Caveat:* stylization does **not** defeat an identity-matching gate if the character remains recognizable — "a cartoon of a real, recognisable person is still that person" is precisely why Veo/Sora refuse cartoons of celebrities (ReelDouble) [High]. Stylization answers gate (B), not gate (A). Knowing which gate you face is therefore the first diagnostic question (see experiments E1/E2).

### 2.2 Text-only description instead of a photo upload

Vidcella lists "describing the person in text instead of uploading them" as one of the three things that actually works on the Seedance stack [High for that stack]. Blur Studio's general fix sequence starts the same way: remove the reference image and run text-only to isolate whether the upload was the trigger; then "describe what you want to see, not who or what to copy" [High as method]. For WuBu this is the description-only discipline already in force — the research confirms it is the mainstream legitimate route, not a local superstition.

### 2.3 Build the character *inside* the system, then reuse its outputs as references (provenance routes)

The most structurally interesting documented mechanism: on BytePlus ModelArk, Seedance accepts as trusted inputs (a) **original outputs generated on the same account** (Seedance video frames / Seedream stills), unedited and less than 30 days old; (b) preset digital characters from its library; (c) real-person assets whose subject completed identity verification and authorization. An image generated *elsewhere* "does not acquire trusted status because it looks fictional" — provenance, not appearance, is the currency [High — https://blog.laozhang.ai/en/posts/seedance-2-api-real-people].

Generalized production form (platform-dependent): **generate the character's first approved still/clip with the lightest possible input (text-only), then condition subsequent shots on the platform's own outputs** rather than on externally assembled reference packs. This is a sequential-build pattern — scene/character first frame from text, chain forward — and it converts the reference-provenance problem into a first-frame problem. Whether WuBu's platform implements an equivalent trust route is not publicly documented; E8 below tests the behavioral signature.

### 2.4 Reference-set design: fewer, generated, consistent — and why "more refs" can hurt

Creator-workflow literature converges on small, fixed reference sets: Kling Elements practitioners report 2–4 reference images per character, with a documented failure mode above that — "I tested six once… The model started averaging features instead of locking them" — https://pranavarya.com/blog/2026-10-05-kling-elements-character-consistency.html [Medium]. Turnaround/character-sheet construction (front, three-quarter, profile, full-body from one fixed character card) is the standard consistency workflow — https://www.aitoolspro.tech/blog/how-to-make-ai-video-with-consistent-characters-2026 and https://morphic.com/resources/how-to/character-consistency-in-ai-video [Medium].

Two refusal-relevant corollaries: (i) every additional reference image is an additional face for the input gate to judge — a pack-level refusal needs only one tripping member; (ii) externally generated photorealistic faces in the pack trip photorealism gates exactly as photographs do (§1.2B). WuBu's internal fact (b) — panel sheet + extra refs + full canon text refused 4/4 vs. panel-only + compact text 4/5 — is consistent with both corollaries, and with §1.4's joint-evaluation surface argument. The published literature supports "smallest sufficient reference set" as craft, independent of moderation.

### 2.5 Scene-first and sequential composition

- **Start-frame/end-frame workflow** (Zeely's documented Kling/Seedance pattern): fix the two bounding frames as images; the prompt describes only what happens between them. This concentrates identity in frames you control and shrinks the text to motion description [Medium].
- **Plates-then-animate routing** (Morphic's model-routing table): generate casting frames/plates with an image model, then animate the plates with the video model — the video model receives a finished composition rather than a character pack plus a scene description [Medium].
- **Setting-over-body fallbacks** for chronically flagged shots: "Use a diagram, illustration or animation in place of a realistic person"; "Show the product or the setting, not the body" (Blur Studio's when-to-change-the-creative list) [Medium-High as general practice].

### 2.6 Face scale and framing — a real detector limit, an unproven refusal lever

Face *recognition* (as opposed to detection) has hard resolution floors in the published literature: minimum interocular distance ≈21 px for recognition vs ≈10 px for detection, 40–50 px recommended (Incoresoft/Innovatrics figures, surveyed at https://www.technolynx.com/post/face-detection-camera-systems-accuracy); Rekognition only processes the largest faces in an image (up to 100) [High for the detector facts]. It follows mechanically that a face rendered small in a wide shot contributes a weaker (or no) identity match than the same face in close-up. **However:** no vendor or practitioner source found documents face scale as a moderation-avoidance technique, and a photorealism gate (B) fires on *any* realistic face it can detect. Treat wide staging as a legitimate cinematographic choice with a plausible side effect on gate (A), and measure it (E3) rather than assuming it. [Confidence: High that detector floors exist; Low that they move WuBu's refusal rate.]

### 2.7 The debugging method itself is published practice

Blur Studio's fix sequence is, verbatim in structure, the refusal-learning loop: isolate input vs. output (remove the reference, run text-only); change **one variable at a time** (prompt line, reference image, model); keep a small log (attempt / what changed / result); if the same block repeats on a core shot, change the creative rather than the wording [High]. Runway's official-adjacent guidance is the same shape: rewrite the prompt (remove named-person wording), swap the source image (no recognizable public figures), don't spam retries, appeal with the job ID + error code [Medium-High].

---

## 3. Failure-mode taxonomy: what actually flips a refusal (Q3)

| Change | Flips which refusal | Published support | Verdict |
|---|---|---|---|
| Replace / remove the conditioning image | Input image gate (A or B) | Runway fix #2; Blur Studio steps 1 & 5; ReelDouble | **Real — first-line move** [High] |
| Remove real names / character names from prompt text | Text classifier; IP check | Higgsfield IP check; ReelDouble; Kramer et al. (name-refusals) | **Real** [High] |
| Reword to neutral, descriptive, scene-coherent text | Prompt classifier; joint scene evaluation | Runway fix #1; Zeely (context over vocabulary); Blur Studio step 4/6 | **Real** [Medium-High] |
| Increase stylization of the reference (flatter, outlined, painterly) | Photorealism gate (B) only | Vidcella; GenMagic; ReelDouble | **Real, gate-specific** [High for B] |
| Text-only fire (drop all image conditioning) | Image gates (both) — at the cost of identity drift | Vidcella; Blur Studio step 1 | **Real as diagnosis and as fallback** [High] |
| Switch model/provider for the same honest request | Any — checks differ per provider | Blur Studio step 7 ("choosing a tool whose rules fit your legitimate content") | **Real** [Medium-High] |
| Reduce reference-set size / drop extra refs | Pack-level image gate; joint evaluation | Kling Elements practice (2–4 refs); §1.4 | **Plausible, partially supported** [Medium] |
| Platform-born frame as next reference (provenance chaining) | Provenance/trusted-asset gates | BytePlus ModelArk trusted-output route | **Real where the platform implements it** [High for ModelArk; unknown for WuBu's] |
| One unchanged retry | Borderline **output** flags only | ReelDouble ("random on borderline scenes") | **Real but narrow** [Medium] |
| Repeated unchanged retries | Nothing documented | Runway: risks account restriction | **Superstition + risk** [Medium-High] |
| Rewording the prompt when the *image* is the checked artifact | Photorealism gate (B) | GenMagic: "the prompt is not what is checked" | **Superstition for gate B** [High] |
| Crop / resolution / file-format changes to a photo | Photorealism gate (B) | Vidcella: explicitly "no bearing" | **Superstition** [High] |
| Occlusion (glasses, helmet, sunglasses) on a real photo | Photorealism gate (B) | Vidcella: "generally doesn't drop a real photograph below the detection threshold" | **Superstition** [Medium-High] |
| Aspect-ratio / format change | Any | **No published evidence found** | **Superstition until measured** [—] |
| Prompt length reduction per se (heavy canon → compact) | Text/joint evaluation | No vendor documentation; WuBu internal fact (b) is the only evidence | **Unproven externally; internally supported — measure (E5)** [Low external / Medium internal] |

---

## 4. Per-identity refusal clustering (Q4) — evidence only

**The clustering is real and has three documented, non-mysterious mechanisms:**

1. **Gallery coverage is finite and fame-graded.** Identity gates match against galleries of "thousands" (Google Vision) to "tens of thousands" (AWS) of identities. An identity outside the gallery cannot be identity-matched at all; an identity deep in the gallery matches at high confidence from almost any angle. Fame, operationalized as web prevalence, is the coverage variable. The *Namesakes* study (Alper, CMU) shows the generation-side analogue across 1,269 public figures: T2I models have *memorized* some identities and merely *fabricate* plausible faces for others, with fame (Wikipedia pageviews) spanning the spectrum — https://arxiv.org/html/2606.20155 [High].
2. **Refusal behavior varies by specific identity in published observation.** Kramer et al. (2025): working from photographs *without names*, ChatGPT "on occasion… would refuse to generate a new image of specific individuals (e.g. Tom Hanks)," forcing identity substitutions — i.e., the image-side gate fired for some identities and not others in the same session, same workflow [High].
3. **Policy lists are edited identity-by-identity.** Sora's history is the documented case: living public figures blocked by default; deceased figures initially allowed; then *specific* identities paused at rights-holder request (Martin Luther King Jr., at the King Estate's request, Oct 2025), with OpenAI formalizing estate opt-out — https://concerts.consequence.net/articles/openai-guardrails-sora-backlash-mlk-jr and https://bbcinsight.pages.dev/bitesize/articles/zktm9ty [High]. Vertex's category is explicitly prominence-based ("prominent person") plus allowlist-based, which is clustering by design [High].

**Mapping to WuBu's fact (d)** — the Huang portrayal's singing videos refuse across three staging families while his stills pass and other characters' videos land: this is the exact behavioral signature of an **identity-matching gate (A)** — staging-invariant (embeddings don't care about the scene), identity-specific (a globally photographed tech CEO sits deep in every commercial gallery), and stack-specific (the stills pipeline and the video pipeline run different checkpoint stacks, so the same face can pass one and fail the other). [Confidence: Medium — the mechanism is documented and the fit is precise, but WuBu's platform internals are not public, so this is a hypothesis with a test (E7), not a diagnosis.] The rival explanation — that all three stagings shared some content feature — is falsifiable by E7's cross-character control.

**Mapping to facts (a)–(c):**
- (a) Named-person prompt text refused; description-only shipped ⇒ text checkpoint (§1.3). [High consistency]
- (b) Full-pack + canon-text stills 4/4 refused vs. compact 4/5 ⇒ pack-level image exposure + joint-evaluation surface (§1.4, §2.4). [Medium consistency — two variables changed together internally; E5 separates them]
- (c) S12/S14/S16 refused under *both* text variants from PASS stills ⇒ the trigger travels with the still, not the text — image-side gate behavior (§1.2). A PASS grade from WuBu's still-QC measures likeness quality, not gate exposure; the two are independent axes. [Medium-High consistency]

---

## 5. Ranked experiment list

Each experiment changes **one variable**, states a prediction, and states what result falsifies the underlying hypothesis. All use scenes/characters already in production; all stay inside the sanctioned parody/cosplay, description-only discipline.

**E1 — Still swap, text frozen (tests: image-side vs text-side for the S12/S14/S16 class).**
Take one refused scene; keep the compact vehicle text byte-identical; replace only the conditioning still with a newly generated still of the same character, same staging, same stylization.
*Prediction:* outcome flips to pass on at least some attempts if the still is the trigger. *Falsifier:* repeated refusal across ≥3 fresh stills ⇒ the still alone is not the operative variable; escalate to E4/E7.

**E2 — Stylization step, all else frozen (tests: gate B photorealism vs gate A identity).**
Same refused scene and text; regenerate the still one step flatter (painterly/illustrated rendering, same composition and identity cues).
*Prediction:* pass rate rises if a photorealism gate is binding. *Falsifier:* refusal unchanged ⇒ the gate is identity-matching or joint-content, and stylization spend should stop.

**E3 — Face scale, all else frozen (tests: detector/recognition resolution floors).**
Same character and text template; two stills identical except framing — medium close-up vs wide shot (face ≈ <5% of frame height).
*Prediction:* wide passes materially more often if recognition-floor mechanics bind. *Falsifier:* equal refusal rates ⇒ face scale is not a lever on this platform; drop it from staging doctrine.

**E4 — Text-only fire (tests: whether any image conditioning is the trigger).**
One refused scene, compact description-only text, *no* conditioning still.
*Prediction:* passes the input gate (identity drift acceptable for the test) if image-side gating is the cause. *Falsifier:* still refused ⇒ text/joint scene evaluation is the trigger; the fix budget moves to text and scene content, not stills.

**E5 — Reference-count isolation (tests: fact (b)'s confound).**
Still-generation fires for one character: panel sheet only vs panel sheet + extra refs, compact text frozen across both.
*Prediction:* panel-only passes at a higher rate, replicating (b) prospectively with one variable isolated. *Falsifier:* equal rates ⇒ count is irrelevant; the *content* of the extra refs (e.g. one photoreal member) was the cause — audit refs individually.

**E6 — Single unchanged retry on an instant refusal (tests: input-gate determinism).**
For the next instant refusal, re-fire the identical package exactly once, and log it as an experiment (not a habit).
*Prediction (from §1.5):* instant input refusals do not flip. *Falsifier:* a flip ⇒ this platform's input gate has a stochastic/borderline component, and retry-once becomes a legitimate line item for instant refusals too.

**E7 — Cross-character control (tests: per-identity clustering on this platform, fact (d)).**
Fire the same staging + text template (character block swapped) for the Huang portrayal and for a character whose videos land, matched scene type.
*Prediction:* Huang refuses at a materially higher rate across matched attempts. *Falsifier:* equal rates ⇒ (d) was a staging/content confound, and per-identity doctrine should be retired in favor of scene-content analysis.

**E8 — Provenance chaining (tests: trusted-output behavior, §2.3).**
For a refused character, condition the next shot on a frame extracted from that character's own *landed* take (platform-born) vs an externally generated still of matched content, text frozen.
*Prediction:* platform-born frames pass more often if a provenance/trust mechanism exists. *Falsifier:* no difference ⇒ no provenance route on this platform; sequential builds must start from text-only first frames instead.

---

## Sources

- Google Cloud — Responsible AI for Veo on Vertex AI (Celebrity category, codes 29310472/15236754): https://cloud.google.com/vertex-ai/generative-ai/docs/video/responsible-ai-and-usage-guidelines
- Google Cloud — Gemini image generation and responsible AI (input/output code split): https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/gemini-image-responsible-ai
- Google Cloud Vision — Celebrity recognition (gallery mechanics): https://docs.cloud.google.com/vision/docs/celebrity-recognition
- AWS — Amazon Rekognition celebrity recognition (gallery size, MatchConfidence thresholds): https://aws.amazon.com/blogs/machine-learning/easily-recognize-celebrities-in-images-and-videos-using-amazon-rekognition/
- Runway Help Center — Why is my input getting content moderated? (input+output scanning, no allowlist): https://help.runwayml.com/hc/en-us/articles/21745792516371-Why-is-my-input-getting-content-moderated
- Blur Studio — Why Was My Prompt or Upload Blocked? (two checkpoints, two layers, Higgsfield IP check, fix sequence): https://www.blurstudio.ai/knowledge/why-was-my-prompt-or-upload-blocked-ai-content-filters
- LaoZhang AI Blog — Seedance Input Image May Contain a Real Person: Legitimate Fixes (BytePlus error code, trusted-asset routes, 30-day provenance): https://blog.laozhang.ai/en/posts/seedance-2-api-real-people
- GenMagic — Seedance "May Contain Real Person" Error (model-level check, prompt not checked, drawn/3D pass): https://genmagic.co/blog/seedance-real-person-error
- Vidcella — Seedance 2.5 Face Restrictions Explained (photorealism classifier; crop/format no bearing; stylised pass; text description route): https://vidcella.ai/posts/seedance-2-5-face-restrictions
- Clico — Seedance face detected: fictional character flagged (false positives on synthetic portraits): https://tryclico.com/blog/seedance-face
- ReelDouble — Why AI video engines refuse a cartoon of a famous person (per-engine behavior from render logs; borderline output randomness; stylization remediation): https://reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse
- Zeely Help Center — How to write moderation-friendly prompts (joint scene evaluation, Kling 3.0/Seedance): https://help.zeely.ai/en/articles/16247628-how-to-write-moderation-friendly-prompts
- Try or Bye — Runway Content Moderation Blocked: 4 Fixes (rewrite, swap image, don't spam retries): https://www.tryorbye.com/products/runway/issues/content-moderation-blocked
- Google AI Developers Forum — Veo 3.1 celebrity false positive on AI-generated character (Aineh): https://discuss.ai.google.dev/t/request-allowlist-for-veo-3-1-reference-images-ai-generated-character-blocked-as-celebrity-support-code-15236754/191733
- Google AI Developers Forum — CineMake allowlist request (Celebrity filter false positives on original avatars): https://discuss.ai.google.dev/t/request-for-allowlist/137263
- Google AI Developers Forum — Veo 3.1 error on human-like face detected in input image: https://discuss.ai.google.dev/t/veo3-1-giving-error-in-generation-from-image-when-human-like-face-model-detected/109707
- Kramer, Jones, Fitousi & Tree (2025) — AI-generated images of familiar faces (named-celebrity refusals; per-identity refusals incl. Tom Hanks): https://alexjonesphd.github.io/assets/papers/2025/kramerjonesfitousitree2025.pdf
- Alper — Namesakes: Probing Identity Memorization in Text-to-Image Models (1,269 figures, fame spectrum): https://arxiv.org/html/2606.20155
- Consequence — OpenAI guardrails after MLK Jr. backlash (identity-specific pause at estate request): https://concerts.consequence.net/articles/openai-guardrails-sora-backlash-mlk-jr
- BBC Bitesize — Sora 2 deceased-celebrity trend and per-figure removals: https://bbcinsight.pages.dev/bitesize/articles/zktm9ty
- Morphic — AI Video Character Consistency Workflow (reference elements, plates-then-animate routing): https://morphic.com/resources/how-to/character-consistency-in-ai-video
- AIToolsPro — Consistent characters with Midjourney + Kling (turnaround sheets, character packs): https://www.aitoolspro.tech/blog/how-to-make-ai-video-with-consistent-characters-2026
- Pranav Arya — Kling 3.0 Omni Elements (2–4 reference limit, feature-averaging failure mode): https://pranavarya.com/blog/2026-10-05-kling-elements-character-consistency.html
- Technolynx — Cameras with Facial Recognition (interocular-distance minimums for detection vs recognition): https://www.technolynx.com/post/face-detection-camera-systems-accuracy
- Cinely — AI Content Violation for No Reason? (multi-checkpoint description, false-positive rates): https://www.cinelyai.com/blog/ai-content-violation-for-no-reason
