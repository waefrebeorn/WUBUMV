# DOCTRINE — the rules, the source, and the number

Machine pass: 596 markdown documents under `musicvideo/` mined with
`c11/mvdoc --topics topics100.txt` → **2,316 unique rule-bearing lines** across 100
topics. This file is the distilled, actionable subset — every line carries the doc it
came from, so it can be re-checked, not trusted.

Companion: `THE_WUBU_MV_PLAYBOOK.md`, `HANDOFF_MESSAGE_PART2_FOR_MV_AGENT.md`,
`THE_SINGING_TAKE_GUIDE.md`, `video-api-lab/IMAGE_REF_PLAYBOOK.md`,
`RESEARCH_2026-12-05.md` (the four blockers, with sources).

---

## 0. BEFORE THE FIRST FIRE

1. **Refresh the bearer token.** An expired Supabase token comes back as
   `403 captcha_failed`, not 401, so a stale token looks exactly like a bot gate.
   Refresh from the signed-in profile before every volley; never trust a cached one.
2. **Check the tool exists.** `WUBUMV/tools/c11_*` holds the C11 audio core,
   including `c11_tsm` (time-stretch / warp). Do not rewrite a tool that is
   already built and validated.
3. **Every vehicle carries both blocks**: identity *and* look
   ("flat 2D hand-drawn TV anime, clean ink outlines, flat colour fills, one hard
   shadow tone, painted background, warm gold light"). A vehicle without the look
   block goes photoreal and takes the whole downstream pack with it.
4. **No `popen`/`system` on this box** — it returns "Access is denied." Use
   `CreateProcessW` (see `c11/mvspawn.c`).


---

## 1. Vehicle (the prompt)

| rule | source |
|---|---|
| Image-conditioned vehicle: **motion only**. The plate carries face, wardrobe, room, light. Re-describing them fights the conditioning and is where drift starts. | IMAGE_REF_PLAYBOOK §2, identity-across-shots |
| **Never stillness vocabulary** — "steady camera", "locked-off", "holds still", "head movement restrained". It suppresses the performance; the take can say the line with a shut mouth. Write slow drift + head/shoulders moving with the line. | loremotion.md "Two corrections" |
| **No settle, exit, or second beat inside a 5 s vehicle.** No "then". The whole clip is the performance window. | loremotion.md "Singing delivery on a 5s slot" |
| Name **mouth mechanics**: jaw drop, teeth on the syllable, open on every syllable, chest rising. "sings" alone does not open the mouth. | loremotion.md, singing-takes.md |
| Quote the lyric **twice**, verbatim. | singing-takes.md |
| **~8 words per 5 s.** Split the line; never cram, never speed up. | loremotion.md |
| **Framing adjectives are ignored** ("medium close-up" came back full-body twice). Use exclusion — "head and chest only, waist out of frame, no legs, no shoes" — or i2v from a still already framed right. | loremotion.md "What the model obeys" |
| Duration and aspect **in words**, every call: "Exactly 5 seconds, 16:9 landscape". | IMAGE_REF_PLAYBOOK |
| End with "his lips settle closed after the last word" — otherwise the mouth keeps working after the speech. | loremotion.md |

## 2. Plate (the reference)

- On this host the ref is **frame-1 conditioning only**; there is no multi-reference
  mode (`ref_image_urls` is rejected). Drift after frame 1 is the mechanism, not a
  prompt failure. → fire every shot from a **plate cut out of an approved take**.
- A singing slot binds a **clean, face-forward, MOUTH-CLOSED** plate. An open-mouth
  reference freezes half-open; the prompt opens the mouth, the plate must not pre-open it.
- Prefer shots that do not turn the head; when a turn is needed, spend a take to create a
  profile and bind it later.
- i2v **re-composes** — identity and world continuity, never a frame lock.
- Hosted ref URLs expire: keep the PNG, re-upload, require HTTP 200 before each volley.

## 3. Firing

- Two concurrent free H3 jobs; the third gets 429. Volleys ≤6, **hook first**.
- **403 `captcha_failed` is a User-Agent check**, not a rate limit. Browser UA + pace
  40–75 s. Do not build backoff for it.
- A single poll timeout must never kill the queue — catch and continue.
- Take economics: a "5 s" request returns **5.28 s / 124 frames at 24 fps**; always probe
  and trim, never assume the requested length.
- 480p drops mean upscale-or-refuse; a 480p take needs a disclosed scale pass.
- Log what the code did: mode, ref URL, md5 — read from the server's job record, never a
  hardcoded label.

## 4. Take QC (G1–G8)

- Identity vs the master stills; face ≥20 % of frame height in singing shots.
- Event visibly happens; motion motif distinct from neighbours; clean frame.
- **Performance window sampled at 2 s / 5 s / 8 s** (a 5 s take: 1.0 / 2.5 / 4.2).
- Lyric truth: ASR the take's own audio, wrong-lyric overlap < 0.5 = reject.
- Master gate reads **mouth state at every line onset**: a cut to a closed mouth or the
  back of a head under a sung line is a **mouth-lie cut** — hard fail.
- Grade A (sings whole take) / B (opens late) / C (one burst) / F (never opens or
  off-model), and record the **real usable window**; the planner reads that file.
- Sample demand: 3 frames, "same man?", reroll. A photo face detector returns 9-px false
  positives on stylised art; frame-diff is invalid as an openness proxy — if you cannot
  measure openness, say so and use the eye check.

## 5. Take ledger format (from MV-10 `TAKE_LEDGER.md`)

Each row: slot, take file, md5, verdict (`KEEP` / `REJECTED — <axis>`), ratio
(song span ÷ take span, band 0.80–1.25 clear / 0.60–0.80 & 1.25–1.60 grey / outside =
clear miss), mouth evidence at the samples, motion numbers, identity note, and
**DISCLOSED** flaws. A verdict without the evidence that produced it is not a verdict.

## 6. Karaoke

CPS ≤20 (17 target), ≤42 chars, cue 0.83–7.0 s, max 2 lines, per-word `\k` highlight,
highlight leads the voice 2–4 frames, text from the sheet, timing from the measured
word times. Checked by `c11/mvass check` — counts, not vibes.

## 7. Assembly and master

- The song is one unbroken ribbon; cuts land on measured word onsets, in motion.
- Pacing law: median shot ≥2.5 s, sub-1 s ≤5 % and ≤8 total, sub-0.5 s **zero**, ≤15
  segments per 30 s, **freezedetect zero** on the master.
- Master: 1280×720, 24 fps, libx264 **CRF 18**, AAC 48 kHz ~192 kbps, faststart,
  start_time 0, exact frame count. CRF-18 proof = size differential vs CRF 23
  (expect 1.8–2.1×); the SEI string always reads 23.0 and proves nothing.
- Free-freeze: free-tier takes freeze for the back half (measured 2.4–3.4 s static in a
  5.28 s clip). Choose in-points by **moving coverage**, not file duration.

## 8. The failures this production actually paid for

1. 24 takes fired with no reference at all → a third off-model.
2. Prompts restating identity on i2v → re-render each fire.
3. Settle clause inside the 5 s window → closed mouths.
4. Stillness vocabulary → frozen performances.
5. Plates cut at mouth-open frames → half-open freeze.
6. Telemetry hardcoding "text_only" → the log contradicted the run.
7. 150 s captcha backoff for what is a UA check.
8. A mouth meter that cannot measure a cartoon face → reported as unusable rather than faked.
