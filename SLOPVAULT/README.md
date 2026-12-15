# SLOPVAULT — how WUBUMV crosses over with the Slopcannon world

Built 2026-12-14 on the user's order: search the popular
characters, gather them meticulously, and keep with the trends
by checking social media for which videos actually went viral.
This vault is the bridge: when a WuBu story casts a Slopcannon
character — or a Slopcannon character walks into a WuBu show —
it casts from here, with the creator credited and the
character's canon intact.

## What is actually popular (viral evidence only)

Site statistics are noise (user ruling, 2026-12-14) and are
not used anywhere in this vault. Tiers come from viral
social evidence — X, TikTok, press — checked by character
name across all 114 published characters (every catalog page
scraped). The good ones:

- **Tier S — tens of millions.** Two borrowed-gravity
  families. (1) **Cube's brainrot champions**: Ballerina
  Cappuccina (~73.6M estimated views, the genre's most
  viewed; debut 19.5M in three weeks), Tralalero Tralala
  (first video 7M, 17M in three months), Tung Tung Tung
  Sahur (hundreds of millions across TikTok/YouTube, Fortnite
  skin), Brr Brr Patapim, Chimpanzini Bananini, Espressona
  Signora. Engagement rate above 25% in the academic sample.
  Folklore, castable via Cube's sheets. (2) **The Theo
  family**: six variants riding the Smooth Off wave (12.7M
  reaction clip, podcast segment, TikTok audio trend,
  charting tracks). **Likeness flag** — trend-watch, never
  cast. See `cards/theo-family.md`, `cards/cube-brainrot.md`.
- **Tier 1 — proven viral in-scene.** The AirBudd universe
  (2.5M X views across 17 videos; Hank-Mother 760K, Peter
  Griffin Juicy 550K — the carriers are licensed-cartoon
  covers, Emiry/Wasian Emily ride them as supporting cast);
  the Cannon Boyz via Roll1er (278K views / 14 videos, top
  track 41K) and bone's gravity (67K followers, top post
  150K); Kirk Sahur and Jensen Huang-Kim (likeness flags,
  meme/merch evidence). Original mascots, open-remix with
  attribution — **the crossover bench**.
- **Tier 2 — real but small.** Working artists with catalogs
  and small audiences: Nurse Red Eye, Dan, Stoin, Silas
  Vale, Von Petty, Thommy Smoove, The Eugene, Gustav, Cube's
  originals (Nigel Batt, Kiwilo, Derek Mercer, Jean Phil),
  insatiable goods' cast. No viral spike found; castable on
  craft.
- **Tier 3 — no viral footprint found** (68 characters,
  checked by name 2026-12-14). In the index, not carded.
  Any of them jumps tiers the week a video pops; the trend
  check is how we notice.

Makers whose gravity exceeds their catalog characters:
**Emily Youcis** (60K followers; Will Stancil Show 1.4M
views twice; Someone To Watch Over Me 191K; Jensen rap
80K) and **jtevesobs** (Golden Cannon winner, Sloptoberfest
$25K). Their characters are not in the catalog — watch the
makers, not just the roster.

Full census: `INDEX.md` (114 characters) + `catalog.json`.

## Crossover protocol

1. **Cast from Tier 1 first.** Original mascots with locked
   canon, open remix, attribution required — credit the named
   creator in the post and in the ledger. Their sheets carry
   paste-into-every-prompt identity blocks; use them verbatim,
   that is what they are for.
2. **Likeness tiers are hard flags.** Tier S (Theo) and the
   likeness singles (Von Petty/Tom Petty, Jensen Huang-Kim,
   Koreo Theo, Thommy Smoove's source) are study-and-trend
   material. The house rule stands: likeness work routes to
   local models and the user's call, never auto-cast.
3. **Brainrot champions are shared folklore with live
   litigation around them** (Tung Tung trademark fight,
   Dec 2026: the Roblox *Steal a Brainrot* developers won
   dismissal of the infringement counterclaims). Cube's
   versions are the castable sheets; keep them in the
   brainrot register (see `../WUBU3D_BRAINROT_SLATE.md`).
4. **A crossover is a story, not a cameo sticker.** The guest
   enters a WuBu game (a list, a jar, a chair, a count) and
   plays it by its law. WigPig is the exception that proves
   it: he is *designed* as the background extra who steals
   the scene — cast him in a different job every episode and
   never explain him.
5. **Credit travels.** Every crossover post names the
   character's creator. The vault card is the credit source.

## Trend-check protocol (keeping with it)

Run when the user asks, or when a new link lands — in-session
only, nothing background (the Dec 11 shutdown stands):

1. Re-pull the census: `GET api.slop.cc/v1/characters/public`
   (limit≤50, offset paging) + Slop TV MCP `list_characters`
   (chip=popular and chip=most) at `POST tv.slop.cc/mcp`
   (no auth). Diff against `catalog.json`: new characters,
   version bumps, first films/followers/views.
2. Social sweep per Tier S/1 name + any riser: X and TikTok
   first (that is where this scene lives), then IG/Threads/FB.
   Record: the biggest video, its views/comments, the date,
   and what the comments are actually saying (the joke the
   audience thinks it is watching).
3. Re-tier. A character moves up on evidence, down on
   silence. Date every claim in the cards; undated popularity
   is how vaults rot.
4. Push the vault the same session. A trend noticed and not
   written down is a trend missed.

## Cards

- `cards/theo-family.md` — Tier S, the viral engine, likeness flag
- `cards/cannon-boyz.md` — Nikita Boar / NB / Lil Wig / WigPig / Wiglet / Count Nikula
- `cards/airbudd-universe.md` — AirBuddDwyer / Emiry / Wasian Emily / Chinese Bone / spongedrake / the memorial cards
- `cards/cube-brainrot.md` — Cube's 28: brainrot champions + originals
- `cards/kirk-sahur.md` — the Kirkified Tung Tung
- `cards/nurse-red-eye.md` — the working horrorcore artist
- `cards/raven-sparrow.md` — Dz Diaz's iterated universe
- `cards/working-artists.md` — Dan, Stoin, Silas Vale, Von Petty, Thommy Smoove, The Eugene, Gustav & co.
- `EXPANDED_UNIVERSE.md` — everything viral beyond the catalog: Claudia, Saindra, the P(Doom) relay, makers leaderboard, Sloppies winners, the blog/chart layer
