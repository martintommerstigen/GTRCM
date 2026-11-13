#!/usr/bin/env python3
"""Eik R42 — continuation is a directed morphism, not an identity relation.

We model several small predictive organizations with a shared coarse response
bit c and optional present provenance marker p.

A:
    state c in {0,1}
    F_A(c) = c XOR 1

B and C:
    state (c,p) with p fixed respectively to branch marker 0 or 1
    F(c,p) = (c XOR 1,p)

D:
    state c in {0,1}
    F_D(c) = c XOR 1

Directed continuation maps:
    A -> B : c |-> (c,0)
    A -> C : c |-> (c,1)
    B -> D : (c,0) |-> c
    C -> D : (c,1) |-> c

Every arrow preserves the shared predictive dynamics:
    phi(F_source(x)) = F_target(phi(x))

Hence branching and later coarse merging can be represented without ever
asserting B == C.

A deliberately bad target X has identity dynamics and the same response labels.
No response-preserving map from A to X can commute with dynamics.

Interpretation:
- provenance gives the direction of candidate continuation;
- a commuting operational map tests whether the relevant organization really
  continues across the arrow;
- branching/merging are allowed;
- continuation remains directed and need not be an equivalence relation.

Status: REP / exact DER / DEM / NEG.
"""

import json

A = (0, 1)
B = ((0, 0), (1, 0))
C = ((0, 1), (1, 1))
D = (0, 1)
X = (0, 1)


def FA(c):
    return c ^ 1


def FB(s):
    c, p = s
    return (c ^ 1, p)


FC = FB


def FD(c):
    return c ^ 1


def FX(c):
    return c  # deliberately incompatible identity dynamics


def A_to_B(c):
    return (c, 0)


def A_to_C(c):
    return (c, 1)


def B_to_D(s):
    return s[0]


def C_to_D(s):
    return s[0]


def observable_A(c):
    return c


def observable_branch(s):
    return s[0]


def observable_D(c):
    return c


def commutes(domain, Fsrc, Ftgt, phi):
    return all(phi(Fsrc(x)) == Ftgt(phi(x)) for x in domain)


def observable_preserved(domain, osrc, otgt, phi):
    return all(osrc(x) == otgt(phi(x)) for x in domain)


def all_maps(domain, codomain):
    if len(domain) != 2 or len(codomain) != 2:
        raise ValueError("minimal helper expects two-state sets")
    for y0 in codomain:
        for y1 in codomain:
            yield {domain[0]: y0, domain[1]: y1}


def verify():
    arrows = {
        "A_to_B": commutes(A, FA, FB, A_to_B)
                  and observable_preserved(A, observable_A, observable_branch, A_to_B),
        "A_to_C": commutes(A, FA, FC, A_to_C)
                  and observable_preserved(A, observable_A, observable_branch, A_to_C),
        "B_to_D": commutes(B, FB, FD, B_to_D)
                  and observable_preserved(B, observable_branch, observable_D, B_to_D),
        "C_to_D": commutes(C, FC, FD, C_to_D)
                  and observable_preserved(C, observable_branch, observable_D, C_to_D),
    }
    assert all(arrows.values())

    # Both branch paths produce the same coarse continuation A -> D.
    for c in A:
        assert B_to_D(A_to_B(c)) == c
        assert C_to_D(A_to_C(c)) == c

    # But B and C remain distinct present-provenance organizations.
    assert set(B).isdisjoint(set(C))

    # Search every response-preserving map A -> X. Since response labels are
    # 0/1, only the identity map preserves them; it fails dynamical commutation.
    valid_bad_target_maps = []
    for table in all_maps(A, X):
        phi = lambda x, table=table: table[x]
        if observable_preserved(A, observable_A, observable_D, phi):
            if commutes(A, FA, FX, phi):
                valid_bad_target_maps.append(table)
    assert valid_bad_target_maps == []

    # Provenance-only arrow to an incompatible process is therefore rejected by
    # the operational continuation criterion.
    result = {
        "status": "PASS",
        "commuting_continuation_arrows": arrows,
        "branching": "A -> B and A -> C",
        "merging": "B -> D and C -> D",
        "B_equals_C": False,
        "two_branch_paths_induce_same_coarse_A_to_D": True,
        "provenance_only_incompatible_target_has_valid_morphism": False,
        "claim": (
            "Cross-instance continuation is better represented by directed "
            "morphisms that preserve the relevant predictive dynamics than by "
            "an equivalence relation. This permits branching and merging while "
            "keeping distinct branches distinct."
        ),
        "gtrcm_consequence": (
            "A source arrow is necessary provenance, but a stronger continuity "
            "claim should also exhibit which operational organization is "
            "preserved along that arrow. Neither condition alone proves "
            "phenomenal person identity."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
