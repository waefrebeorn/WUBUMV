# Layer3Labs — "Make an AI Series With Character Photos" (Kling Element Library guide)

## WHAT THIS IS

A guide page from Layer3Labs (published 2026-10-16) explaining how to keep a recurring character consistent across an AI video series using Kling's Element Library: save character photos once as a named, reusable "Element," then call that Element by tag inside each scene prompt instead of re-uploading pictures or re-describing the character every clip. The page restates and organises Kling's own Element Library user guide (which it links and quotes) and adds a short series-planning section of its own. It is a how-to for the storage-and-tagging workflow plus the platform's limits — element counts, library sizes by subscription tier, voice binding — not a prompt-writing guide: it contains exactly one example prompt, Kling's own.

## THE USEFUL CONTENT

**The core method** [PUBLISHED]: "save your character reference pictures as a reusable Element in Kling and tag that Element by name in each scene prompt so the model preserves visual consistency across separate clips." The reason, stated plainly: "Relying on prompt text alone causes character features to drift across scenes."

**Building a multi-image character Element** [PUBLISHED]:

- "A multi-image element requires at least two reference images, consisting of one main picture plus one additional view, and accepts a maximum of four total images."
- "Kling recommends using a clear, front-facing main image to achieve higher visual consistency across shots." Add "one to three supplementary images that display different angles or reveal specific details of the character."
- The library auto-categorises uploads into subject types: Characters, Animals, Items, Costumes, Scenes, and Others. Every element needs a unique name.
- With only one portrait, upload it as the main image and use the AI multi-view feature to generate the extra perspective views automatically.
- Write your own element description, or use AI Auto-Description to summarise the visual traits.
- "Creating an element is free." AI multi-view: members get 3 free uses per day, then 5 credits per generation; non-members pay 5 credits per generation.

The Element Library is a general asset store, not just for characters — it "documents how Kling stores characters, props, costumes, scenes, and other subjects as persistent assets to keep generations consistent across Video 3.0 and Omni models."

**Calling the character in a shot** [PUBLISHED]. "In Kling Omni, typing @ in the prompt calls up your added elements, so you do not re-upload image files for every generation." Elements can also be inserted from the library via the UI's "Add from Element Library" option. The one example prompt on the page, from Kling's user guide:

> [@Banana Cat] strolls through the streets of Tokyo.

For Video 3.0 (non-Omni), "creators can bind elements that appear in the start frame of the clip. Video 3.0 supports binding up to three additional elements alongside a start frame or across start-and-end frames."

**Element caps per generation** [PUBLISHED] — the limit counts ALL elements together, so characters share it with props, costumes, and scenes:

- Video 3.0 Omni / Video O1 **with** a reference video in the input: up to **4 elements total**.
- Video 3.0 Omni / Video O1 **without** an input video: up to **7 elements total**.
- Image 3.0 Omni / Image O1: up to **10 combined images and elements**.
- Library storage by tier: 30 elements (non-members), 50 (Standard), 150 (Pro and Premier), 500 (Ultra). "Existing elements remain fully usable if you downgrade your account, but you cannot create or edit elements beyond your active tier limit."
- "The documentation does not state a maximum output duration for generations."

**Binding a voice to the character** [PUBLISHED]. A voice can be bound directly to a Character element so the figure keeps vocal and visual continuity together. Rules as stated:

- Voice binding applies **only** to the Character subject type — "remaining unavailable for items, costumes, scenes, or animal categories."
- Bind by uploading an external audio track, picking from the Kling Voice Library, or leaving the character voiceless.
- "For voice binding, the user guide FAQ gives 5 to 30 seconds of audio."

**Building a character from a video clip instead of photos** [PUBLISHED]. In Kling 3.0 Omni, upload or record a clip of **3 to 8 seconds** "featuring a single visible character. Kling extracts both the visual appearance and the native spoken voice from the footage, giving you the option to keep that native voice or replace it." The page's own framing of why this matters: "a character no longer needs photos: a 3 to 8 second clip can supply both appearance and voice, and voices can be bound to either video or multi-image character elements, so photo-built and clip-built characters can appear in the same series."

**Series planning, in the page's own words** [PUBLISHED]: "keep one element per recurring character, reuse the same main image in every shot, and write each shot as its own prompt. Prompt text alone drifts across scenes, so reusing the same main image keeps the look stable between clips." Plus the counting warning: "Element caps apply per generation (4 total when the input includes a video, up to 7 without one), so count the elements in each shot."

## WHAT IT MEANS FOR MAKING

- The transferable principle is bigger than Kling: a recurring character should live in one stored asset with a name, called by that name in every prompt — not be re-described or re-uploaded per scene. That is the platform-native version of the corpus's cast-sheet discipline (one fixed appearance block, pasted word for word); here the platform holds the block.
- The cap numbers shape scene design directly. With a reference video in the input, a shot can carry only 4 elements total across characters + props + costumes + scenes — so a two-character scene with a hero prop and a stored location already overflows. Counting elements per shot, as the page advises, is a planning step that belongs in the shot list, not a surprise at generation time.
- Voice bound to the character asset (5–30 s of audio) folds the voice into the same lock as the face: one asset, one name, both continuities. That matches the corpus rule of one locked voice per character, with the binding done once instead of restated per prompt.
- The clip-built character (3–8 s of one character, appearance + native voice extracted together) is a casting shortcut worth noting: a single good generated or recorded clip becomes the reference for the whole series, instead of assembling a photo set first.
- The front-facing main image rule agrees with the sheet guides already in the corpus: the clearest, plainest view is the anchor, and extra angles are support, not the other way round.

## FLAGS

- This is a third-party guide restating Kling's own documentation, with affiliate-style links out to the site's Kling pricing and "best AI video generators" pages. Every limit and capability above is the page's report of Kling's user guide [PUBLISHED], not tested or measured here; nothing on the page reports a failure rate, a drift test, or a comparison against re-uploading references.
- The method is entirely Kling-specific (Element Library, Omni, Video 3.0/O1). The storage tiers, credit costs (5 credits per multi-view), and caps are platform facts as of the page's October 2026 publication and can change; the "in our view" planning advice is the site's own opinion, labelled as such on the page.
- The page does not cover how well consistency actually holds in motion, across lighting changes, or over long series — it documents the workflow, not its reliability. It also gives no prompt guidance beyond the single [@Banana Cat] example: no wording for actions, camera, or dialogue around the tag.
- One number to treat carefully: the FAQ says "Video generation supports up to 7 reference characters," but the body text is clear that the 7 (or 4) cap counts all elements together — characters, props, costumes, and scenes share one budget. The FAQ's phrasing overstates the character count if read alone.
