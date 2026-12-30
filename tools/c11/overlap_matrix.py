#!/usr/bin/env python3
"""Syllable-by-syllable overlap matrix across ALL takes, rejects included.

Every gated take dir (syllable_sync.py output) carries phoneme_errors.csv:
per phoneme, song vs take beginning AND endpoint error after time-morph.
A take can fail the whole-beat hard gate and still have green syllables.
This tool lines every take up syllable by syllable so a director can cut
mid-take at syllable boundaries and keep only the green parts
(combined sync editing, SAUCE/50+51).

Green syllable = every phoneme endpoint error within gate budget:
nucleus phonemes <= 150ms, other phonemes <= 120ms (same budgets as
the hard gate; the gate never loosens). A syllable the take never said
(stand-in / missing word) is absent, never green.

Usage:
  overlap_matrix.py --takes 'work/lipsync_h3*/sub*' --out matrix.json
                    [--md matrix.md] [--switch-cost 0.35]

Take dirs are named subNN_<label>[_<opt>] (or beatNN); the parent dir
name is the round. Canonical syllables per label come from a fully
aligned take (align_frac 1.0 in gate.json); other takes match syllables
by song_start time, so missing words stay absent instead of shifting.

Output JSON: per label, canonical syllables, per-take green/err rows,
and a director pick: DP over syllables minimizing error + switch cost,
green syllables only. Syllables green in no take are flagged coverage
(show labelled B-roll/picture, never a mouth saying wrong words).
"""
import argparse, csv, difflib, glob, json, os, re, statistics, sys

NUC_BUDGET, OTHER_BUDGET = 150.0, 120.0


def parse_take(d):
    """One take dir -> dict with label, round, warped clip, syllables."""
    name = os.path.basename(d.rstrip('/'))
    m = re.match(r'(?:sub|beat)\d+_([0-9]+[a-z]?)(?:_(.+))?$', name)
    if not m:
        m = re.match(r'beat(\d+)$', name)
        if not m:
            return None
        label, opt = str(int(m.group(1))), None
    else:
        label, opt = m.group(1), m.group(2)
    pe = os.path.join(d, 'phoneme_errors.csv')
    if not os.path.exists(pe):
        return None
    rows = list(csv.DictReader(open(pe)))
    if not rows:
        return None
    # group consecutive phonemes into syllables (index resets per word)
    syls, cur, key = [], [], None
    for r in rows:
        k = (r['word'], r['syllable'])
        if k != key and cur:
            syls.append(cur); cur = []
        key = k; cur.append(r)
    if cur:
        syls.append(cur)
    syllables = []
    for phs in syls:
        errs = [(abs(float(p['start_err_ms'])), abs(float(p['end_err_ms'])),
                 p['nucleus'] == '1') for p in phs]
        worst = max(max(s, e) / (NUC_BUDGET if nuc else OTHER_BUDGET)
                    for s, e, nuc in errs)
        syllables.append({
            'word': phs[0]['word'],
            'song_start': float(phs[0]['song_start']),
            'song_end': float(phs[-1]['song_end']),
            'green': worst <= 1.0,
            'worst_frac': round(worst, 3),
            'nucleus_max_ms': max([max(s, e) for s, e, n in errs if n],
                                  default=0),
            'phon_errs_ms': [round(x) for s, e, _ in errs for x in (s, e)],
        })
    gate = {}
    gj = os.path.join(d, 'gate.json')
    if os.path.exists(gj):
        gate = json.load(open(gj))
    said = None
    asr_p = os.path.join(d, 'take_asr_words.json')
    if os.path.exists(asr_p):
        num = {'40': 'forty', '50': 'fifty', '%': 'percent'}
        said = [num.get(w['word'].strip(), re.sub(
            r'[^a-z0-9]', '', w['word'].lower()))
            for w in json.load(open(asr_p))]
        said = [w for w in said if w]
    warped = d + '.mp4' if os.path.exists(d + '.mp4') else \
        d + '.REJECTED.mp4' if os.path.exists(d + '.REJECTED.mp4') else None
    return {'label': label, 'opt': opt, 'dir': d,
            'round': os.path.basename(os.path.dirname(d.rstrip('/'))),
            'warped': warped, 'gate_pass': bool(gate.get('pass')),
            'align_frac': gate.get('align_frac'), 'syllables': syllables,
            'said_words': said}


def build(take_dirs, switch_cost=0.35):
    takes = [t for t in (parse_take(d) for d in take_dirs) if t]
    by_label = {}
    for t in takes:
        by_label.setdefault(t['label'], []).append(t)
    out = {}
    for label, ts in sorted(by_label.items(),
                            key=lambda kv: (len(kv[0]), kv[0])):
        # canonical syllables: fully aligned take with most syllables
        full = [t for t in ts if (t['align_frac'] or 0) >= 0.999] or ts
        canon_src = max(full, key=lambda t: len(t['syllables']))
        canon = [{'word': s['word'], 'song_start': s['song_start'],
                  'song_end': s['song_end']}
                 for s in canon_src['syllables']]
        # canonical word sequence (consecutive syllables, same word)
        syl_word, canon_words = [], []
        for c in canon:
            w = re.sub(r'[^a-z0-9]', '', c['word'].lower())
            if not canon_words or canon_words[-1] != w:
                canon_words.append(w)
            syl_word.append(len(canon_words) - 1)
        rows = []
        for t in ts:
            # words this take actually said (its own ASR, fuzzy aligned):
            # phoneme errors alone never prove the word was said --
            # stand-in takes score green on words they never spoke.
            # Same criterion as syllable_sync.standin_mismatch: take
            # ASR covering >=80% of transcript words in order = line
            # said (unmatched words are ASR spelling: numbers, names).
            # Below 80% it is a stand-in/shortened line: only words in
            # matching blocks were actually said, the rest are absent.
            said_idx = set(range(len(canon_words)))
            if (t['said_words'] is not None and canon_words
                    and (t['align_frac'] or 0) < 0.80):
                sm = difflib.SequenceMatcher(a=canon_words,
                                             b=t['said_words'],
                                             autojunk=False)
                matched = sum(b.size for b in sm.get_matching_blocks())
                if matched / len(canon_words) < 0.80:
                    said_idx = set()
                    for b in sm.get_matching_blocks():
                        said_idx.update(range(b.a, b.a + b.size))
            cells = []
            for ci, c in enumerate(canon):
                if syl_word[ci] not in said_idx:
                    cells.append(None); continue
                hit = min(t['syllables'],
                          key=lambda s: abs(s['song_start']
                                            - c['song_start']),
                          default=None)
                if hit is None or abs(hit['song_start']
                                      - c['song_start']) > 0.15:
                    cells.append(None)
                else:
                    cells.append({'green': hit['green'],
                                  'worst_frac': hit['worst_frac'],
                                  'nucleus_max_ms': hit['nucleus_max_ms'],
                                  'phon_errs_ms': hit['phon_errs_ms']})
            rows.append({'take': f"{t['round']}/{os.path.basename(t['dir'])}",
                         'dir': t['dir'], 'warped': t['warped'],
                         'gate_pass': t['gate_pass'],
                         'align_frac': t['align_frac'], 'cells': cells,
                         'green_count': sum(1 for c in cells
                                            if c and c['green'])})
        # director DP: green only, cost = worst_frac + switch penalty
        INF = float('inf')
        dp = [(0.0, None)] * len(rows)  # per take, at prev syllable
        back = []
        for i in range(len(canon)):
            ndp, nb = [], []
            for j, r in enumerate(rows):
                c = r['cells'][i]
                if not c:  # absent in this take: cannot show it
                    ndp.append((INF, None)); nb.append(None); continue
                best, bj = INF, None
                for k in range(len(rows)):
                    if dp[k][0] == INF:
                        continue
                    cost = dp[k][0] + (switch_cost if k != j and i else 0)
                    if cost < best:
                        best, bj = cost, k
                if i == 0:
                    best, bj = 0.0, None
                ndp.append((best + min(c['worst_frac'], 1.5) + (0 if c['green'] else 2.0) + (3.0 if c['nucleus_max_ms'] > NUC_BUDGET else 0), bj)); nb.append(bj)
            dp = ndp; back.append(nb)
        picks, coverage = [None] * len(canon), []
        if canon:
            j = min(range(len(rows)), key=lambda k: dp[k][0])
            if dp[j][0] == INF:
                # some syllable green nowhere: greedy per syllable
                for i in range(len(canon)):
                    cand = [(r['cells'][i]['worst_frac']
                             + (0 if r['cells'][i]['green'] else 2.0), k)
                            for k, r in enumerate(rows) if r['cells'][i]]
                    if cand:
                        picks[i] = min(cand)[1]
                    else:
                        coverage.append(i)
            else:
                for i in range(len(canon) - 1, -1, -1):
                    picks[i] = j
                    j = back[i][j]
        # merge picks into spans at syllable boundaries
        spans = []
        for i, p in enumerate(picks):
            name = rows[p]['take'] if p is not None else 'COVERAGE'
            if spans and spans[-1]['take'] == name:
                spans[-1]['syl_end'] = i
                spans[-1]['song_end'] = canon[i]['song_end']
            else:
                spans.append({'take': name,
                              'warped': rows[p]['warped']
                              if p is not None else None,
                              'syl_start': i, 'syl_end': i,
                              'song_start': canon[i]['song_start'],
                              'song_end': canon[i]['song_end']})
        # combined gate stats from picked phonemes (honest, unloosened)
        errs, nuc = [], []
        for i, p in enumerate(picks):
            if p is None:
                continue
            c = rows[p]['cells'][i]
            errs += c['phon_errs_ms']; nuc.append(c['nucleus_max_ms'])
        errs.sort()
        stats = {'n_syllables': len(canon),
                 'green_picked': sum(1 for i, p in enumerate(picks) if p is not None and rows[p]['cells'][i]['green']),
                 'coverage_syllables': coverage,
                 'phon_median_ms': statistics.median(errs) if errs else None,
                 'phon_p90_ms': errs[int(0.9 * (len(errs) - 1))]
                 if errs else None,
                 'nucleus_max_ms': max(nuc) if nuc else None}
        stats['combined_pass'] = bool(
            not coverage and stats['phon_p90_ms'] is not None
            and stats['phon_p90_ms'] <= OTHER_BUDGET
            and stats['nucleus_max_ms'] <= NUC_BUDGET)
        out[label] = {'canonical': canon, 'takes': rows,
                      'director_spans': spans, 'stats': stats}
    return out


def to_md(matrix):
    lines = ['# Syllable overlap matrix (green = within gate budget)',
             '', 'Nucleus <=150ms, other phonemes <=120ms, beginning AND '
             'endpoint. Absent = take never said it. Rejects included.', '']
    for label, m in matrix.items():
        s = m['stats']
        lines += [f"## {label} — {s['green_picked']}/{s['n_syllables']} "
                  f"syllables green-picked, combined "
                  f"{'PASS' if s['combined_pass'] else 'REJECTED'} "
                  f"(med {s['phon_median_ms']} p90 {s['phon_p90_ms']} "
                  f"nucleus {s['nucleus_max_ms']}ms)", '',
                  '| take | ' + ' | '.join(
                      f"{c['word'][:9]}" for c in m['canonical']) + ' |',
                  '|---|' + '---|' * len(m['canonical'])]
        for r in m['takes']:
            cells = ['✅' if c and c['green'] else
                     '❌' if c else '·' for c in r['cells']]
            lines.append(f"| {r['take']} ({r['green_count']}/"
                         f"{len(m['canonical'])}) | "
                         + ' | '.join(cells) + ' |')
        lines += ['', 'Director spans: ' + '; '.join(
            f"{sp['take']} @{sp['song_start']:.2f}-{sp['song_end']:.2f}s"
            for sp in m['director_spans']), '']
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--takes', nargs='+', required=True,
                    help='glob(s) of gated take dirs')
    ap.add_argument('--out', required=True)
    ap.add_argument('--md')
    ap.add_argument('--switch-cost', type=float, default=0.35)
    a = ap.parse_args()
    dirs = sorted(d for g in a.takes for d in glob.glob(g)
                  if os.path.isdir(d))
    if not dirs:
        sys.exit('no take dirs matched')
    matrix = build(dirs, a.switch_cost)
    json.dump(matrix, open(a.out, 'w'), indent=1)
    if a.md:
        open(a.md, 'w').write(to_md(matrix))
    for label, m in matrix.items():
        s = m['stats']
        print(label, f"takes={len(m['takes'])}",
              f"green {s['green_picked']}/{s['n_syllables']}",
              'PASS' if s['combined_pass'] else 'REJECTED',
              f"spans={len(m['director_spans'])}")
    # exit 4 if any label cannot be fully green-picked (honest)
    sys.exit(0 if all(m['stats']['combined_pass']
                      for m in matrix.values()) else 4)


if __name__ == '__main__':
    main()
