# GetStarrd — "Character Sheet or Storyboard Grid? How to Build the Reference Image for AI Video"

Item 108. Source: https://www.getstarrd.app/blog/seedance-character-sheet-vs-storyboard-grid — retrieved in full on the plain fetch, 2026-12-05.

## WHAT THIS IS

A vendor guide [PUBLISHED] from Starrd, an AI video studio whose pipeline builds a reference image for every generation it runs. The article compares the two composite reference images that do most of the work in Seedance-style image-to-video: the **character sheet** (one image, same subject from several angles and poses) and the **storyboard grid** (one image divided into panels, each a moment of the shot). The authors say their observations come from watching both constructions succeed and fail across "a lot of paid renders" on their own pipeline. One caveat they state up front: **that pipeline runs Seedance 2.0, not 2.5** — they argue the behaviour is about how a video model reads a composite image rather than the version number, but every number in the piece comes from 2.0.

## THE USEFUL CONTENT

**The two constructions fail in opposite directions.** [PUBLISHED]

| | Character sheet | Storyboard grid |
|---|---|---|
| Protects | Identity, from any camera angle | Environment, staging, on-screen elements |
| Leaves open | Where the scene happens, how it is staged | Exactly what the subject looks like |
| Model behaviour | Free to stage; motion tends to be continuous | Sequences the panels; tends to cut between them |
| Best for | Transformations, performance, anything camera-orbiting | Stadiums, game UI, broadcast graphics, specific sets |
| Main failure | Scene drifts from what you imagined | Hard cuts, and worse likeness |

The decision question, in their words: not "which is better" but **"what can I not afford to get wrong in this shot."** If both the person and the place matter equally, do not make one image do both jobs — "A character sheet plus a **separate environment plate as a second reference** beats a grid that tries to carry identity and staging at once."

**1. A grid sequences by design, so it cuts.** Panels read as an ordered series of moments, so the model treats them as shots to move through and produces hard cuts between them. Their concrete test [PUBLISHED]: a six-panel grid of a single frozen instant shot from six angles, meant as a camera orbit, "produced not an orbit but six cuts." Rebuilding it as a four-panel character sheet with an explicit instruction to interpolate fixed the cutting completely. If a grid must be used with continuous motion, the prompt has to say so in these words: **"interpolate smoothly between these views, never cut"** — "the grid's sequencing bias is strong enough that leaving it unaddressed almost always produces cuts."

**2. Any generated reference has already lost some likeness — and this is structural, not a prompting problem.** When a sheet or grid is built from someone's photo, the image model **re-renders** the person; it does not composite the original pixels. "Faces and hair shift in that step, before the video model has seen anything. So the video is not drifting from your subject, it is faithfully rendering an intermediate that already drifted." Two mitigations, in their order of effectiveness: (a) **pass the original photo as a second reference alongside the generated sheet** — the video model gets both and "pulls likeness partway back"; (b) **skip the intermediate entirely** where the shot allows it — send the real photograph straight to the video model for the best likeness available, at the cost of the sheet's staging control and aspect-ratio normalisation.

**3. Multi-view builds hold the clothes and lose the limbs — and the video model reads that as motion.** Across a four-to-six-panel build, current image models hold wardrobe, lighting and scene very well; what drifts is **arm position and the stride phase of background people**. The video model reads two panels with slightly different arm positions as the beginning and end of a movement — sometimes a free gift, but "when you wanted stillness, it is the reason you did not get it." The same logic is why the turnaround row must keep a **neutral expression**: a smile in one view and not another is another false motion cue.

**Character sheet build spec.** [PUBLISHED] Six views is the sweet spot: three turnaround angles (front, three-quarter, profile) plus three action poses — "enough angles to survive a camera move, few enough that each panel stays large enough to hold facial detail. Under three views the model invents; past eight, each panel gets too small to be useful." Two rules "that matter more than the wording": **keep lighting identical across panels** (different lighting per panel reads as different scenes and the model tries to reconcile them) and keep the turnaround expression neutral.

**Storyboard grid build spec.** [PUBLISHED] Three to six panels, larger each, laid out in reading order because that is the order the model moves through them. Say **"no panel numbers"** and **"no text overlays"** explicitly — image models add them, and "any text baked into a reference frame tends to survive into the video as garbled lettering." Match the reference image's aspect ratio to the intended output: "A 9:16 reference feeding a 16:9 generation invites recomposition, and the most common symptom is cropped heads."

**The ten-second decision list.** [PUBLISHED] (1) Is there anything in the scene the model will get wrong from a description — a specific stadium, game UI, broadcast graphic, branded set? If yes, lean grid. (2) Will a viewer know this face? If yes, lean character sheet, and pass the original photo as a second reference regardless. (3) Does the camera move around the subject? If yes, character sheet — "Orbits need angles, and grids give cuts." (4) Both 1 and 2 true? Character sheet for the person, separate environment plate for the place — "Two references, two jobs."

**Common mistakes, as listed:** building a grid when a sheet was needed because a grid felt more thorough ("More panels is not more control; it is more sequencing"); different lighting across panels ("the most common self-inflicted wound in both constructions"); letting text into the reference; forgetting the original photo ("It is one extra slot and it is the highest-value slot you will spend"); and assuming the sheet fixes likeness on its own — "It fixes *angle coverage*. Likeness is a separate fight."

## WHAT IT MEANS FOR MAKING

- **Choose the reference by the failure you can live with, not by thoroughness.** A sheet protects the person and lets the model stage the scene; a grid protects the place and costs likeness and continuity. This is a per-shot call, and when both matter the answer is two references with one job each, not a bigger composite.
- **This reframes the sheet-vs-grid question already in the corpus.** #520 (Astorie) builds the whole six-frame storyboard as one 3×2 grid image; #552 (GenMagic) and #566 (InVideo) build one combined character sheet. This guide explains the hidden cost of the grid route — it sequences and cuts — and gives the countermeasure sentence verbatim. It also cuts against Luma's anti-sheet rule at #579 from the other side: separate labeled files vs one sheet is still unsettled, but "one image, one job" is the shared rule underneath both.
- **Panel drift inside a reference is a motion instruction whether you meant it or not.** Arm position and stride phase differing between panels will be animated. That turns reference-building QC into a motion check: identical lighting, neutral turnaround expressions, and matched limb positions are what buy stillness.
- **For real-person work, the likeness fight is lost at the reference-building step, before video generation starts.** The fix is cheap and mechanical: always spend one reference slot on the original photo next to any generated sheet or grid.

## FLAGS

- Vendor content: Starrd sells an AI studio whose templates pre-build these references, and the article ends in that pitch ("If you would rather not build one, the templates there have the construction already chosen per scene"). The method is separable from the pitch, but the framing — reference construction as the big lever — is also their product's premise.
- All observations come from the authors' own pipeline on **Seedance 2.0, not 2.5** [PUBLISHED, their own caveat]; the claim that both versions behave the same is their assertion, not a demonstrated comparison. No counts, failure rates, or test method are published — "a lot of paid renders" is the whole evidence base, so the six-view sweet spot, the 3–6 panel range, and the orbit test are single-source practice, not benchmarks.
- Three linked Starrd pages carry the rest of the system (a likeness guide, a full reference guide "how to spend the other 49 slots," and a prompt handbook) and were not fetched; the "49 slots" figure implies a 50-reference budget on their pipeline, which conflicts with the per-model ceilings recorded elsewhere in this corpus (#521's 8-subject real limit, #552) and is not reconciled here.
- Scope is the reference image only: prompt grammar, dialogue, and audio are out of frame by design.
