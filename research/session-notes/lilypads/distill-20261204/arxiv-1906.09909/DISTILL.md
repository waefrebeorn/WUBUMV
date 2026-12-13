# Distill — Deep Exemplar-based Video Colorization

## WHAT THIS IS

"Deep Exemplar-based Video Colorization" by Bo Zhang, Mingming He, Jing Liao, Pedro V. Sander, Lu Yuan, Amine Bermak, and Dong Chen (HKUST, City University of Hong Kong, Microsoft Research Asia, and others), arXiv:1906.09909v1, June 2019 [PUBLISHED]. It presents the first end-to-end neural network that colorizes a black-and-white video using one color reference image as the guide, built specifically to keep colors stable from frame to frame instead of flickering.

## THE USEFUL CONTENT

The problem it attacks: colorizing each frame on its own flickers, and the older fix — colorize the first frame and propagate its colors forward — piles up errors until long clips fall apart. The method instead re-checks the reference image on every frame [PUBLISHED].

The method, in plain steps:

1. Work in LAB color space. The network only has to predict the two color channels; the grayscale frame supplies brightness [PUBLISHED].
2. A correspondence subnet matches the grayscale frame to the reference image by meaning, not by position. It compares deep features (VGG19 layers relu2_2 through relu5_2) between the frame and the reference, builds a similarity score for every pairing, and uses those scores to warp the reference's colors onto the frame. It also outputs a confidence map marking where the match is trustworthy [PUBLISHED].
3. A colorization subnet takes four inputs — the grayscale frame, the warped reference colors, the confidence map, and the previous frame's finished colorization — and produces this frame's colors. Using the previous frame keeps motion smooth; using the reference on every frame stops errors from accumulating [PUBLISHED].
4. Six losses train it together: perceptual (output must mean the same thing as the input), contextual (output colors must resemble the reference's colors in matching regions), smoothness (neighboring similar pixels get similar colors, edge-aware so color does not bleed), adversarial (a video discriminator judges pairs of consecutive frames, so flicker itself is penalized), temporal consistency (colors must agree along optical-flow paths), and L1 (exact color match, used when the reference is a frame of the same video) [PUBLISHED].
5. During training they deliberately damage the matching (noise in the reference and features) so the colorization subnet learns to cope when the correspondence is wrong [PUBLISHED].

Results a maker would act on:

- Speed: 0.61 seconds per frame, against 90 seconds per frame for the previous best exemplar-based method — roughly 150× faster, because the matching is learned instead of solved by slow optimization each time [PUBLISHED].
- Quality: best realism score in their tests (FID 4.02 vs 4.78 for the next best), and the colorized frames were classified correctly most often, meaning the colors were semantically right, not just pretty [PUBLISHED].
- Stability: its flicker measure (5.84) sits close to real video (5.22) and beats per-frame colorizers, without the blurring that temporal-filter post-processing causes. In propagation tests its quality stayed flat across 45+ frames while optical-flow, STN, and VPN methods degraded [PUBLISHED].
- People preferred it: in a 20-user study it was ranked first 50.66% of the time against per-frame colorizers, and 79.67% against color-propagation methods [PUBLISHED].
- Two working modes from one network: give it a colored frame from the same video and it propagates that look; give it a color image of a different scene and it transfers that palette and mood onto the video — swapping the reference gives different color versions of the same footage [PUBLISHED].
- Training scale, for reference: 1,052 stock videos plus portrait videos (768 after filtering), references pulled from ImageNet, plus 70,000 fake "videos" made by warping still images; frames at 384×216; 10 epochs [PUBLISHED].

Known failure: on long shots the color of an object can slowly drift (their example: a train changes from red to blue and back) because matching is still done frame by frame [PUBLISHED, authors' own appendix].

## WHAT IT MEANS FOR MAKING

This is directly about post-production work a video maker actually does: colorizing black-and-white or archival footage, giving generated clips a consistent grade, and restyling footage to match a chosen reference image. The design lesson is the part that outlives the 2019 code: anchor every frame to the reference, do not just chain each frame to the one before it. Chaining is what makes AI-processed video drift and flicker over a long shot; re-checking a fixed reference each frame is what stops the drift. The same pattern applies when choosing or judging modern tools — a tool that grades shot-by-shot against a reference still will hold a look; one that only smooths between frames will blur or wander. The two-mode point is also practical: one reference image can define the whole palette of a piece, and re-rendering with a different reference is a cheap way to produce alternate color versions of the same edit. As a literal tool this is research-only — a 2019 paper with no product attached, trained at low resolution — but its architecture (match by meaning, weight by confidence, judge frame pairs for flicker) is the blueprint later colorization and style-transfer tools follow, and its named failure mode tells a maker exactly what to watch for: slow color drift on long shots.

## FLAGS

- Version: this distill is from arXiv v1 (24 Jun 2019), the only version fetched [MEASURED].
- The "two orders of magnitude faster" claim is the authors' framing; the concrete numbers in the paper are 0.61 vs 90 seconds per frame [PUBLISHED].
- All quality numbers come from the authors' own test sets (ImageNet 10k images, Videvo clips, DAVIS) and their own 20-person user study — small samples, not independently verified [PUBLISHED].
- The PDF text was extracted with pdftotext from a two-column layout, so a few sentences interleave columns; every number quoted here was cross-checked against the paper's tables where the tables exist [MEASURED].
- The method needs a suitable color reference image; when nothing in the reference matches a region, it falls back on learned guesses, which is where artifacts come from [PUBLISHED].
