# ANGLE 3 — LIKENESS + EXAGGERATION PROMPTING

Research date: 2026-11-22. Scope: how creators get recognizable public-figure likenesses and extreme cartoon anatomy through hosted text-to-video / image-to-video generators, in the parody/cosplay register. Our generator profile assumed throughout: text prompt + optional still-image references, no audio input.

Evidence grading used below: **[documented]** = stated by a vendor, platform doc, or a studio publishing its own render logs · **[practitioner]** = published by working creators/studios from their own production · **[community]** = forum/Reddit/guide claims, unverified · **[speculation]** = my inference, marked as such.

---

## 0. The scene this is for (what the meme actually does)

The "Smoove Off" / coal-mine wave (Know Your Meme, entry updated 2026-11-20) is the reference case, and its staging is instructive because almost none of it is one heroic prompt:

- Oct 2026: AI-generated **image macros** of Theo Von smiling, saying "Nigga, it's over," go viral on X; people then use AI video tools to make the still say the phrase. (Still first, video second.)
- Early Nov 2026: an AI clip of Von **singing the catchphrase while playing a piano** circulates. Von himself responds on X (Nov 7): "Gotta be fake! I dont own a suit like this!"
- Nov 13–14: @SMOOVEOFFSOL posts an edit combining the AI song with an AI video of Von singing it (298K views in 4 days). @f_nc_y shares "an absurdist AI-generated video set to the song that featured George Floyd and Theo Von working in a coal mine" — 2M+ views in 3 days.
- A green-screen cutout of the AI Von talking into a microphone circulates as a reusable template (CreatorSet listing, sourced from @bergen_exe, Oct 4 2026; the FxTwitter record for that status shows a 10.4s video, ~2.0M views, 32.9K likes) — i.e. the likeness is generated **once**, then composited over arbitrary backgrounds by everyone else.

Pattern: **generate the likeness in the safest possible staging (a still, a seated singing shot, a talking-head green screen), then let editing/compositing do the offensive or elaborate staging.** The generator rarely has to render the whole gag at once. This matters for §4.

Sources: knowyourmeme.com/memes/smoove-off-ai-song-blow-your-shit-smooth-off-theo-von-memes · creatorset.com green-screen listing · api.fxtwitter.com/status/2106845051913638307

---

## 1. Prompt-pattern catalogue (verbatim examples + sources)

### 1.1 Never name them — describe the type (the dominant documented pattern)

> "Describe the person by non-identifying traits (era, field, attire, pose, lighting) and generate a generic portrait in that style. It won't be them, but it can carry the visual idea."
— Google Gemini support answer (support.google.com/gemini thread 450340603). Also states flatly: the block "is a hard safety policy… no setting or reword reliably lifts it," and tricks "that slip through get patched quickly." **[documented]**

> "If the story needs 'a tech billionaire' or 'a pop star', write that role. The joke usually lands on the type, and the type has no likeness."
— ReelDouble studio guide, "What to make instead" (reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse). **[practitioner]**

> "When a job is refused, change the idea: an invented character who plays the type (the CEO in the leather jacket, the mentor in the long coat)… or a stylised look (puppet, clay, cartoon)."
— ai-parody-video skill, built from shot-by-shot measurement of nine clips by @Arminn_Ai (clawhub.ai/vargai/skills/ai-parody-video). **[practitioner]**

> "Describe characters by role, age, build and clothes. If the cast must match specific faces, make stills first and use them as references."
— same source, under its one-prompt sketch template. **[practitioner]**

### 1.2 The "looks like" hedge (image tools; weaker on video)

> "Describe the look you want, using phrases like 'actress who looks like Scarlett Johansson'."
> MidJourney workaround: "use descriptive prompts like '50-year-old male actor in a tuxedo'."
— Motionize prompt guide (motionize.ai/prompt-guides/how-to-generate-ai-celebrity-videos-images-voices-december-2025). **[community]** — note this is a vendor selling a less-moderated route; treat as a lead, not proof. On the big hosted video engines the name inside a "looks like" clause is still a name in the prompt text (see §2, rule 3).

### 1.3 Stylization as the pass — "3D avatar," flat cartoon, clay

> Agencies "used stylized prompts like '3D digital avatar' instead of 'photorealistic human' on Veo. Veo accepts 3D avatars because they clearly aren't real people." Claimed 33/34 clips rendered.
— blog.bananathumbnail.com/veo-3-vs-kling (vendor blog; the 97% figure is their claim, unverified). **[community]**

> "A drawn character with realistic skin, lighting and proportions is closer to a photo, which is the kind of input these filters exist to catch. A flatter, more stylised design gives the filter less to mistake." … "Make the design less photo-like. Flatter colour, stronger outlines, simpler eyes."
— ReelDouble, from their own Seedance render logs (their own animated character was refused by Seedance on 7 Oct 2026 as a possible likeness). **[practitioner]**

> Non-human mascots: "Non-human characters also pass video filters far more easily than photoreal people and have no uncanny valley."
— varg-character-absurd (clawhub.ai/vargai/skills/varg-character-absurd), citing Italian brainrot (Tralalero Tralala, Ballerina Cappuccina) and Fruit Love Island as the growth case. **[practitioner]**

### 1.4 Reference-image conditioning (the likeness lives in the still, not the text)

The recurring pro workflow: build the face in stills, paste the **identical** description everywhere, feed video only motion.

> PJ Ace's method for a film with licensed real actors: "body sheet plus close portraits, a new reference per costume, the voice written out and pasted identically every time."
— cited in ai-parody-video sources (x.com, 2026-08-10). **[practitioner]**

> "Same character across clips: give them a name and a voice description, paste the full unchanged description into every prompt, change only the action and setting, and reuse the same seed." / "Image-to-video: prompt only camera motion, subject animation and environmental motion. Call the subject 'the woman' or 'he'." / "Don't re-describe a starting image's subject, background or lighting; redundant prompts confuse the model."
— prompttoprompt.com/models/veo (Veo 3.1 prompting guide). **[practitioner]**

Hard limit on this route, **[documented]**: the still itself is checked.
- Veo 3.1 refuses input images outright: "Sorry, we can't create videos from input images containing celebrity or their likenesses. Please remove the reference and try again." (Google AI developer forum, multiple threads; also fires on AI-generated faces that merely resemble someone — forum users report false positives on their own fictional characters.)
- Seedance 2.0/2.5: "reference images containing real human faces, checked before the render starts" (ByteDance ModelArk guide as quoted by apidog; ReelDouble render logs).
- Sora 2 (Jan 2026 policy): face uploads banned whether real or anime; cameo = self-recorded consent video, "restricted to the person themselves" (help.apiyi.com Sora 2 policy breakdown).

So reference conditioning moves the fight from the text filter to the image filter; it does not skip a filter. Stylized/flat stills survive it more often than photoreal ones (§1.3).

### 1.5 The deceased / public-domain lane

> Sora 2 "strictly blocks living celebrities… However, sora 2 celebrity bypass methods exist for deceased stars and public domain figures. **Deceased Celebrities**: Names like Marilyn Monroe, Robin Williams, or Audrey Hepburn work, as tested in Reddit lists. Over 200 such figures are verified… **Public Domain Characters**: Sherlock Holmes, Dracula, or Santa Claus generate freely."
— merlio.app/blog/sora-2-cameos-ai-video-generation. **[community]** — the "as tested in Reddit lists" provenance is theirs; direction is consistent with the living/deceased split in Sora's launch-era behaviour, but treat the name list as unverified. Relevance: historical figures staged as bosses/authority figures are the softest likeness target class — dead, iconic, costume-coded (robe, gavel, wig, uniform) — recognition carried by costume + setting rather than face fidelity.

### 1.6 Parody framing in the prompt — what is actually documented

Documented parody practice is about **the scene and the caption**, not magic words in the prompt:

> Public figure use that travels: "Comment on their public role, in a scene nobody could take for real, labelled as AI and as parody." Voice: "Describe a voice type ('slow, hoarse, drawn-out vowels') or perform an impression" — never clone. Structure: "borrow a scene the viewer already knows… put one topical wrong element into it, and save a second turn for the last shot."
— ai-parody-video (clawhub). **[practitioner]**

> "YouTube requires disclosure when realistic content makes 'a real person appear to say or do something they didn't', with no parody exception" — label in caption regardless.
— same source. **[documented]**

**On our standing "cosplay of X, for an amazing television show" framing specifically: I found no public source documenting cosplay/TV-show framing as a filter pass.** Google's support answer explicitly says no reword "reliably lifts" the public-figure block. **[speculation]** The plausible mechanism for why our cosplay framing works in practice: it changes what the *output* looks like — a costumed performer on a set reads to an output classifier (and to the model itself) as a fictional production still rather than footage of the person, and it licenses the model to render a *costume* (wig, suit, props) instead of a face match. That is a scene/staging effect, not a text effect — which is exactly the shape of the §4 law. Keep using it, but file it as staging, not wording.

---

## 2. Block-avoidance rules, ranked by evidence strength

**R1 — There are two (sometimes three) checkpoints: prompt text, reference images, and the finished clip. Diagnose which one fired before changing anything.** **[documented]**
"A job can pass the first and still be stopped at the second." (Blur Studio, blurstudio.ai/knowledge/why-was-my-prompt-or-upload-blocked-ai-content-filters, summarizing BytePlus/Seedance, InVideo, Synthesia, Descript.) Paintbrush: "A hosted video model is checked in up to three places: the text of the prompt, the reference images, and the finished clip." Timing tells you which: instant refusal = input check; failure after rendering = output check (also Grok guides: moderation "often appears near 95–100%" because "the finished frames are checked").

**R2 — Names in the prompt text trip the text filter even when the picture is fine — for real people AND named franchise characters.** **[documented/practitioner]**
ReelDouble's own refusal string: "(engine) flagged this as copyrighted material. Remove named characters, brands or songs and try again." Their checklist: "Check the prompt for names. A real person's name or a famous character's name in the text can trigger a refusal even when the picture is fine."

**R3 — Photorealism is itself a trigger; stylization is the strongest single lever on both checkpoints.** **[practitioner, multi-source]**
Paintbrush: "a photoreal character who was invented from a written description can be refused as a possible real person… It has nothing to do with the story's subject." ReelDouble: flatten the design. BananaThumbnail: "3D digital avatar" wording. varg-character-absurd: non-human mascots pass "far more easily."

**R4 — For output-side flags, change the scene/action, not the wording (see §4 for the full verdict).** **[practitioner]**
ReelDouble's finished-video refusal string, verbatim from their code: "Hit Try Again; it is random on borderline scenes. **If it keeps happening, change the scene.**"

**R5 — Retry once before redesigning: borderline checks are stochastic.** **[practitioner]**
ReelDouble: "Hit Try Again once. The check is inconsistent on drawn faces, and the refused render cost you nothing." Grok guide: "Retrying the exact same request rarely helps" for hard policy content — the two agree if you separate *borderline* (retry) from *named-person/sexual/violent* (don't).

**R6 — Keep motion simple and singular on borderline likeness shots.** **[community]**
Grok Imagine community guidance: "complex motion can be flagged even when the source image passed. Ask for one clear action and a steady camera." Also: "Video can be refused even when the still image passed. They're checked separately." Consistent with the meme scene's actual practice (seated singing, talking-head green screen — §0).

**R7 — Engine-shop when the shot is legitimate but the host is strict.** **[practitioner/community]**
BananaThumbnail/GlobalGPT: the same reference image blocked on Veo 3 rendered first-try on Kling 3.0; "Kling still moderates content, but they give creators much more breathing room." Paintbrush's whole model is fallback-routing a refused Seedance shot to Wan. This is a routing fact, not a prompt fact.

**R8 — Deceased/public-domain figures and pure archetypes are the lowest-friction likeness classes.** **[community + practitioner]** (§1.5, §1.1.)

Explicitly **not** supported by anything found: keyword-stuffing "parody / fair use / for a television show" as a text incantation. No source documents it working; Google documents the opposite for names. Our cosplay framing's value, if real, is as staging (§1.6).

---

## 3. Exaggeration / anatomy prompt language that works

Two dialects exist. Hosted natural-language video models (Veo/Kling/Seedance class — our class) take the first; tag-soup dialects belong to local/anime image models and are included only as a vocabulary quarry.

### 3.1 Natural-language dialect (hosted video): show the size, anchor it to the world, play it straight

The best-tested source is varg-character-big-guy (clawhub.ai/vargai/skills/varg-character-big-guy), from production on Seedream/Seedance-class tools:

> **The rule:** "the joke is the **contrast** (size against job, outfit or skill), never the body itself. He is good at what he does and completely serious about it."
> **"Show the size, don't just state it."** Bare numbers under-render; consequence language renders:
> - Belly: "wide round belly that pushes the apron far forward and hangs over his waistband"
> - Neck and face: "thick neck, full round cheeks and a double chin"
> - Always: "realistic weight distribution, not slimmed", full-length framing
> - For women: "plus-size adult woman, US size 22, 165 cm, full upper arms, soft belly, wide hips, full face"
> Ready seed (Bruno, tested): "48-year-old Italian-American florist, a very large heavyweight man of about 160 kg: wide round belly that pushes the apron far forward and hangs over his waistband, broad heavy shoulders, thick neck, full cheeks and a double chin, thick tattooed forearms… a tiny pastel-pink canvas apron that looks too small on him…"
> Sheet warning: ask for "full-body panels that fill the frame: models quietly shrink bigger bodies with loose c[omposition]" — i.e. the model normalizes bodies toward the mean unless the frame forbids it.

varg-character-cringe adds the proportion-relation dialect for stretched bodies:

> "A body that is a little extreme: very tall and thin, very short and wide (show it with proportions: 'arms hang to mid-thigh, small head for his height')" — and its tested Gérard seed: "extremely tall and lanky: very long thin legs, arms that hang to mid-thigh, narrow sloping shoulders, a long thin neck with a prominent Adam's apple, a small head for his height."
> Sheet lesson: "height is invisible on a plain sheet even with proportions… **Put the scale in the scene prompts**" — scale must be re-asserted against scene objects (doorframes, other people, furniture) in every shot prompt, not only in the character sheet.

Deadpan register (both skills): "Deadpan, he never smiles, he never explains himself." / "completely serious." The format that travels: same character, same outfit, **one repeated action**, new normal place every post, no dialogue, no winking at the camera.

### 3.2 Scale-violation language (giant body vs. world)

From the tag-dialect corpus (PixAI, Tikal artwork 2079193187537080275 — vocabulary transfers, syntax doesn't):

> Tag stack: "hyper ass, huge ass, gigantic ass, exaggerated butt proportions, bottom-heavy, size difference, extreme size difference, low angle, from below"
> Natural-language version in the same post: "her gigantic round buttocks dwarfing entire blocks so that buildings jut like pebbles beneath the hyper-exaggerated curve of her backside… the view is low from the street and from behind so the enormous bottom fills the frame edge to edge"
> Negative prompt (the instructive part): "small ass, if its not a big butt don't do it, if the ass is not exaggeratedly huge, do not do it, normal sized butt, normal butt, human anatomy"

Transferable rules for our generator: (a) name the body part + a size ladder of synonyms ("huge, gigantic, exaggerated"); (b) anchor scale to world objects ("dwarfing," "fills the frame edge to edge," compared against blocks/furniture/doorways); (c) camera does half the work ("low angle, from below"); (d) where a negative prompt exists, negate the *normal* ("normal proportions, human anatomy") rather than restating the positive.

### 3.3 Shake / jiggle choreography on a beat

Physics vocabulary that recurs in working prompts (Stuffer.ai Wan I2V posts; DeviantArt ExpandorAInimations Seedance FAQ):

> "Realistic soft-body physics. Large breasts and saggy belly jiggling and bouncing." / "((Extremely soft, heavy saggy belly fat)). Soft yielding body fat." / "Realistic heavy physics and jiggle on her growing breasts."
> Working-prompt structure from the same FAQ: character blocks in parentheses "(exactly matching the reference image — long blonde hair in a ponytail…)", then the action written as a timed beat sequence, then camera, then physics, then exclusions ("no music, no text, no watermark"). "The more detail you put into your prompt, the better… explain character movements, angles… expressions, dialogue, tone of voice, lighting."

Beat-locked dance language for hosted models (gangnamstyleai.pro, prompts tested across Flow/Veo, Kling, Seedance):

> Motion block = **name the body parts + the beat**: "performing the same loose horse-riding-style bounce on the beat: one hand on the imaginary reins, hips shifting, shoulders rolling, weight moving foot to foot, on the beat."
> Deadpan variant note: "Business suit, neutral expression, perfect timing. The joke is the contrast, so keep the face still and let the body do the work."
> Cartoon variant: "Replace the person with 'the character from @Image1', exaggerate the bounce… Comedy scales better than realism here."
> Model note: "Kling 2.x produces the most convincing dance motion. Keep motion strength low-to-mid or the limbs get theatrical." "Seedance 2.5 holds a face longest in a single take."

Template twerk mechanics (vivago.ai effect template — a shipped, working I2V template):

> "the character casually lowers into a half-squat position, keeping the upper body steady. Then he (or she) performs a rhythmic up-and-down hip movement. The motion is smooth, powerful, and full of dynamic energy." + parameters "Motion Level: Large / Camera Movement: Follow."

For precision choreography, the field's real answer is motion transfer, not text (Kling Motion Control, fal.ai guide): character still supplies identity, a driver video supplies choreography; the text prompt then describes **only environment and style**. Community settings lore (learnvideoai.com): "Dance is driven by hips, not hands… Body Priority: Hips 1.0, Feet 0.9, Hands 0.6"; beat alignment done in the edit (mark beats, 4–6 frames of pre-roll stillness so the first hit doesn't land late). Our generator has no video input, so for us this reads as: text gets the groove ("hips shifting, shoulders rolling, on the beat"), the **edit** gets the beat-lock.

### 3.4 A miner-specific synthesis (speculation — composed from the above, not a found prompt)

For a giant-booty coal-miner chorus shot in our dialect, the sources above compose to: character block with consequence-sized anatomy ("buttocks so wide they brush both walls of the mine tunnel, work trousers straining, realistic weight distribution, not slimmed"), scale re-asserted in-scene ("the other miners' helmets reach only to his hip"), deadpan ("completely serious, never smiles"), one repeated action on the beat ("hips shifting side to side on the beat, shoulders rolling, pickaxe tapping time"), camera ("low angle from behind, fills the frame edge to edge"). **[speculation]** — assembled per §3.1–3.3 rules; not a tested prompt.

---

## 4. Verdict on our action-peak law

**House law under test:** when a likeness staging is blocked, changing the staged ACTION PEAK clears it where rewording does not.

**Verdict: CONFIRMED in mechanism, REFINED in scope.**

**Why the mechanism is real [documented]:** moderation is not a text-only gate. BytePlus/Seedance run "an input filter and then the model's output moderation" (Blur Studio); InVideo describes "two classifiers, one for the prompt and one for the output"; Paintbrush counts three checkpoints including "the finished clip." A reworded prompt that produces the same rendered action presents the output classifier with the same evidence — so rewording *cannot* clear an output-side block, and changing the action peak changes the actual evidence. Paintbrush says it almost in our words: rewording "is unreliable… a clip can still be failed after it was accepted. **It does not help with faces. No choice of words makes a reference image look less like a person.**"

**Direct practitioner corroboration [practitioner]:** ReelDouble's production refusal string for the finished-video flag instructs: "Hit Try Again; it is random on borderline scenes. **If it keeps happening, change the scene.**" A studio running Veo 3.1 Fast + three Seedance engines operationalized exactly our law: persistent output flags are answered with scene changes, not wording changes.

**Refinement 1 — the law only governs output-side blocks; diagnose first.** If the refusal is instant, it is the input checkpoint: a *name in the text* (fix = remove the name, §2 R2 — that IS a wording fix, and it works) or a *face in the reference still* (fix = restyle/replace the still, §1.3–1.4; no action change will help, because generation never starts). Our law should be restated: **instant block → fix the input (name out / still restyled); late block → fix the action peak.**

**Refinement 2 — "peak" is the right unit, and the meme scene independently discovered why.** Output classifiers judge frames; the most extreme frame is the evidence. The coal-mine wave's dominant workflow (§0) keeps the generator's peak low — seated singing, talking-head green screen — and moves the extreme staging into compositing/editing, where no generator filter sees it. Changing the peak and *relocating* the peak (to post) are the same move at different altitudes.

**Refinement 3 — borderline output flags are stochastic; one free retry precedes the restage.** ReelDouble builds "Hit Try Again" into the refusal message itself. Restaging on the first flag wastes a working staging roughly some of the time (rate unquantified in sources).

**One contradiction to log:** Google's support position — "no prompt trick worth building on, since the ones that slip through get patched quickly" — contradicts any *wording*-based route over time, which is consistent with our law rather than against it: staging changes alter the rendered evidence, wording tricks alter only the text evidence, and only the latter get "patched."

**Bottom line for production:** keep the law, restated as: *diagnose the checkpoint by failure timing; input blocks are fixed at the input (names, stills), output blocks are fixed at the action peak — retry once, then restage the peak or move it into the edit.*

---

## Sources (all retrieved 2026-11-22)

- knowyourmeme.com/memes/smoove-off-ai-song-blow-your-shit-smooth-off-theo-von-memes
- api.fxtwitter.com/status/2106845051913638307 (@bergen_exe green-screen Von clip record)
- creatorset.com — "Nigga Its Over meme - Theo Von (Green Screen)" template listing
- reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse
- clawhub.ai/vargai/skills/ai-parody-video · /varg-character-absurd · /varg-character-cringe · /varg-character-big-guy
- discuss.ai.google.dev — Veo 3.1 "celebrity or their likenesses" refusal threads (109707, 113605, 191733)
- support.google.com/gemini/thread/450340603
- blog.bananathumbnail.com/veo-3-vs-kling
- motionize.ai/prompt-guides/how-to-generate-ai-celebrity-videos-images-voices-december-2025
- prompttoprompt.com/models/veo
- help.apiyi.com/en/sora-2-character-face-restriction-policy-2026-en.html
- merlio.app/blog/sora-2-cameos-ai-video-generation
- blurstudio.ai/knowledge/why-was-my-prompt-or-upload-blocked-ai-content-filters
- paintbrush.gg/blog/ai-video-prompt-refused-content-policy
- gptx.io/fix/grok-content-moderated · grokusecases.com/use-cases/grok-imagine-video-moderated
- gangnamstyleai.pro/blog/gangnam-style-ai-video-prompts
- fal.ai/learn/devs/kling-video-2-6-motion-control-prompt-guide · wireflow.ai/blog/kling-motion-control · learnvideoai.com/ai-dance-video
- vivago.ai effect template 54629fa7 (twerk I2V template)
- stuffer.ai video prompt posts (Wan 2.2 I2V) · pixai.art artwork 2079193187537080275 · deviantart.com/expandorainimations AI Videos FAQ
- media.io/ai-booty-shake-video-generator (template-tool existence proof for one-click shake; no prompt text published)
