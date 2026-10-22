#!/usr/bin/env python3
"""GTRCM finite-model reproduction: local refractory trace -> effective grammar.
Conditional REP/DER/NEG only. Python standard library, exact fractions.
"""
from fractions import Fraction as F


def effective_m(lam, theta):
    assert F(0) < lam < 1 and F(0) < theta < 1
    j, trace = 0, F(1)
    while trace > theta:
        j, trace = j + 1, trace * lam
    return j


def sequential_probe(true_m, r0, d, c, R, B, minimum=F(1)):
    """Begin immediately after committed 1. Probe at every j=1,...,m.
    No committed 1 (and no supply) before j=true_m. Probe cost precedes
    the accepted event, whose net change R-d occurs atomically.
    """
    reserve = F(r0)
    steps = []
    for age in range(1, true_m + 1):
        reserve -= d
        steps.append((age, "realized 0", reserve))
        if reserve < minimum:
            return False, steps
        reserve -= c
        steps.append((age, "veto" if age < true_m else "accepted", reserve))
        if reserve < minimum:
            return False, steps
        if age == true_m:
            reserve = min(B, reserve + R - d)
            steps.append((age, "realized 1 and supplied", reserve))
            return reserve >= minimum, steps
    raise AssertionError("Impossible empty loop")


def known_m_cycle(m, reserve, d, R, B, minimum=F(1)):
    for _ in range(m):
        reserve -= d
        if reserve < minimum:
            return False, reserve
    reserve = min(B, reserve + R - d)
    return reserve >= minimum, reserve


def audit():
    assert effective_m(F(1, 2), F(3, 10)) == 2
    assert effective_m(F(3, 5), F(2, 5)) == 2
    assert effective_m(F(1, 2), F(1, 4)) == 2
    assert effective_m(F(1, 2), F(249, 1000)) == 3
    assert effective_m(F(11, 20), F(1, 4)) == 3
    cases = 0
    for m in range(1, 9):
        for d in (F(1, 2), F(1), F(3, 2)):
            for c in (F(1, 4), F(1, 2), F(1)):
                for unit in range(1, 121):
                    B = F(unit, 4)
                    R = (m + 1) * d
                    observed, _ = sequential_probe(m, B, d, c, R, B)
                    predicted = B >= 1 + m * (d + c)
                    assert observed == predicted, (m, B, d, c)
                    cases += 1

    good, events = sequential_probe(2, F(4), F(1), F(1, 4),
                                    F(3), F(4))
    assert good
    assert events == [
        (1, "realized 0", F(3)),
        (1, "veto", F(11, 4)),
        (2, "realized 0", F(7, 4)),
        (2, "accepted", F(3, 2)),
        (2, "realized 1 and supplied", F(7, 2)),
    ]
    failed, _ = sequential_probe(2, F(13, 4), F(1), F(1, 4),
                                 F(3), F(13, 4))
    assert not failed
    assert known_m_cycle(2, F(13, 4), F(1), F(3), F(13, 4))[0]
    assert known_m_cycle(2, F(7, 2), F(1), F(3), F(4)) == (
        True, F(7, 2))

    # If a finite store B must tolerate unknown m with no supply until
    # the first accepted 1, choose m>(B-minimum)/d as a no-go witness.
    print("finite_parameter_cases:", cases)
    print("m(1/2,3/10):", effective_m(F(1, 2), F(3, 10)))
    print("robust_m(lambda<=11/20,theta>=1/4):",
          effective_m(F(11, 20), F(1, 4)))
    print("learning_startup_threshold(m=2,d=1,c=1/4,rmin=1):", F(7, 2))
    print("resource_trace:", events)
    print("known_m_survives_from_B_13/4_but_serial_probe_does_not: yes")



def grammar_audit():
    """Check local threshold dynamics against the effective forbidden words.
    This is an independent, exhaustive finite-length language check.
    """
    from itertools import product

    def accepts(word):
        trace = F(0)
        for event in word:
            if event == "1":
                if trace > F(3, 10):
                    return False
                trace = F(1)
            else:
                trace *= F(1, 2)
        return True

    counts = []
    for n in range(16):
        allowed = 0
        for letters in product("01", repeat=n):
            word = "".join(letters)
            expected = "11" not in word and "101" not in word
            observed = accepts(word)
            assert observed == expected, (word, observed, expected)
            allowed += int(observed)
        counts.append(allowed)
    for n in range(3, len(counts)):
        assert counts[n] == counts[n - 1] + counts[n - 3]
    assert counts[:11] == [1, 2, 3, 4, 6, 9, 13, 19, 28, 41, 60]
    print("exhaustive_grammar_words_including_epsilon:", sum(2**n for n in range(16)))
    print("grammar_counts_n0_to_n10:", counts[:11])


if __name__ == "__main__":
    audit()
    grammar_audit()
