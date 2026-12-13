# Distill — Flick: "How to Make AI Movies with 3D Blocking: Data From 9 Films" (recovered page for the Jaime Yao / "A Proper Introduction" entry)

Recovered source: https://flick.art/blog/how-to-make-ai-movies — full text saved as page.txt in this folder. The queue entry's recorded URL was truncated to "https://flick.art/blog/h…".

## WHAT THIS IS

The registry entry (ledger #99/#100) logged two links for Jaime Yao's film "A Proper Introduction": the tools page https://flick.art/tools/ai-film-generator and a blog URL truncated in the ledger to "https://flick.art/blog/h…", the rest never captured [PUBLISHED — the registry note itself says the blog URL was truncated as recorded].

The page distilled here is Flick's blog article "How to Make AI Movies with 3D Blocking: Data From 9 Films" by Bilguun Bayarkhuu (a Flick growth engineer), Oct 2026 [PUBLISHED]. It was found by listing every current Flick blog post from Flick's own blog sitemap (https://flick.art/blog/sitemap.xml), cross-checked with web search and the Internet Archive CDX index of flick.art/blog/* [MEASURED — this distill's recovery work]. Three pointers: (1) its slug starts with "h", the one surviving letter [MEASURED]; (2) "A Proper Introduction" is one of its nine case films and its method section is built on Jaime Yao's own tutorial ("Featured tutorial: Jaime Yao") [PUBLISHED]; (3) the film's own Flick page says "Jaime's blog post explains that the Blender screenshots looked synthetic… so he reduced them to simple sketches first" — and this article carries the same point in nearly the same words: "Jaime found Blender screenshots came out looking synthetic, which is why A Proper Introduction went through sketches first" [PUBLISHED]. Confidence: good, not certain — see FLAGS.

## THE USEFUL CONTENT

A six-step method for making a short AI film, each step evidenced by prompt counts from nine finished films' public workflows [PUBLISHED — all counts are Flick's own canvas data]:

**The cost shape.** Median 84 generations per finished minute — from 21 for a simple narrated film to 194 for "A Proper Introduction", where every shot was sketched first. About 5.5 seconds of video generated per second on screen; 72% of all generations were stills, because a video take with references costs roughly 10–60× an image take. So each frame is settled as a still before motion is paid for.

**Step 1 — Timed beats before generating anything.** A beat is one moment the audience has to see, in order, with a rough length. The Herder was planned as 11 timed beats in a canvas note that doubled as the shot list. Flick Academy's rule: three beats per scene (Before, Turn, After), each a visible action.

**Step 2 — One look, repeated word for word.** The Herder's line — "Miniature diorama / tilt-shift macro cinematic look, shallow DOF" — opens 196 of its 254 video prompts; Jaime picked that look partly because small AI inconsistencies get lost in the blur. From his prompt cheat sheet: "replace vague style words with visible instructions" — name texture, light and palette instead of writing "cinematic".

**Step 3 — A reference sheet for every character, set and key prop.** Built once, reused everywhere: the "A Proper Introduction" knight sheet was a reference in 167 generations, the film's most-used image, and its cardboard-box prop got its own sheet (every side, plus size and material notes). Habits: build sheets from frames of early test clips so they match what the video model already produces; generate each sheet on two models and keep the better; extend a sheet (face → waist-up → full body) rather than redrawing it.

**Step 4 — When a prompt can't place the camera or the actors, block the shot in 3D.** In Flick's 3D Stage the agent builds a rough set from one image, one coloured stand-in stands for each character, and the shot is judged from the camera's own preview. Moves are timed on a timeline (a 3D animatic) before any video exists, and the camera move can be filmed with your phone — a QR code puts the phone inside the scene, so the handheld shake is really performed. The governing rule: each reference gets one job — images control faces, costumes, set and light; "the 3D video is only for camera movement" (Simay Ezer Pekcan). Jaime always tries prompting first and blocks in 3D only when camera path or positions keep missing — one In 'twixt Vows shot needed the camera to turn exactly 90 degrees.

**Step 5 — Animate finished stills; say what each reference controls.** Video prompts name each reference's job (183 of In 'twixt Vows' 263 kept prompts tie each character to their sheet with an "appearance match" line), then set the camera, then describe one action at a time. In "A Proper Introduction", 191 of 206 kept video prompts open with the camera (handheld or locked) and 163 ask for no background music. Shots are joined with first/last frame pairs — 44 of The Herder's clips were generated between a first and a last frame.

**Step 6 — Sound and cut.** Record voices before the video when there is dialogue, and pass the voice clips to the video model as references (Embedding Valley passed 15 ElevenLabs v3 clips to Seedance this way). Assemble a rough cut early; drop a shot that doesn't help the story even if it was expensive.

**"A Proper Introduction" in the article's numbers** [PUBLISHED]: 5:45 runtime; 897 image and 217 video generations; 32 minutes of video generated; top models Nano Banana Pro and Kling O3 Pro; about 70 shots blocked in Blender and redrawn as sketches because the raw screenshots looked synthetic.

## WHAT IT MEANS FOR MAKING

- The budget logic transfers to any toolset: stills are cheap, video is 10–60× dearer, so consistency problems (face, costume, set, camera position) get settled in a still or a blocking pass before a single video take is paid for [INFERRED from the article's cost data].
- Consistency is a system, not a prompt trick: one look line repeated word for word + a sheet for every character and key prop + a line in every video prompt stating what each reference controls [PUBLISHED as the nine films' shared practice].
- Blocking — sketch, layout or 3D — is the general fix for camera geometry; it controls only camera path, timing and positions while the generated images control everything else, and the two never swap jobs. Timed beats written first double as the shot list and prevent generating good-looking shots that have no place in the film [PUBLISHED].

## FLAGS

- **Identification is probable, not proven.** The truncated URL preserves only "h". Rivals found and rejected: https://flick.art/blog/blender-ai-filmmaking is Jaime's own authored guide to this exact pipeline, but its slug starts with "b", contradicting the surviving letter; https://flick.art/blog/how-to-storyboard is built heavily on this film and repeats the synthetic-screenshots point, but is a general guide by a different author; https://flick.art/blog/how-i-made-a-viking-film-with-ai is Jaime's and starts with "h", but covers a different film (Ulysses) and never mentions "A Proper Introduction" [MEASURED — byline and content checks for this distill].
- **This same URL is also queue item 39.** The registry cites it in full for Simay Ezer Pekcan's "Happy Souls Alive" (ledger #101/#102), and the article does cover her film (her shot is the worked example of the 3D-animatic section) — one article serving two film entries matches the registry's own behaviour, since it also cites animation-styles-for-ai under two films [PUBLISHED — registry]. If item 41 was meant to be a page distinct from item 39, this identification should be revisited.
- Vendor article: the workflow ends in Flick-only features (3D Stage, Omni Reference, the Flick agent) and Flick credit pricing; the generation counts are Flick's counts of its own users' public canvases [PUBLISHED], not independently audited.
