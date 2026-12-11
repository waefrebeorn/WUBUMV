# Study — @renproton, "THIS IS AN ACTUAL F*CKING GOLDMINE" (16 repos = a motion-design studio)

**Post:** https://x.com/renproton/status/2118392436863201677 — posted Thu Nov 05, 2026, 17:18 UTC [PUBLISHED]
**Author:** @renproton ("renproton"), bio "AI content creator | builder — DMs always open", 1,405 followers [PUBLISHED]

## What the post is

A long text post (an X note tweet, 1,754 characters as returned by the API) with a 15-second video attached. The text is a numbered list of 16 free open-source tools, each with a one-line job description and a GitHub link [PUBLISHED]:

- The headline: "THIS IS AN ACTUAL F*CKING GOLDMINE" [PUBLISHED]
- The claim under it: "Opus 5.5 + 16 open-source repos = A complete motion-design studio without After Effects that prints $$$" and "all repos for FREE" [PUBLISHED — these are the post's own claims, not verified facts]
- The 16, in the post's order: Remotion (build videos with React), Storyboarder (plan shots, animatics), Anime.js (animation timelines, easing), Flubber (shape morphing), Pixelorama (pixel art, sprites), Three.js (3D scenes), PlayCanvas (real-time 3D), cannon-es (3D physics), Sverchok (procedural geometry in Blender), Effekseer (particle effects), twigl (live shaders, GIF loops), Bark (voices and sound), Pedalboard (audio effects), OBS Studio (screen capture), Shotcut (timeline editing), FFmpeg (encode and deliver) [PUBLISHED]
- The list is ordered as a production line, and the post says so at the end: "Brief → storyboard → motion → sound → render → launch." [PUBLISHED]
- The last line is a deferral: "save this list → pick a tool, then read the full guide for Opus 5.5 Motion Engineering ↓" [PUBLISHED]. The guide itself is not in this post's data — the ↓ points somewhere the API record does not include. Flag kept: this post is the list and the hook; the promised full guide was not retrieved and may sit in a reply or off-platform.

## The numbers

- Views: 92,457 — about 66× the author's 1,405 followers [MEASURED from PUBLISHED counts]
- Likes: 1,131 — 1.22% of views
- Bookmarks: 2,437 — 2.64% of views, and 215% of likes. Bookmarks more than double the likes, which is the clearest save-it-for-later signature a post can have: people filed this to use, not just to approve of [MEASURED]
- Retweets: 113 (0.12% of views) / Replies: 35 / Quotes: 3 [PUBLISHED]

## The video

- File: 15.13 s, 1080×1350 (4:5 portrait), 30 fps, H.264 + AAC, md5 `1515eab17ee65f383dba70df36d56bfd` [MEASURED]
- It is a screen recording, with the mouse cursor visible, of a website the author built for this list [MEASURED from frames; maker reading INFERRED — see below]. The site is called "The stack": header "TOOLS / 001–016", a search box reading "Find your next rabbit hole…", the line "16 REPOS. ONE MOTION STUDIO.", a counter reading "16 / 16", and category tabs along the bottom: Everything / Motion / 3D / FX / Audio / Delivery. The site's own header says "Built with Claude — OPUS 5.5" [MEASURED from frames].
- What happens in the 15 seconds, in order [MEASURED from sampled frames]:
  1. The wall of tool cards, headline "The whole f*cking studio." (the post's headline, repeated on the site). Cards for Remotion and FFmpeg are in front.
  2. The wall slides through the Motion tools (Anime.js, Flubber cards), then the headline changes to "Give it some weight." over the 3D tools (Three.js, PlayCanvas, cannon-es, Sverchok, Effekseer).
  3. At about 4.6 s the cannon-es card opens into a full page: "EXPERIMENT 008 / CANNON-ES — One hit. Full chaos. All physics." It is a working physics playground: a stack of pastel blocks, a copper ball, sliders for POWER / BOUNCE / TIME, a frame scrubber (282 frames, 60 FPS), and the actual cannon-es code in a panel labelled PHYSICS.TS. The demo plays — the ball knocks the stack down, shown in slow motion (the readouts change to POWER 0.90 / BOUNCE 0.65 / TIME 0.25, "SLOW-MO / 0.25×").
  4. At about 9.2 s the page closes, back to the card wall on the FX tab, headline now "Let it fall apart.", Effekseer in front.
  5. It ends on the Delivery tab, headline "Cut it. Ship it.", with the FFmpeg card in front reading "Ready to ship."
- Each stage of the scroll gets its own headline, and each headline describes what that stage does: the whole studio, give it weight (3D/physics), let it fall apart (FX), cut it and ship it (delivery) [MEASURED from frames].

## Shots

- The detector reported 2 shots, average shot length 7.53 s, first cut at 9.23 s. That is only half right, and it is flagged here as unreliable: the 9.23 s boundary is real (the experiment page closing), but the detector missed the page opening at about 4.6 s entirely [MEASURED against sampled frames].
- Frame-based reading: this is one continuous screen recording with no camera cuts at all. It has 3 visual segments — card wall → experiment page → card wall — so the honest numbers are 3 segments, first transition at ≈4.6 s, average segment ≈5.0 s [MEASURED].

## Speech

- One ASR pass (Checkpoint B, distil-large-v3, vad_filter on): 0 segments, 0 words, speech time 0 s, speech share 0% [MEASURED]. There is no speech to transcribe, so no WPM is quoted.
- The audio track is not silent: it is a loud music bed (mean volume −10.4 dB, peaks at 0.0 dB) with no voice in it [MEASURED]. The video carries everything visually; the words live in the post text.

## Maker or reposter?

The poster is the maker [INFERRED, strongly supported]. The evidence: the site in the video carries "Built with Claude / OPUS 5.5" in its own header, matching the post's pitch; the author's bio calls him a builder; and the recording is a first-person walkthrough of the site with his own cursor driving it. This is a man showing a thing he built, not a repost of someone else's clip.

## Flags kept, not smoothed over

- Only 1 of the 16 tools is actually opened in the video (cannon-es). The other 15 appear as cards. The video proves the site exists and one experiment runs; it does not prove the full "complete studio" workflow end to end [MEASURED].
- "Prints $$$" is a claim in the post text with no evidence attached to it anywhere in the post [PUBLISHED claim, unverified].
- The post names the model "Opus 5.5" and the site header repeats it. That name is reported here exactly as written; whether it matches a real, current product name was not verified in this study [PUBLISHED as written].
- The promised "full guide" the last line points to (↓) is not part of this post's record and was not retrieved. The list is complete in the post; the guide is a deferred second step [MEASURED from the API record].

## What this post does that is worth stealing

The list is the post, but the video is the proof. A 16-item tool list is normally a screenshot or plain text — this author built the list into a small working website, with each tool as a card and at least one of them opening into a live, playable demo, then filmed himself using it for 15 seconds. The cannon-es demo is chosen well: of all 16 tools, a physics stack collapsing in slow motion is the one that shows, in three seconds, what the tool does — no explanation needed. The writing does the rest of the work in a strict order: shout the value in the headline, remove the price objection ("all repos for FREE"), give every item exactly one plain job, close with the pipeline as a single line of arrows, and only then ask for the save. The numbers agree with the design — bookmarks at 215% of likes, from an account with 1,405 followers reaching 92,457 views. People did not applaud this post; they filed it.
