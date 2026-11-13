#!/usr/bin/env python3
r"""Eik R46 — finitely many exact scales do not identify the full law.

Use the same projective system as R45:
    X_n = Z / 2^n Z
    p_n(x) = x mod 2^n.

For any chosen observed depth k define two compatible law families:

    A_n(x) = x + 1 mod 2^n

    B_n(x) = x + (1 + 2^k) mod 2^n.

For every n <= k:
    2^k == 0 mod 2^n
so A_n == B_n exactly on the entire state space.

At level n = k+1:
    2^k != 0 mod 2^(k+1)
so the laws differ for every state.

Both families separately commute with every scale projection.

Thus no finite collection of exact coarse-scale transition laws uniquely fixes
a compatible continuation to all finer scales.

Status: known modular/projective mathematics / exact DER / DEM / NEG.
"""

import json

MAX_K = 9


def modulus(n):
    return 1 << n


def project(n, x):
    return x % modulus(n)


def law_A(n, x):
    return (x + 1) % modulus(n)


def law_B(k, n, x):
    return (x + 1 + (1 << k)) % modulus(n)


def family_compatible(law, max_n):
    checks = 0
    for n in range(1, max_n):
        for x in range(modulus(n + 1)):
            lhs = project(n, law(n + 1, x))
            rhs = law(n, project(n, x))
            assert lhs == rhs
            checks += 1
    return checks


def verify():
    cases = []
    total_checks = 0

    for k in range(1, MAX_K + 1):
        A = lambda n, x: law_A(n, x)
        B = lambda n, x, k=k: law_B(k, n, x)

        checks_A = family_compatible(A, MAX_K + 2)
        checks_B = family_compatible(B, MAX_K + 2)
        total_checks += checks_A + checks_B

        # Exact agreement on all states at all observed scales n <= k.
        agree_checks = 0
        for n in range(1, k + 1):
            for x in range(modulus(n)):
                assert A(n, x) == B(n, x)
                agree_checks += 1

        # Exact disagreement on every state at the first unseen finer scale.
        n = k + 1
        diff_count = sum(
            1 for x in range(modulus(n))
            if A(n, x) != B(n, x)
        )
        assert diff_count == modulus(n)

        cases.append({
            "observed_through_level_k": k,
            "exact_agreement_checks_on_observed_levels": agree_checks,
            "first_different_level": n,
            "states_different_at_first_new_level": diff_count,
            "states_at_first_new_level": modulus(n),
            "A_increment": 1,
            "B_increment": 1 + (1 << k),
        })

    result = {
        "status": "PASS",
        "k_values_checked": list(range(1, MAX_K + 1)),
        "projective_family_compatibility_checks": total_checks,
        "cases": cases,
        "claim": (
            "For any finite observed scale depth k, two distinct fully "
            "projectively-compatible law families can agree exactly on every "
            "state at every level through k and diverge at k+1. Finite exact "
            "regime knowledge therefore does not identify a unique full "
            "cross-scale law."
        ),
        "gtrcm_consequence": (
            "If GTRCM has no empirically established terminal scale, matching "
            "all currently accessible effective physics is insufficient to "
            "derive the full theory. A genuine GEN principle must constrain how "
            "law continues across newly individuable scales, or produce a blind "
            "prediction at a scale not used in construction."
        ),
        "not_claimed": [
            "nature is 2-adic",
            "there is no terminal physical scale",
            "finer physics is forever inaccessible",
            "the two increment laws are realistic physics",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
