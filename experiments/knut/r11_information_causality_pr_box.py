#!/usr/bin/env python3
"""
Knut R11 — causal-provenance / information-causality sanity check.

Purpose
-------
Compare a 2->1 random-access-code task in three regimes:
1. classical one-bit communication without nonlocal resource,
2. quantum/CHSH-strength entanglement-assisted strategy,
3. PR-box no-signalling resource.

The task:
- Alice receives two independent uniform bits x0,x1.
- Bob receives a uniform query b in {0,1}.
- Alice may send one classical bit m to Bob.
- Bob outputs a guess g for x_b.

Known benchmark strategies:
- best classical one-bit RAC success = 3/4,
- CHSH/quantum strategy success = cos^2(pi/8),
- PR-box strategy success = 1.

We also compute the information-causality score
    I(x0:g | b=0) + I(x1:g | b=1)
for a symmetric binary channel with the listed success probability.
For uniform independent bits and symmetric success p, this is
    2 * (1 - h2(p)).

Thus:
- classical: score < 1,
- quantum Tsirelson strategy: score < 1,
- PR box: score = 2 > 1 communicated classical bit.

This is a DEM of standard results and NOT a GTRCM derivation of information
causality or quantum theory. It is used as a negative/selection test for the
R11 candidate principle: source-dependent distinguishability should not appear
at a receiver without adequate causal provenance across the physical cut.

No ontological status is assigned to "bit", mutual information, or the numeric
score; they are a chosen REP of operational distinguishability.
"""

from __future__ import annotations

import math


def h2(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def ic_score(success_probability: float) -> float:
    return 2.0 * (1.0 - h2(success_probability))


def pr_box_protocol(x0: int, x1: int, b: int, a_out: int) -> int:
    """
    A PR box satisfies A xor B = a*b where Alice inputs a=x0 xor x1.
    We choose Alice's output A=a_out. The corresponding Bob output is fixed.
    Alice sends m=x0 xor A; Bob returns g=m xor B.
    """
    a = x0 ^ x1
    A = a_out
    B = A ^ (a & b)
    m = x0 ^ A
    g = m ^ B
    return g


def verify_pr_box_perfect_rac() -> None:
    for x0 in (0, 1):
        for x1 in (0, 1):
            for b in (0, 1):
                for a_out in (0, 1):
                    g = pr_box_protocol(x0, x1, b, a_out)
                    target = x0 if b == 0 else x1
                    assert g == target


def main() -> None:
    verify_pr_box_perfect_rac()

    p_classical = 0.75
    p_quantum = math.cos(math.pi / 8.0) ** 2
    p_pr = 1.0

    values = {
        "classical_one_bit": (p_classical, ic_score(p_classical)),
        "quantum_CHSH": (p_quantum, ic_score(p_quantum)),
        "PR_box": (p_pr, ic_score(p_pr)),
    }

    assert abs(p_quantum - (2.0 + math.sqrt(2.0)) / 4.0) < 1e-15
    assert values["classical_one_bit"][1] < 1.0
    assert values["quantum_CHSH"][1] < 1.0
    assert abs(values["PR_box"][1] - 2.0) < 1e-15

    print("R11 causal-provenance / IC sanity check: PASS")
    for name, (p, score) in values.items():
        print(f"{name:20s} success={p:.12f}  IC_score={score:.12f}")
    print("communicated classical capacity in this representation: 1 bit")
    print("PR protocol verified exhaustively for all x0,x1,b,A outputs")


if __name__ == "__main__":
    main()
