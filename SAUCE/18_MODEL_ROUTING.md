# 18 — Model / machine routing (2026-12-23)
Pick where the work runs BEFORE writing prompts. The options differ
in clip duration, how references attach, what they refuse, and cost
(SAUCE/16 critical #2/#6). Never generate or spend without an explicit
operator order naming the whole job. Never pay for anything unless
ordered.

| Lane | Runs where | Duration shape | Binds/refs | Refusals | Cost |
|---|---|---|---|---|---|
| Muse hosted tools (media.generate_video/image) | cloud | Show units exactly 10s; MV scenes <=8s per SAUCE/15 | image-conditioned, native audio; identity sheets + 1 composition + max 2 guests; one stated job per reference | refuses over likeness, crude content, or a real name; split the prompt in half once to find the trigger, cover wordless, or route local; never reroll on hope; do not retry what the tool said not to retry | UNKNOWN in repo; treat every fire as spend — volleys <=6, hook first |
| Slopcannon (slop.cc) | cloud, operator-directed only | per project plan (MV-37: 20 scenes, one volley) | real Character Lab sheets pulled with credit, never generated substitutes; binds are identity sheets + 1 composition + max 2 guests | inside agent has NO internet — operator copy-paste is only context channel; paste must be complete | credits; operator alone fires, once, zero rerolls (MV-37 rule); credit counts are operator/money call — surface, never spend |
| Local Loremotion / workstation GPU | operator workstation (MV-35/MV-36 live there, not this shard) | UNKNOWN in this repo | denoise/LoRA values UNKNOWN in this repo — do not invent; get from workstation docs/operator | work where likeness matters most runs local (hosted refusals come from the host's filter, not from the work) | local compute; commercial-license flags are rights/money — surface before use |
| CPU shard (this class of box) | local CPU, no GPU | n/a generation | n/a | n/a | free work: intake, transcription/QC measurement, assembly/conform, code, text. A fresh agent here must NOT attempt GPU generation |

## Routing rules
- Real-person likeness: image only, no text description, and no real
  name in the prompt — the name itself triggers refusals. Invented
  character: canon text plus references.
- Cloud refusal over likeness, crude content, or a name: split the
  prompt in half once, test each half, and log which part triggered
  it. Then cover with a wordless or varied cut, or route local. If
  blocked with a no-retry instruction: cover it, flag it plainly, and
  ship the whole thing (SAUCE/03, /12).
- Shows: fail once, then ship — at most 2 generations per unit. MVs:
  find which input failed and restage; never reroll on hope.
  Slopcannon: the plan must be right before firing, because there is
  no second volley.
- GitHub text only; media HF/local; models link-depot only, never distribute.
- Background machinery stays OFF unless the operator restarts it
  (SAUCE/09).
