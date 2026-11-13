#!/usr/bin/env python3
r"""Eik R49 — collective agreement fails under hidden common-mode error.

Physical world:
    (a,b,e)
where a,b are source bits and e is a shared instrument/error bit.

Two nominally different sensors:
    A = a XOR e
    B = b XOR e

If e is ignored, (A,B) looks like complete two-bit access.
But over the FULL physical world (a,b,e), the joint map is not injective:

    (a,b,e) and (1-a,1-b,1-e)

give the same pair (A,B).

Adding more reports derived from the same common-mode structure does not help.
For example:
    C = a XOR b
is exactly A XOR B and adds no new separation.

A physical witness of the common-mode degree:
    E = e
makes (A,B,E) injective over all eight full states.

Interpretation:
collective subjectivity requires physically independent/separating channels,
not merely multiple agreeing reports.

Status: exact finite DER / exhaustive DEM / NEG.
"""

from itertools import product
import json

WORLD = tuple(product((0, 1), repeat=3))


def A(s):
    a, b, e = s
    return a ^ e


def B(s):
    a, b, e = s
    return b ^ e


def C_invariant(s):
    a, b, e = s
    return a ^ b


def E_witness(s):
    return s[2]


def sig(s, probes):
    return tuple(p(s) for p in probes)


def classes(probes):
    groups = {}
    for s in WORLD:
        groups.setdefault(sig(s, probes), []).append(s)
    return groups


def verify():
    AB = classes((A, B))
    ABC = classes((A, B, C_invariant))
    ABE = classes((A, B, E_witness))

    assert len(AB) == 4
    assert all(len(v) == 2 for v in AB.values())

    # C is algebraically redundant with A,B.
    assert len(ABC) == 4
    assert sorted(map(len, ABC.values())) == [2, 2, 2, 2]

    # Physical error witness breaks the ambiguity.
    assert len(ABE) == 8
    assert all(len(v) == 1 for v in ABE.values())

    # Explicit common-mode ambiguity.
    for a, b, e in WORLD:
        twin = (1 - a, 1 - b, 1 - e)
        assert sig((a, b, e), (A, B)) == sig(twin, (A, B))

    # If an analyst falsely assumes e=0, every e=1 world is reconstructed as
    # the complemented source state.
    wrong_reconstructions = 0
    for s in WORLD:
        a, b, e = s
        inferred = (A(s), B(s))
        if e == 0:
            assert inferred == (a, b)
        else:
            assert inferred == (1 - a, 1 - b)
            wrong_reconstructions += 1
    assert wrong_reconstructions == 4

    result = {
        "status": "PASS",
        "full_world_states": len(WORLD),
        "AB_joint_classes": len(AB),
        "AB_class_sizes": sorted(len(v) for v in AB.values()),
        "ABC_redundant_joint_classes": len(ABC),
        "ABE_with_error_witness_classes": len(ABE),
        "false_e0_assumption_wrong_worlds": wrong_reconstructions,
        "claim": (
            "Multiple embedded observers do not create a robust collective "
            "perspective merely by agreeing. Hidden common-mode physical state "
            "can make distinct source worlds observationally identical. A new "
            "channel that distinguishes the common-mode degree is required."
        ),
        "gtrcm_consequence": (
            "Collective subjectivity must be defined on the full coupled "
            "source-instrument world. Independence is itself a physical claim "
            "requiring provenance/counterfactual tests; it cannot be inferred "
            "from the number of reports."
        ),
        "not_claimed": [
            "real sensor errors are binary",
            "one error witness always suffices",
            "objective truth is recovered by adding sensors",
            "quantum contextuality reduces to classical common-mode error",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
