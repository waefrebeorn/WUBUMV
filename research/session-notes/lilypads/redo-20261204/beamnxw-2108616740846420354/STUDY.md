# Study — @beamnxw, "Opus 5.5 can run a whole motion design studio"

Post: https://x.com/beamnxw/status/2108616740846420354
Posted: 2026-10-09 17:53 UTC, by @beamnxw (18,701 followers, verified)
The post itself carries no video and no photo. Its whole payload is a link to an X Article, "Motion Engineering with Opus 5.5: Build Launch Videos You Can Sell." This study covers the post text and the full article text, which the post page data returns in full.

Post text [PUBLISHED]: "Opus 5.5 can run a whole motion design studio / Sell a 20-second launch clip built from real product screens / Copy the motion engineering prompts and delivery process / Build your offer before the next product launch ↓" plus the article link.

Numbers from the post page data [PUBLISHED]: 1,733,435 views, 1,138 likes, 3,025 bookmarks, 128 retweets, 28 replies, 51 quotes. Bookmarks are about 2.7 times the likes — people saved this as a manual rather than applauded it.

## What the article is

A complete how-to for making a 20-second product launch video with a coding agent (Claude Code driving Remotion), written as 16 headed sections, about 2,000 words of body text, with 14 images [MEASURED from the article data: 203 content blocks, 16 header blocks, 14 media entities, all images — there is no video file anywhere in the article]. The images are designed one-page diagrams, one per section, each restating that section as a picture. The cover image is a full one-page summary of the entire method, including a filmstrip of the example shot labeled with frame numbers: Reveal 120, Press 195, Result 210, Hold 234, Cut 420.

## How it is built, in order

The tweet does the pricing before the click: a sellable product (a 20-second launch clip), what you get (the prompts and the delivery process), and a deadline ("before the next product launch"). The article then runs in production order:

1. Analyze a reference video: sample it at two images per second, then inspect real frames around the important events; give the reference one job (an entrance, a transition, a cursor action).
2. Write the shot as an event with four steps: starting state, cursor on the action, the press, the result. The worked example is an export button: filled report, press, finished file held on screen long enough to read its name.
3. Put five decisions in a written brief (a BRIEF.md template is given): copy, assets, layout, timing, and the rest of the shot decisions in one file the agent works from.
4. Check the layout against the longest version of the headline before animating anything.
5. Build in Remotion with frame numbers as the source of truth: movement driven by the current frame, fixed seeds for randomness, timing written in seconds then converted to frames.
6. Reading windows: count a hold from the moment the words become legible; eight frames at 30 fps is about 0.27 seconds; test by reading aloud at normal speed and lengthen any hold that ends before you finish.
7. Review loop: render three stills (opening, product result, closing) and check them before polishing motion; corrections are written in four fields — location, observed problem, change, what must stay fixed — and fixes go in order: missing information and unreadable text first, then timing, then detail.
8. Sound is placed on event frames: the click on the visible press, the reveal sound's hit on the visual reveal.
9. Setup and export: install Node.js, Claude Code, FFmpeg; extract the reference; render; verify the export with ffprobe (the example: 1080×1080, 30 fps, about 20 seconds).
10. Longer films: each scene gets an incoming and an outgoing state, shared fonts and palette, and boundary checks after every local edit.
11. The offer: package the exercise as a "Launch Clip" — one feature, one approved script, one 20-second 1080×1080 video, one cover image from an approved frame, one revision round — at a $150 pilot price, which the article itself calls illustrative.
12. Sell it: build the sample first, time the whole job, then pitch developers who have a working feature and a release date, with feedback kept in frame numbers. It closes with "Save this so you don't lose it," a follow ask, and links to the author's Substack and Telegram.

## What carries the count

Frame numbers. Every event in the example is counted in frames, not seconds: the press at 6.5 seconds is frame 195 at 30 fps, the closing shot starts at frame 420. Feedback in the article's own example comments is also in frames ("make the cursor a bit slower on the press" is the only soft one; "move the file 12 px to the left," "extend the hold by 6 frames"). One flag, noticed and not fixed: most of the article and both diagrams put the product-result frame at 210, but the still-rendering section tells the reader to render frame 240 for the result and change it if it lands elsewhere — the two numbers do not agree.

## Speech

None. There is no audio or video attached to the post or inside the article, so there is no speech rate to measure. The only "delivery" being timed is the reader's: the article's own rule is that on-screen text in the videos it teaches must survive a read-aloud test.

## Things worth copying

1. Price the outcome in the post and keep the method behind one click. The tweet sells a 20-second clip and a deadline; the article is the manual.
2. Number events in frames. "Extend the hold by 6 frames" is an edit an agent or a person can execute exactly; "make it feel slower" is not.
3. Review three stills — opening, result, closing — before spending anything on motion polish. Most failures are visible in the stills.
4. Write every correction as location, observed problem, change, and what stays fixed, and fix in a set order: missing information, unreadable text, timing, detail.
5. End a teaching post by turning the lesson into a priced package with a sample-first rule and a named buyer. The last third of this article is a sales process, not more technique — and the bookmark count (3,025 saves against 1,138 likes) suggests the package is what people kept.

## Claim classes and scope

[PUBLISHED] = post text, author, date, counts, article title and body text, from the post page data (saved as fx.json in this folder; article text extracted to article.txt). [MEASURED] = block and image counts, word count, the bookmark-to-like ratio, the frame-210/240 mismatch, and the contents of the four images I downloaded and read (cover plus three section diagrams, in imgs/). [INFERRED] = why people bookmarked it; the article's claims about what the method can do are the author's claims, not tested here. Honest limits: I read 4 of the 14 article images; the rest are described from their captions and section text. I did not open the linked Substack or Telegram, did not run the workflow, and cannot verify that any launch clip was actually sold at the $150 price — the article itself labels that price illustrative.
