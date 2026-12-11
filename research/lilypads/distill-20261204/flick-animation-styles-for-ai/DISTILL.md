# Flick — "Animation Styles for AI: 15 Looks, Real Prompts and Films"

Source: https://flick.art/blog/animation-styles-for-ai (Flick blog; author Bilguun Bayarkhuu, growth engineer at Flick) [PUBLISHED]

## WHAT THIS IS

A catalogue of 15 animation styles, each from a real film or tutorial made in Flick (Flick's AI film platform), with the filmmaker's own style prompt quoted. A "style" here is a short written description of the look — brush or line quality, shapes, shading, texture, palette — written once and pasted at the start of every prompt, or locked in with a Flick style preset or a Midjourney style reference (`--sref`) code [PUBLISHED]. The back half shows how one film, *Happy Souls Alive*, developed and held its hand-painted look.

## THE USEFUL CONTENT

The 15 styles, with the words that do the work (all quotes [PUBLISHED]):

1. **Hand-painted storybook** (*Happy Souls Alive*, Seedance 2.0) — "Painterly gouache texture with visible dry-brush strokes, flattened painterly perspective"; faces kept low-detail so they hold in motion; palettes "locked per location"; rule out "no jitter, no exaggerated performance." The same block opens 18 of the film's video prompts.
2. **Painted 2D, cel-shaded characters** (*Duro*, Seedance 2.5) — "animated on twos at 12 frames per second," "visible line jitter and boil," "not vector-clean, not stiff," "no 3D render, no CGI smoothness, no motion blur, no literal camera lens vocabulary."
3. **Flat pastel cartoon** (*Mila & Sasa*, Nano Banana 2 stills, Seedance 2.0 motion) — signature line: "Outlines only at joints and where different colors meet." The character sheet fixes the palette, so video prompts shrink to "Keep the flat 2D pastel cartoon style."
4. **90s anime** (*Obsession x Perfect Blue*, Nano Banana 2) — "flat anime cel shading," "grainy late 90s film texture," "analog VHS softness." A too-modern frame was fixed with a second "Regrade and restyle" edit prompt.
5. **Pixar-style 3D** (*Battery Boy*, Seedance 2.5) — "appealing rounded forms… tactile fabrics, weathered metal, physically convincing toy motion… restrained squash-and-stretch… exceptionally readable faces." Opening line also bans music: "no music, native SFX only."
6. **Hand-drawn watercolor** (*The Little Fox's Dream*, Midjourney) — "hand-drawn watercolor style," "soft animation lighting," "ethereal atmosphere," "gentle motion blur." One prompt variation became the film's most-used reference (13 generations).
7. **Two-tone woodcut** (*In Our Time*, Seedance Pro) — "woodcut-like linework," "strict two-tone palette of deep desaturated blue and off-white" (naming both colors keeps a third out), plus "same composition and style as the source image… no new details, no change in lighting."
8. **Ink wash** (Jaime Yao) — "hand-drawn European animation style with blue-gray ink washes, delicate pen lines, and subtle paper texture." He pastes the full style text into Flick's agent memory so it lands in every still prompt.
9. **Construction-paper cutout** (*Embedding Valley*, Seedance 2.0) — "construction-paper animation throughout. Keep all character movement simple, restrained, and cutout-like"; edits repeat "cut-paper edges," "simplified shape language."
10. **Paper stop motion** (*Boxing at the Opera*, Seedance 2.5) — one line: "aesthetic stop motion video of paper strips being woven into the image. aesthetic film grain physical media." Flick's tip: name the material (felt, clay, paper).
11. **Miniature diorama** (*The Herder*, Seedance 1.5 Pro) — "miniature diorama / tilt-shift macro look, shallow DOF, warm late-afternoon haze." Extras must be prompted as figurines ("not realistic humans"); life-size ones were shrunk in edits to 4–5 heads tall.
12. **Hand-painted wooden figurine** (*Guard*, Nano Banana Pro) — "carved miniature officer figurine," "hand-painted wooden miniature style"; hold it by naming every feature to keep, plus "Do not change his age, expression or style; do not repaint his face."
13. **Traditional 2D via preset** (*To My Grandma*, Midjourney + Flick preset, Seedance 2.5) — no style words in the prompt at all ("grandma and a little girl are walking together"); video prompts add only "keep visual style." Flick's docs warn: "Avoid conflicting style descriptions" when a style is pinned.
14. **Painted anime via `--sref`** (*Mouse Chef*, Midjourney) — code `--sref 541394247` carries the whole look; the scene prompt is just "a chill afternoon." The motion prompt asks for "really exaggerated, cartoony motion."
15. **Classic 2D cartoon via `--sref`** (*Merry Christmas Lofi*, Midjourney) — one reused code, `--sref 1595834906`, on every prompt; scene lines stay loose ("dancing in Merry Christmas!").

**Two ways to hold a style** [PUBLISHED]: styles 1–12 write the look in words and repeat the block verbatim at the start of every prompt; styles 13–15 keep prompts to a few plain words and let a preset or code carry the look. Either way: decide the style before making anything, and never describe it differently from shot to shot.

**How *Happy Souls Alive* found its style** (8 steps) [PUBLISHED]: (1) Start from reference images, not a prompt — the director gave Claude her references and story and asked it to describe the brush work, shapes, shading and texture, then turn that into one reusable style prompt. (2) Test in Midjourney with motion in mind; drop versions with dense wall textures that might drift once animated; keep "visible dry brush strokes, simplified shapes, and minimal facial detail." (3) Approved images go in a Midjourney mood board used for every new character and place; save the text too. (4) Make character sheets in the style ("Create front, side and back views of this character. Keep the face, hairstyle and costume identical"); the first character's sheet becomes the style reference for the next. (5) Give hard details their own reference: a garment pierced by an arrow got a separate prop image, and the video prompt says clothing comes from the prop image, face from the character sheet. (6) Block the shot in 3D (cubes and a figure in Flick's 3D Stage) — only the framing carries into the painted image, plus a recorded orbit move with set duration, direction and distance. (7) Generate, telling each reference its job: the painted image controls design, costume, lighting and style; the 3D video controls only the camera path ("one smooth clockwise orbit, keeping a steady speed and the same distance from the characters for the full 10 seconds"). (8) Hide cuts where set pillars pass in front of the camera, so clips read as one continuous move.

**Model split across the 14 films** [PUBLISHED]: Midjourney for finding/testing a look; Nano Banana and GPT Image for character sheets and style-keeping edits; Seedance 2.0/2.5 for most motion.

## WHAT IT MEANS FOR MAKING

- A style is a fixed block (or fixed code/preset), written once and repeated verbatim, never rephrased per shot. The load-bearing words are concrete and physical: medium (gouache, woodcut, construction paper), surface (dry-brush strokes, line boil, paper grain), an explicit palette — sometimes just two named colors — and one or two "rule out" negatives. Motion behavior can live in the style block too ("animated on twos," "cutout-like" movement).
- Test styles as stills first and judge by whether they survive motion: simple faces and low detail hold; dense texture drifts. The page's closing line: "Every look you settle before you animate saves video rerolls" [PUBLISHED].
- Split references by job: character sheet for the face, prop image for a hard-to-describe object, blocked 3D view for framing and camera path only.
- If a look can't be put into words, a preset or `--sref` code can carry it — but then the prompt must not also describe a style, or the two fight [INFERRED from Flick's own warning].

## FLAGS

- This is Flick's own blog promoting Flick: every entry ends in a "Try this preset in Flick" link, and the page closes with a signup offer (100 free credits, 100 more every Monday) [PUBLISHED]. Preset names and "Try" links are marketing, not neutral recommendations.
- The credit/time table (e.g. Seedance 2.5 with references ≈ 550 credits, ≈ 6 min) is Flick's own platform data ("Flick data, successful generations in the last 90 days, October 2026") [PUBLISHED] — a vendor claim, not independently verified.
- The claim that *Happy Souls Alive* "won best AI film at the New York Focus Independent Film Festival 2026" is the director's statement as reported by Flick [PUBLISHED]; not independently verified.
- Style 8's wording is the filmmaker's spoken description from a YouTube video, not his pasted prompt — the page itself notes this [PUBLISHED].
- The quoted prompts are excerpts (elided with "…" in the original): the working core of each prompt, not the complete text [MEASURED — visible in the fetched page].
