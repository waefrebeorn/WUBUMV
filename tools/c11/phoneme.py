#!/usr/bin/env python3
"""Phoneme units + HARD SYNC GATE (user hard rule, 2026-12-25).

"If its not synced proper ITS REJECTED. ... you squished footage and
did not match its phoneme timing to the song. I SAID PER SYLLABLE."

Two pieces, both pure/testable:

1. Grapheme-to-phoneme grouping. MMS_FA forced alignment gives a
   span per CHARACTER (forced_align.py). Characters are grouped
   into phoneme units (digraphs ch/sh/th/ph/ng/ck/qu/wh, vowel
   teams, r-controlled vowels, silent final e) so each phoneme
   inherits the aligned span of its letters on BOTH the song side
   and the take side. ENDPOINT ALIGNMENT (user, 2026-12-26):
   anchors go at BOTH the beginning AND the end of every phoneme
   (take start->song start, take end->song end); both endpoint
   errors are then checked after the warp.

   This is an English grapheme heuristic, not a pronouncing
   dictionary: it groups letters the way English usually sounds
   them. It never invents timing -- every phoneme time comes from
   the CTC alignment of that phoneme's own letters.

2. hard_gate(): the REJECTED verdict. A scene is substituted into
   a music video ONLY if sync is measured proper:
     - no BAD-SYLLABLE / BAD-GAP segment, alignment >= 80%
     - SPLICE MAP proven: take audio is lip-synced to its video
       (user correction 2026-12-26), so take-audio FA timing IS
       the video's per-syllable timing. The gate measures that
       splice (phoneme errors below), not a generic mouth ROI.
       Mouth ROI is advisory: INCONCLUSIVE (face small/dark,
       generic ROI) does not reject a proven splice; a CONCLUSIVE
       mouth disagreement (corr >= 0.3 and after-lag off, or
       confident windowed scan) falsifies the take A/V premise
       for that take and DOES reject.
     - mouth-peak error after warp gates only when the mouth
       signal is conclusive: >= 70% coverage, median <= 80ms,
       <= 25% > 120ms
     - phoneme error after warp (BOTH take phoneme endpoints --
       start and end -- mapped through the framemap vs song
       phoneme start/end): median |err| <= 60ms, p90 <= 120ms,
       no nucleus (vowel) endpoint > 150ms
   Anything else = REJECTED: named, kept at master timing, never
   substituted, render written as .REJECTED.mp4 for inspection.
"""
import re

# grapheme unit -> (phoneme label, is_vowel). Longest match wins.
UNITS = {
    "tch": ("CH", 0), "dge": ("JH", 0),
    "sh": ("SH", 0), "ch": ("CH", 0), "th": ("TH", 0),
    "ph": ("F", 0), "wh": ("W", 0), "ng": ("NG", 0),
    "ck": ("K", 0), "qu": ("KW", 0), "gh": ("G", 0),
    "ea": ("IY", 1), "ee": ("IY", 1), "ai": ("EY", 1),
    "ay": ("EY", 1), "oa": ("OW", 1), "ow": ("OW", 1),
    "oo": ("UW", 1), "ou": ("AW", 1), "oi": ("OY", 1),
    "oy": ("OY", 1), "au": ("AO", 1), "aw": ("AO", 1),
    "ew": ("UW", 1), "ie": ("IY", 1), "ei": ("EY", 1),
    "ue": ("UW", 1), "ui": ("UW", 1), "ey": ("EY", 1),
    "ar": ("AAR", 1), "er": ("ER", 1), "ir": ("ER", 1),
    "or": ("AOR", 1), "ur": ("ER", 1),
    "a": ("AE", 1), "e": ("EH", 1), "i": ("IH", 1),
    "o": ("AA", 1), "u": ("AH", 1), "y": ("IY", 1),
    "b": ("B", 0), "c": ("K", 0), "d": ("D", 0), "f": ("F", 0),
    "g": ("G", 0), "h": ("HH", 0), "j": ("JH", 0), "k": ("K", 0),
    "l": ("L", 0), "m": ("M", 0), "n": ("N", 0), "p": ("P", 0),
    "q": ("K", 0), "r": ("R", 0), "s": ("S", 0), "t": ("T", 0),
    "v": ("V", 0), "w": ("W", 0), "x": ("KS", 0), "z": ("Z", 0),
}
VOWELS = set("aeiou")


def grapheme_units(word):
    """[(grapheme, phoneme, is_vowel, char_start, char_end)] for a
    normalized (a-z') word. Silent final e (after a consonant, word
    has another vowel, not consonant+le) merges into the previous
    unit instead of becoming its own phoneme. Doubled consonants
    are one phoneme. Apostrophes ride along with the prior unit."""
    w = re.sub(r"[^a-z']", "", word.lower())
    units, i = [], 0
    while i < len(w):
        if w[i] == "'":
            if units:
                g, p, v, a, _b = units[-1]
                units[-1] = (g + "'", p, v, a, i + 1)
            i += 1
            continue
        for n in (3, 2, 1):
            if i + n > len(w):
                continue
            g = w[i:i + n]
            if g in UNITS:
                p, v = UNITS[g]
                # doubled consonant = one phoneme (spaghetti tt)
                if n == 1 and not v and units and units[-1][0] == g \
                        and units[-1][4] == i:
                    pg, pp, pv, pa, _pb = units[-1]
                    units[-1] = (pg + g, pp, pv, pa, i + 1)
                else:
                    units.append((g, p, v, i, i + n))
                i += n
                break
        else:
            i += 1
    # silent final e: "love", "spaghetti" no; consonant+le keeps it
    if len(units) >= 2 and units[-1][0] == "e" \
            and not units[-2][0].endswith("l") \
            and any(u[2] for u in units[:-1]):
        g, p, v, a, b = units[-2]
        units[-2] = (g + "e", p, v, a, units[-1][4])
        units.pop()
    return units


def phoneme_spans(word, char_spans, syllable_ranges):
    """Phonemes of one word with aligned times.

    char_spans: [(start_s, end_s, score)] per normalized character.
    syllable_ranges: [(char_start, char_end)] per syllable.
    Returns [{phoneme, grapheme, start, end, score, syllable,
    nucleus, syllable_onset}] -- nucleus = first vowel phoneme of
    its syllable (mouth-open point), syllable_onset = first
    phoneme of its syllable."""
    out = []
    seen_nucleus = set()
    for g, p, v, a, b in grapheme_units(word):
        seg = char_spans[a:b] or char_spans[-1:]
        if not seg:
            continue
        syl = next((i for i, (s0, s1) in enumerate(syllable_ranges)
                    if s0 <= a < s1), len(syllable_ranges) - 1)
        nucleus = bool(v) and syl not in seen_nucleus
        if nucleus:
            seen_nucleus.add(syl)
        out.append({
            "phoneme": p, "grapheme": g,
            "start": round(seg[0][0], 3), "end": round(seg[-1][1], 3),
            "score": round(sum(c[2] for c in seg) / len(seg), 3),
            "syllable": syl, "nucleus": nucleus,
            "syllable_onset": not any(u["syllable"] == syl for u in out),
            "vowel": bool(v)})
    # ENDPOINT TILING (2026-12-26 whole-video diagnosis): CTC char
    # spans are peaky -- a phoneme's letters occupy 1-3 frames and
    # the sustain/transition after them is blank. Anchoring the
    # raw char end created absurd endpoint pairs (MV-22 S22
    # sauce~AO 3.2% then ~AO~end 325%: word ratio was 186%) and
    # 1-char words ('I' = 20ms song vs 220ms take = 1100% BAD +
    # 1.1s hold). A phoneme ENDS when the next phoneme BEGINS:
    # tile ends to the next phoneme onset inside the word. The
    # word-final phoneme end is the word end (caller extends word
    # ends over sustain); it must never precede its own onset.
    for cur, nxt in zip(out, out[1:]):
        if nxt["start"] > cur["start"]:
            cur["end"] = nxt["start"]
    if out:
        word_end = max(c[1] for c in char_spans) if char_spans else out[-1]["end"]
        out[-1]["end"] = round(max(out[-1]["end"], word_end,
                                   out[-1]["start"] + 0.02), 3)
    return out


# --- hard gate thresholds (SAUCE/38; change there and here together)
GATE = {
    "align_min": 0.80,
    "mouth_corr_min": 0.30,
    "mouth_lag_max_frames": 2,
    "peak_coverage_min": 0.70,
    "peak_median_max_ms": 80,
    "peak_over120_frac_max": 0.25,
    "phon_median_max_ms": 60,
    "phon_p90_max_ms": 120,
    "nucleus_max_ms": 150,
}


def _pct(sorted_vals, q):
    if not sorted_vals:
        return None
    k = min(len(sorted_vals) - 1, int(q * len(sorted_vals)))
    return sorted_vals[k]


def hard_gate(bad, align_frac, mouth_inconclusive, mouth_lag_ok,
              scan_falsifies, peak_errs_ms, n_syllables,
              phon_errs_ms, nucleus_errs_ms, gate=GATE):
    """Returns (passed, reasons, stats). passed=False means
    REJECTED: not synced proper (or not proven synced), never
    substituted. peak_errs_ms/phon_errs_ms are |err| lists."""
    reasons = []
    if bad:
        reasons.append("BAD-SYLLABLE/BAD-GAP segment present")
    if align_frac < gate["align_min"]:
        reasons.append(f"alignment {align_frac:.0%} < "
                       f"{gate['align_min']:.0%}")
    # Splice-map gate (2026-12-26): take audio FA = video timing.
    # Mouth INCONCLUSIVE is a failed ROI measurement, not failed
    # sync -- it must not override a proven per-phoneme splice.
    # Conclusively wrong mouth still falsifies and rejects.
    if not mouth_inconclusive and not mouth_lag_ok:
        reasons.append("mouth conclusively disagrees: after-lag "
                       "not near 0 (take A/V premise falsified)")
    if scan_falsifies:
        reasons.append("windowed mouth scan confidently disagrees")
    peaks = sorted(peak_errs_ms)
    coverage = len(peaks) / max(1, n_syllables)
    peak_med = _pct(peaks, 0.5)
    over = (sum(1 for e in peaks if e > 120) / len(peaks)) if peaks else 1.0
    if not mouth_inconclusive:  # peak gate only on a real signal
        if coverage < gate["peak_coverage_min"]:
            reasons.append(f"mouth-peak coverage {coverage:.0%} < "
                           f"{gate['peak_coverage_min']:.0%}")
        if peak_med is None or peak_med > gate["peak_median_max_ms"]:
            reasons.append(f"mouth-peak median |err| "
                           f"{peak_med if peak_med is None else round(peak_med)}ms "
                           f"> {gate['peak_median_max_ms']}ms")
        if over > gate["peak_over120_frac_max"]:
            reasons.append(f"{over:.0%} of syllables mouth-peak err "
                           f">120ms (max {gate['peak_over120_frac_max']:.0%})")
    phon = sorted(phon_errs_ms)
    phon_med, phon_p90 = _pct(phon, 0.5), _pct(phon, 0.9)
    nuc_max = max(nucleus_errs_ms) if nucleus_errs_ms else None
    if not phon:
        reasons.append("no phoneme timing measured")
    else:
        if phon_med > gate["phon_median_max_ms"]:
            reasons.append(f"phoneme median |err| {phon_med:.0f}ms > "
                           f"{gate['phon_median_max_ms']}ms")
        if phon_p90 > gate["phon_p90_max_ms"]:
            reasons.append(f"phoneme p90 |err| {phon_p90:.0f}ms > "
                           f"{gate['phon_p90_max_ms']}ms")
    if nuc_max is None:
        reasons.append("no nucleus phoneme measured")
    elif nuc_max > gate["nucleus_max_ms"]:
        reasons.append(f"worst nucleus phoneme |err| {nuc_max:.0f}ms "
                       f"> {gate['nucleus_max_ms']}ms")
    stats = {"peak_coverage": round(coverage, 2),
             "peak_median_ms": None if peak_med is None else round(peak_med),
             "peak_over120_frac": round(over, 2),
             "phon_median_ms": None if phon_med is None else round(phon_med),
             "phon_p90_ms": None if phon_p90 is None else round(phon_p90),
             "nucleus_max_ms": None if nuc_max is None else round(nuc_max),
             "n_phonemes": len(phon), "n_nuclei": len(nucleus_errs_ms)}
    return (not reasons), reasons, stats
