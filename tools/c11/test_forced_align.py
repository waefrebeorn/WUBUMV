#!/usr/bin/env python3
"""Known-answer tests for forced_align CTC trellis (no model needed:
synthetic emissions). Run: python3 test_forced_align.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forced_align as fa

VOCAB = {"<blank>": 0, "<pad>": 1, "</s>": 2, "<unk>": 3,
          **{c: 4 + i for i, c in enumerate("abcdefghijklmnopqrstuvwxyz")}}


def emissions_for(seq, vocab_size=31):
    logp = np.full((len(seq), vocab_size), -9.0)
    for t, tok in enumerate(seq):
        logp[t, tok] = -0.01
    return logp


def main():
    a, b = VOCAB["a"], VOCAB["b"]
    # blank a a blank b b blank -> a=[1,3) b=[4,6)
    spans = fa.ctc_viterbi(emissions_for([0, a, a, 0, b, b, 0]), [a, b])
    assert spans[0][:2] == (1, 3) and spans[1][:2] == (4, 6), spans
    assert all(s[2] > 0.9 for s in spans)
    # repeated char must split at the blank: a blank a a blank
    spans = fa.ctc_viterbi(emissions_for([a, 0, a, a, 0]), [a, a])
    assert spans[0][:2] == (0, 1) and spans[1][:2] == (2, 4), spans
    # token with no emission support still gets a placed span, low score
    spans = fa.ctc_viterbi(emissions_for([0, a, 0, 0]), [a, b])
    assert spans[1][2] < 0.01, spans
    # transcript tokens: word separator between words, chars mapped
    toks, dropped = fa.transcript_tokens(["Meat-balls!", "yeah"], VOCAB)
    assert dropped == [], dropped
    ids = [t[0] for t in toks]
    assert fa.WORD_SEP in ids and len(ids) == 9 + 1 + 4, ids
    # syllable onsets read off char spans (monkeypatch model pieces)
    fa.load_vocab = lambda model_dir=None: VOCAB
    words = ["ab"]
    logp = emissions_for([0, a, a, 0, b, b, 0])
    out = fa.align_transcript(np.zeros(16000), 16000, words,
                              lambda w: ["a", "b"], logp=logp)
    assert out[0]["start"] == 0.02 and out[0]["end"] == 0.12, out
    assert out[0]["syllables"][0][1] == 0.02, out
    assert out[0]["syllables"][1][1] == 0.08, out
    # intra-word blank penalty: blank run between same-word chars
    # is charged, so the path cannot idle in blank and let the
    # next char drift late -- it occupies a character state
    # through the sustain instead. Inter-word blank (separator
    # between) stays free.
    logp = emissions_for([0, a, 0, 0, 0, b, 0])
    plain = fa.ctc_viterbi(logp, [a, b], token_group_idx=[0, 0])
    charged = fa.ctc_viterbi(logp, [a, b], token_group_idx=[0, 0],
                             intra_blank_penalty=10.0)
    assert plain[0][:2] == (1, 2) and plain[1][:2] == (5, 6), plain
    assert charged[1][0] < plain[1][0], charged
    free = fa.ctc_viterbi(logp, [a, fa.WORD_SEP, b],
                          token_group_idx=[0, -1, 1],
                          intra_blank_penalty=10.0)
    assert free[0][:2] == (1, 2), free
    # posterior centroid onset centres on occupancy mass, later
    # than the Viterbi first-occupied frame on a smeared emission;
    # cap clamps it near the Viterbi onset
    logp = np.full((9, 31), -9.0)
    logp[:, 0] = -0.7
    logp[1:6, a] = -0.7
    logp[7, b] = -0.01
    logp[0, a] = -9.0
    vit = fa.ctc_viterbi(logp, [a, b])
    post = fa.ctc_viterbi(logp, [a, b], span_mode="posterior")
    capped = fa.ctc_viterbi(logp, [a, b], span_mode="posterior",
                            posterior_cap_frames=1)
    assert post[0][0] > vit[0][0], (vit, post)
    assert capped[0][0] <= vit[0][0] + 1, (vit, capped)
    assert post[1][0] == vit[1][0] == 7, (vit, post)
    # repeat-penalty exemption: intra-word blank penalty charged
    # only for non-exempt groups (chant repeats exempt, SAUCE/45)
    logp = emissions_for([0, a, 0, 0, 0, b, 0])
    exempt = fa.ctc_viterbi(logp, [a, b], token_group_idx=[0, 0],
                            intra_blank_penalty=10.0,
                            penalty_exempt_groups={0})
    assert exempt[0][:2] == plain[0][:2] and exempt[1][:2] == plain[1][:2], exempt
    # single-char onset_std: held-vowel posterior mass centroid is
    # sustain centre; onset = centroid - 1 sigma moves it earlier,
    # multi-char group tokens are untouched
    logp = np.full((12, 31), -9.0)
    logp[:, 0] = -0.7
    logp[2:9, a] = -0.7
    logp[10, b] = -0.01
    single = fa.ctc_viterbi(logp, [a, fa.WORD_SEP, b],
                            token_group_idx=[0, -1, 1],
                            span_mode="posterior")
    shifted = fa.ctc_viterbi(logp, [a, fa.WORD_SEP, b],
                             token_group_idx=[0, -1, 1],
                             span_mode="posterior", onset_std_single=1.0)
    assert shifted[0][0] < single[0][0], (single, shifted)
    assert shifted[2][0] == single[2][0] == 10, (single, shifted)
    print("test_forced_align OK")


if __name__ == "__main__":
    main()
