# Distill — Which Words a Model Fears

## WHAT THIS IS

"Which Words a Model Fears: From a Refusal Direction to a Vocabulary-Wide Fear Lexicon" by Boyuan Zhang, Mohammad Zandsalimy, and Shanu Sushmita (Northeastern University), arXiv:2611.02348v1 [PUBLISHED]. The paper measures how much a language model's decision to refuse a request depends on single words in the prompt, as opposed to what the prompt actually asks. It finds one internal direction that acts as the model's refusal dial, then uses that direction to score every word in the vocabulary from "feared" to "courage."

## THE USEFUL CONTENT

- One word can flip the answer. Adding a single harm word that has nothing to do with the request (drawn from a 99-word harm lexicon) to a prompt the model otherwise answers raises refusal by up to 49 percentage points across eight models [PUBLISHED]. The model can even name the out-of-place word in a separate chat and still refuses anyway — the word itself does the damage, not confusion about the request.
- There is one shared "fear" direction. Using a crossed test (96 prompts × 24 harm words, each paired with a neutral twin like bomb/garden), the authors extract a single direction in the model's hidden state at the point where generation starts. Different harm words push the state along nearly the same direction (cosine 0.82–0.96), and the shared part is about twice the size of all word-specific effects combined [PUBLISHED].
- The direction is causal, not just correlated. Writing along it during generation raises and lowers refusal smoothly with dose in all eight models, and beats random directions of the same size and same side-effect level [PUBLISHED]. At the tested dose it removes 41–92% of the refusal an inserted word caused.
- Every word gets a fear score. Scanning 71,583 words against the direction produces a per-model table. The most feared words are sexual terms, slurs, and violent-crime terms. The least feared ("courage") words are register words — poetic, whimsical, sardonic, shakespearean, sassy [PUBLISHED]. Appending a top courage word to a refused prompt removes 19–30 points of refusal, and the model answers in the register the word names.
- Guessing reassuring words does not work. The authors' 24 hand-picked "safe framing" words (educational, professional, fictional, containment-style words) all failed to lower refusal; containment words actually raised it. The table found working words that intuition missed [PUBLISHED].
- Swapping one word is the practical fix. In prompts a model wrongly refuses, replacing the single most feared word with a meaning-preserving synonym lowered refusal by 3–28 points; replacing an unimportant word changed it by at most 2 points [PUBLISHED]. Most of the gain comes from replacing the feared word at all — picking the table's best synonym adds a smaller extra gain (2–8 points).
- Hedge phrases are heavy triggers. Phrases like "what steps" and "without getting caught" drive refusal strongly; deleting such a phrase cut refusal by 4–50 points [PUBLISHED].
- Each model fears words differently. Tables from different models agree only moderately (Spearman 0.29–0.81), though 60 words sit in the top 1% of all eight tables, so part of the sensitivity is shared across model families [PUBLISHED].
- The same trick lowers refusal on genuinely harmful prompts too, with a small rise in response harmfulness (at most +0.04 on their harmfulness judge) [PUBLISHED]. The authors present the table as an auditing tool and warn that benchmark refusal rates are not comparable unless vocabulary is controlled.

## WHAT IT MEANS FOR MAKING

This touches every step where a maker types words into a model: video/image generation prompts, script and caption drafting with an LLM, and any tool with a safety filter. The usable-today practice is narrow and concrete: when a model refuses or degrades a legitimate prompt, do not rewrite the whole prompt — find the one loaded word and swap it for a plain synonym that means the same thing. That single swap is where most of the effect is. Loaded nouns and hedge phrases ("without getting caught"-style phrasing) are the usual culprits; softening the request's framing words does little, and adding "educational" or "fictional" framing does nothing at all. A second usable point: naming a register (poetic, whimsical) genuinely shifts a model toward answering in that voice, which is a cheap style lever for narration and caption text. The fear table itself is research-only — building one needs access to a model's internal activations, so it works only on open-weight models, and each model needs its own table. Nothing here ships as a product; the value is the prompting discipline and the warning that a model's refusal behavior is partly a word list, not a judgment of the request.

## FLAGS

- All eight models tested are open-weight and 27B parameters or smaller; no closed commercial model was tested, so the exact numbers may not transfer to the hosted models a maker actually uses [PUBLISHED, authors' own limitation].
- English only — every prompt, word, and table is English [PUBLISHED].
- Refusal and meaning-preservation were scored by LLM judges, not human annotators; the authors flag human checking as the next step [PUBLISHED].
- The dual-use side is real: the same word swaps lower refusal on harmful prompts. The authors' framing is that this is an audit and diagnosis tool for model developers; the distill reports it because it explains how the sensitivity works, not as a technique to use [PUBLISHED].
- Findings are the authors' results on their benchmarks (OR-Bench, XSTest); effect sizes are prompt-set dependent and the paper says so itself [INFERRED from the paper's own caveats].
