# Exemplar-based Video Colorization with Long-term Spatiotemporal Dependency (arXiv:2303.15081)

Paper: "Exemplar-based Video Colorization with Long-term Spatiotemporal Dependency"
Authors: Siqi Chen, Xueming Li, Xianlin Zhang, Mingdao Wang, Yu Zhang, Jiatong Han, Yue Zhang — Beijing University of Posts and Telecommunications. Submitted 27 March 2023. [PUBLISHED]
Sources read: abstract page https://arxiv.org/abs/2303.15081 and full text https://arxiv.org/html/2303.15081v1 (method, implementation, experiments, failure cases).

## WHAT THIS IS

A research paper, not a product. It builds a neural network that colorizes a whole black-and-white video from **one color reference image**: you supply a single frame (or picture) with the colors you want, and the model copies those colors onto every grayscale frame, keeping them stable while things move. The stated application is old movie restoration. [PUBLISHED]

## THE USEFUL CONTENT

**How it works, in plain steps:**
1. The video stays in CIELAB color space — the grayscale frames already carry the brightness (L channel); the model only has to predict the color (ab channels) from the reference image.
2. A **Correspondence subnet** matches each part of each frame to the reference using ResNet-101 features, and warps the reference's colors onto the frame. It matches two ways at once — a "vanilla" head that matches by texture, and an "augmented" head that uses global, long-range information — and a later stage combines whichever head did better in each place.
3. **CNN-Transformer blocks** do the feature work: the CNN half keeps local texture and structure, the Transformer half relates distant parts of the frame, which is what stops color from washing out when an object changes shape or moves irregularly.
4. A **Linkage subnet** handles length: the video is processed in blocks of frames, and this part keeps a memory (an "information matrix") of previous blocks and attends to it while coloring the current block, so color stays continuous across the whole video instead of resetting every few frames.

**Training setup, for scale:** trained on 2,090 videos (DAVIS, FVI from YouTube-VOS, Videvo); clips up to 20 frames with the first frame as reference; frames at 384×216; optical flow from RAFT; one RTX 3090 GPU. [PUBLISHED]

**What it actually achieved** (Table 1 of the paper, against the previous best methods DeepExemplar and DeepRemaster):
- Best realism and accuracy scores on both test sets — DAVIS: FID 54.52 (vs DeepExemplar 57.50), PSNR 31.77 (vs 31.05); Videvo: FID 59.77 (vs 65.28), PSNR 30.50 (vs 29.96). [PUBLISHED]
- The visible win is in moving scenes: dancers, a boy riding past a changing graffiti wall, a jumping horse. Rival methods fade or break up exactly there; this one holds color. [PUBLISHED]
- An honest catch the authors state themselves: the methods with the *lowest* flicker score (warp error) got it partly by fading their colors — less color, less measurable flicker. Judging a video tool on a stability number alone rewards washed-out output. [PUBLISHED]
- Ablations: removing the linkage subnet leaves single frames just as good but makes the video flicker more; block size barely changes quality (fastest at 3–5 frames per block). [PUBLISHED]

**Where it fails — the paper's own two failure cases:**
1. **Look-alike objects that swap places** (identical carousel horses rotating into each other's positions) get matched to the wrong reference object and take each other's colors.
2. **An object that is not in the reference at all** (a police car entering the scene) has no color to copy and comes out poorly colored. [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- **The direct use is a look, not a generator**: colorizing black-and-white or desaturated footage where *you* pick the palette. The workflow it proves out is: hand-color (or generate) **one good reference frame**, then let propagation carry that exact palette across the shot — the reference frame is where the art direction lives. That fits archive footage, a black-and-white section that blooms into a chosen color scheme, or forcing a consistent palette onto footage that was shot/generated inconsistently.
- **The transferable lesson is bigger than colorization.** Any per-frame AI process applied to video — colorizing, stylizing, upscaling, relighting — fails in the same two places this paper names: fast irregular motion (fading, flicker, discontinuity) and objects that enter or swap. When evaluating any video tool, test it on the fastest, messiest movement in the piece, not on a calm shot; and expect trouble exactly when a new object enters frame or two similar objects cross.
- **A reference can only give what it contains.** If a character, prop, or costume color never appears in your reference frame, the propagation has nothing correct to copy. In practice: build the reference to include every important element in the shot, or expect the missing ones to come out wrong.
- **Distrust a single "temporal consistency" number** when comparing tools — per the paper's own note, a tool can score stable by being dull. Compare on moving scenes with your eyes, on color richness and stability together.

## FLAGS

- This is a 2023 research paper. The arXiv page links no official code release or usable product; nothing here can be downloaded and run as-is from the paper. A maker would use a product built on this kind of method (reference-guided colorization), not this exact model. [MEASURED — no code/product link on the abstract page]
- All results are the authors' own experiments on two test sets (DAVIS, Videvo) against 2019–2022-era baselines; "outperforms state of the art" is true as of the paper's comparisons, not a claim about today's tools. [PUBLISHED]
- The model was trained and tested at 384×216 resolution; the paper makes no claim about HD output quality. [PUBLISHED]
- Strong dependence on the reference image is the authors' own stated limitation, not a criticism added here. [PUBLISHED]
