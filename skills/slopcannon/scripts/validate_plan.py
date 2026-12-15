"""Pre-flight a cut plan before encoding. Run it every build.

    python validate_plan.py <plan.py> <takes_dir> [--end SECONDS] [--settings settings.json]
                             [--max-street 0.45] [--exempt V22,V24]

--exempt names slots that carry a meaning-critical beat (the wall under "break these walls
down", the gold turn on the last line). Those slots are skipped in the neighbour checks:
the beat is allowed to sit beside a shot from the same world where an ordinary slot would
be sent back. Use it for a handful of slots, never to make a street-heavy plan pass — the
share and run caps still apply, and whatever you exempt belongs in the delivery summary so
the user knows the cut was allowed one adjacency and why.

A plan is a list of slots:
    ("V01", 0.000, 4.514, [{"kind": "uniform", "take": "c00_t1", "t0": 0.2, "t1": 4.7,
                            "s0": 0.0, "s1": 4.514}, ...])
Clip pieces use {"kind": "clip", "clip": "assets/broll/x.mp4", ...} instead of a take.

Checks, in the order they bite:

1. contiguity      every slot starts where the last one ended (gaps break the song clock)
2. frame frames    every piece yields >= 1 frame at 24 fps; rounding can produce negatives
                   and ffmpeg dies with "Value error: Result too large"
3. take windows    t1 - t0 must fit inside the take's measured duration; taking 3.55 -> 6.90
                   from a 5.17 s file silently shortens the master instead of erroring
4. coverage        the pieces of a slot must span exactly s1 - s0
5. total           sum of piece frames, so the caller can assert the encoded file matches
6. settings        with --settings {take: setting}, no two neighbours may share a setting;
                   two street shots may not sit side by side whatever their sub-label
                   (street_mcu after street_wide is still the same street to the viewer), no
                   backdrop may run more than three shots, and the street share is capped
                   globally (--max-street, default 0.45) and per third of the song so the
                   street shots cannot all cluster at the end — the repeat the eye catches,
                   which a pixel distance misses

Exit code 1 on any problem, printing the offending slot.
"""
import importlib.util
import pathlib
import subprocess
import sys
from collections import Counter

FPS = 24
FP = r"C:/Users/eman5/wubu/tools/bin/ffprobe.exe"


def load(path):
    spec = importlib.util.spec_from_file_location("plan", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SLOTS


def dur_of(takes: pathlib.Path, name: str, cache={}):
    if name in cache:
        return cache[name]
    f = takes / f"{name}.mp4"
    d = 0.0
    if f.exists():
        d = float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration",
                                  "-of", "csv=p=0", str(f)],
                                 capture_output=True, text=True).stdout.strip() or 0)
    cache[name] = d
    return d


def main():
    plan_path = pathlib.Path(sys.argv[1])
    takes = pathlib.Path(sys.argv[2])
    want_end = None
    if "--end" in sys.argv:
        want_end = float(sys.argv[sys.argv.index("--end") + 1])

    slots = load(plan_path)
    problems = []
    used = Counter()
    frames = 0
    prev_end = 0.0
    for name, s0, s1, pieces in slots:
        if abs(s0 - prev_end) > 0.02:
            problems.append(f"{name}: gap/overlap, previous end {prev_end:.3f} vs start {s0:.3f}")
        prev_end = s1
        covered = 0.0
        for i, p in enumerate(pieces, 1):
            n = round(p["s1"] * FPS) - round(p["s0"] * FPS)
            frames += n
            covered += p["s1"] - p["s0"]
            if n <= 0:
                problems.append(f"{name}.{i}: {n} frames (s {p['s0']} -> {p['s1']})")
            if p.get("kind") == "clip":
                continue
            used[p["take"]] += 1
            have = dur_of(takes, p["take"])
            if have == 0:
                problems.append(f"{name}.{i}: take {p['take']} missing from {takes}")
                continue
            need = p["t1"] - p["t0"]
            if need > have - p["t0"] + 0.03:
                problems.append(f"{name}.{i}: {p['take']} window {p['t0']:.2f}-{p['t1']:.2f} "
                                f"needs {need:.2f}s, file is {have:.2f}s")
        if abs(covered - (s1 - s0)) > 0.03:
            problems.append(f"{name}: pieces cover {covered:.3f}s but slot is {s1 - s0:.3f}s")
        if want_end and abs(s1 - want_end) < 0.01:
            pass

    # a take used twice is a repeated shot in the finished cut — the user sees it immediately
    for take, n in used.items():
        if n > 1:
            problems.append(f"take {take} used {n} times (every shot must be a distinct take)")

    # setting adjacency: a take fired from the same plate as its neighbour reads as a repeat
    # however different the file is, so the plan carries a take -> setting map.
    if "--settings" in sys.argv:
        import json
        settings = json.loads(pathlib.Path(sys.argv[sys.argv.index("--settings") + 1]).read_text())
        settings = settings.get("settings", settings)
        seq = []
        slot_of = []
        exempt = set()
        if "--exempt" in sys.argv:
            exempt = {s.strip() for s in sys.argv[sys.argv.index("--exempt") + 1].split(",") if s.strip()}
        for name, s0, s1, pieces in slots:
            for p in pieces:
                seq.append("broll" if p.get("kind") == "clip" else settings.get(p.get("take"), "?"))
                slot_of.append(name)
        def world(s):
            return "street" if s.startswith("street") or s == "ots" else s

        for i in range(1, len(seq)):
            if seq[i] == "?" or seq[i - 1] == "?":
                continue
            if slot_of[i] in exempt or slot_of[i - 1] in exempt:
                print(f"  exempt {slot_of[i]}: allowed beside {seq[i - 1]}")
                continue
            if seq[i] == seq[i - 1]:
                problems.append(f"shots {i} and {i + 1} share the setting '{seq[i]}'")
            elif world(seq[i]) == "street" and world(seq[i - 1]) == "street":
                problems.append(
                    f"shots {i} and {i + 1} are both on the street "
                    f"('{seq[i - 1]}' then '{seq[i]}') — a new angle is not a new room")
        run = best = 0
        for s in seq:
            run = run + 1 if world(s) == "street" else 0
            best = max(best, run)
        if best > 3:
            problems.append(f"{best} street shots in a row (cap is 3) — interleave a room")
        cap = 0.45
        if "--max-street" in sys.argv:
            cap = float(sys.argv[sys.argv.index("--max-street") + 1])
        street_total = sum(1 for s in seq if world(s) == "street")
        share = street_total / max(1, len(seq))
        if share > cap + 1e-9:
            problems.append(f"{street_total}/{len(seq)} shots on the street "
                            f"({share:.0%}) — cap is {cap:.0%}; fire more room takes")
        third = max(1, len(seq) // 3)
        for k in range(3):
            chunk = seq[k * third:(k + 1) * third] if k < 2 else seq[2 * third:]
            n = sum(1 for s in chunk if world(s) == "street")
            if chunk and n > max(2, round(cap * len(chunk))):
                problems.append(f"third {k + 1}: {n}/{len(chunk)} street shots — "
                                f"a global cap lets them cluster in one stretch")
        print(f"settings={len(set(seq))} longest_street_run={best} "
              f"street={street_total}/{len(seq)} ({share:.0%})")

    print(f"slots={len(slots)} frames={frames} ({frames / FPS:.3f}s) end={prev_end:.3f} "
          f"distinct_takes={len(used)}")
    if want_end and abs(prev_end - want_end) > 0.02:
        problems.append(f"plan ends at {prev_end:.3f}, song is {want_end:.3f}")
    for p in problems:
        print("  FAIL", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
