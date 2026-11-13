#!/usr/bin/env python3
"""Eik R11 — balanced indefinite signature from reversible response sign reversal.

Conditional theorem.

Let J be a nondegenerate real symmetric / complex Hermitian local response
form with inertia (p,q).  Suppose there exists an invertible local
role-reversal map R such that

    R^* J R = -J.

By Sylvester's law of inertia, congruent forms have the same inertia.
But -J has inertia (q,p).  Therefore p=q.

Conversely, for J=diag(I_n,-I_n), the block-swap
    R = [[0,I],[I,0]]
satisfies R^* J R=-J.

Thus an exact reversible anti-isometry that exchanges the sign of local
response forces a balanced indefinite signature (n,n).

GTRCM status: DER / DEM / OPEN.  The physical premise that exchanging
source/receiver or observation/reaction should act as such an anti-isometry
is NOT derived here from P6; it is a falsifiable candidate bridge.
"""

from __future__ import annotations

import json
import sympy as sp


def balanced_form(n: int) -> sp.Matrix:
    return sp.diag(*([1] * n + [-1] * n))


def role_swap(n: int) -> sp.Matrix:
    z = sp.zeros(n)
    i = sp.eye(n)
    return z.row_join(i).col_join(i.row_join(z))


def inertia_diagonal(J: sp.Matrix) -> tuple[int, int, int]:
    diag = list(J.diagonal())
    pos = sum(1 for x in diag if x > 0)
    neg = sum(1 for x in diag if x < 0)
    zero = sum(1 for x in diag if x == 0)
    return pos, neg, zero


def verify():
    data = {}
    for n in range(1, 7):
        J = balanced_form(n)
        R = role_swap(n)

        assert R.det() != 0
        assert sp.simplify(R.T * J * R + J) == sp.zeros(2 * n)
        assert sp.simplify(R * R - sp.eye(2 * n)) == sp.zeros(2 * n)
        assert inertia_diagonal(J) == (n, n, 0)
        assert inertia_diagonal(-J) == (n, n, 0)

        data[str(n)] = {
            "dimension": 2 * n,
            "inertia_J": list(inertia_diagonal(J)),
            "inertia_minus_J": list(inertia_diagonal(-J)),
            "R_involutive": True,
            "R_transpose_J_R_equals_minus_J": True,
        }

    # Negative examples: unequal signatures have different inertia after sign.
    unequal = {}
    for p, q in ((1, 0), (2, 1), (3, 1), (3, 2), (4, 1)):
        J = sp.diag(*([1] * p + [-1] * q))
        inertia_J = (p, q, 0)
        inertia_minus = (q, p, 0)
        assert inertia_J != inertia_minus
        unequal[f"{p},{q}"] = {
            "inertia_J": list(inertia_J),
            "inertia_minus_J": list(inertia_minus),
            "anti_isometry_impossible_by_Sylvester": True,
        }

    result = {
        "status": "PASS",
        "balanced_examples": data,
        "unequal_signature_negative_controls": unequal,
        "conditional_theorem": (
            "If a nondegenerate local response form admits an invertible "
            "role-reversal anti-isometry R with R^* J R=-J, its positive and "
            "negative inertia must be equal. Conversely every canonical "
            "(n,n) form admits such an involutive block-swap."
        ),
        "gtrcm_candidate_interpretation": (
            "If a physically reversible exchange of the two roles in a "
            "mutual interaction reverses the signed local response form, "
            "balanced indefiniteness (n,n) follows rather than being imported "
            "as a Dirac-specific representation."
        ),
        "not_generated": [
            "why local response must carry a signed bilinear/Hermitian form",
            "why physical role exchange should flip that sign exactly",
            "the value of n",
            "Dirac/Clifford structure",
            "spacetime Lorentz signature",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
