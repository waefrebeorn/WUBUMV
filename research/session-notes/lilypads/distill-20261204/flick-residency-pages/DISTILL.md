# Distill — Flick: "Behind 'The Herder': When Rain Has a Job" (recovered page for the truncated "residency pages" entry)

Recovered source: https://flick.art/blog/behind-the-herder — full text saved as page.txt in this folder. The queue entry's recorded URL was truncated to "https://flick.art/blog/…"; how this page was chosen, and how sure that choice is, is covered in WHAT THIS IS and FLAGS.

## WHAT THIS IS

The registry entry for Dr. Dreams' "Catch Out" (ledger #92/#94) also noted "https://flick.art/blog/… residency pages" — a Flick blog address truncated so completely that nothing after "blog/" survived [PUBLISHED — registry]. No exact recovery is possible from that record alone, so this distill recovered the best-supported distinct page instead: every current Flick blog post was listed from Flick's own blog sitemap (https://flick.art/blog/sitemap.xml), the Internet Archive CDX index of flick.art/blog/* was pulled (79 archived URLs), and the results were cross-checked by web search [MEASURED — this distill's recovery work]. Those routes show Flick runs a "Behind <film>" blog series of first-person case studies of its team and residency films [MEASURED].

The page distilled here is "Behind 'The Herder': When Rain Has a Job" (published 2026-03-10) [PUBLISHED], the case study of The Herder by Jaime Yao. It was chosen because The Herder is a confirmed Flick Residency film — its Flick film page announces "Flick Residency Films Premiere at Cinequest Film Festival" and links directly to this post as its behind-the-scenes page ("See behind the scene: https://flick.art/blog/behind-the-herder") [PUBLISHED] — and because it is distinct from the page already covered by the ai-music-visualizer entry (the Catch Out film), as required. Certainty: a best-fit recovery, not a proven identification — see FLAGS.

## THE USEFUL CONTENT

The post is the filmmaker's own account of making The Herder, a short about a man whose job is stopping the rain [PUBLISHED — the post is written in the first person; Flick's film page credits the film to Jaime Yao]:

**The premise is a one-line "what if".** Watching La Luna and El Empleo on a rainy Los Angeles day led to: rain is something we never negotiate with — "what if rain doesn't simply happen? What if there's a job up there — ordinary, tiring, unromantic — that makes the rain stop when it's time?" The hero is "not a hero, not a wizard — just a worker whose craft becomes invisible the moment it works." The film was planned up front as a timed shot list (the post shows it running from a 0:45 title card to a 2:10 "Bilbo peek moment", covering safety prep, the ladder climb and entering the clouds).

**The look is chosen to hide the tool's weaknesses.** The visual language is miniature macro photography — the tilt-shift feel of a world sharp in one slice and melted away elsewhere. It sells physical labor through tiny textures (wet wood grain, rope fibres, water beading on metal), simplifies the background so no world-building explanation is needed, and — stated plainly — "plays nicely with an AI pipeline: small inconsistencies get absorbed into bokeh and haze, while the important things stay readable and controlled."

**Era as a plausibility device.** The world is "modern Europe" (roughly 1800s–early 1900s): close enough that coats, tools and street life feel practical, far enough that a strange job can hide in plain sight. Craft materials — leather straps, iron hardware, heavy wool — make the cloud herder read as a tradesman, not a fantasy character.

**Character states live on the turnaround sheets.** He drew multiple front/side/back sheets of the herder in different states — with hat, without hat, with umbrella, hands free, wet coat, gear shifting — so that when the film cuts fast, "his silhouette and proportions stay readable, and the audience never has to wonder if it's a different guy." The point of the extra sheets is continuity across states, not just design.

**The working method ("factory mode").** Start in Midjourney to get a base frame — just enough character description to lock the vibe and lighting, deliberately not finalising the protagonist there. Then use Nano Banana to swap in the designed character from the turnaround sheets, so the front/side/back silhouette stays stable across shots. Flick's canvas is the board that keeps base images, variants, swaps and in-betweens organised.

**First frame / last frame pairs.** To control motion and story direction, generate the end state first, then build the start state by editing that same frame — or the reverse. His example: the version with the protagonist became the last frame, an empty plate became the first frame, and the video model bridged them so the herder "emerges" out of the cloud.

**Keep the wrong image with the right feeling.** The favourite shot started as a failure: a flat cotton ground, fog, and a ladder stuck into it — no destination, "more like an awkward object in an empty field" — but the atmosphere (soft whiteout, scale, silence) was perfect. Instead of discarding it, he flipped the frame in Photoshop, and the same elements suddenly read as an ascent. From there it was careful Nano Banana iteration: lock the framing, refine the ladder, control the fog, protect the negative space, keep the figure's movement minimal and believable.

Numbers from the film's public workflow breakdown on its Flick page, fetched alongside the post [PUBLISHED — Flick's film-page data]: 364 image and 254 video generations for a 4:27 film; the miniature look line appears in 196 of the 254 video prompts; 44 clips were made from first/last frame pairs; animation was mostly Kling 3.0 Pro (125 clips) and Seedance Pro (114).

## WHAT IT MEANS FOR MAKING

- Choose the look partly for what it conceals: a shallow-focus, hazy style is not just an aesthetic here, it is the mechanism that absorbs model inconsistencies while keeping the story-carrying details (hands, tools, ladder) readable [PUBLISHED as the maker's stated reasoning].
- Character continuity across changing states (wet coat, hat on/off, carrying gear) is solved on the reference sheets before production, not patched shot by shot [PUBLISHED].
- First frame / last frame pairs are a general control technique for entrances and transformations: fix both ends as stills and let the video model supply only the motion between them [PUBLISHED].
- A failed generation with the right mood is raw material, not waste — flipping and iterating it produced the film's best shot. The maker's own summary of his process: start from a feeling and an image, wrap story around it later, and accept that "the workflow wasn't one big magic button — it was a lot of small decisions" [PUBLISHED].

## FLAGS

- **Identification is a best fit, not a proof.** The truncated record names no slug at all, so no recovery route can establish which residency page was originally logged. Other residency case studies in the same series exist — behind-happy-souls-alive, behind-exhibit, behind-forever-yours, behind-honey-i-am-home, behind-the-last-stop, behind-tired-eyes, echoes-of-the-sun, rebuild-tehran-with-ai, how-witch-came-to-life — and any of them could have been the logged page [MEASURED — blog sitemap and CDX listings]. behind-the-herder was picked because The Herder's residency status and the film page's direct "behind the scene" link to this post are documented, and because it is not the Catch Out material already distilled under the ai-music-visualizer entry.
- Vendor context: this is Flick's own blog showcasing a film made in Flick, and the post says so warmly ("Flick.art became the glue for this whole mess") [PUBLISHED]. The generation counts are Flick's published canvas data, not independently verified.
- The post names no author in its text; attribution to Jaime Yao comes from The Herder's Flick film page and Flick's other guides, which credit the film to him [PUBLISHED there].
- Two different Jaime Yao films have Flick case-study coverage that should not be conflated: The Herder (this post) and "A Proper Introduction" (handled in the separate flick-jaime-yao-proper-introduction distill).
