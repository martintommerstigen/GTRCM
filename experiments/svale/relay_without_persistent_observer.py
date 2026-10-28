#!/usr/bin/env python3
"""Finite reversible witness relay: no persistent physical register across contacts.

Standalone Python 3 standard library. All clocks/agents/registers/gates and finite
sources are explicitly IMPORTED REP, not claims of GTRCM ontology or physics.
"""
from itertools import product, combinations
from fractions import Fraction


def ensembles(n, parity):
    return [bits for bits in product((0, 1), repeat=n) if sum(bits) % 2 == parity]


def relay(sources, registers, contacted=None, witness=None, noise=None):
    """Per contact i: CNOT(s_i -> r_i), then SWAP(r_i,r_{i+1}).

    If contact is skipped, only SWAP is made (relay still traverses the stage).
    witness if present copies initial r0 with CNOT into a prepared physical bit.
    """
    n = len(sources)
    assert len(registers) == n + 1
    r = list(registers)
    w = witness
    if w is not None:
        w ^= r[0]
    if contacted is None:
        contacted = set(range(n))
    if noise is None:
        noise = (0,) * n
    assert len(noise) == n
    for i in range(n):
        if i in contacted:
            r[i] ^= sources[i] ^ noise[i]
        r[i], r[i+1] = r[i+1], r[i]
    return tuple(r), w


def invert_relay(sources, registers, contacted=None, witness=None, noise=None):
    n = len(sources)
    assert len(registers) == n + 1
    r = list(registers)
    if contacted is None:
        contacted = set(range(n))
    if noise is None:
        noise = (0,) * n
    assert len(noise) == n
    for i in reversed(range(n)):
        r[i], r[i+1] = r[i+1], r[i]
        if i in contacted:
            r[i] ^= sources[i] ^ noise[i]
    w = witness
    if w is not None:
        w ^= r[0]
    return tuple(r), w


def distribution(n, parity, contacts=None, initial_bit_values=(0,), witness=False):
    tally = {0: 0, 1: 0}
    for src in ensembles(n, parity):
        for seed in initial_bit_values:
            r = (seed,) + (0,) * n
            end, w = relay(src, r, contacts, witness=0 if witness else None)
            observable = end[-1] ^ w if witness else end[-1]
            tally[observable] += 1
    total = sum(tally.values())
    return tuple(Fraction(tally[k], total) for k in (0, 1))


def noise_correct_probability(n, q=Fraction(1, 4), correlated=False):
    """Exact physical-noise ensemble: independent ancillae or one shared ancilla.

    Each gate is still a reversible CNOT on the whole source+environment+relay.
    """
    outcome = Fraction(0)
    if correlated:
        patterns = [((0,) * n, 1-q), ((1,) * n, q)]
    else:
        patterns = [(bits, q ** sum(bits) * (1-q) ** (n-sum(bits)))
                    for bits in product((0,1), repeat=n)]
    src = (0,) * n
    for environment, weight in patterns:
        final, _ = relay(src, (0,) * (n+1), noise=environment)
        if final[-1] == 0:
            outcome += weight
    return outcome


def run():
    for n in range(2, 9):
        even, odd = ensembles(n, 0), ensembles(n, 1)
        assert len(even) == len(odd) == 2 ** (n-1)
        # All strict subsets are exactly uniform across both ensembles.
        for size in range(n):
            for selected in combinations(range(n), size):
                e = [tuple(x[i] for i in selected) for x in even]
                o = [tuple(x[i] for i in selected) for x in odd]
                assert sorted(e) == sorted(o)
                assert distribution(n, 0, set(selected)) == distribution(n, 1, set(selected))
        # Fully contacted, initialized physical relay distinguishes parity exactly.
        assert distribution(n, 0) == (Fraction(1), Fraction(0))
        assert distribution(n, 1) == (Fraction(0), Fraction(1))
        # An unprepared initial relay bit masks the result completely.
        assert distribution(n, 0, initial_bit_values=(0, 1)) == (Fraction(1, 2), Fraction(1, 2))
        assert distribution(n, 1, initial_bit_values=(0, 1)) == (Fraction(1, 2), Fraction(1, 2))
        # Yet retaining an independent INITIAL-bit witness restores the distinction.
        assert distribution(n, 0, initial_bit_values=(0, 1), witness=True) == (Fraction(1), Fraction(0))
        assert distribution(n, 1, initial_bit_values=(0, 1), witness=True) == (Fraction(0), Fraction(1))
        # This is physically reversible on all world+register states, with witness too.
        if n <= 5:
            for src in product((0, 1), repeat=n):
                for reg in product((0, 1), repeat=n+1):
                    final, _ = relay(src, reg)
                    original, _ = invert_relay(src, final)
                    assert original == reg
                    for wi in (0, 1):
                        final, wf = relay(src, reg, witness=wi)
                        original, wr = invert_relay(src, final, witness=wf)
                        assert (original, wr) == (reg, wi)
        print(f"n={n}: full witness PASS, every strict subset blind PASS, "
              "unprepared mask PASS, prepared predecessor witness PASS")
    q = Fraction(1, 4)
    for n in range(1, 9):
        indep = noise_correct_probability(n, q)
        common = noise_correct_probability(n, q, correlated=True)
        assert indep == (1 + (1 - 2*q)**n) / 2
        assert common == (1 if n % 2 == 0 else 1-q)
        print(f"noisy n={n}: independent={indep}, shared={common}, PASS")
    print("PASS: no source-bit carrier persists through all n contacts; "
          "only a relayed bit role/record persists. All gates globally bijective.")


if __name__ == "__main__":
    run()
