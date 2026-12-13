# MV-1 "ON FILE" — making-of dossier

## 1. The song

"ON FILE" is the WuBuTV network anthem — the opening track of what the
project README calls Era II. It is a 90s boom-bap funk song about filing
paperwork: the hook is "Put it on file, you put it on the file," sung by a
gruff male lead, with deadpan spoken verses and a shouted group chorus.
The words describe the network's own cast at work — UNC at the Corrections
Desk, a lamp, a ledger, a count written on a board, a blank card.

The song exists in this record as a finished Suno prompt and a finished
lyric sheet, both written 2026-10-21. The prompt (`suno_prompt.txt`) is a
two-box Suno prompt (Style / Exclude / Lyrics) with these settings: Suno
model v6-wild for the first pass, Variety off, Style Influence about 75,
Max Mode on, male vocal, custom duration 96 seconds. Target: 120 BPM,
48 bars, exactly 96.000 seconds, every bar exactly 2.000 seconds.

**The record shows no finished track.** The README says plainly that no
track exists until the prompt is run, and the network intake log says the
same ("prompt + lyrics only, no track yet"). There is no audio file, no
masters folder, and no take record anywhere in the project folder. As far
as this record goes, MV-1 was written and planned but never produced.

## 2. Intake and analysis

There was no delivered track to measure, so there is no audio analysis and
no measured lyric timeline in this folder. What exists instead is
pre-production checking of the prompt itself, run before the prompt was
allowed out:

- A Suno prompt check (`suno_qa.py` at 120 BPM, 96,000 ms): PASS. The
  lyrics are 334 words, 98% one-syllable words, no word of four or more
  syllables, and the declared 48 bars match the delivered grid of 48 bars.
- A prosody check (`prosody.py`): PASS. The meter holds in every section —
  five beats per line, locked to the bar. The bridge and outro are marked
  spoken and are exempt from the sung-meter rule.
- A vowel check (`vowels.py`): the chorus count lines carry a buried
  vowel chain that lands; the outro is deliberately plain.

The lyric timing was designed, not measured: because the song was written
to a fixed grid (48 bars at 120 BPM), every section has an exact planned
start and end time (see the plan below). The README also gives the
standing instruction for when a track does come back: if Suno returns a
duration other than 96.000 seconds, re-time the grid to the delivered
duration — never send the track back over a one-second miss.

## 3. The plan

The video was planned as seven sections cut on section boundaries only,
all footage silent (the song is the only audio), no text burned into
footage, and the `~ WuBu ~` hoodie wordmark checked on every frame that
shows UNC. Planned grid:

- 0.000–16.000 — Chorus. Cold open on the hook. UNC at the Corrections
  Desk, one take, hoodie wordmark verified per frame.
- 16.000–32.000 — Verse 1. The desk itself: lamp, ledger, the room.
  Silent takes only.
- 32.000–48.000 — Chorus. The widest shot in the piece; the count on the
  board.
- 48.000–64.000 — Verse 2. Laura moves, everyone else holds still; the
  blank card gets the longest shot.
- 64.000–72.000 — Bridge. The spoken line over a dead bar: "No dub. No
  drop. The room was found. The crowd was made. The paperwork is real."
- 72.000–80.000 — Chorus, short form: one hook pair, then the ledger line.
- 80.000–96.000 — Outro. Drums drop out; an iris-out at 94 seconds as the
  closing button.

Cast and sets named in the plan: UNC at the Corrections Desk, Laura, the
desk/lamp/ledger set, the count board, the blank card. No vehicle or scene
prompt files were ever written — the folder holds no generation prompts.

## 4. How it was made

It wasn't, as far as this record shows. The making stopped at the written
stage: prompt written, lyrics written, prompt checks passed, scene grid
planned. The README assigns the next step to "the Producer" running the
prompt in Suno, and assigns the finished masters (16:9 network master and
9:16 reel master) to `masters/` in this folder. That folder was never
created. There are no takes, no volleys, and no assembly records.

## 5. QC and problems

The only checks in the record are the three prompt checks in section 2,
all passed. No production QC exists because no footage was generated. The
record names the risks the plan was built around: the hoodie wordmark
drifting (a hard fail on any UNC frame), cuts landing on beats instead of
section boundaries, and a delivered track whose length differs from the
96-second grid.

## 6. Versions and verdict

One version exists: the written package (README + prompt + lyrics),
dated 2026-10-21. No masters, no fixes, no later versions. The record
contains no verdict from the user on MV-1 — no approval, no rejection,
nothing. The record doesn't say why production never started.

## 7. Where it shipped

Nowhere, per this record. The README's ship plan — masters into this
folder, registered in the CDN flow to the Hugging Face dataset, announced
to the #wubu-mv-6a90e1 channel, delivered to chat — was never carried out
as far as any file here shows. No platform posts, holds, or exclusions
are recorded for MV-1.

## 8. Key files

- `README.md` — the whole project record: why the track exists, the
  prompt settings, the gate results, the scene grid, the ship plan.
- `suno_prompt.txt` — the complete Suno prompt (style, exclusions,
  lyrics) with the delivery spec in its header.
- `lyrics.txt` — the lyric sheet alone, kept for the record and for
  word timing.
