#!/usr/bin/env python3
"""Eik R15 — the R14 differentiated orbit is exactly a Z4 / dihedral phase.

Given the conditional R14 microevent candidate

    d = a XOR b
    a' = a XOR (m AND d)
    b' = b XOR (m AND d)
    m' = m XOR d,

the differentiated sector d=1 has four states

    010 -> 011 -> 100 -> 101 -> 010.

Define
    q = 2*a + m  in Z4
on this sector, and map q to the fourth root of unity z=i^q.

Then exactly:
- forward microevent F: q -> q+1 mod 4,  z -> i z;
- inverse:              q -> q-1 mod 4,  z -> -i z;
- participant swap:     q -> q+2 mod 4,  z -> -z;
- mediator flip:        q -> 1-q mod 4,  z -> i conjugate(z);
- mediator flip conjugates F to F^{-1}.

Thus the minimal oriented differentiated orbit carries the dihedral symmetry
D4 of a square and a discrete U(1) subgroup Z4.

This does NOT derive continuous complex quantum amplitudes.  It is an exact
structural bridge from the R14 finite event to a discrete complex phase.

Status: conditional DER / DEM / OPEN.
"""

from __future__ import annotations

import json


# Represent fourth roots exactly as integer pairs (real, imaginary).
ROOTS = {
    0: (1, 0),
    1: (0, 1),
    2: (-1, 0),
    3: (0, -1),
}


def mul_i(z):
    x, y = z
    return -y, x


def mul_minus_i(z):
    x, y = z
    return y, -x


def negate(z):
    return -z[0], -z[1]


def conjugate(z):
    return z[0], -z[1]


def mul_i_conjugate(z):
    return mul_i(conjugate(z))


def forward_state(s):
    a, b, m = s
    d = a ^ b
    return a ^ (m & d), b ^ (m & d), m ^ d


def inverse_state(s):
    a, b, m = s
    d = a ^ b
    return a ^ ((1 ^ m) & d), b ^ ((1 ^ m) & d), m ^ d


def swap_participants(s):
    return s[1], s[0], s[2]


def flip_mediator(s):
    return s[0], s[1], 1 ^ s[2]


def phase_index(s):
    a, b, m = s
    assert (a ^ b) == 1
    return (2 * a + m) % 4


def phase(s):
    return ROOTS[phase_index(s)]


def verify():
    differentiated = [(0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1)]

    rows = []
    for s in differentiated:
        q = phase_index(s)
        z = phase(s)

        sf = forward_state(s)
        si = inverse_state(s)
        ss = swap_participants(s)
        sm = flip_mediator(s)

        assert phase_index(sf) == (q + 1) % 4
        assert phase(sf) == mul_i(z)

        assert phase_index(si) == (q - 1) % 4
        assert phase(si) == mul_minus_i(z)

        assert phase_index(ss) == (q + 2) % 4
        assert phase(ss) == negate(z)

        assert phase_index(sm) == (1 - q) % 4
        assert phase(sm) == mul_i_conjugate(z)

        # Time reversal identity T F T = F^-1.
        assert (
            flip_mediator(forward_state(flip_mediator(s)))
            == inverse_state(s)
        )

        rows.append({
            "state": "".join(map(str, s)),
            "q": q,
            "z": list(z),
            "F_state": "".join(map(str, sf)),
            "swap_state": "".join(map(str, ss)),
            "mediator_flip_state": "".join(map(str, sm)),
        })

    # General finite cyclic extension: for every even N, define
    # R(q)=q+1, T(q)=1-q, S(q)=q+N/2.  Then TRT=R^-1 and SR=RS.
    cyclic_extensions = {}
    for N in (4, 6, 8, 10, 12, 16, 32, 64):
        assert N % 2 == 0
        for q in range(N):
            R = lambda x: (x + 1) % N
            Rinv = lambda x: (x - 1) % N
            T = lambda x: (1 - x) % N
            S = lambda x: (x + N // 2) % N

            assert T(R(T(q))) == Rinv(q)
            assert S(R(q)) == R(S(q))
            assert T(T(q)) == q
            assert S(S(q)) == q

        cyclic_extensions[str(N)] = {
            "rotation_step": "q -> q+1 mod N",
            "time_reflection": "q -> 1-q mod N",
            "role_half_turn": f"q -> q+{N//2} mod N",
        }

    result = {
        "status": "PASS",
        "z4_rows": rows,
        "exact_identifications": {
            "forward": "z -> i*z",
            "inverse": "z -> -i*z",
            "participant_swap": "z -> -z",
            "mediator_flip": "z -> i*conjugate(z)",
            "time_reversal": "T F T = F^-1",
        },
        "finite_even_cycle_generalization": cyclic_extensions,
        "conditional_conclusion": (
            "The differentiated orbit of the R14 candidate is exactly a Z4 "
            "phase rotation with dihedral reflections. The mediator polarity "
            "acts as a time-reversal reflection, and participant role swap is "
            "a half-turn. This gives a discrete complex-phase representation "
            "without assuming complex numbers as primitive."
        ),
        "not_generated": [
            "continuous U(1)",
            "complex Hilbert space",
            "Born rule",
            "why arbitrarily fine phase cycles should physically exist",
            "why R14 constraints are fundamental",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
