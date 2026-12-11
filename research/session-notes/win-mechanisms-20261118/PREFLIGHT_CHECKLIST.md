# PRE-FLIGHT PROMPT CHECKLIST — win before you fire

One pass, ~10 minutes, before the first video call of any unit
batch. Every item names the failure it prevents. A failed item is
fixed in the prompt, the panel, or the script — never "watched at
QC". (Source: WIN_MECHANISMS.md in this directory.)

## A. Arithmetic (kills the episode-scale loss — ON AIR U2)
- [ ] Every unit's word count × the show's RATE CARD s/word +
      pauses ≤ the unit's span. No generic wps guesses.
- [ ] Speakers per generation ≤ 2; Camp B (one speaker) is the
      default and any second voice is a logged budget event.
- [ ] Calls remaining ≥ units remaining + 1 refire reserve.

## B. Script facts → prompt assertions (kills PROP / TEXT take-kills)
- [ ] ABSENCE INVENTORY written for the unit: every absence the
      story depends on (empty ___, blank ___, no ___ anywhere)
      listed from the locked script.
- [ ] Each absence has a closing ABSENCE BLOCK assertion in the
      vehicle — late, positive, concrete (bare rusted metal, not
      "empty-ish").
- [ ] END STATE pin present in four sub-fields + TAIL ASSERTION
      block restating the final frames' faces/hands/props.
- [ ] Declared-blank surfaces are small / background / angled in
      the PEAK — or the unit is designed board-free. Real text =
      PIL plates only.

## C. Bindings (kills IDENTITY kills and joint failures)
- [ ] Speaking unit? The SPEAKER's canonical face is bound as an
      image in the call, and the casting rule is stated in words
      (exactly one ___; the speaker is the one in ___).
- [ ] Image 1 = previous unit's accepted chain frame; PEAK bound
      at master aspect; every ref read back this session (a bad
      ref poisons every take).
- [ ] Panel prompts on file quote LOOK_BLOCK_VERBATIM from the
      cast card (cite the card's md5) — no summary-built panels.
- [ ] ATTRACTOR CLASS checked on every card: ICONOGRAPHIC
      characters are not drift-gated on their iconographic traits.

## D. The lint (kills the spoken prompt-leak — 30 seconds)
- [ ] `lint_vehicle.py` (or the manual whole-word scan) run on the
      assembled vehicle, outside the speech block: pause / beat /
      clause / hesitation / full stop / colon / says — CLEAN,
      printout filed in work/qc/.
- [ ] Cast names appear only inside the speech block and
      reference labels — nowhere in free prose.
- [ ] Voice spec pasted in scrubbed form only; one verb per
      character per beat in action sentences.

## E. Speech block (kills format and delivery failures)
- [ ] Speech block LAST, isolated, rendered in the model's own
      syntax from its MODEL_SYNTAX card; colon form at script
      layer; no quotation marks on no-quote routes.
- [ ] Every line carries its ONE delivery tag; every non-speaker
      carries a LISTENER_STATE (listens silently, mouth closed).
- [ ] Duration + aspect stated in text on every call (an unstated
      aspect follows the images).

## F. Panels already settled (kills §3 round-churn)
- [ ] Any Sequence/Animatic disagreement from panel review was
      settled by MEASUREMENT (bbox / ratio), not by a re-render.
- [ ] PEAK story-state read against the unit's STATE_ASSERT —
      the picture shows the state the script is in, not a nearby one.

**Sign-off:** coordinator initials + date, filed at the head of
work/GATE_LOG.md §4 before the first call. If an item cannot be
checked, the unit does not fire — that is the whole doctrine:
the checklist is the win mechanism; QC is only its witness.
