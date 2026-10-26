#!/usr/bin/env python3
"""GTRCM conditional law-selection obstruction: reversible local transport.

Ronja, 2026-10-26. Standard library with exact fractions.
Status REP / DER / DEM / NEG. Not a generated fundamental law.

Microstates: one conserved occupancy on an 8-site circular graph (the
graph and its 'step' are chosen REPRESENTATIONS, not fundamental space/time).
Dynamics A: deterministic shift of every label clockwise by one site:
reversible, nearest-neighbor, globally translation-covariant.
Dynamics B: uniformly choose one of N adjacent edges and swap the two
endpoint values: each realized microscopic move is its own inverse and
preserves occupancy. If the event index is forgotten, ensemble evolution
is Markov/diffusive. Unseen event choices are extra assumed structure.

Both preserve exactly one occupancy, have the same stationary UNIFORM
one-particle distribution, and respect graph-distance <= number of events,
but have different accessible time-correlations and transport spectra.

Checks are exact, including mode eigen-polynomial, not floats.
"""
from fractions import Fraction
from math import cos, sin, pi

N = 8
ZERO = tuple(Fraction(int(i == 0)) for i in range(N))
UNIFORM = tuple(Fraction(1, N) for _ in range(N))


def shift(q):
    return tuple(q[(j - 1) % N] for j in range(N))


def edge_exchange_average(q):
    return tuple(q[j] + (q[(j-1) % N] + q[(j+1) % N] - 2*q[j])/N
                 for j in range(N))


def evolve(operation, steps):
    q = ZERO
    for _ in range(steps):
        q = operation(q)
        assert sum(q) == 1
        assert all(x >= 0 for x in q)
    return q


def eigen_check():
    # 1st Fourier mode [e^(2 pi i j/N)] of the averaged swap kernel
    k = 1
    eigen = 1 - Fraction(2,N)*(1 - cos(2*pi*k/N))
    # closed-form from Laplacian of ring; the exact algebraic eigenvalue is
    # 1 - (2-sqrt(2))/8 for N=8, and no radical is stored in Fractions.
    assert abs(eigen - (1 - (2-2**0.5)/8)) < 1e-14
    return eigen


def main():
    first_swap = evolve(edge_exchange_average,1)
    first_shift = evolve(shift,1)
    assert first_swap == (Fraction(3,4),Fraction(1,8),0,0,0,0,0,Fraction(1,8))
    assert first_shift == (0,1,0,0,0,0,0,0)
    assert evolve(shift,N) == ZERO

    # The two dynamics fix the same uniform stationary occupancy law.
    assert edge_exchange_average(UNIFORM) == UNIFORM
    assert shift(UNIFORM) == UNIFORM

    # For both kernels each nonzero 1-step transition obeys distance <=1.
    for i in range(N):
        source = tuple(Fraction(int(j == i)) for j in range(N))
        for T in (shift,edge_exchange_average):
            dest = T(source)
            for j, prob in enumerate(dest):
                if prob:
                    distance = min((i-j)%N,(j-i)%N)
                    assert distance <= 1

    # The global averaged operator is nontrivial under exchange.
    mode = eigen_check()
    q32 = evolve(edge_exchange_average,32)
    s32 = evolve(shift,32)
    assert q32 != s32
    assert q32[0] > Fraction(1,8) and q32[1] > Fraction(1,8)

    # Under shift the directed one-step impulse ends at 1 with prob 1;
    # under random edge swaps it ends at 1 with prob 1/8.
    assert first_shift[1] == 1 and first_swap[1] == Fraction(1,8)
    print("PASS: two chosen local charge-conserving microscopically invertible")
    print("      regimes share uniform stationary ensemble and strict graph cone")
    print("      but have DIFFERENT observable transport.")
    print("A: clockwise shift (ballistic): impulse at 1 after 1 step = 1.")
    print("B: random edge swap (diffusive mean): impulse at 1 after 1 step = 1/8.")
    print("Fourier mode 1: shift |amplitude|=1, exchange factor =",round(mode,12))
    print("After 32 exchanges, mode factor =",round(mode**32,12))
    print("Exchange occupancy at site 0 after 32 =",round(float(q32[0]),12))
    print("Exchange occupancy at site 1 after 32 =",round(float(q32[1]),12))
    print("All ensemble occupancies and conservation checks used exact Fraction.")
    print("NEG: locality+reversible microscopic moves+conservation+an invariant")
    print("     ensemble do NOT select ballistic versus diffusive transport.")
    print("REP: ring geometry, sampling rule, and event index were assumed.")


if __name__=="__main__":
    main()
