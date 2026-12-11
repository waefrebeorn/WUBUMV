# Tool Mastery from the Web — what others publish about hosted video/image generators

Date: 2026-11-22. Commissioned by user Telegram msg 917 ("online research and
learn how to use your tools by researching your tools"). RESEARCH ONLY — no
generation calls were made for this report.

**Method.** Read first: our own measured notes
(`~/workspace/custom-skills/video-api-mastery/SKILL.md`, lab battery of
2026-11-06) and the tool-facing sections of
`~/workspace/custom-skills/slopcannon/SKILL.md`. Then web research across
official vendor documentation (Google Vertex AI, Runway help center,
MiniMax via checked secondary docs), public API references (Kling,
Seedance/BytePlus, Veo 3.1, Luma via gateways and resellers), practitioner
write-ups that ran tests (PixVerse, M Studio, Vinc, Prompt Architects), and
one peer-reviewed measurement paper (CVPR, KAIST). Every finding below
carries a source URL, an evidence grade, and — where one exists — a cheap
test on OUR pipeline (`media.generate_video` / `media.generate_image`,
which expose NO numeric parameters: no seed, no duration/aspect fields,
no negative-prompt field; duration and aspect are steered in prompt text).

**Grades.** *documented* = the vendor's own docs/API reference say it.
*measured-by-others* = someone ran generations and reported numbers or a
controlled comparison. *folklore* = asserted widely, no data shown.

**The frame for everything below.** Our generator is a hosted wrapper
whose underlying model is not named in our tool contract. The single most
valuable thing the web teaches is that there is no portable "AI video
prompting" skill: vendor requirements contradict each other (Finding 1),
so the only rules safe to import are the cross-vendor consensus ones, and
everything else has to be measured on our tool — which is exactly what the
video-api-mastery lab exists for. Findings are ranked by expected
production value for the Slopcannon pipeline.

---

## Finding 1 — Vendor prompting rules are mutually contradictory; per-model cheat sheets are the industry norm

- **Claim.** M Studio, building a multi-model storyboard tool, compiled
  every major vendor's official prompting guidance side by side and
  concluded: "these models have mutually contradictory prompting
  requirements, and a prompt that follows one vendor's guide actively
  violates another's." Concrete diffs: Kling 2.x wants subject + movement
  + scene + camera + lighting + atmosphere and has a dedicated
  `negative_prompt` field; Runway Gen-4 supports NO negative phrasing at
  all and wants references addressed by `@tag`; Veo wants an audio line
  that "does nothing on any model except Veo"; Wan takes `[Image 1]`-style
  reference tokens and up to ~5,000 characters.
- **Source.** https://mstudio.ai/blog/ai-filmmaking/how-to-prompt-ai-video-models
- **Evidence.** *documented* (compiled from vendor guides; the table is
  checkable against each vendor's docs, and the individual rows I sampled
  — Runway negatives, Kling budgets — match the primary docs below).
- **For our pipeline.** This is the meta-finding: any future "prompting
  tip" found online is vendor-scoped until measured on our tool. It
  validates the lab-battery approach and warns against importing, e.g.,
  Runway's or Veo's guide wholesale into vehicle templates.
- **Cheap test.** None — this is a reading discipline, not a behavior.

## Finding 2 — On Veo 3.1, Kling v3 and Seedance, frame images and reference images are MUTUALLY EXCLUSIVE

- **Claim.** When frame images (first/last frame) are set, reference
  images are dropped or ignored. Vercel's gateway docs state it
  identically for all three vendors: Veo 3.1 — "Frames and references are
  mutually exclusive. When `frameImages` is set, `inputReferences` …
  are ignored." Kling v3 — `inputReferences` "switches the call to
  reference-to-video. Cannot be combined with `prompt.image`,
  `frameImages`, or `imageTail`." Seedance — "When `frameImages` is set,
  `inputReferences` and the legacy … `referenceImages` / `referenceVideos`
  are dropped with a warning."
- **Sources.**
  https://vercel.com/ai-gateway/models/google/veo-3.1-fast-generate-001 ·
  https://vercel.com/ai-gateway/models/klingai/kling-v3.0-i2v ·
  https://vercel.com/ai-gateway/models/bytedance/seedance-v1.0-pro
- **Evidence.** *documented* (gateway API references mirroring vendor
  request semantics, three independent vendors).
- **For our pipeline.** Our tool takes ONE ordered list interleaving text
  and images, with no frame/reference role fields. Our measured two-image
  journey (start anchor → invented middle → destination-dominant ending)
  already behaves differently from a strict first/last-frame model. But
  if the wrapper underneath follows the same convention, a call that
  mixes a would-be "first frame" with later character/style refs may
  silently re-role or drop some images. Our current doctrine never mixes
  more than 2 images, so exposure is limited — but any future 3+ image
  call must first prove every image is actually being read.
- **Cheap test (one call).** Fire a 3-image call: image 1 = scene anchor,
  image 2 = a visually unmistakable second subject (e.g. a bright red
  lighthouse), image 3 = a third unmistakable element, with text naming
  each role. Probe the output for all three elements. Absence of image
  2/3's content = the wrapper re-roles or drops trailing images, and
  multi-ref vehicles are unsafe until characterized.

## Finding 3 — The industry consistency unit is a multi-angle set of 3–4 images per character, frontal first — as SEPARATE images

- **Claim.** Kling's Elements system defines a character as one frontal
  image plus up to 3–4 additional reference images (angles, expressions);
  video generations can bind up to 3 elements in start-frame mode (up to
  7 reference characters in the 3.0 library). Vinc's cross-vendor
  synthesis of the docs: "Three is the common ceiling per character.
  Runway, Veo and Omni all cap a character at three images. Kling allows
  four per element," and Kling recommends "uploading a front-facing image
  for higher consistency" as the main reference, then 1–3 more "from
  different angles or showing additional details." Element descriptions
  should state the character's core characteristics AND what to ignore.
- **Sources.** https://wavespeed.ai/models/kwaivgi/kling-elements-advanced ·
  https://vinc.ai/blog/consistent-characters-in-ai-video ·
  https://www.segmind.com/models/kling-3-text2image
- **Evidence.** *documented* (vendor feature docs + a docs-only synthesis;
  Vinc explicitly did not test the techniques).
- **For our pipeline.** Our panel sheet packs front/three-quarter/profile
  into ONE image (standing user method, msg 864) — the web's version of
  the same idea is separate images per angle, which no vendor doc
  describes as equivalent to a composite sheet. Our tool is UNTESTED
  beyond 2 images, so we do not know whether 3 separate angle images beat,
  match, or lose to the panel sheet here. This is the highest-value
  open measurement in this report, because likeness work is the current
  production bottleneck.
- **Cheap test (two calls).** Same character, same vehicle text: (a)
  panel sheet as the single image entry; (b) frontal + three-quarter +
  full-body as three separate image entries with role sentences
  (Finding 9). Grade both on the house identity rubric (feature-by-feature
  HIT/CLOSE/MISS, as in the MV-29 lab ledger). Whichever wins becomes the
  default conditioning form; the loser stays as fallback.

## Finding 4 — Adherence is killed by requirement load, not word count — and the first sentence carries the most control

- **Claim.** PixVerse's tested guide (7 prompt cases generated under one
  controlled setup, scored on adherence / motion control / consistency /
  camera stability): "Longer Prompts Produce Worse Output, Not Better …
  The first sentence carries the most control, while later details can
  become weak suggestions that compete with each other." A Wan-focused
  practitioner guide asserts 15–25 words give the best adherence and
  >40 words degrade (no data shown — that number is folklore-grade).
  Pippit's analysis, citing the CVPR 2025 T2V-CompBench study, reframes
  it as *requirement load*: every added condition is another condition
  the output must satisfy simultaneously, and compositional generation is
  measurably hard. Kling's documented word budgets (via M Studio's
  vendor-guide compilation): text-to-video 60–100 words; image-to-video
  only 15–40 words, describing motion and camera alone.
- **Sources.** https://pixverse.ai/en/blog/ai-video-prompt-guide-7-tested-fixes ·
  https://www.pippit.ai/blog/why-long-ai-video-prompts-produce-worse-results ·
  https://wanvideogenerator.com/blog/why-ai-video-doesnt-follow-prompt-guide ·
  https://mstudio.ai/blog/ai-filmmaking/how-to-prompt-ai-video-models
- **Evidence.** *measured-by-others* for the dilution effect (small-n
  vendor-run test, six scored criteria); *documented* for Kling's word
  budgets; *folklore* for the specific 15–25-word figure.
- **For our pipeline.** Slopcannon vehicles are LONG by design:
  affirmation canon block + per-second mouth-state timeline + LOOK block
  + prohibition footer can run to several hundred words. Our Stage-3 law
  already puts the EVENT sentence first — which matches "first sentence
  carries the most control." But nothing on our pipeline has ever
  measured whether the canon block's length costs adherence or motion
  (the refusal wave measured text load against REFUSALS and found it not
  dominant; adherence is a different axis). Note the tension with our
  conformance law: the MV-29 lab showed drift lives where the description
  is silent, i.e. text detail DOES carry identity on our tool. Both can
  be true — identity detail may earn its place while staging/timeline
  detail competes. Only a measurement separates them.
- **Cheap test (two calls).** One scene fired twice: (a) the full house
  vehicle verbatim; (b) a compressed vehicle = event sentence + identity
  canon essentials + camera line + footer, nothing else. Compare G7
  lyric overlap, identity rubric, motion baseline (frame-diff), and
  look/QC verdicts. If (b) matches (a) on identity and beats it on motion
  or adherence, the compressed form becomes the default vehicle shape
  and the canon moves to the still stage (where the stills-first method
  already puts it).

## Finding 5 — In-prose negation is the weakest exclusion mechanism there is; our prohibition footer sits in the contested zone

- **Claim.** Negative prompting works, where it works at all, through
  classifier-free guidance: the negative text replaces the unconditional
  branch and the sampler steers away from it. Models without a guidance
  pass (distilled models, most hosted APIs) have no slot for it at all.
  Vendor support splits three ways (Prompt Architects' matrix, read
  against each vendor's own docs, Aug 2026): a real `negative_prompt`
  field (Kling 1.6/2.1 — 2,500 chars; Wan — 500 chars, auto-truncated;
  Veo on Vertex), prose-only (Kling 3.0 dropped the documented field;
  Sora 2; Veo on the Gemini API), or actively discouraged. Google's own
  guidance: write plain nouns in the negative field ("wall, frame") and
  avoid negation words — its Imagen guide warns that "a rainy city street
  at night with no people" can fail because the model "may interpret" the
  word *people* as something to include. Runway's Gen-4 guide: "Negative
  phrasing is not supported and may produce unpredictable or even
  opposite results" (their fix: not "No camera movement" but "Locked
  camera. The camera remains still.").
- **Sources.** https://designerbox.ai/blog/negative-prompt/ ·
  https://prompt-architects.com/blog/198-negative-prompt-support-matrix-which-models-actually-use-them ·
  https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide ·
  https://outputweekly.com/news/do-negative-prompts-still-matter
- **Evidence.** *documented* (vendor guides + CFG mechanism from the
  Ho & Salimans 2022 paper as summarized in the first two sources).
- **For our pipeline — CONTRADICTION FLAG.** Our tool has no negative
  field, so the Slopcannon {END} prohibition footer is in-prose negation
  — precisely the mechanism two major vendors document as weak or
  counterproductive. Yet our own house measurement treats the footer as
  load-bearing law (MV-14 G2 on-screen-text failures; the prompt-arts
  aggregate kept it against research advice for exactly that reason).
  Both records can be right if our wrapper parses the footer into a
  negative branch, or if our underlying model handles prose negation
  better than Runway's/Google's. This is now the sharpest open question
  in vehicle design, and it is decidable for three calls.
- **Cheap test (three calls).** One text-artifact-prone scene class
  (signage-rich staging) fired three ways: (a) footer verbatim;
  (b) footer rewritten as positive scene description (the same
  exclusions expressed as what the frame DOES contain); (c) no footer.
  Count G2 text artifacts per arm. Keep whichever arm wins as house law
  and retire the argument.

## Finding 6 — Image-conditioned generation is measurably more static than text-only generation; the fix is a softer reference, not stronger words

- **Claim.** Peer-reviewed measurement (Choi et al., KAIST, CVPR):
  I2V models built by fine-tuning T2V models "frequently suppress motion
  dynamics … resulting in more static videos compared to their T2V
  counterparts." In their controlled Wan 2.1 test (same architecture,
  T2V clip's first frame fed back as the I2V input), I2V dynamic degree
  dropped 18.6% vs T2V at equal quality. The mechanism: high-frequency
  detail in the conditioning image locks the sampling trajectory onto
  the static appearance within the first denoising steps. Diagnostic
  proof: low-pass filtering the input image raises dynamic degree
  monotonically with filter strength; their adaptive version gains
  ~33–36% dynamic degree on VBench-I2V at no quality cost. A second
  paper (DyMoS) independently identifies the same "reference frame
  dominance" mechanism via attention analysis.
- **Sources.** https://arxiv.org/html/2506.08456v1 ·
  https://arxiv.org/pdf/2605.19398v4
- **Evidence.** *measured-by-others* (peer-reviewed, controlled paired
  comparison, named benchmark).
- **For our pipeline.** This is the model-side explanation of failure
  modes we already fight with law: the MOTION LAW, the stop-start QC
  fail, "a take must already be moving at the cut." It also predicts our
  measured first-frame-lock behavior (signature intact at 0.5 s,
  dissolving by 0.75 s). The actionable lever is new to us: when a take
  comes back too static, our current reroll axes are text-side (facing,
  delivery, staging). The paper says the conditioning IMAGE's sharpness
  is itself a motion variable.
- **Cheap test (two calls).** One motion-critical vehicle fired with
  (a) the sharp reference, (b) the same reference downscaled to 50% and
  back up (or lightly Gaussian-softened), everything else identical.
  Compare the frame-diff motion baseline and the stop-start read. If
  (b) moves more at equal identity, "soften the ref" becomes a named
  reroll axis for static takes.

## Finding 7 — "Describe motion, not the image" is a three-vendor consensus — and it taxes our identity-restatement habit

- **Claim.** Runway's Gen-4 guide: "Reiterating elements that exist
  within the image in high detail can lead to reduced motion or
  unexpected results" — prompt text should describe motion. Seedance's
  API guidance (KreatorFlow, official BytePlus partner): "The model can
  already see the picture. Describe what moves, how the camera moves and
  what changes, not what the image shows." M Studio's compilation of
  Kling's guide: for image-to-video, Kling asks for movement and camera
  only — "long scene description just gives the model contradictions to
  resolve."
- **Sources.** https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide ·
  https://developers.kreatorflow.ai/guides/seedance-api-image-to-video ·
  https://mstudio.ai/blog/ai-filmmaking/how-to-prompt-ai-video-models
- **Evidence.** *documented* (three vendors' own guidance, convergent).
- **For our pipeline.** Our singing vehicles restate the full identity
  canon in text on every call even when the character is also in the
  conditioning still. The conformance law demands it (drift lives where
  description is silent — measured on OUR tool in the MV-29 lab), so
  this is a genuine tension, not a mistake: the vendors are optimizing
  for motion on generic subjects; we are optimizing for identity on
  specific ones. Finding 4's compressed-vehicle test is the arbiter —
  it measures whether the restatement costs motion on our tool.
- **Cheap test.** The Finding 4 test doubles as this one (motion
  baseline is one of its readouts).

## Finding 8 — Hosted pipelines commonly REWRITE your prompt before generation; a rewriter can invent storyboard-contradicting details

- **Claim.** Prompt rewriting/optimization is a shipped, often default-on
  feature across the industry: Veo's `enhancePrompt` (Vertex surface;
  Vercel's gateway doc lists it as defaulting to true), MiniMax's
  `prompt_optimizer` (present on every Hailuo variant), Alibaba's
  `prompt_extend` for Wan, Kling's prompt optimization, Google's
  rewriting inside Flow. M Studio's warning from production use: Wan's
  rewriter "will expand a terse prompt for you — which is great until it
  invents details that contradict your storyboard."
- **Sources.** https://vercel.com/ai-gateway/models/google/veo-3.1-fast-generate-001 ·
  https://www.eachlabs.ai/blog/how-to-write-better-hailuo-2-3-prompts ·
  https://mstudio.ai/blog/ai-filmmaking/how-to-prompt-ai-video-models
- **Evidence.** *documented* (parameters and defaults in API references;
  the invention risk is practitioner-reported).
- **For our pipeline.** Our tool's contract shows no optimizer toggle, so
  if a rewriter exists we cannot switch it off — we can only detect it.
  One piece of evidence it is NOT aggressively rewriting: quoted speech
  in our V-01 test was synthesized verbatim (whisper p=0.994). But
  visual-text handling is unmeasured; a rewriter that "helpfully"
  normalizes unusual staging could be an invisible cause of drift we
  currently blame on the sampler.
- **Cheap test (one call).** Plant two probes in one vehicle: a rare,
  specific, checkable detail (an unusual object/color pairing unlikely
  to be "improved") and a deliberate oddity a rewriter would normalize
  (e.g. an asymmetric prop arrangement). If the output systematically
  replaces both with generic equivalents while a plain control detail
  survives, treat a rewriter as present and shorten vehicles toward
  rewriter-proof phrasing (concrete nouns, no ornamental clauses).

## Finding 9 — Multimodal models take explicit per-image ROLE sentences; our interleaved entries can carry them today

- **Claim.** MiniMax's H3 documentation pattern for reference generation:
  state in plain words what each input is for — its official examples
  open with duration/aspect, then name each image's role ("Image 1:
  mood; Image 2: character"; "Use Image 1 as the character. Use Video 1
  as the camera reference and follow its path"), then action, camera,
  and a separate sound line. Kling and Runway formalize the same idea as
  tokens (`@Element1`, `@Image1`, `@tag` names for references). Veo is
  the counterexample: its reference images have "no prompt syntax for
  addressing them individually" (Vercel gateway doc) — roles can only be
  described, not addressed.
- **Sources.** https://iosur.com/en/posts/hailuo-prompt-guide/ ·
  https://poyo.ai/hub/kling-4-0-image-api-guide ·
  https://vercel.com/ai-gateway/models/google/veo-3.1-fast-generate-001 ·
  https://mstudio.ai/blog/ai-filmmaking/how-to-prompt-ai-video-models
- **Evidence.** *documented* (vendor docs and official example prompts).
- **For our pipeline.** Our tool's interleaved entry list is the closest
  match in the industry to H3's input shape: text can sit immediately
  before or after each image. Our two-image journey recipe already names
  image 2 in the transition text; the published pattern says to do this
  for EVERY image, explicitly, as a role declaration ("the first image
  is the character; keep his face"; "the second image is the room; take
  only its layout"). Cost: zero. This is the cheapest untested upgrade
  in the report.
- **Cheap test (two calls).** The Finding 3 test's arm (b) includes role
  sentences; to isolate the effect, fire one 2-image journey with and
  without explicit role sentences and compare end-anchor MAE against
  the destination ref on the lab's existing probe harness.

## Finding 10 — Durations quantize to small vendor sets everywhere; our 5 s / 10 s measured points fit the pattern, and the rest of the set is unmapped

- **Claim.** No major hosted model offers a duration continuum: Veo 3.1
  takes 4, 6 or 8 s; Kling pre-v3 takes 5 or 10 s (v3: 3–15 integer);
  Hailuo takes 6 or 10 s (6 only at 1080p); Runway Gen-4 takes 5 or
  10 s; Seedance takes 2–12 s steered partly by in-prompt flags
  (`—duration`, `—ratio`, `—seed`, `—camerafixed` appended to the text).
  Seedance's "adaptive" ratio follows the input image — the same
  behavior our lab measured (unstated aspect adopts the images' aspect).
- **Sources.** https://docs.leonardo.ai/docs/veo-31 ·
  https://doc.dreayun.com/en/reference/kling?op=get-kling-v1-action-action2-task-id&leaf=386060323 ·
  https://prompt-architects.com/blog/180-minimax-hailuo-2-3-prompt-templates ·
  https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide ·
  https://docs.comfy.org/development/comfy-router/models/byteplus/seedance-1-0-pro-fast-251015/code
- **Evidence.** *documented* (API references and vendor guides).
- **For our pipeline.** Our tool measured "exactly 5 seconds" → 5.000 s
  and a 10.000 s default — consistent with a quantized set, not proof of
  one. Every other duration (7, 8, 12, 15 s) is unmeasured. Knowing the
  true set matters for planning: scenes planned at native durations
  avoid warp-to-fit work at assembly, and a snapped/ignored duration
  request discovered mid-volley costs a take.
- **Cheap test (one call each, batchable across volleys).** Request
  "exactly 7 seconds", "exactly 8 seconds", "exactly 12 seconds" on
  throwaway subjects; ffprobe the results. Snapping to 5/10 confirms a
  two-point set; exact hits extend the planning grid.

## Finding 11 — Vendor "first frame" language overstates exactness; our measured law (conditioner, not frame source) is the correct one

- **Claim.** Vendor-side prose routinely promises frame fidelity:
  Seedance partner docs say first-frame mode means "the clip starts
  exactly on your picture"; a Luma guide says a start keyframe "fixes
  the first frame" and "takes the look of the shot out of the model's
  hands." The same Luma guide documents that chained extension is lossy:
  "Each extension is a fresh generation that inherits a single frame, so
  small changes in colour, texture and faces accumulate."
- **Sources.** https://developers.kreatorflow.ai/guides/seedance-api-image-to-video ·
  https://www.dreamdrive.ai/learn/luma/luma-keyframes-loops-and-extend/
- **Evidence.** *documented* claims — contradicted by measurement on our
  tool.
- **For our pipeline — CONTRADICTION FLAG (web vs our bank).** Our lab
  measured frame 0 as a near-replica (MAE 43.17 vs ≈111 cross-control),
  never pixel-identical, with the lock dissolving by ~0.75 s. Had we
  trusted the vendor wording, we would have promised frame-exact cuts
  the generator cannot make. Our law stands; this finding exists so the
  next reader of a vendor guide discounts "exactly" and "fixes"
  accordingly. The Luma drift-accumulation note does corroborate a gap
  in our notes: our resume-chaining probe measured ONE hop; multi-hop
  chains should be assumed to compound drift until measured otherwise.

## Finding 12 — Seeds are best-effort even where they exist; our pipeline has none, so reproducibility = saved refs + snapshot resume only

- **Claim.** Veo exposes a `seed` parameter (Vertex/Leonardo/fal all list
  it), and Google's docs as synthesized by Vinc say the same seed with
  unchanged parameters "should produce the same videos." But the
  cross-industry pattern is best-effort: OpenAI's cookbook — determinism
  "is not guaranteed," contingent on an unchanged `system_fingerprint`;
  Sarvam's docs report their own testing found seed "did not measurably
  reduce output variation compared to omitting it."
- **Sources.** https://vinc.ai/blog/consistent-characters-in-ai-video ·
  https://developers.openai.com/cookbook/examples/reproducible_outputs_with_the_seed_parameter ·
  https://docs.sarvam.ai/api/token-factory/how-to/get-repeatable-results ·
  https://docs.leonardo.ai/docs/veo-31
- **Evidence.** *documented* (parameter existence + vendor caveats) plus
  one *measured-by-others* negative (Sarvam).
- **For our pipeline.** Our tool has no seed field at all, so nothing
  changes operationally — but two planning corollaries are worth
  banking: (1) never design an A/B that assumes a reroll can hold the
  sampler fixed; every comparison on our tool is a fresh draw, so
  one-call differences are anecdotes until replicated; (2) the only
  continuity mechanisms available to us remain the ones already in
  doctrine — saved reference images and `resume_from_snapshot_id`.

## Finding 13 — Dialogue syntax is surface-specific even within one model family; our quoted-speech success is itself diagnostic

- **Claim.** Google's current best-practices page tells Veo users to put
  a colon after the speaker and skip quotation marks; M Studio's
  compilation adds that Veo's dialogue syntax differs by API surface —
  "Colon syntax on Vertex, quoted lines on the Gemini API — same model
  family, different parsing" — and that Veo's `[00:00–00:02]` timestamp
  syntax is the only first-class timing control among the major models.
- **Sources.** https://vinc.ai/blog/veo-3-prompt-guide ·
  https://mstudio.ai/blog/ai-filmmaking/how-to-prompt-ai-video-models
- **Evidence.** *documented* (Google docs as read by Vinc, Nov 2026;
  M Studio's surface diff).
- **For our pipeline.** Our V-01 test had QUOTED speech synthesized
  verbatim (whisper p=0.994). If our wrapper were Veo-on-Vertex, quotes
  would be the deprecated syntax — so either our tool is a different
  surface/model, or it parses quotes regardless. Either way, generated
  audio is dropped in assembly and is never a timing source, so the
  production stakes are low; the value is diagnostic (one more fingerprint
  of what the wrapper is not) and for any future bumper/episode work
  that keeps generated speech.
- **Cheap test (two calls, only if speech-keeping work resumes).** Same
  line in quotes vs colon form; compare take-ASR exact-match rate.

## Finding 14 — One documented quirk for image calls: on Kling's image API the negative prompt silently does nothing in image-to-image mode

- **Claim.** Tencent Cloud's Kling image API guide states
  `negative_prompt` "is supported only for text-to-image generation;
  negative prompts are not supported in image-to-image generation
  scenarios where `image` is not empty."
- **Source.** https://indonesia.tencentcloud.com/document/product/1300/85048
- **Evidence.** *documented* (vendor cloud docs for the Kling image API).
- **For our pipeline.** Our `media.generate_image` behavior with
  reference images + exclusion text is untested. If our image tool
  shares this shape, every exclusion written into a ref-conditioned
  image call (panel-sheet builds, storyboard stills) is inert, and
  exclusions only bite in text-only image calls. This folds into
  Finding 5's A/B on the image side: fire one ref-conditioned still
  with and without its exclusion text and diff the artifact rate.

---

## What the web CONFIRMED in our banked notes (no action)

- **Unstated aspect follows the input images.** Seedance "adaptive"
  ratio and MiniMax's "video resolution follows the first frame image"
  document the same behavior our lab measured (3:2 refs → 1152×768).
  Our "always state aspect in text" law matches vendor guidance.
  Sources: https://docs.comfy.org/development/comfy-router/models/byteplus/seedance-1-0-pro-fast-251015/code ·
  https://prompt-architects.com/blog/180-minimax-hailuo-2-3-prompt-templates
- **No audio input exists on the flagship either.** Veo's model page
  lists audio *generation* but not audio *input* — you cannot hand it a
  song. Our tool's "no audio entry kind" is industry-normal, not a
  wrapper deficiency. Source: https://vinc.ai/blog/veo-3-prompt-guide
- **Identity carries strongest, fine details drift.** Vendor docs
  themselves warn "fine details like freckles and logos can drift"
  (Vinc's synthesis) — consistent with our measured strength order
  (identity > composition > props > exact hue).
  Source: https://vinc.ai/blog/consistent-characters-in-ai-video
- **Prompt simplicity + one-variable iteration.** Runway's guide
  ("thrives on prompt simplicity"; add one element at a time) matches
  our Stage-4 one-axis-per-reroll law.
  Source: https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide

## Internal staleness flag (our own notes, not the web)

`video-api-mastery/SKILL.md` still lists `resume_from_snapshot_id`
chaining as UNTESTED, but the Slopcannon skill records probe P1
(2026-11-13) as measured: one text entry on the prior snapshot continued
the scene, frame-0 MAE 45.24 vs the resumed ending, same base snapshot
id with a new suffix. The mastery skill's fenced list is stale on that
row and should be reconciled by whoever next edits it (this report is
research-only and edits nothing).

## Test queue, in firing order (all cheap; none fired by this report)

1. **Role sentences + 3-image probe** (Findings 2, 3, 9 combined):
   3 calls — panel-sheet arm, separate-angles arm, role-sentence A/B.
   Settles our default likeness conditioning form.
2. **Footer A/B** (Finding 5): 3 calls, text-artifact-prone staging.
   Settles the prohibition footer's form as house law.
3. **Compressed vs full vehicle** (Findings 4, 7): 2 calls, one scene.
   Settles default vehicle length/shape.
4. **Soft-ref motion test** (Finding 6): 2 calls. Adds or rejects a new
   reroll axis for static takes.
5. **Duration grid probes** (Finding 10): 3 calls at 7/8/12 s, foldable
   into any volley's spare capacity.
6. **Rewriter probes** (Finding 8): 1 call, piggyback on any volley.
