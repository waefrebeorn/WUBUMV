#!/usr/bin/env python3
"""Duplicate-span audit for an assembled MV (user verdict
2026-12-27: "spaghetti has bad scene reuse").

Coverage that replays a master instrumental span at a second
timeline position is scene reuse even when each coverage source
is used only once -- the span already appears in the assembly
at its own position. This audit measures reuse directly on the
assembled video instead of trusting the coverage bookkeeping:
frames are d-hashed (9x8 gray gradient, 64 bit) at --fps, and
near-duplicate frame pairs separated by more than --min-gap
seconds are chained into duplicate spans (same offset diagonal,
consecutive samples). A span of >= --min-span seconds is
reported as REUSE with both timeline positions.

Calibrated on MV-22 smooth (2026-12-27): the three reused
coverage spans chained at mean dhash distance 1.9-3.2/64,
while the nearest similar-but-different shots (S06 chef vs
pasta machine, same set) sat at 6.7/64. Default threshold
6/64 separates replay from similar framing; a time-morphed
(+46%) re-encoded replay still chains. Exit 4 when reuse is found, 0 when clean, so delivery
scripts can gate on it. No generation, no fades: this only
measures.
"""
import argparse
import subprocess
import sys

W, H = 9, 8  # dhash grid: 8x8 gradient bits


def frame_hashes(path, fps=2.0):
    """64-bit dhash per sampled frame, in timeline order."""
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-an",
         "-vf", f"fps={fps},scale={W}:{H},format=gray",
         "-f", "rawvideo", "-"],
        capture_output=True, stdin=subprocess.DEVNULL)
    raw = r.stdout
    n = len(raw) // (W * H)
    hashes = []
    for i in range(n):
        f = raw[i * W * H:(i + 1) * W * H]
        h = 0
        for y in range(H):
            row = f[y * W:(y + 1) * W]
            for x in range(W - 1):
                h = (h << 1) | (1 if row[x] > row[x + 1] else 0)
        hashes.append(h)
    return hashes


def duplicate_spans(hashes, fps=2.0, threshold=6, min_gap=4.0,
                    min_span=1.5):
    """Chain near-duplicate pairs into spans.

    Returns [(t1_start, t1_end, t2_start, t2_end, mean_dist)]
    with t2 > t1 + min_gap. A time-morphed replay drifts off a
    fixed diagonal, so chaining allows the offset to move by
    one sample per step.
    """
    n = len(hashes)
    gap = int(min_gap * fps)
    # candidate pairs grouped by rounded offset diagonal
    pairs = {}  # (i, j) -> dist, only near duplicates
    for i in range(n):
        hi = hashes[i]
        for j in range(i + gap, n):
            d = bin(hi ^ hashes[j]).count("1")
            if d <= threshold:
                pairs[(i, j)] = d
    # chain: extend (i, j) by (i+1, j+1) or (i+1, j) / (i, j+1)
    # (morph drift), greedily longest-first, each pair used once
    used = set()
    spans = []
    for (i, j) in sorted(pairs, key=lambda p: (p[0], p[1])):
        if (i, j) in used:
            continue
        chain = [(i, j)]
        used.add((i, j))
        ci, cj = i, j
        while True:
            nxt = None
            for cand in ((ci + 1, cj + 1), (ci + 1, cj),
                         (ci, cj + 1), (ci + 2, cj + 1),
                         (ci + 1, cj + 2)):
                if cand in pairs and cand not in used:
                    nxt = cand
                    break
            if nxt is None:
                break
            chain.append(nxt)
            used.add(nxt)
            ci, cj = nxt
        t1a, t2a = chain[0]
        t1b, t2b = chain[-1]
        span1 = (t1b - t1a + 1) / fps
        span2 = (t2b - t2a + 1) / fps
        if min(span1, span2) >= min_span and len(chain) >= 3:
            md = sum(pairs[p] for p in chain) / len(chain)
            spans.append((t1a / fps, (t1b + 1) / fps,
                          t2a / fps, (t2b + 1) / fps, md))
    # merge overlapping reports (same reuse found from two seeds)
    spans.sort(key=lambda s: (s[2], s[0]))
    merged = []
    for s in spans:
        if merged and s[2] < merged[-1][3] and s[0] < merged[-1][1]:
            m = merged[-1]
            merged[-1] = (min(m[0], s[0]), max(m[1], s[1]),
                          min(m[2], s[2]), max(m[3], s[3]),
                          min(m[4], s[4]))
        else:
            merged.append(s)
    return merged


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=2.0)
    ap.add_argument("--threshold", type=int, default=6,
                    help="max dhash distance (bits/64) for a "
                         "near-duplicate frame pair")
    ap.add_argument("--min-gap", type=float, default=4.0,
                    help="min seconds between the two positions")
    ap.add_argument("--min-span", type=float, default=1.5,
                    help="min duplicate span seconds to report")
    a = ap.parse_args()
    hashes = frame_hashes(a.video, a.fps)
    if not hashes:
        print(f"duplicate_audit: no frames decoded from {a.video}",
              file=sys.stderr)
        return 2
    spans = duplicate_spans(hashes, a.fps, a.threshold,
                            a.min_gap, a.min_span)
    dur = len(hashes) / a.fps
    if spans:
        print(f"REUSE: {len(spans)} duplicate span(s) in "
              f"{a.video} ({dur:.1f}s sampled at {a.fps}fps)")
        for t1a, t1b, t2a, t2b, md in spans:
            print(f"  {t1a:.1f}-{t1b:.1f}s replayed at "
                  f"{t2a:.1f}-{t2b:.1f}s "
                  f"({min(t1b - t1a, t2b - t2a):.1f}s, "
                  f"mean dhash dist {md:.1f}/64)")
        return 4
    print(f"CLEAN: no duplicate span >= {a.min_span}s in "
          f"{a.video} ({dur:.1f}s sampled at {a.fps}fps, "
          f"threshold {a.threshold}/64)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
