# Study — clipcraft7, the boy whose breath melts ice (status 2125983689066627100)

**What it is:** a 4-minute-24-second AI fruit-people cartoon with no post text at all [PUBLISHED]. A mango-headed schoolboy has breath so bad that yellow clouds pour out of his mouth — visible to the audience in nearly every shot — but he never figures it out. Everyone around him avoids him, masks up, sends him home, and finally expels him, and he misreads every rejection. Then he enters a contest to melt a giant block of ice for $50,000,000, and the breath he never knew about wins it for him.

**Source:** https://x.com/clipcraft7/status/2125983689066627100 — posted by @clipcraft7 ("ClipCraft AI", ~182,000 followers) on Thu Nov 26, 2026, 16:03:04 UTC, about 47 minutes after the same account's tattoo-bounty episode [PUBLISHED]. Post text is completely empty [PUBLISHED].

## The numbers

- Views: 550,100 / likes: 4,388 / bookmarks: 1,620 / retweets: 252 / replies: 111 / quotes: 36 [PUBLISHED, via FxTwitter at study time]. Roughly six times the views of the tattoo episode the same account posted the same afternoon.
- Duration: 264.48 s [MEASURED]. Size: 576×1024 vertical, 30 fps [MEASURED]. File: 47,603,611 bytes, md5 `0afc93c014a1f14225d204e2de1a62f2` [MEASURED].

## What happens

1. **The mystery opens.** The boy is cheerful about a school test, but everyone is hurrying away from him. When he talks to people, they cover their noses and sometimes run. He concludes the test must be very important. His breath comes out as thick yellow gas in every shot; he is the only one who can't see it.
2. **Mom won't say it.** He asks his mother. She reels, covers her nose, and blames an open manhole cover. The next morning he makes the one decision the plot needs: he skips brushing his teeth — "It always makes me late, and it doesn't even make a difference."
3. **The world masks up.** On the school bus a kid announces him ("here comes shit breath") and every passenger puts on a mask; the boy decides there must be a virus going around. The driver sends him to the back seat. At school he is told he got the highest grade and can go home early — he believes he is being rewarded for being smart. At home his mother wears a respirator mask ("allergies") and advises him to meet girls over WhatsApp or Facebook, "anything that isn't face-to-face." He thinks she is going senile.
4. **The truth is said out loud and he still misses it.** The bus driver drives straight past him. The school guard tells him he is expelled — "now you never need to come back." His summary of his life: "I'm so nice to everyone. I do everything right. But nobody wants me around."
5. **The contest.** He sees the Ice Challenge: melt a huge block of ice, win $50,000,000. His reason for entering is one line — "If I won, my mom would never have to pay bills again." Entry takes no forms. His free popsicle melts in his hand and he wonders if it is really that hot. The other contestants mock the kid with no equipment.
6. **The win he doesn't understand.** The announcer runs it like a sport: a chainsaw fails, a costly jackhammer fails. The boy is last, with nothing. Someone in the crowd realises what is about to happen ("Oh my God. I think I know how you'll do it") while the boy himself is still saying "Honestly, I have no idea how I'm going to melt this thing" — as his breath pours over the block and the whole thing melts. He is declared grand winner and poses with a giant $50,000,000 cheque, his breath still drifting into the presenter's face.

## How the speech works

- 942 words across 112 segments, ≈214 words per minute [MEASURED, Checkpoint-B ASR, covering 0–260 s of the 264.5 s file]. Most of it is the hero talking — a running first-person monologue of confusion ("I don't understand why everyone avoids me") mixed with dialogue scenes. There is no separate narrator; the hero narrates his own story without ever understanding it. Speech covers about 76% of the runtime [MEASURED].
- The burned-in captions are one word at a time in yellow. Cross-checked against the ASR at more than twenty sampled points across the whole film — "strange," "noses," "something," "virus," "congratulations," "senile," "block," "competition," "contestants," "jackhammer," "melt," "winner," "believe," "tomorrow," "morning," "meant," "power," "find" — every sampled caption word matches the ASR at about that moment, with no contradictions [MEASURED].
- **Flags, not fixed:** several ASR segments are long merged run-ons where speakers are glued together and punctuation is lost (notably ~61–80 s and ~240–255 s); the wording there is reliable as gist, not as exact lines. One clear garble: "My pothicle just melted" (~203 s) is plainly "My popsicle just melted" — the frame shows him holding the popsicle at the ice-cream stall. The bus kid's announcement is heard as "here comes shit breath" (~93 s); it is reported as heard. The transcript's last segment ends mid-line at 260 s ("…I'm so happy. No need to") and the final ~4.5 seconds are not covered by the ASR pass — the closing words are unverified; the ending itself (winner declared, cheque pose) is confirmed by the frames and captions.

## What this one does that is new or notable

- **The hero is the only person who doesn't know the premise.** The cause is drawn on screen from the first seconds — yellow gas with every breath — so the audience spends four minutes waiting for him to catch up, and he never does. Every scene is the same joke run at a higher price: covered noses, then masks, then a back seat, then a fake award, then expulsion. The escalation is in what the world does to keep him away, not in anything he does.
- **Every rejection arrives disguised as good news, and he accepts the disguise.** Sent home early becomes "highest grade in school"; his mother's respirator becomes "allergies"; even the expulsion is first delivered as an honour. The film lets the audience hear both versions of each scene — the polite lie and the reason underneath — which is where most of the comedy sits.
- **His one free choice preserves the flaw.** Skipping the toothbrush is a small, lazy, completely believable decision, stated in one line — and it is the only reason the winning power still exists at the end. The story never fixes him; it pays him.
- **The score is one poster and one cheque.** The $50,000,000 is announced in-world, repeated by the hero, printed on the arena banners, and finally printed on the cheque he holds. His motive is priced in the same currency: not fame, but his mother never paying bills again.
- **The contest is refereed like a real sport.** An announcer, named equipment, eliminations in order — chainsaw, then jackhammer, then the boy with nothing. The professional tools failing one by one is what makes the bare-handed win land, and the crowd figures out his power a beat before he does, so the audience gets the reveal twice.

## Maker or reposter?

A small sticker-style watermark — a cat-like face with a bow, no readable name — sits in the bottom-right corner of nearly every frame [MEASURED]. It is not the posting account's name or branding. That points to the film coming from another maker's branded series and clipcraft7 reposting it [INFERRED]; who the maker is cannot be read from the file.

## Honest limits

- The plot is read from frame grids (one frame every ~10 s, plus a caption-strip pass every ~3 s) plus the ASR transcript; short beats between sampled frames can be missed.
- The ASR pass was run in small chunks with checkpointing after repeated out-of-memory kills on this machine (several study agents were transcribing at once); the model and settings are the standard Checkpoint-B ones, and the merged-segment and garble flags above stand.
- The last ~4.5 seconds of audio are not transcribed (see flags); nothing in this study relies on them.
- View and like counts are a snapshot from study day, 2026-12-04.
