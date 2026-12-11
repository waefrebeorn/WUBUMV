# Item 133 — @HeyoPatriot (X profile)

## WHAT THIS IS

An X profile page, retrieved through the FxTwitter API profile endpoint on 2026-12-05 (full record saved in page.txt). @HeyoPatriot ("heyopatriot", Texas, account created July 24, 2023, verified) [PUBLISHED]. The bio reads: "🇺🇲 #SI #web3 #memes #mma — Creator of @slopAMPapp ⚡" and the website field points to slopAMP.com [PUBLISHED].

The account's scale is posting volume, not audience: 136,271 tweets and 5,622 media posts against 3,221 followers, with 272,306 likes given [PUBLISHED, from the profile record]. That ratio marks it as a very high-frequency poster in meme/web3/MMA circles rather than a channel built around a single body of work.

The one concrete creative work attached to the profile is SlopAMP, a free, open-source desktop media player he built: "Winamp + VLC, smashed together" [PUBLISHED, @slopAMPapp bio]. The app (version 3.2.2, Windows and Linux) plays nearly any local format through bundled FFmpeg, plays and downloads YouTube and X links via yt-dlp, has a built-in file manager and MP4/MP3 trim editor, and ships the Butterchurn visualizer (open-source MilkDrop) with 1,700+ visualizer presets [PUBLISHED, slopAMP.com]. The dedicated app account @slopAMPapp is small: 37 followers, 50 tweets, 21 media posts [PUBLISHED]. Promotion runs through the personal account instead.

## THE USEFUL CONTENT

- **Ship a free tool, promote it from the personal account.** The product account is nearly dormant (50 tweets); the personal account with the existing audience carries the promotion. The bio's only work claim is "Creator of @slopAMPapp" [PUBLISHED]. The pattern: the tool is the credential, the person is the channel.
- **The player itself is a maker's tool, not just a viewer.** Three concrete features matter for video/audio work: (1) one player that handles almost any format by playing directly, repackaging on the fly without re-encoding, or converting live with GPU acceleration (NVENC, then AMF, then QuickSync, CPU fallback) [PUBLISHED, slopAMP.com]; (2) paste a YouTube or X link and it plays or saves as video/MP3, with a built-in trim editor [PUBLISHED]; (3) a MilkDrop-lineage visualizer with 1,700+ presets built in [PUBLISHED].
- **Volume as a presence strategy.** 136K tweets in under two and a half years is several posts an hour, sustained [INFERRED from the profile counts]. Whatever else the account does, its method is constant high-frequency posting in fast-moving meme topics (#memes, #web3, #mma hashtags in the bio) [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- A visualizer with 1,700+ presets inside a free player is directly relevant to music-video work: audio-reactive visuals of the Winamp/MilkDrop kind are a cheap, proven way to give a track moving pictures, and SlopAMP bundles that engine with playback and link downloading in one place [INFERRED].
- The link-download-and-trim path (paste an X or YouTube link, save it, trim it in the same app) is a practical intake tool for studying reference clips [INFERRED].
- The promotion pattern is worth noting plainly: a free open-source tool gives a small account something real to point at, and the personal account does the distributing. The app account alone reached almost nobody (37 followers) [PUBLISHED counts; INFERRED reading].

## FLAGS

- No individual posts were retrievable on any route — the FxTwitter profile endpoint returns profile data only, and the Internet Archive has no snapshot of this profile. Everything about posting content beyond the counts comes from the bio and the linked site, not from reading the feed.
- The FxTwitter route was case-sensitive for the linked app account: the exact-case path 404'd, the lowercase path returned the full record.
- SlopAMP's download features carry the site's own caveat: "Only download videos you have the right to save" [PUBLISHED, slopAMP.com].
- Follower/tweet counts are a snapshot from 2026-12-05 and will drift.
