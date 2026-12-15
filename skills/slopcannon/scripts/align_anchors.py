#!/usr/bin/env python3
"""align_anchors.py — propose PCHIP anchors for one take against one song window.

Inputs are two word lists measured independently:
  --take-words  a take's words.json  ({"words":[{word|w, start|s, end|e}]})
  --song-words  the song's words.json, same shape
  --t0 --t1     the song window this scene covers (seconds)

Output: the `pchip` piece dict that WUBUMV's projects/MV-*/work/assembly_build.py
consumes, plus every token dropped on either side. Dropped SONG words are
lip-sync holes: cover them with a cut, never by stretching the song.

This proposes anchors; it does not render. Read the report before pasting.

Usage:
  python align_anchors.py --take-words work/qc/mv22_s04_t2/words.json \
      --song-words album/track_audio/track03_words.json --t0 0 --t1 5
"""
import argparse
import difflib
import json
import re


def norm(w):
    return re.sub(r"[^a-z']", "", str(w).lower())


def load(path, text_keys, start_keys, end_keys):
    d = json.load(open(path, encoding="utf-8"))
    items = d.get("words", d) if isinstance(d, dict) else d
    out = []
    for it in items:
        text = next((it[k] for k in text_keys if k in it), "")
        start = next((it[k] for k in start_keys if k in it), None)
        end = next((it[k] for k in end_keys if k in it), None)
        if text and start is not None and norm(text):
            out.append({"word": text, "start": float(start),
                        "end": float(end if end is not None else start)})
    return out


def align(take_words, song_words):
    a = [norm(w["word"]) for w in take_words]
    b = [norm(w["word"]) for w in song_words]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    pairs, dropped_take, dropped_song = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                pairs.append((take_words[i1 + k]["start"], song_words[j1 + k]["start"]))
        elif tag == "replace":
            n = min(i2 - i1, j2 - j1)
            for k in range(n):
                pairs.append((take_words[i1 + k]["start"], song_words[j1 + k]["start"]))
            dropped_take += [take_words[i]["word"] for i in range(i1 + n, i2)]
            dropped_song += [song_words[j]["word"] for j in range(j1 + n, j2)]
        elif tag == "delete":
            dropped_take += [take_words[i]["word"] for i in range(i1, i2)]
        elif tag == "insert":
            dropped_song += [song_words[j]["word"] for j in range(j1, j2)]
    return pairs, dropped_take, dropped_song


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--take-words", required=True)
    ap.add_argument("--song-words", required=True)
    ap.add_argument("--t0", type=float, required=True)
    ap.add_argument("--t1", type=float, required=True)
    ap.add_argument("--take-name", default=None)
    a = ap.parse_args()

    tw = load(a.take_words, ("word", "w"), ("start", "s"), ("end", "e"))
    sw = [w for w in load(a.song_words, ("word", "w"), ("start", "s"), ("end", "e"))
          if a.t0 <= w["start"] < a.t1]
    if not tw or not sw:
        raise SystemExit("empty word list on one side — check the JSON shape and the window")

    pairs, dt, ds = align(tw, sw)
    keep = []
    for p in sorted(pairs):
        if not keep or (p[0] > keep[-1][0] and p[1] > keep[-1][1]):
            keep.append(p)
    if not keep:
        raise SystemExit("no monotonic anchors — the take is not singing this window")
    end_pair = (tw[-1]["end"], sw[-1]["end"])
    if end_pair[0] > keep[-1][0] and end_pair[1] > keep[-1][1]:
        keep.append(end_pair)

    name = a.take_name or "mvXX_sNN_tN"
    print(f"take words: {len(tw)} | song window {a.t0}-{a.t1}: {len(sw)} words")
    print(f"anchors: {len(keep) - 1} matched + END")
    print(f"dropped from take: {dt}")
    print(f"dropped from song: {ds}  <- each one is a lip-sync hole; cover it with a cut")
    span_take = keep[-1][0] - keep[0][0]
    span_song = keep[-1][1] - keep[0][1]
    if span_take > 0:
        print(f"overall ratio song/take = {span_song / span_take:.2f}x "
              f"(generation band 0.80-1.25x; outside it, reroll on PACING)")
    print("\nSCENES piece:")
    print(' ("S__", %.2f, %.2f, %d, [' % (a.t0, a.t1, round((a.t1 - a.t0) * 24)))
    print('   {"kind": "pchip", "take": "%s",' % name)
    print('    "anchors": [%s]}])' % ", ".join(f"({x:.2f}, {y:.2f})" for x, y in keep))


if __name__ == "__main__":
    main()
