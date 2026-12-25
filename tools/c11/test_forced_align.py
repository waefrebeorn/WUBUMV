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
    print("test_forced_align OK")


if __name__ == "__main__":
    main()
