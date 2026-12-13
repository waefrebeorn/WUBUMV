# DISTILL — ASS Subtitle Karaoke Effects (ConvertIntoMP4)

Source: https://convertintomp4.com/blog/ass-substation-karaoke-effects-tutorial
Retrieved: 2026-12-05. **Partial retrieval only — the article body could not be captured. See FLAGS before using anything here.**

## WHAT THIS IS

A tutorial post on the ConvertIntoMP4 blog, titled "ASS Subtitle Karaoke Effects: Per-Syllable Timing and Animated Typography", published 2026-05-08 [PUBLISHED]. Its stated scope, in the page's own words [PUBLISHED]:

> "This post covers ASS karaoke timing syntax, the animation effects, the positioning tricks, and the workflow for producing professional-quality ASS subtitles."

The page frames ASS (Advanced SubStation Alpha) against SRT [PUBLISHED]:

> "ASS (Advanced SubStation Alpha) was created by anime fan-translators in the early 2000s when SRT couldn't handle their needs: per-syllable karaoke timing, complex positioning, multiple typefaces, animation, and visual effects integrated with subtitles."

> "SRT is for delivery; ASS is for production where styling matters."

And it positions ASS as still current for "anime fansubs, karaoke videos, music videos with synchronized lyrics, and any subtitle workflow that needs styling beyond plain text" [PUBLISHED].

## THE USEFUL CONTENT

Only the framing above could be captured. The substance the tutorial exists for — the karaoke timing tag syntax, the animation-effect recipes, the positioning tags, and the step-by-step workflow — is in the article body, which no retrieval route could extract (see FLAGS). **No tag, syntax rule, or recipe from this tutorial is recorded in this distill, because none was actually read.** Anything filled in from general ASS knowledge would be a guess about what this page says, so it is deliberately left out.

What the captured text does establish [PUBLISHED]:

- The tutorial treats per-syllable highlighting as the core karaoke technique (its description promises "the syntax for per-syllable highlighting and styled effects").
- It covers three technique areas beyond timing: animation effects, positioning, and a production workflow.
- Its format advice: produce in ASS when styling matters; deliver in SRT.

## WHAT IT MEANS FOR MAKING

- For lyric videos and word-highlight captions, ASS is the production format worth working in: it is the format that carries per-syllable timing and styled/animated text, where SRT carries neither [PUBLISHED as the page's framing].
- If this tutorial is ever captured in full, its value would be the exact karaoke/animation tag recipes — that capture is still outstanding. The page should be re-fetched from a network that Cloudflare does not block, or via a browser session that passes its bot check.

## FLAGS

- **Article body NOT retrieved.** Retrieval attempts, 2026-12-05, all evidenced in this folder:
  - Browser text extraction (two attempts): returned only the title, three intro paragraphs, and the metadata block (page.txt). The body sits behind JavaScript rendering and was not in the extracted text.
  - curl with a browser user-agent: Cloudflare hard block — "Sorry, you have been blocked… You are unable to access convertintomp4.com" (raw.html).
  - Internet Archive: availability API and CDX index both return zero snapshots for this URL.
  - r.jina.ai reader proxy: HTTP 429 (rate limit), then HTTP 401 "blocked from performing anonymous queries due to bad IP reputation" (jina.txt).
  - archive.today: CAPTCHA wall (archive_today.html).
  - Google Translate proxy: HTTP 403 (translate.html).
  - allorigins and codetabs proxies: HTTP 522 (origin unreachable through them).
  - Two web searches: the page's own body text does not appear in search results; only other sites' ASS documentation surfaces.
- Because the body was never read, nothing in this distill describes the tutorial's actual tags, syntax, or recipes. The [PUBLISHED] quotes above are verbatim from the captured intro and are the only content attributed to the page.
- The published date (2026-05-08) and the "still serves these niches in 2026" line are the site's own [PUBLISHED], not independently checked.
