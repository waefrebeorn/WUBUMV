# DISTILL — SpicyLab: "Why AI Generators Reject Your Prompts — and How to Fix False Blocks"

Source: https://spicylabai.app/why-ai-generators-reject-your-prompts/
Dated November 20, 2026 [PUBLISHED]. Fetched in full on the plain route, 2026-12-05.

## WHAT THIS IS

A troubleshooting guide [PUBLISHED] from SpicyLab, an adult-content generator, about why image generators refuse prompts that should be allowed — false blocks on lawful, fictional adult content — and how to find which part of the filter stack did the refusing. Its stated scope is narrow and it says so up front: "This guide is about troubleshooting prompts for lawful, fictional adult content between adults," and its final section lists what stays blocked everywhere, on purpose [PUBLISHED].

The transferable value for any prompt work is the model of the filter stack and the diagnostic method. Both apply to ordinary prompts too: the same stack produces the false blocks on violence words, medical terms and place names that show up in non-adult work [INFERRED].

## THE USEFUL CONTENT

**A prompt is judged by a stack of four layers, each crude in a different way** [PUBLISHED]:

1. **The wordlist** — "matches literal strings — whole words, fragments of words, common misspellings and leetspeak variants — against a banned list. It has no idea what your sentence means; it knows what your sentence *contains*."
2. **The classifier** — an ML model scores the whole prompt across risk categories. "Unlike the wordlist it understands paraphrase, which is why synonym-swapping alone so often fails: you changed the letters, not the meaning it scored." Thresholds are set cautiously because a miss on a safety category costs the platform far more than refusing a lawful prompt.
3. **The rewriter** (LLM-fronted tools only) — chat-based generators never send your text to the image model; a language model rewrites it first under standing instructions you never see, and can refuse or quietly soften it. "When a chat tool refuses, you are often negotiating with this layer, not with the image model."
4. **The output check** — the finished image is classified too and "can be withheld, blurred or replaced with a safety notice even though the prompt sailed through."

Two stack properties [PUBLISHED]: error messages are "deliberately generic" because "a precise answer is a map of the fence"; and "repetition is itself scored" — hammering a filter with near-identical attempts reads as probing and escalates to warnings, time-outs and bans.

**The diagnostic: bisect the prompt** [PUBLISHED]. "Delete half of it and resubmit. If the short version passes, the trigger lives in the half you removed; if it still fails, it lives in the half you kept. Halve again. Within three or four rounds you are staring at the exact phrase." The guide says nine times out of ten the culprit is a substring casualty or an ambiguity problem, not anything explicit [PUBLISHED].

**Substring casualties (the Scunthorpe problem)** [PUBLISHED]: the wordlist matches letter-strings inside innocent words. The guide's table, verbatim:

| Flagged wording | Why it trips | Compliant rephrase |
| --- | --- | --- |
| "cocktail dress" | Substring match inside an innocent word | "evening gown," "formal dress" |
| "peacock-feather fan" | Same substring, different innocent word | "iridescent feather fan" |
| "breaststroke, front crawl" | Anatomy term on a blunt list, read without context | "swimming the front crawl" — drop the anatomical half |
| "a cottage in Essex" | Place name containing a flagged string | "a cottage in the English countryside" |
| "shiitake mushrooms" | Profanity substring in a food word | "wild mushrooms" |
| "pussy willow in a vase" | Double-meaning plant name, read the wrong way | "willow branches in a vase" |

It also notes that in 2023 Midjourney's banned-word list reportedly included plain clinical terms — "uterus, cervix, mammary glands" — blocking medical and educational phrasing [PUBLISHED as the guide's report].

**Ambiguity is scored as risk** [PUBLISHED]: a text filter "can only weigh signals," so wording that leaves a key fact unclear gets refused on the cautious side. The guide's case is character age, but the mechanism it describes is general: unclear signals plus a risk category equals a refusal. Its fix pattern is to state the fact plainly instead of implying it, and remove the ambiguous words entirely rather than balancing them with qualifiers.

**Describe, don't name** [PUBLISHED]: named real people — famous or private — are refused by design, as are indirect routes ("an 'exactly like the actress in…' description detailed enough to identify one person") and franchise characters on copyright grounds. The remedy given is also a craft rule: "describe an original character. Build the face you want from features — face shape, hair, eyes, styling, presence — the way character-consistency workflows do, and keep the description sheet so she stays herself across a series." Their example: "Auburn hair in a 1940s wave, green eyes, a beauty mark at the left corner of her mouth."

**Uploads are judged separately, and blunter** [PUBLISHED]: input images go through their own classifier that "sees shapes and skin-tone ratios, not intent" — a clothed beach photo can fail on skin area, a tight crop on what it isolates. Fixes given: start from your own generated images (no likeness problem, chains from tool to tool), and widen the crop so the full outfit, room and occasion are visible — "the classifier cannot hear arguments, only see ratios."

**The working method, condensed** [PUBLISHED]: "Bisect first"; "Swap the word, keep the picture" (visual synonyms render the same image); "Write what the camera sees" — the vocabulary of photography (framing, wardrobe, light, pose) scores lower than slang; "change one thing at a time, and keep notes: every tool's stack is tuned differently, and a short personal list of what each of your tools accepts is worth more than any universal 'bypass' list."

## WHAT IT MEANS FOR MAKING

- When a generation is refused, diagnose before editing. The four-layer model tells you what kind of fix can work: a wordlist hit needs a different word, a classifier hit needs a clearer prompt, a rewriter hit means your text never reached the model, and an output hit means the text was never the problem [INFERRED].
- Bisection is the general tool: it works on any long prompt, for any refusal, and it beats random word deletion, which the guide notes also racks up repeated-attempt penalties on stricter platforms [PUBLISHED/INFERRED].
- The substring problem explains a class of baffling refusals in ordinary work — place names, food words, plant names, clinical terms — and the fix is always the same shape: swap the word, keep the picture [INFERRED].
- "Describe, don't name" lines up with the rest of this corpus on likeness: build the character from a feature sheet and keep the sheet. It is both the compliant route and the consistency route [INFERRED].
- Camera language over slang is the same lesson the video guides teach for quality; here it is also the wording least likely to trip a classifier [INFERRED].

## FLAGS

- The guide is published by SpicyLab to support its own adult generator, and it ends by recommending that product. The stack model and the bisection method are stated generally and match how the corpus's other moderation sources describe these systems, but the commercial interest is there [PUBLISHED].
- The guide is explicit that some refusals are not false blocks and no rephrase applies: minors and minor-coded characters, and identifiable real people without consent, "stay blocked everywhere," and it calls that "the system working." It also states that rephrasing is only legitimate on a tool whose rules allow the content — on a platform that bans the category outright (its example: Midjourney banning adult content), working around the filter is a terms violation [PUBLISHED]. This distill records the guide's diagnostic method and its stated limits; it is not a set of instructions for getting disallowed content past a filter.
- The legal claim in section 7 — the US TAKE IT DOWN Act (in force since 19 May 2025 per the guide), covering AI "digital forgeries" of identifiable people, with a 48-hour platform takedown duty "enforceable since May 2026" and a first federal conviction — is the guide's own statement of the law [PUBLISHED], not independently verified here, and not legal advice.
- Platform policy details (OpenAI, xAI, Midjourney clauses; the DALL·E 3 rewriter instructions "that surfaced publicly"; the 2023 Midjourney wordlist report) are quoted or paraphrased by the guide from the platforms and prior reporting; none were re-checked against the primary sources in this distill [PUBLISHED as the guide's claims].
- Nothing in the guide is measured: no refusal rates, no test sets, no counts. Rates like "nine times out of ten" are the author's rule of thumb [PUBLISHED as assertion].
