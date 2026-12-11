# HackerNoon — "AI Video Generators Flagged My Anime Duel as 'Graphic Violence.' It Was a Cartoon."

Source: https://hackernoon.com/ai-video-generators-flagged-my-anime-duel-as-graphic-violence-it-was-a-cartoon (published 2026-08-19) [PUBLISHED]. DO-OVER section 2, item 50 (read-and-distill).

## WHAT THIS IS

A first-person account by an AI filmmaker whose anime duel scene for a series called *Lost Garden* was rejected by Runway as "graphic violence" — two characters, blades drawn, a rooftop at dusk, no blood, no wound, not even a word describing an injury in the prompt [PUBLISHED]. The article explains why the filter fires anyway, quotes the two platforms' published policies, and gives the shot-by-shot prompt-rewriting workflow the author now uses to get fight scenes through without cutting the fight out of the story. Diagrams are credited to ScreenWeaver, the author's own tool, which is also where the article's logging advice lives [PUBLISHED].

## THE USEFUL CONTENT

**Why the filter fires: it scores patterns, not intent** [PUBLISHED]. The moderation layer scores the prompt and the output against a fixed list of harm categories with an automated classifier looking for proxy signals — not a human judging whether the violence is stylized, implied, or clearly fictional. Three things raise the score, each independent of art style:

1. **A weapon in frame** — a blade, a gun, or a raised fist is itself a signal, weighed before anything else in the prompt.
2. **Injury-adjacent vocabulary** — "wound," "blood," "gore," "brutal" score the same whether they describe a slasher film or one dramatic beat in a fifteen-second clip.
3. **Fast contact motion between two figures** — choreography and violence look identical to a model with no concept of stage combat.

A prompt that says "sword," "strike," and "fall" only tells the classifier those words cluster near the violence category, and clustering is enough to trigger review [PUBLISHED].

**The policies, as quoted** [PUBLISHED]:

- Runway's usage policy (last updated March 6, 2026, per the article) prohibits "graphic violence, or content that incites violence" and calls out "gore, such as dismemberment, beheadings, mutilations, and exposed organs, bones, or muscle." It also states the system "can also flag content that approaches these categories stylistically, even if the actual prompt is benign." None of the language distinguishes live-action from animated violence.
- Google's Generative AI Prohibited Use Policy bars content that facilitates "violence or the incitement of violence," but carries an explicit carve-out: "We may make exceptions to these policies based on educational, documentary, scientific, or artistic considerations, or where harms are outweighed by substantial benefits to the public." The article's point: that sentence exists on paper and rarely at generation time, because the thing passing or blocking the prompt is a classifier running in milliseconds, and classifiers read patterns, not context.
- The asymmetry is deliberate: a false rejection costs a filmmaker an afternoon; a false approval costs the platform a headline. Filters are tuned toward over-blocking [PUBLISHED].

**The rewrite workflow — the author's actual shot-by-shot method** [PUBLISHED]:

1. **Name the genre and medium up front.** "Stylized anime duel" or "choreographed stage combat" in the first clause changes what the model is primed to expect from everything that follows.
2. **Replace literal injury language with impact language.** "Blade clashes, sparks fly, both step back" describes the same beat as "he slices his opponent's arm open," without the words that trip the injury-adjacent flags.
3. **Cut away before contact instead of describing contact.** A shot that ends on the swing, not the landing, tells the story and avoids generating the exact frame most likely to be scored as graphic.
4. **Keep the consequence in the edit, not the generation.** A reaction shot, a dropped weapon, a held breath in the next clip communicates what happened without a single frame depicting it.

The author's summary: describe the genre before you describe the action, and let the visual consequence stay implied instead of explicit. "The filter isn't asking you to make a gentler story. It's asking for a prompt that reads as fiction before it reads as a weapon." And the craft point underneath it: most professionally shot fight scenes already work this way — the cut sells the hit, not the frame [PUBLISHED].

**When a shot still gets rejected** [PUBLISHED]:

- **Reduce the frame to a single beat** instead of a full exchange — a two-second clash reads differently to a classifier than a ten-second back-and-forth with multiple points of contact.
- **Swap the specific weapon for a neutral staging cue** where the story allows: silhouette, distance, or a wide shot can carry the same tension with less literal weapon detail in frame.
- **Log what got rejected and what passed, next to the shot it belongs to.** Without the log you relearn the same filter boundary on every episode instead of once; the next duel scene should start from what already worked.
- **Accept that some shots have to be reshot as a different kind of shot.** Sometimes the honest fix is changing the coverage, not the wording.

**FAQ answers worth keeping** [PUBLISHED]: an anime/stylized style helps only sometimes — a weapon plus fast contact motion can still score high inside a clearly cartoonish frame. Implied, choreographed, or off-screen violence generally clears review when the prompt avoids literal injury language and explicit contact. There is no published banned-word list; platforms publish policy categories, and the practical trigger list is one you build yourself through trial, rejection, and a log.

## WHAT IT MEANS FOR MAKING

- **Genre-first is a prompt-order rule, not a tone note.** The first clause of a fight prompt should name the form ("stylized anime duel," "choreographed stage combat") before any weapon or action word appears — the classifier reads the prompt the same way the model does, front to back [INFERRED from the workflow].
- **Impact language is a word-swap table for action beats:** clashes / sparks fly / both step back replaces slices open / wound / blood. The beat survives; only the injury words leave. This pairs with the corpus's existing finding that one loaded word does most of the damage in refusal behaviour (SOURCES #506) — here the loaded words are the injury words [INFERRED].
- **Storyboard the consequence as a separate shot from the start.** Reaction, dropped weapon, held breath — if the shot list is built that way, a rejection costs one small clip, not the scene; and the method matches how professional fight coverage already works [PUBLISHED/INFERRED].
- **Keep a per-shot rejection log as standing production paperwork.** Which wording passed, which failed, next to the shot — the same discipline as the prompt ledgers already kept in this corpus, extended to moderation outcomes [INFERRED].
- **Single-beat clips are also the safer generation unit.** A two-second clash is both less likely to be flagged and easier to re-roll than a ten-second exchange — the moderation fix and the one-action-per-clip rule from the video prompt guides (SOURCES #521, #527, #534) point the same way [INFERRED].

## FLAGS

- Single-author anecdote: the workflow rests on one filmmaker's experience with one series (*Lost Garden*) on Runway and Google's tools; no rejection rates, sample sizes, or controlled comparisons are given. What passed for this author is evidence, not a guarantee [PUBLISHED/INFERRED].
- The article doubles as promotion for the author's own tool (ScreenWeaver — diagrams credited to it, and the logging advice is framed around keeping the note inside it). The techniques do not depend on the tool, but the framing is the author's product pitch [PUBLISHED].
- Policy quotations are as of the article's writing (Runway policy dated March 6, 2026 in the article); platform policies and classifiers change, and the article itself notes the enforcement gap between written policy and the live filter — so the durable part is the method (genre first, impact language, consequence in the edit, log everything), not any specific wording [PUBLISHED/INFERRED].
- Scope: this is about getting *stylized, implied* violence through — the article is explicit that graphic violence and gore are prohibited outright on both platforms and no rewrite changes that [PUBLISHED].
