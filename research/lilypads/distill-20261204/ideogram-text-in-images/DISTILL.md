# Distill: Ideogram — Text in Images (official prompting guide)

## WHAT THIS IS

Ideogram's own documentation page on getting words rendered inside generated images: posters, book covers, thumbnails, signs, labels, embroidery, painted walls. It covers how to word the prompt, how to describe the lettering style, how to handle several text blocks in one image, the stated limits, and how to repair misspelled text afterwards in Ideogram Studio. Everything below is from that page [PUBLISHED].

## THE USEFUL CONTENT

**The core rule: quote the exact words.** Anything inside quotation marks in the prompt is text to render. Keep the spelling and capitals exactly as they should appear [PUBLISHED].

Five working rules for the prompt itself [PUBLISHED]:

1. **Quote the exact words** — quotation marks are the signal that text follows.
2. **Mention the text early** — text named near the start of the prompt comes out more reliably than text added at the end.
3. **Say where it appears** — give the words a location, e.g. "Painted across the mural behind the artist" or "curving along the bottom."
4. **Keep it short** — each extra word raises the odds of a typo or a dropped letter; short phrases work best.
5. **Keep the scene simple** — a busy scene leaves less room for clean lettering.

Worked examples from the page, verbatim [PUBLISHED]:

- `A risograph poster pasted on a sunlit brick wall with text that reads: "Everything you can imagine is real. – Pablo Picasso"` — the prompt names the text and where it goes; the model chooses layout and lettering.
- `On the wall behind the artist, the phrase "Inspire Daily" is painted in large brush strokes across a mural, at the back of a vibrant and creative studio.`
- `A vintage poster design with the words "Ride Free" curving along the bottom in retro lettering, featuring a smiling woman on a bicycle on a countryside road.`

**Two ways text can exist in the scene** [PUBLISHED]:

- *Text on an object* — the words sit on something: a cap "embroidered with the team's name, 'Red Panda,' displayed boldly in white bold script font below the sleek red panda design."
- *Text formed by objects* — the scene itself spells the word: "A splash of milk comes out of the glass, forming the word 'Milk' in a swirly manner just above the glass."

**Describe lettering by weight, shape and mood — not by font name.** The guide says to describe how the letters look rather than relying on a font name to reproduce a particular font file. Its style vocabulary, shown on the word "Welcome": "bold sans-serif", "ultra thin sans-serif", "serif", "thin rounded bauhaus style", "thin and refined formal script … with flourishes", "an elongated and artistic 1960's hippie-style". Colour and ground are stated plainly too: "in deep forest green on a warm cream background." If you leave the style out, the model picks one that suits the scene [PUBLISHED].

**Several blocks of text:** give each block its own words, style and place, and describe them in reading order, top of the image down [PUBLISHED]. Verbatim example:

> "A vintage jazz poster. At the top, the headline 'BLUE NOTE SESSIONS' in large gold serif capitals. Below the trumpeter, 'Live jazz every Saturday night' in off-white italic serif. At the bottom, 'THE VELVET ROOM' in small gold sans-serif capitals."

**Structured alternative:** on Ideogram 4.5 and 4.0 you can use a JSON prompt where each text element gets its own `text`, `desc` (how it looks), `color_palette` and `bbox`. The page stresses these only guide the composition — you still inspect the placement and spelling [PUBLISHED].

**Stated limits** [PUBLISHED]: titles and short blocks work well; body copy and full documents should be added later in a design tool. English renders most accurately; non-Latin scripts and accented letters can come out wrong or not at all.

**Fixing a misspelling, in the page's order** [PUBLISHED]: (1) generate again — each run gives the text another chance; (2) swap long or unusual words for shorter ones; (3) fix only the text in Studio so the rest of the image stays the same. Practical inversion: it is often easier to keep an image whose text is right and fix the scene around it than the other way around. In Studio, "Layerize text" turns baked-in text into editable layers you can retype, move or restyle; failing that, use AI edit ("change the sign to read Open Daily") or Select area (paint over the wrong word and say what it should read — needs a paid plan). Detection is not guaranteed for every decorative or distorted word.

**Generated lettering vs. editable text layer** [PUBLISHED]: use generated lettering when the words should belong to the scene (a sign, embroidery, a painted wall); use a Studio text layer when the exact wording, font, size or placement must stay editable — in a text layer you pick a real font and edit the wording directly.

## WHAT IT MEANS FOR MAKING

- Treat quotation marks as a hard contract: the exact string inside them is the deliverable, so proofread the prompt, not just the output. Capitalisation in the prompt is capitalisation in the image.
- Front-load the words. If a title matters, it goes in the first sentence of the prompt, with its location attached, before scene decoration piles up.
- Budget words like money: one short phrase per surface. A poster with a headline, a sub-line and a venue name is three separate blocks, each with its own position and style, listed top to bottom.
- Specify lettering the way you'd brief a sign painter — weight, shape, era, mood, colour — instead of naming fonts. "Thin rounded Bauhaus" is an instruction the model can act on; a trademarked font name is not.
- Plan the fix loop in advance: expect a typo rate, re-roll first, shorten problem words second, then reach for layer/edit tools. When one generation nails the lettering but the scene is off, keep it and repair the scene — correct text is the scarcer asset.
- For wording that must stay exact and revisable (titles, credits), generated lettering is the wrong tool; that text belongs in an editable layer or a post-production pass.

## FLAGS

- This is the vendor's own guide: its reliability claims ("text named near the start comes out more reliably") are Ideogram's assertions about its own models [PUBLISHED], not independently measured results.
- The JSON-prompt fields (`text`, `desc`, `color_palette`, `bbox`) are stated to apply to Ideogram 4.5 and 4.0 specifically; behaviour on other versions or other generators is not covered by the page [PUBLISHED].
- Select area, one of the three repair routes, requires a paid plan [PUBLISHED] — a pricing/plan claim that can change.
- The techniques are described for Ideogram's image models. The general shape (quote it, place it, keep it short, describe the lettering) is likely portable to other text-capable image generators, but that transfer is not tested here [INFERRED].
