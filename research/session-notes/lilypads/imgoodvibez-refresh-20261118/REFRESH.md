# Refresh — @im_goodvibez ("Goodness 🦋"), roach network node 2

Refreshed 2026-11-18 (late) on the user's re-sighting (Telegram msg 692, 2026-11-18 23:13 EST: the profile link again, "another one"). This account is already node 2 of the roach network (studied 2026-11-18, `lilypads/imgoodvibez-20261118/report.md`); this pass is a delta check against that banked snapshot, plus folding in tonight's clipcraft7-aggregation verdict on its TikTok satellite.

Method: FxTwitter profile endpoint (`api.fxtwitter.com/im_goodvibez`), pulled 2026-11-19T04:20Z — raw JSON saved at `raw/fx_profile_2026-11-18.json` in this directory. The banked snapshot was pulled the same calendar day (2026-11-18), so the deltas below are **intraday** (hours apart), not day-over-day. No X search route exists; no new post-level sample was reachable this pass (see gaps).

## 1. Field-by-field delta table

| Field | Banked (2026-11-18 study) | Now (refresh pull) | Delta |
|---|---|---|---|
| Display name | Goodness 🦋 | Goodness 🦋 | unchanged |
| X id | 1892694507314884610 | 1892694507314884610 | unchanged |
| Joined | Thu Feb 20 2025 | Thu Feb 20 21:55:50 +0000 2025 | unchanged |
| Followers | 25,261 | 25,381 | **+120** |
| Following | 4,510 | 4,511 | +1 |
| Tweets (lifetime) | 73,172 | 73,173 | +1 |
| Media posts | 1,058 | 1,061 | +3 |
| Likes given | 72,858 | 72,841 | −17 |
| Bio text | "Ai content creator\| Digital story teller\|l Dm for ADS & promo / click here http://www.tiktok.com/@aifruit292" | identical text (raw: same wording, the TikTok URL as the bio's only link facet) | unchanged |
| Location | California, USA | California, USA | unchanged |
| Website field | none (link rides in bio text) | null | unchanged |
| Verified | yes (individual) | yes (individual) | unchanged |
| Protected | — (not recorded) | false | newly recorded |

Notes on the numbers:

- **Followers +120 inside a few hours** while the account posted almost nothing in the same window (tweets +1). Growth on this node does not wait for its own posting — consistent with the banked study's INFERRED verdict that growth is network-driven (pod amplification + follow churn), not hit-driven.
- **Likes given −17**: a small negative delta (un-likes, or liked posts deleted). Recorded as observed; no mechanism is evidenced either way.
- **Media +3 against tweets +1**: recorded as observed. Media counts and tweet counts do not reconcile 1:1 across pulls (indexing/reconciliation on the platform side is the plausible cause); no conclusion drawn.

## 2. Cadence delta

- Span used: joined 2025-02-20 → 2026-11-18 = **636 days** (the banked study's own span).
- Lifetime average: 73,173 tweets / 636 days = **~115 posts/day** — identical to the banked figure (~115/day). The lifetime cadence rating does not move.
- Intraday observation: between the banked pull and this pull (same calendar day), the account added **1 tweet**. Against a 115/day lifetime average that is a near-quiet window. One inter-pull interval cannot re-rate cadence — posting on this node may be bursty or batch-scheduled — but it does qualify the average: 115/day is a lifetime mean, not a steady drip, and tonight's window caught the account almost idle while its follower count still climbed +120.

## 3. Template-stability verdict

**UNCHANGED.** Every template-bearing field on node 2 is identical to the banked snapshot: the pipe-separated role stack ("Ai content creator| Digital story teller|l" — including the "|l" typo, which persists as a fingerprint), the "Dm for ADS & promo" business line, exactly one outbound link typed into the bio text (its TikTok satellite), no website field, the glamour-neutral "California, USA" location, bought individual verification, and the display name "Goodness 🦋". Node 2 remains a fully dressed, stable storefront — the shared roach template is not drifting on this node.

## 4. The @aifruit292 satellite link — now CONFIRMED

Tonight's clipcraft7 aggregation study (`lilypads/clipcraft7-aggregation-20261118/NEW_FINDINGS.md`, "TikTok — the @aifruit292 verdict") settled the question the banked node-2 study left open:

- **@aifruit292 is @im_goodvibez's own TikTok satellite — not clipcraft7's TikTok.** Basis: node 2's bio funnels to it as its only outbound link; clipcraft7's own link graph is YouTube-only and contains no TikTok. The clipcraft7 connection is amplification (node 2 retweets @clipcraft7 from X), not shared operation. Evidence grade: MODERATE-HIGH at the account-function level; operator identity formally unknown; no public evidence of shared operation found.
- Fresh satellite numbers from the aggregation pull: @aifruit292 at **2,372 followers (+30 vs the banked 2,342), 113 videos (+1), 11,600 hearts (+200)**, 5 following, signature empty, bio link null, unverified; zero mentions of "clipcraft" or "goodvibez" in the profile payload.
- Folded into the node-2 record: the satellite is this node's content shelf, confirmed; the node-to-clipcraft7 pipe is an amplification pipe only.

## 5. Anything genuinely new

- The account **resurfaced to the user**: the user re-sent node 2's profile on 2026-11-18 (msg 692) hours after its first sighting (msg 626), reading it as a fresh find ("another one"). A dressed node re-presenting as new to the same observer is itself network behaviour — the template's sameness is what makes a known node look like a new one. Recorded in NETWORK.md's behaviour notes.
- Followers crossed 25,381 (+120 intraday) — the only count moving at speed tonight.
- Nothing else: no bio edit, no link change, no name change, no new mechanic visible on any surface this pull could inspect.

## 6. Gaps

- No post-level sample this pass: no X search route exists and no individually reachable recent post IDs surfaced through the routes available tonight, so the reaction-caption template check at post level was **not** re-run. The template-stability verdict above rests on the profile surface (bio/name/link/verification), which is where the shared template lives; post-level grammar stands as banked on 2026-11-18, unverified tonight.
- The exact hour of the banked pull is not recorded in the banked study, so the inter-pull interval is "same calendar day, hours apart" — the intraday deltas are stated at that precision and no finer.
- @aifruit292 video-level data remains JS-gated (unchanged from the banked study); only profile stats were re-read, via the aggregation study.
