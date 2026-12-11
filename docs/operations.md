# Operations runbooks

> Scope: production-era runbooks for the workstation pipeline
> (the MV-36 line). Kept as the operating record of that era;
> the current method canon is `../THE_WUBU_MV_PLAYBOOK.md` and
> the local pipeline is
> `../research/home-slopcannon/HOME_CANNON_BLUEPRINT.md`.

Tools below live in the live project: `~/wubu/loremotion/projects/MV-36_on-my-way/work/selfimprove/`
(mirror intended for `tools/` here once the pipeline is quiet).

## Fire a volley

1. `reflexion_tools.py audit` — any token with ≥3 rejects gets a variable change.
2. `search_bank.py "<phrase>"` per line — bank a fragment before firing fresh.
3. Build with `build_lib.py`; run its preflight (`python build_lib.py <jobs.json>`).
4. Fire: `python fire_wrap.py <jobs.json> <logfile>` — refreshes bearer per job,
   retries captcha once, skips landed takes, sweeps zombies.
5. Slow queue (15–25 min/job) is normal on bad nights — check log mtime and the
   job ledger before declaring a hang. `mvfire` pid present ≠ stuck.

## Gate a take (one command)

```
python gate_take.py <take_name> "<sheet line>" <song_span>
```

Prints ASR text/span/ratio, freeze events, head-crop + mouth-sheet paths.
Then vision-check head (≥430px, Sr. vs Jr.) and sheet (mouth per frame), and
append the verdict the same turn (`--append "KEEP|BANK|REJECT(reason)"`).

Gate law: SINGING = ASR exact **and** mouth articulates at onset and sampled
vowels. Teeth-grin counts as articulating; pucker on a non-oo word or any
CLOSED mid-line frame fails. VISUAL = mouth closed or invisible in every frame.

## Failure quick reference

| Symptom | Cause | Fix |
|---|---|---|
| `captcha_failed` | expired bearer | refresh token, retry that job (fire_wrap does this) |
| `Service temporarily unavailable` on submit | prompt shape (custom prose) | use only the proven builder shape (`build_lib`) |
| `cannot read <file>.json` | builder assert crashed before write | auto-fit in build_lib; run builder foreground first |
| exit 127 on mvfire path | typo'd absolute path | preflight path check; copy canonical constants |
| Words collapse/fabricate | line >12 words/5s | clause-split; accent-naming for dialect (done did/said) |
| Loop reset 2.1→3.0s | OPEN plate / repeated phrase | NEUTRAL plate; gate as fragment, split at reset |
| Mouth closed mid-line | legato missing | fragment spans only; never ship as continuous |

## Assembly + delivery

- Master audio: `album/ogg/track01.ogg` (240.96s for MV-36) — probe duration
  before mux; never `-shortest` against a guessed track.
- Assert picture frames == `round(duration*24)` (5783 for MV-36).
- Karaoke: `mvass` needs `{"words":[...]}` dict input; gate must PASS
  (cps/chars/duration violations = 0) before mux.
- Telegram delivery: ≤20 MB encode, one send per artifact (gateway crashes on
  repeat media sends). Full master stays on disk.
