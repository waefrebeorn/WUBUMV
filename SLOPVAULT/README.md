# SLOPVAULT — how WUBUMV crosses over with the Slopcannon world

Built 2026-12-14 on the user's order: search the popular
characters, gather them meticulously, and keep with the trends
by checking social media for which videos actually went viral.
This vault is the bridge: when a WuBu story casts a Slopcannon
character — or a Slopcannon character walks into a WuBu show —
it casts from here, with the creator credited and the
character's canon intact.

## What is actually popular (the honest headline)

Slop TV's own character catalog is brand new. Its #1
"popular" character (The Eugene) has 1 film, 1 follower, 5
views; 55 of the 60 listed characters have zero of
everything. **On-platform popularity does not exist yet. The
gravity is off-platform** — on X and TikTok — and that is
where this vault measures it:

- **Tier S — the viral engine: the Theo family.** The
  "Smooth Off / It's Over" Theo Von meme wave is the biggest
  thing in the Cannon world right now by orders of magnitude:
  Theo reacted on his own podcast (Dec 3), the reaction clip
  did 12.7M views, his own cut 2.46M impressions, the coal-mine
  video 2.7–3M+, the TikTok audio trend ran for weeks, tracks
  charted on Spotify/iTunes, Dexerto and Know Your Meme wrote
  it up. Six Theo variants sit in the catalog. **Likeness
  flag: a real, living person who has publicly said "this is
  not me."** Trend-watch and study; do not cast as house
  characters. See `cards/theo-family.md`.
- **Tier 1 — the original mascots.** The Cannon Boyz (Nikita
  Boar, Lil Wig, WigPig, Wiglet), the AirBudd universe
  (AirBuddDwyer, Emiry, Chinese Bone), Kirk Sahur, and Cube's
  Italian-brainrot champions (Tralalero, Tung Tung, Patapim,
  Chimpanzini, Espressona, Ballerina). Original or
  meme-native, open-remix with attribution, built to be cast.
  These are the crossover bench.
- **Tier 2 — working artists and invested canon.** Real
  catalogs and deep sheets, small audiences: Nurse Red Eye,
  Dan, the Stoin band, Silas Vale, Cube's originals (Nigel
  Batt, Kiwilo, Derek Mercer, Jean Phil), Dz Diaz's Raven
  Sparrow universe (iterated to v7), insatiable goods' cast.
- **Tier 3 — catalogued, no signal yet.** In the index, not
  carded. Any of them can jump tiers the week a video pops;
  the trend check is how we notice.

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
