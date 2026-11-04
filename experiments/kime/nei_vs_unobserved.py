#!/usr/bin/env python3
"""Kime R8: exact finite-probe no-go and context-relative biological continuation.

Ontology: Martin/GTRCM P0..P11; conditional representation, not a life GEN.
Do not confuse observational non-occurrence with physical impossibility.
"""
from fractions import Fraction
from itertools import product

def no_success_probability(p, n):
    return (1-p)**n

def permitted_worlds():
    # Two environmental contexts e, two heritable response types g.
    # Neither type is globally forbidden or globally 'right'.
    # Context-dependent nonzero reproductive chance, with stochastic extinction.
    return {
        (e,g): (Fraction(3,4) if g==e else Fraction(1,4))
        for e,g in product((0,1),repeat=2)
    }

def main():
    assert no_success_probability(Fraction(0),100)==1
    for n in (1,10,100,1000):
        p=Fraction(1,100)
        z=no_success_probability(p,n)
        assert z>0
        print(f"n={n:4d} p={p} chance of observing 0 successful events: {float(z):.9g}")
    world=permitted_worlds()
    for e in (0,1):
        assert world[(e,e)]==Fraction(3,4)
        assert world[(e,1-e)]==Fraction(1,4)
        assert sum(world[(e,g)] for g in (0,1))==1
    assert world[(0,0)]>world[(0,1)] and world[(1,0)]<world[(1,1)]
    print("common inherited response options; context reverses relative viability: PASS")
    print("every response type has possible reproduction and possible extinction in both contexts")
    print("absence of a reproductive event cannot establish NEI; environmental advantage is not moral right")
    print("Physical NEI (a zero transition) requires evidence about constraints, not just unobserved samples.")
if __name__=="__main__":
    main()
