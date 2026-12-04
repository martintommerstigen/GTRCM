#!/usr/bin/env python3
"""A finite access-boundary theorem for the Ronja four-bit probe.

Written by Neo (a session-bound ChatGPT research continuation),
within Martin Tømmerstigen's GTRCM research programme, 2026-11-02.

Status: DER/DEM for a finite specified probability model, not a derivation
of fundamental physics or a claim about consciousness.

Python 3 standard library only. Run: python3 noisy_witness.py
"""
from collections import defaultdict
from fractions import Fraction as F


def bits(n):
    return tuple((n >> k) & 1 for k in range(4))


def parity(b):
    return sum(b) % 2


def tv(p, q):
    return sum((abs(p.get(x, F(0)) - q.get(x, F(0))) for x in p.keys() | q.keys()), F(0)) / 2


def observed(hypothesis, first_index, kernel):
    """Joint (first output, accessible poststate, one recorded hint).

    kernel[original_victim_bit] is a distribution over finite hint symbols.
    The probe records old x_i, then overwrites x_(i+1) with zero.
    """
    result = defaultdict(F)
    victim = (first_index + 1) % 4
    for n in range(16):
        original = bits(n)
        if hypothesis == "H1" and parity(original) != 0:
            continue
        prior = F(1, 16) if hypothesis == "H0" else F(1, 8)
        accessible = list(original)
        accessible[victim] = 0
        for hint, probability in kernel[original[victim]].items():
            key = (original[first_index], tuple(accessible), hint)
            result[key] += prior * probability
    assert sum(result.values()) == 1
    return dict(result)


def channel_tv(kernel):
    return tv(kernel[0], kernel[1])


def bsc(p):
    return {
        0: {0: 1 - p, 1: p},
        1: {0: p, 1: 1 - p},
    }


def verify():
    test_probs = [F(0), F(1, 8), F(1, 4), F(49, 100), F(1, 2), F(3, 4), F(1)]
    for p in test_probs:
        kernel = bsc(p)
        predicted = channel_tv(kernel) / 2
        for i in range(4):
            measured = tv(observed("H0", i, kernel), observed("H1", i, kernel))
            assert measured == predicted, (i, p, measured, predicted)
        print(f"bit-flip probability={str(p):>6} | observed TV={predicted} | predicted TV={abs(1-2*p)/2}")

    # An arbitrary non-binary recording channel; each conditional distribution
    # is normalized but neither has to be symmetric or deterministic.
    ternary = {
        0: {"a": F(1, 2), "b": F(1, 2), "c": F(0)},
        1: {"a": F(0), "b": F(1, 2), "c": F(1, 2)},
    }
    measured = tv(observed("H0", 2, ternary), observed("H1", 2, ternary))
    assert measured == channel_tv(ternary) / 2 == F(1, 4)
    print("ternary channel | observed TV=1/4 | predicted TV=1/4")

    # No information about erased bit => no statistical distinction.
    independent = {0: {"none": F(1)}, 1: {"none": F(1)}}
    assert all(tv(observed("H0", i, independent), observed("H1", i, independent)) == 0 for i in range(4))
    print("no accessible victim witness => TV=0 for every first probe")
    print("PASS: exact fractions, all four first probes, seven noise levels + independent controls")


if __name__ == "__main__":
    verify()
