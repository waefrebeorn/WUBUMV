# COMPLETION STUDY 2026-11-27 — Seb_254_Clark (Clara Belle): ASR completion pass

Completion wave W1 (user order: study ALL sent videos, no sampling).
Audit: SOURCES.md registers four posts. The two 2026-11-25 posts
(`2125268036366250480` Apple/Papaya; `2124915443274318138` Crazy
Kitchen Showdown) had full reads in report.md (complete videos,
contact sheets, full ASR). The two QUEUED 2026-11-27 posts were
read in full in BACKLOG_STUDY_2026-11-27.md, which also supplied
the legibility section the 2026-11-25 report never wrote. Two
loose ends remained, both in the destroyed-house post
(`2125878139310190766`): its ASR had been run on the **base**
model under CPU contention, and one line — the eggplant officer's
accusation at the arrest — was garbled and reported unrecovered.
This wave re-downloaded the post and ran a complete
faster-whisper **small** pass (en, p=1.00; transcript:
`_w1_work/seb_house_transcript.txt`).

## What the small-model pass established

- Every other line in the backlog study is corroborated,
  including the title lines (*"I'm very hungry. Please give me
  some food. My time has come. The babies are coming."* /
  *"Our house has been completely destroyed. Where are we going
  to live now?"* / *"How will we fill our children's
  stomachs?"*), the plea (*"Please, we have little children at
  home. Let us go."* / *"Forgive us."*), the recruitment exchange
  with the banana pop star, the narrator bridges, and the
  officer's closing coda (*"These are the same children whose mom
  and dad I handed over to the police… I've got an idea."*).
- One wording sharpened: the second title question is preceded
  by *"Now we are eating."* (14.98s) — the father speaks it over
  the spilled-food beat; the base pass had folded it into the
  title line.
- **The officer's charge:** the small model garbles it
  identically to the base model — *"What have you done? I've
  thumb thumbs a big dough in 122."* A focused distil-large-v3
  pass over the isolated 14–28s window was then run in this
  wave. Verdict: see below.

**Verdict — the line is garbled in the source, and is now
closed as unrecoverable.** The distil-large-v3 pass over the
isolated window renders the same failure with the same phonetic
skeleton: *"What have you done? I've thumb-thums of baked
dough and one-twent-two."* Three models (base, small,
distil-large-v3) fail on the same phrase in the same place
while transcribing everything around it cleanly — the
factory's own TTS mangles the charge (the residue suggests an
inventory-style accusation involving baked dough, but
reconstructing wording from residue would be invention, and
none is offered). The arrest beat's content is fully carried
by the pictures — accusation posture, plea, refusal, handcuffs
— exactly as the backlog study said. This was the folder's
last open question; it is closed as a source artefact, not a
study gap.

## Verdict for the folder

All four registered posts now have full reads, and this folder's
one flagged gap is closed one way or the other by the verdict
above. Nothing else in the folder was outstanding. The
transplants (costume-as-ledger → SHE TOOK MY FACE; villain's
own-mouth coda → THE BIG JAR; title-as-spoken-question → all
five shows' post copy; answered plea → MY LANDLORD IS A BABY;
process-as-plot → NO TALKING AT THE TABLE; full-plate payoff →
ONE MILLION PETALS) are banked in BACKLOG_STUDY_2026-11-27.md.
Repost verdict stands: seb is a distribution node for named
factories (FruitStudio; sajid_salmani_sahab via Moj) — craft
only.
