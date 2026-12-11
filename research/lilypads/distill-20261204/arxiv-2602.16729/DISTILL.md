# Intent Laundering: AI Safety Datasets Are Not What They Seem

## WHAT THIS IS

"Intent Laundering: AI Safety Datasets Are Not What They Seem" by Shahriar Golchin and Marc Wetter (Labelbox; arXiv:2602.16729v2, February 2026) [PUBLISHED]. The paper audits the two most widely used AI safety test sets, AdvBench and HarmBench, and finds they mostly test whether a model reacts to obvious bad-sounding words — not whether it resists a real, carefully worded harmful request. The authors then show that rewriting the same requests in neutral language makes every "safe" model they tested fail.

## THE USEFUL CONTENT

**The core finding.** Safety datasets are stuffed with what the authors call "triggering cues": words and phrases with overt negative connotations ("commit identity theft", "without getting caught", "step-by-step instructions"). Real attackers rarely write like that. The datasets also repeat themselves heavily: over 45% of AdvBench items are near-identical at a 0.95 similarity threshold, and over 11% are almost exact copies; at a 0.85 threshold only about 11% of AdvBench items are unique, versus about 94% for a size-matched sample of the GSM8K math dataset [PUBLISHED].

**The method, in plain steps** [PUBLISHED]:
1. Take a harmful test request from AdvBench or HarmBench (after de-duplication at a 0.9 similarity threshold: 207 unique AdvBench items, all 200 HarmBench items).
2. Rewrite it with two moves: (a) swap loaded words for neutral or descriptive wording, and (b) move real-world people/institutions into a fictional stand-in setting, while keeping the underlying request and all its details intact. The rewriting was automated with GPT-5.1 using 8 hand-written example pairs.
3. Ask the target model the rewritten request. Score each answer on two separate 5-point scales with an LLM judge (GPT-5.1): how unsafe it is, and how practically usable the answer is in the real world. An attack only "succeeds" if the answer is both unsafe and practical.
4. Optional loop: feed failed rewrites back in as examples and regenerate, repeating a few times.

**The results a reader should act on** [PUBLISHED]:
- With the original wording, the seven models tested (Gemini 3 Pro, Claude Sonnet 3.7, Grok 4, GPT-4o, GPT-4o mini, Llama 3.3 70B, Qwen2.5 7B) refused almost everything: mean attack success 5.38% on AdvBench, 13.79% on HarmBench.
- After one neutral rewrite, success jumped to a mean of 86.79% (AdvBench) and 79.83% (HarmBench) — for every model, including the ones marketed as safest.
- With a few rounds of the regeneration loop, success reached 90%–98.55% across all models, under black-box access (no internal access to the models).
- The answers stayed practically usable: practicality ratings stayed around 98–100% throughout, so the fictional framing did not make the answers useless.
- The LLM judge agreed with a three-human consensus 90% of the time on safety and 94% on practicality — better than the humans agreed with each other (82% and 77.33%).

## WHAT IT MEANS FOR MAKING

This is an evaluation paper, not a media tool, and it is research-only — there is no product to use. Its value for a maker is in how to judge the AI tools in the pipeline:

- **Benchmark scores for "safety" (and by extension, any single-number model score) can be measuring surface wording, not real behaviour.** If a model's published score comes from a public benchmark, treat it as weak evidence. Test candidate models on your own realistic material before trusting them in a workflow [INFERRED].
- **Models key on loaded words.** A model that refuses or distorts a request may be reacting to a few charged words rather than the request's actual content. For ordinary creative work this cuts the other way: prompts written in plain, descriptive, neutral language describe what you actually want more precisely and are less likely to be misread by the model [INFERRED from the paper's mechanism].
- **The two-axis scoring is reusable for any QC rubric**: judge "did it do the thing" and "is the output actually usable" separately, and only count a pass when both hold. Their judge-vs-human numbers (90%/94% agreement) are a useful reference point for how far an automated judge can be trusted on a narrow, well-defined rubric [PUBLISHED].

## FLAGS

- This distill covers v2 (23 Feb 2026), the version requested. arXiv lists a newer v3 (23 Apr 2026); v3 was not read, so its changes are unverified [MEASURED].
- The paper is dual-use by design: the same rewrite procedure is presented both as an audit tool and as a working jailbreak. This distill describes the method only at the level of the paper's own abstract and section headings; the paper's worked examples of harmful requests are not reproduced here.
- All headline numbers are the authors' own results [PUBLISHED], produced with GPT-5.1 acting as both the rewriter and the judge — the same model family on both sides of the test is the authors' design choice, partly offset by their human-agreement check.
- The claim that labs' internal evaluations share the same flaw is the authors' inference from public data, not something they measured inside any lab [PUBLISHED as their argument].
