#!/usr/bin/env python3
"""Kime R9: reciprocal interaction can remain externally indistinguishable.

This is a deliberately constructed GTRCM counterexample, not an explanation
of biology, subjective consciousness, or Gaia as one experiential individual.

Provenance: Martin's NEI/non-NEI, operational individuation, mediated sensing;
Eik Gaia inclusion vs feedback, Andreas behavioral equivalence and physical
interventions. This file introduces only a finite XOR countermodel.
"""
from itertools import product

BITS = (0, 1)
INPUTS = tuple(product(BITS, repeat=2))


def distributed_step(state, inputs, cut=None):
    """Two interacting internal carriers. Each cross-link has a causal role."""
    a, b = state
    uv, ir = inputs
    a2 = a ^ uv ^ (b if cut != "B_to_A" else 0)
    b2 = b ^ ir ^ (a if cut != "A_to_B" else 0)
    return (a2, b2), a2 ^ b2


def centralized_step(_state, inputs):
    uv, ir = inputs
    return 0, uv ^ ir


def trace_distributed(word, cut_step=None, cut=None):
    state = (0, 0)
    report = []
    inner = []
    for t, inp in enumerate(word):
        state, y = distributed_step(
            state, inp, cut if t == cut_step else None)
        inner.append(state)
        report.append(y)
    return tuple(report), tuple(inner)


def trace_central(word):
    state = 0
    report = []
    for inp in word:
        state, y = centralized_step(state, inp)
        report.append(y)
    return tuple(report)


def observed_classes(ir_connected, full_comparison):
    """UV available locally. Optional IR transduction to external output."""
    classes = {}
    for uv, ir in INPUTS:
        _, out = distributed_step((0, 0), (uv, ir if ir_connected else 0))
        report = (uv, out) if full_comparison else (out,)
        classes.setdefault(report, []).append((uv, ir))
    return classes


def main():
    # First exhaustive check all 2^(2n) input words for n <= 7.
    count = 0
    for n in range(8):
        for word in product(INPUTS, repeat=n):
            got, _ = trace_distributed(word)
            assert got == trace_central(word), (word, got)
            count += 1
    assert count == sum(4 ** n for n in range(8)) == 21845

    # Symbolic identity valid for ANY internal state, not just initial 00:
    # (a XOR uv XOR b) XOR (b XOR ir XOR a) = uv XOR ir.
    for state in INPUTS:
        for inp in INPUTS:
            _, y = distributed_step(state, inp)
            assert y == (inp[0] ^ inp[1])

    # Mutually affecting hidden states can continue changing with flat output.
    stable_report, hidden = trace_distributed(((1, 1), (0, 0)))
    assert stable_report == (0, 0)
    assert hidden == ((1, 1), (0, 0))

    # To make a physical cut meaningful, first create an actual internal
    # preparation. For the B->A cut, make B=1; for A->B, make A=1.
    preps = (
        ("B_to_A", ((0, 1), (0, 0))),
        ("A_to_B", ((1, 0), (0, 0))),
    )
    for cut, word in preps:
        uncut, _ = trace_distributed(word)
        broken, _ = trace_distributed(word, cut_step=1, cut=cut)
        assert uncut == (1, 0), (cut, uncut)
        assert broken == (1, 1), (cut, broken)

    # A sensor is not enough; an actually accessible comparison must preserve
    # its difference, and the local UV record is part of that comparison.
    classes = {
        "without_IR": len(observed_classes(False, True)),
        "with_IR_and_comparison": len(observed_classes(True, True)),
        "with_IR_but_only_one_report_bit": len(observed_classes(True, False)),
    }
    assert classes == {
        "without_IR": 2,
        "with_IR_and_comparison": 4,
        "with_IR_but_only_one_report_bit": 2,
    }
    print("all external-word histories checked:", count, "/21845 PASS")
    print("all current internal states and inputs: symbolic identity PASS")
    print("hidden internal history under unchanged output:", stable_report, hidden)
    print("both reciprocal link cuts after physical preparation change output: PASS")
    print("mediated sensory classes:", classes)
    print("NEG: external sensorimotor equivalence does not determine internal individuation")
    print("OPEN: physical contact/probe preparation and phenomenal Gaia unity")
if __name__ == "__main__":
    main()
