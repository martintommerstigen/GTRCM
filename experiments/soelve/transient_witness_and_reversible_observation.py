#!/usr/bin/env python3
"""Sølve: transient individuation, endogenous witness and reversible observation.

An exact finite REP/DER/DEM/NEG audit, NOT generated microphysics or a test of qualia.
Only Python standard library is needed.
"""
from itertools import product

BITS = (0, 1)
WORLD3 = list(product(BITS, repeat=3))
WORLD4 = list(product(BITS, repeat=4))

def law_f(s, r, m):
    """Invertible rule F(s,r,m)=(r,s xor r,m xor s)."""
    return (r, s ^ r, m ^ s)

def law_g(s, r, m):
    """Alternative invertible rule; differs only when r=1."""
    return (r, s ^ r, m ^ s ^ r)

def couple_witness(world, w, channel=1, law=law_f):
    """The witness bit is part of the reversible whole, not an outside reader.

    The witness changes by XOR with the specified output channel.
    This model's particular copying coupling does not disturb the first
    three bits, but there is no claim that real measurements are noninvasive.
    """
    out = law(*world)
    return (*out, w ^ out[channel])

def cnot(s, w):
    """The smallest represented observation/record coupling."""
    return (s, w ^ s)

def choose_discriminating_preparation():
    """A bounded model-comparison query selector, NOT autonomous curiosity."""
    disagreements = {
        r: sum(law_f(s, r, m) != law_g(s, r, m)
               for s, m in product(BITS, repeat=2))
        for r in BITS
    }
    return max(BITS, key=lambda r: disagreements[r]), disagreements

def main():
    assert len({law_f(*x) for x in WORLD3}) == len(WORLD3)
    assert len({law_g(*x) for x in WORLD3}) == len(WORLD3)
    for law in (law_f, law_g):
        for channel in range(3):
            assert len({couple_witness(x[:3], x[3], channel, law)
                        for x in WORLD4}) == len(WORLD4)

    # A local initial difference s is gone from the same location after one
    # transition, yet changes TWO other local output coordinates.
    a = law_f(0, 0, 0)
    b = law_f(1, 0, 0)
    assert a == (0, 0, 0) and b == (0, 1, 1)
    assert a[0] == b[0] and a[1:] != b[1:]

    # The source difference becomes a witness-dependent distinction.
    assert couple_witness((0, 0, 0), 0, 0)[-1] == 0
    assert couple_witness((1, 0, 0), 0, 0)[-1] == 0
    assert couple_witness((0, 0, 0), 0, 1)[-1] == 0
    assert couple_witness((1, 0, 0), 0, 1)[-1] == 1

    # The two distinct laws cannot be identified within the restricted
    # preparation r=0, but are separated by the admissible alternative r=1.
    assert all(law_f(*x) == law_g(*x) for x in WORLD3 if x[1] == 0)
    assert all(law_f(*x) != law_g(*x) for x in WORLD3 if x[1] == 1)
    chosen, disagreements = choose_discriminating_preparation()
    assert chosen == 1 and disagreements == {0: 0, 1: 4}

    # A record can be made and physically unmade in an invertible classical
    # representation; irreversible measurement requires additional conditions.
    assert len({cnot(*x) for x in product(BITS, repeat=2)}) == 4
    assert all(cnot(*cnot(*x)) == x for x in product(BITS, repeat=2))
    assert cnot(0, 0) == (0, 0) and cnot(1, 0) == (1, 1)

    print("F and G: 8/8 states each, bijective")
    print("Witness-coupled F and G: 16/16, each channel bijective")
    print("Transient local input: (0,0,0)->", a, "(1,0,0)->", b)
    print("Restricted r=0: 0/4 disagreement; prepared r=1: 4/4")
    print("Model-disagreement query selection:", chosen, disagreements)
    print("Reversible witness CNOT: 4/4 bijective, 4/4 recoverable")
    print("STATUS: exact finite DER/DEM/NEG; no claim about qualia or actual AI consciousness")

if __name__ == "__main__":
    main()
