# Area 3 — AI first/last frame + MV craft (read 2026-11-07; VERIFIED LIVE marked)

VERIFIED LIVE (browser_open 2026-11-07):
- Luma official guide: Keyframes = set start frame + end frame, upload or generate in Dream Machine; text prompt guides transition (e.g. sunset→starry night); Extend with an image keyframe as destination, extended videos up to 9s in that guide.
  https://lumalabs.ai/learning-hub/how-to-use-keyframes
- Adobe Firefly official help (updated 16 Jun 2026): First + Last frame uploads are "fixed points... video starts and ends with them"; prompt optional with both frames but describing them smooths transition; adding an end frame DISABLES Motion/camera options; Current frame can capture a frame from a generated video as first/last frame of next — built-in chaining.
  https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/generate-videos-using-images.html?clickref=&mv=affiliate&mv2=pz&as_camptype=&as_channel=affiliate&as_source=partnerize&as_campaign=futurepublishing
- PixVerse official Transition page: provide opening frame, closing frame + prompt describing how scene should change; single visual event (camera pushing through doorway); keep important details visible in both; similar scale/framing eases morph; generated movement ≠ crossfade.
  https://pixverse.ai/en/product/ai-video-transition
- DreamDrive cross-platform comparison (pub 2026-10-17, upd 2026-11-01): Kling 4.0 start+end; Veo 3.1 in Flow Frames to Video first or first+last on Lite/Fast/Quality, 4/6/8s, audio works; Gemini Omni Flash first/first+last up to 10s; Luma Ray3.2 up to 16 keyframes, up to 20s 1080p; Seedance 2.5 first+last + references (role-tagged in prompt); MiniMax H3 first/last/both; Pika via Pikaframes; Runway Gen-4.5 = first frame ONLY, start/end in Runway app via hosted Kling/Veo models. Frame-pair rules: make end frame by EDITING a copy of start; keep lens/light/aspect; prompt describes movement not frames; one movement per clip; chain for bigger journeys.
  https://www.dreamdrive.ai/learn/cross-platform/start-and-end-frames-which-ai-video-platforms/

Index:
- Kling: Frames feature interpolates start→end; use last frame of one gen as start of next to chain (Lorphic guide). Kling 3.0 3-15s, 4.0 up to 30s + up to 10 keyframes per Oct 2026 comparisons — re-check in-app at production time.
  https://lorphic.com/what-is-kling-ai-full-guide/
  https://loopdesk.ai/blog/best-ai-tools-for-ambient-video-loops
- Pika Pikaframes: 2+ images, first=open, last=close, intermediates=waypoints, up to 5 keyframes / ~25s total; "use last frame of one clip as first of next so join is invisible"; prompt = describe transition, not frames.
  https://www.dreamdrive.ai/learn/pika/pika-prompting-and-pikaframes/
- Hailuo/MiniMax H3: first+last frame mode, up to 15s, native 2K.
  https://www.floyo.ai/workflows/minimax-h3-first-last-frame-to-video-9ps93oyurrn0
- Seedance transitions guide: control last frame of A + first frame of B; match camera direction/lighting; chain = last frame of every clip is first frame of next.
  https://www.seedance.tv/blog/seedance-video-transitions-guide-2026
- Infinite-zoom workflow (RadioTV): continuous push forward, pass through small detail (eye, flame, keyhole) into new scene containing next detail; each clip's last frame = next clip's first frame; loop version: final scene zooms into detail that IS first scene; snapshot button extracts last frame; Flow 8s clips 9:16 in tutorial.
  https://theradiotv.net/viral-infinite-zoom-videos-with-ai/
- Medium chaining explainer: shared frame is the seam; worked 12s push-through-room example A(open→mid) B(mid→end); Kling image/image_tail, Luma frame0/frame1 naming.
  https://medium.com/@shrutisaagar13/first-frame-last-frame-how-i-chain-ai-clips-into-one-continuous-shot-e6649434e689
- Camera prompt craft (ClipSpeed, synthesising Runway/Kling/Seedance guides): write move like a grip — start, path, stop, speed, lens; ONE main move per shot; dolly ≠ zoom (add "no zoom" to push-ins); "push through an opening... one continuous move, no cuts" template.
  https://www.clipspeed.ai/blog/ai-video-camera-movement-prompts.html
- Loop caveat (LoopDesk, checked vs vendor pages 20 Oct 2026): Luma dedicated Loop generates seamlessly looping video but loop NOT supported with 10s clips, HDR or an end frame (loops 5s); alternative loop method on Veo/Kling/Runway/Firefly/Pika = same image as first AND last frame.
  https://loopdesk.ai/blog/best-ai-tools-for-ambient-video-loops
- MV editing craft: Hanna Eng guide — markers on downbeats + section changes before cutting; intro long/slow, verse hold + cut on phrase ends, pre-chorus progressively shorter cuts, chorus/drop cut hardest on beat, bridge change texture/location/speed to reset eye; vary on/off-beat, don't cut every beat whole song.
  https://www.hanna-eng.com/guides/monter-un-clip-musical/
- Star Guitar (Gondry/Chemical Brothers): continuous train-window shot, every landscape element placed exactly in sync with a musical element; Gondry plotted song on graph paper, modelled scenery with objects; as song elaborates, landscape complexifies. Also Around the World: each musical layer = a dancer group.
  https://www.nme.com/blogs/the-movies-blog/the-visual-sorcery-of-michel-gondry-5-great-music-videos-18943
  https://www.flavorwire.com/174775/10-reasons-why-michel-gondry-should-stick-to-music-videos
- Kinetic typography: plain word-to-word cut on beat is baseline workhorse; stretch/squash for fast/loud hook words; 2-3 words/sec max readable; heavy condensed sans (Anton, Bebas Neue, Oswald, Montserrat Black); key words scaled up / accent colour when they land; hold final line ~2s; land key words on waveform beats.
  https://oakgen.ai/blog/kinetic-typography-without-after-effects
  https://www.videotto.com/blog/how-to-make-a-kinetic-typography-video
  https://layerproof.app/blog/kinetic-typography/ (Prince "Sign o' the Times" as early all-animated-lyrics MV precedent)
- AI MV workflow 2026: song is storyboard — map sections first, 3-5 approved storyboard frames per section, character bible/reference sheets before video, motion prompts narrow (action + camera + what stays unchanged); text/hands/accessories are common failure points — another reason to add type in post, not in-model.
  https://www.cinemadrop.com/blog/how-to-make-an-ai-music-video
  https://pctechmag.com/2026/09/from-song-to-screen-an-ai-music-video-workflow-with-gpt-image-2-5-and-seedance-2-5/
