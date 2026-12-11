# DISTILL — OpenAI community thread: are Sora 2 cameo features coming to the API?

Source: https://community.openai.com/t/sora-2-api-are-the-cameo-features-coming-to-the-api/1361267/2
Full thread text (all 5 posts, with poster metadata) saved as page.txt in this folder.

## WHAT THIS IS

A thread on the OpenAI Developer Community forum (Discourse), opened 2025-10-06 by user Glen Rhodes (@grhodes), asking whether the Sora app's cameo feature — recording your own likeness so the model can put a consistent, verified version of you in videos — can be used through the Sora 2 API. The thread has 5 posts total; the last is dated 2025-11-05. Every poster is a regular forum user: in the thread data, all five have admin = false and moderator = false [MEASURED from the fetched thread data]. No OpenAI staff member posted in the thread.

## THE USEFUL CONTENT

**The question (post 1, @grhodes, 2025-10-06).** He has been using the preview Sora 2 API and asks if cameos work through it, because "one of the greatest aids to character consistency is the cameo feature on the app." His blocker, stated plainly: "the only option I see is a reference image/video, but of course if you use an image of a person in those, it's blocked by the content moderation system." He asks directly: "Is this coming to the API?"

**The only documentation-based answer (post 2, @_j, 2025-10-07).** This user quotes what he says was published that day under "Guardrails and restrictions" for the API:

> - Only content suitable for audiences under 18 (a setting to bypass this restriction will be available in the future).
> - Copyrighted characters and copyrighted music will be rejected.
> - Real people—including public figures—cannot be generated.
> - Input images with faces of humans are currently rejected.

His comment on it: "Nothing about 'soon to be unlocked for you to replicate ChatGPT features'." If the quoted restrictions are accurate, they rule cameo-style use out on the API as it stood: a cameo is a real person's likeness, real people cannot be generated, and face photos as input are rejected. He also offers an analogy — DALL-E 3 inpainting existed in ChatGPT but never came to the API — as a reason to expect app features may never reach the API. That analogy is his opinion [INFERRED], not documentation.

**The docs check (post 3, @anon1374209, 2025-10-07).** This user reports checking two official pages: the Sora 2 model page (platform.openai.com/docs/models/sora-2) — "nothing about it here" — and the video-generation guide, which "talks about consistency" and points to the Sora 2 prompting guide, but "all they say is to just uses prompts for consistency, so no word on cameos on the api for sora 2." So as of that date, the official API route to character consistency was prompt wording, not cameos [PUBLISHED as this user's report of the docs].

**The frustration post (post 4, @Antonio_Bray, 2025-10-07).** Says the API is "useless" for his use cases without cameo "to capture my personal likeness," suggests OpenAI add watermarking or a Cameo-style authentication system to the API instead. His predictions about competitors dominating within two months are speculation, labelled as such here.

**The unanswered bump (post 5, @rowads-sf, 2025-11-05).** Tags @OpenAI_Support: "can we please get an official update on this ? it seems that some companies are advertising that they have access to this, is it possible?" No reply follows it in the thread. The claim that some companies advertise cameo API access is this user's unverified claim — he gives no company name, link, or evidence [INFERRED / unverified].

**What is actually established, in total:** (1) as of October 2025, the API's published restrictions, as quoted in the thread, banned generating real people and rejected human-face input images; (2) the docs' consistency answer was prompting, per a user's check of the official pages; (3) no OpenAI staff answer exists in this thread, and the direct request for one (post 5) went unanswered in the thread. Whether cameos later came to the API is NOT answered by this thread either way.

## WHAT IT MEANS FOR MAKING

- Do not design a Sora 2 API workflow that depends on cameos or on putting a real person's likeness in a video. On the evidence in this thread, that path was blocked at the restriction level, not just missing a button.
- Character consistency through the API, per the docs route reported here, means prompt craft and non-face references — the same discipline as any other model without a likeness feature.
- App features are not API features. A feature being prominent in the consumer app (cameos are a headline Sora app feature) is no evidence it exists, or is coming, in the API. Check the API docs and restrictions, not the app's marketing, before building on a feature.
- A forum thread with no staff reply is evidence of an unanswered question, not of a hidden yes or no. The correct record is "not announced in this thread," full stop.

## FLAGS

- The guardrails quote in post 2 is secondhand: a forum user quoting documentation "published today" (2025-10-07). It is tagged [PUBLISHED] as quoted in the thread; this distill did not re-verify it against the live docs page, which may have changed since.
- Everything in posts 4 and 5 beyond the bare questions — competitor predictions, the "companies advertising access" claim — is forum speculation and is labelled as such above.
- Thread state as fetched: 5 posts, last posted 2025-11-05, not closed and not archived in the fetched data [MEASURED]. That means the silence is an unanswered thread, not a formally closed one — and a staff answer could exist somewhere else (docs, changelog, another thread) that this page does not show.
- Post dates are October–November 2025; the Sora 2 API was in preview then. Anything time-sensitive here (restrictions, "currently rejected") is a snapshot of that window, not a statement about the API today.
