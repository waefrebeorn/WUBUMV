# Distill — Vuela: "How to Make Viral Stick Figure Series with AI: the Stickocalypse Case"

Source: https://vuela.ai/blog/how-to-make-viral-stick-figure-series-with-ai
(The URL recorded in the queue, `https://vuela.ai/blog/how-to-make-viral-stick-figure-series-`, ends in a dash and 404s — it was truncated. The full article was found by searching the site and fetched in full; nothing here is filled in from other sources.)

## WHAT THIS IS

A teardown, published by Vuela (a tool vendor), of a working format: the YouTube channel @Stickocalypse_Shorts, which tells a zombie survival story in serialized stick-figure Shorts. The article transcribes the channel's episodes, pulls out a seven-piece script formula and a fixed shot rotation, then shows the same formula applied to an original series ("The Last Supermarket") made with Vuela's own tools. [PUBLISHED]

Format definition, in the article's words: "Shorts of 60 to 100 seconds with stick figures seen from the side, at ground level, in sets drawn as flat layers of color with fog. A narrator tells the story in the third person and the captions are burned into the video. The story moves forward in parts and every part ends on a cliffhanger." [PUBLISHED] And: "The drawing is simple on purpose: it reads in a second on a phone screen and leaves the story in charge." [PUBLISHED]

Background numbers (context only): Part 1 "The Last Farm" at 4.2M views, Part 2 at 270K, Part 4 at 142K, Part 5 at 60K, 35,600 subscribers, figures checked October 19, 2026. [PUBLISHED] The article's own reading of the drop-off: "Part 1 is the one the algorithm shows to people who do not know the channel, and the next parts live mostly on viewers who come back. That is why every part needs its own hook, even when it continues the story." [PUBLISHED]

## THE USEFUL CONTENT

### The script formula — seven pieces, in order

Vuela transcribed the episodes and found the same skeleton in all of them: [PUBLISHED]

1. **A counterintuitive hook in the second person.** It opens with "if the zombie apocalypse starts while you're on a farm", tells you not to do the obvious thing (run to town) and promises you are in a good place to survive, except for one very stupid mistake. "The viewer stays to find out what the mistake is."
2. **The main character stands in for the viewer.** Then it switches to the third person: "Eli's first instinct is to drive into town. Don't. The narrator corrects the character the way it would have corrected you."
3. **A practical guide dressed up as a story.** "There is a time limit (30 minutes before the power grid fails), a priority (water first), the real mechanics (the well runs on an electric pump) and a cost to every decision (a generator can be heard hundreds of meters away)."
4. **Concrete numbers.** "30 chickens, 12 cattle, one horse and a dog that barks at everything. Numbers make the story believable and give people something to comment on."
5. **Short lines and rule lines.** One-word lines — "Don't", "Nothing", "Silence" — "and sentences that work on their own, like a survival rule. Those are the ones people repeat in the comments."
6. **The mistake is paid in the next part.** "The generator noise in Part 1 is what brings the neighbor in Part 2. And the others."
7. **An ending with a concrete threat.** "There was only one problem. Someone was already inside the fence." — "There is never a 'what would you do?' at the end: the hook is the threat."

Cast is minimal: "the main character, someone who arrives and an animal or an object that works as an alarm." [PUBLISHED]

### The full example script (155 words for 60 seconds)

Vuela's own Part 1 for their supermarket version, quoted in full in page.txt. The beats, annotated by the article itself: hook against instinct ("don't run for the exit"), a time limit (twenty minutes before looters come), real mechanics with a trade-off (cut the power and the automatic doors stay shut, but the freezers die and "the meat lasts two days without cold"), the mistake planted (he pulls down the metal shutter instead — "And the whole neighborhood hears it"), concrete numbers ("twelve hundred cans, eight hundred bottles of water"), a trouble character planted (Tomás, "who won't stop calling his wife"), and the two-beat ending: "There was only one problem. Inside the walk-in freezer, someone started pounding on the door." [PUBLISHED]

Script length target: "about 150 words for 60 seconds." [PUBLISHED]

### The edit — a new shot every 2–3 seconds, five shot types

"No framing lasts more than three seconds, and it always mixes the same shot types:" [PUBLISHED]

- **A top-down map** of the place with the supplies labeled. "It situates the viewer and comes back every time the place changes."
- **A wide shot** from the side, with the horde small in the fog.
- **A close-up** of the main character: "the brows carry the fear."
- **An insert** of one object big on screen: a lock, a fuse box, a counter.
- **An over-the-shoulder shot** towards the threat.

"And every episode has at least three different settings." [PUBLISHED]

### Serialization rules

- Part 2's job, stated plainly: "Part 2 has to make Part 1's mistake pay off and open a new problem." [PUBLISHED] In their example, the freezer-pounder is Lucía the butcher, hidden there three hours; the shutter noise has brought a dozen infected to the front; and Tomás opens the loading dock for his wife, "who does not come alone."
- Every part still needs its own hook (see the drop-off reading above).
- For another language, regenerate the episode from the translated script with a native voice — "Translating the finished video is not enough, because the map labels and the captions would stay in the original language." [PUBLISHED]

### Production method (Vuela's own pipeline)

- The look is code animation, not an AI video model: stick figures "animated in code from each character's description, with joints, hordes and a new shot every 2-3 seconds. Each frame is drawn from that code, so the characters look the same in every shot and nothing melts or morphs." [PUBLISHED]
- Their tested finding: "AI video does not work for this format. Our first test animated frames with an AI video model, and it showed: the stick figures warped and it looked AI-made. Code animation is what gives these channels their look." [PUBLISHED]
- "Editing is not optional. A version with a few long shots is boring even with a good script. A cut every 2-3 seconds is part of the format." [PUBLISHED]
- The channel-replication tool studies a reference channel (three most-viewed videos, transcribed narration, frames) and writes editable "script notes" — the formula bullets above — that then drive every episode. Their warning: "Check what the replica learns. The script notes drive every episode: read and fix them before you write Part 1." [PUBLISHED]
- Costs in Vuela credits, for reference: channel replication 65 credits once, 12 credits per script, 520 credits and about 25 minutes per 60-second episode with narration, music, sound effects and burned-in captions. [PUBLISHED]
- Theme transfer, per the FAQ: "The formula works for any survival story with practical decisions: a blackout, a shipwreck, a snowstorm, an invasion. What makes it work is the concrete problem and the cliffhanger, not the zombies." [PUBLISHED]
- Their originality line: "Do not copy the channel. Create your own characters, places and problems. The formula belongs to nobody; their stories do." [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- This is a complete, portable short-serial engine that needs no visual fidelity at all: a seven-beat script skeleton (second-person hook → viewer-proxy character corrected by the narrator → practical decisions with real costs → concrete numbers → rule lines → last part's mistake paying off → concrete-threat ending) plus a five-shot rotation cut every 2–3 seconds. Either half can be lifted without the other.
- The narration structure is the distinctive part: the viewer is addressed first, then watches a character make the viewer's own first-instinct mistake and get corrected with a dry "Don't." The narrator is a guide, not a storyteller, and every decision carries a stated practical cost.
- Serialization is mechanical, not open-ended: each part must cash the previous part's planted mistake and plant a new problem. The cliffhanger is a concrete threat already inside the fence, never a question to the audience.
- The production lesson generalizes past stick figures: for a drawn/2D look, code animation held character consistency where an AI video model warped the figures. Simple flat art + fast cutting + a strong script beat model-generated motion.
- Effort allocation, in their words: "The part that takes longest is reviewing the script, and it deserves more of your time than anything else." [PUBLISHED]

## FLAGS

- Vendor content: Vuela sells the replication tool and the animation studio used in the walkthrough, so the process section is also a product demo. The formula teardown itself is presented as transcription-based analysis of a third-party channel. [PUBLISHED]
- View counts and subscriber numbers are Vuela's own check of the channel on October 19, 2026, not independently verified here. [PUBLISHED]
- The episode table skips Part 3 without explanation; only Parts 1, 2, 4, 5 are listed. [PUBLISHED]
- Stickocalypse's actual production method is not stated in the article — the code-animation method described is Vuela's way of replicating the look, not a claim about how the original channel is made. [INFERRED]
- The recorded queue URL was truncated (trailing dash); the article was recovered by site search at the full URL above. [MEASURED]
