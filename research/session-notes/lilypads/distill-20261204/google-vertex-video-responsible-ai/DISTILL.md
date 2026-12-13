# Distill — Google Vertex AI Video Responsible AI and Usage Guidelines (Veo)

Source: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/responsible-ai-and-usage-guidelines (fetched 2026-12-05, text saved as page.txt in this folder)

## WHAT THIS IS

Google's official responsible-AI page for Veo video generation on its cloud platform (the page title now reads "Veo on Gemini Enterprise Agent Platform"; the URL is still under Vertex AI). It explains, in Google's own words, how Veo's safety filters screen prompts and outputs, what the error/support codes mean, and what recourse exists. Everything below is [PUBLISHED] by Google unless tagged otherwise.

## THE USEFUL CONTENT

**Everything you send in is screened.** Text prompts, input images, and input videos are all assessed against safety filters covering harmful categories — the page names `violence`, `sexual`, `derogatory`, and `toxic` as examples. The filters enforce three documents: the Google Cloud Platform Acceptable Use Policy, the Generative AI Prohibited Use Policy, and Google's AI Principles.

**There are two different failure signals, and they mean different things:**

1. A hard error such as "The prompt couldn't be submitted" or "it might violate our policies" means the *input* triggered a safety filter — the request never ran.
2. Fewer videos returned than requested means generation ran but some *outputs* were blocked for not meeting safety requirements.

**Blocks come with a support code, and the code names the category.** Google's example message: "Veo could not generate videos because the input image violates Agent Platform's usage guidelines. If you think this was an error, send feedback. Support codes: 15236754". The full mapping from the page:

| Support code(s) | Category | What it means |
| --- | --- | --- |
| 58061214, 17301594 | Child | Content depicting children is rejected unless `personGeneration` is set to `"allow_all"` **and** the project is on the allowlist for the feature |
| 29310472, 15236754 | Celebrity | Photorealistic representations of a prominent person are rejected unless the project is on the allowlist |
| 64151117, 42237218 | Video safety violation | General safety violation |
| 62263041 | Dangerous content | Potentially dangerous content |
| 57734940, 22137204 | Hate | Hate-related content |
| 74803281, 29578790, 42876398 | Other | Miscellaneous safety issues |
| 89371032, 49114662, 63429089, 72817394, 60599140 | Prohibited content | Child-safety or other sensitive prohibited content |
| 35561574, 35561575 | Third-party content | Guardrails related to third-party content |
| 90789179, 43188360 | Sexual | Sexual or suggestive content |
| 78610348 | Toxic | Toxic content |
| 61493863, 56562880 | Violence | Violent content |
| 32635315 | Vulgar | Vulgar content |

**The two hard gates worth knowing by name.** Children and photorealistic celebrities are not a matter of prompt wording: both are rejected by default and only open up through an allowlist (plus, for children, the `personGeneration: "allow_all"` setting). There is no prompt trick documented for either.

**The only appeal path stated on the page** is the one inside the error message itself: "If you think this was an error, send feedback." The page documents no settings panel, threshold adjustment, or formal appeal process beyond that feedback route and the allowlists above.

## WHAT IT MEANS FOR MAKING

- Read the support code before changing anything. It tells you which rule you hit — input wording (violence/sexual/vulgar wording in the prompt), the subject itself (child, celebrity), or third-party content in a reference image — and each needs a different fix.
- Build Veo work around original, fictional adult characters. Photorealistic real people and any depiction of children are gated behind allowlists most projects will not have, so scripts and reference images should be designed to never need them.
- Treat a short return (fewer clips than requested) as output-side filtering, not a bug: the practical response is to request more candidates than the shot needs and expect some to be dropped [INFERRED].
- Reference images are screened too, not just prompts — a blocked image input (the page's own example error is about an input image) means checking the picture, not the text.
- The "third-party content" code (35561574/35561575) is the one to watch when feeding in branded, copyrighted, or other people's material as references [INFERRED: the page says only "guardrails related to third-party content"].

## FLAGS

- The page is short and high-level. It gives no filter thresholds, no list of blocked words, and no configuration detail — it points to a separate "safety filters" doc for how filters are configured, which was not part of this fetch.
- The page title's branding ("Gemini Enterprise Agent Platform") differs from the Vertex AI branding in the URL, suggesting a rename in progress [INFERRED from the page itself].
- "Send feedback" is the only recourse the page states; whether feedback ever reverses a block is not addressed.
- All rules and codes above are Google's published documentation as of the fetch date; enforcement behavior in practice is not tested here.
