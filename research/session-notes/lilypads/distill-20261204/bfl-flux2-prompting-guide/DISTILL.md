# Distill — Black Forest Labs FLUX.2 Prompting Guide

Source: https://docs.bfl.ml/guides/prompting_guide_flux2 (fetched 2026-12-05, text saved as page.txt in this folder)

## WHAT THIS IS

Black Forest Labs' official prompting guide for FLUX.2 [pro] and [max], their image generation models. It is a primary source: the exact prompt structure, syntax tricks, and parameter values the maker itself prescribes. Everything below is [PUBLISHED] by BFL unless tagged otherwise.

## THE USEFUL CONTENT

**The core structure.** Every prompt follows **Subject + Action + Style + Context**: the main focus, what it is doing or its pose, the artistic approach or medium, then setting, lighting, time, and mood. Word order matters — the model pays more attention to what comes first. The prescribed priority order is: main subject → key action → critical style → essential context → secondary details.

**Prompt length.** Short prompts of 10–30 words are for quick concepts and style exploration; 30–80 words is "usually ideal for most projects"; 80+ words is for complex scenes needing detailed specification.

**Photorealism by naming gear and eras.** Instead of describing a look abstractly, name the camera, film, or era. The guide's own descriptor strings:

- Modern Digital: "shot on Sony A7IV, clean sharp, high dynamic range"
- 2000s Digicam: "early digital camera, slight noise, flash photography, candid, 2000s digicam style"
- 80s Vintage: "film grain, warm color cast, soft focus, 80s vintage photo"
- Analog Film: "shot on Kodak Portra 400, natural grain, organic colors"

For camera and lens simulation generally, the pattern is `shot on [camera], [lens], [settings]` — be specific about settings (the guide's long multi-reference example uses "35mm spherical lens at f/5.6" and "Dappled forest light at 1/125").

**Text inside images.** Put the literal text in quotation marks and describe it as an object in the scene: "The text 'OPEN' appears in red neon letters above the door." Also specify placement relative to other elements, a style phrase ("elegant serif typography", "bold industrial lettering", "handwritten script"), a size phrase ("large headline text", "small body copy", "medium subheading"), and a hex code for the text color: "The logo text 'ACME' in color #FF5733".

**Hex color control.** Signal a hex code with a keyword like "color" or "hex" in front of it (`color #FF5733`, `Apple: #0047AB`). Gradients take a start and end: "Gradient start: #02eb3c", "Gradient end: #edfa3c". This is the mechanism for exact, repeatable colors instead of color words.

**JSON structured prompts.** For complex scenes, production workflows, and automation, FLUX.2 accepts a JSON prompt (`{"scene": "...", "style": "..."}`). Each subject gets a `type`, a `description` with explicit color specification, a `position`, and `color_match: "exact"` — so a product can be broken into components with an exact hex per part. BFL says natural language and JSON are understood equally well; JSON wins when you need to iterate on one element independently, natural language wins for quick exploration and simple single-subject scenes.

**Multi-reference editing.** You can feed several reference images and combine them — clothing into outfits, furniture into rooms, products into composite scenes, and character identity across variations. Reference limits: [pro] 8, [flex] 10, [dev] about 6. The guide's worked example combines 8 references (clothing, accessories, style elements) into one fashion editorial shot, driven by a long prompt that stacks film stock, lens, subject placement, background detail, light behavior, and named photographer references (Thomas Struth, Candida Höfer) at the end.

**Character consistency for sequential art.** For comics and panels: define the character in detail once, keep that description the same across panels, and generate each panel separately.

**Prompt upsampling.** FLUX.2 has a `prompt_upsampling` parameter that automatically expands a short prompt into a richer one — for quick iterations and exploring variations when you have a concept but not a crafted prompt.

**Size and parameter limits.** Aspect ratios 1:1, 16:9, 9:16, 4:3, 21:9. Output dimensions must be multiples of 16; minimum 64×64; maximum 4MP (e.g. 2048×2048), with up to 2MP recommended for most uses. On [flex]: `guidance: 4.5` (range 1.5–10) for prompt adherence, `steps: 50` maximum, and `seed` (e.g. `seed: 42`) for reproducible results.

**Other capabilities stated.** Prompts can be written in languages other than English (French, Thai, Korean are the examples) for more culturally authentic results. Infographics work from a single natural-language brief that names the title, the number of sections, the icon use, and a hex color scheme.

## WHAT IT MEANS FOR MAKING

- Front-load every prompt. If the character is the point, the character is the first words; style and setting never lead.
- Keep one fixed character description block and paste it unchanged into every prompt for that character — that is the guide's whole consistency method for panels, and it transfers directly to keyframes for video shots.
- Replace color words with hex codes for anything that must match across images (a character's jacket, a product, a brand color). "Red" drifts; #E91E63 does not.
- For photoreal looks, spend words on camera, film stock, and light behavior rather than on adjectives like "realistic" or "high quality" — the guide never uses quality adjectives; it names gear and eras.
- Use JSON prompts when a scene is built by a pipeline or needs one element changed at a time; use plain language when exploring.
- Generate in the delivery aspect ratio from the start (9:16 for vertical video keyframes), sized in multiples of 16, and stay at or under 2MP unless the shot needs more.

## FLAGS

- The fetched text extraction did not include the expanded content of some interactive sections: the four worked examples under Prompt Structure, the detail under Camera and Lens Simulation, the Base Schema under JSON Structured Prompting, and the Best Practices Summary. Their headings and surrounding text are captured in page.txt; the missing example text was not filled in from any other source.
- Guidance and steps values are marked [flex]-only in the guide's own quick reference; the page title covers [pro] and [max], so not every parameter listed applies to every FLUX.2 variant.
- All effectiveness claims ("usually ideal", "precise control", "understands both formats equally well") are the vendor's own statements [PUBLISHED], not independently tested here.
