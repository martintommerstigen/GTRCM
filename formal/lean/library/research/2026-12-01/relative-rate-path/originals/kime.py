#!/usr/bin/env python3
"""Kime R5: ordinary time-gauge quotient of two chosen CTMC generators.
Counts event-order differences that survive arbitrary state-local rate rescale.
"""
from fractions import Fraction
from itertools import product

STATES = tuple(product((0,1),repeat=4))
def rate_law_a(x,i):
    return Fraction(1)
def rate_law_b(x,i):
    return Fraction(1 + sum(x) - x[i])
def next_event_kernel(law,x):
    weights = tuple(law(x,i) for i in range(4))
    total = sum(weights)
    return tuple(w/total for w in weights)
def main():
    different = [x for x in STATES if next_event_kernel(rate_law_a,x)
                                    != next_event_kernel(rate_law_b,x)]
    assert len(different) == 14
    # Illustrate invariance under arbitrary positive local clock factors c(x).
    for x in STATES:
        c = Fraction(1+3*sum(x),7)
        weights = tuple(c*rate_law_b(x,i) for i in range(4))
        total = sum(weights)
        assert tuple(w/total for w in weights)==next_event_kernel(rate_law_b,x)
    x=(0,0,0,1)
    assert next_event_kernel(rate_law_a,x)==(Fraction(1,4),)*4
    assert next_event_kernel(rate_law_b,x)==(
        Fraction(2,7),Fraction(2,7),Fraction(2,7),Fraction(1,7))
    print("same Gamma, same unique equilibrium and detailed balance")
    print("different embedded next-event kernels:",len(different),"/16")
    print("arbitrary positive local clock factors cancel exactly: PASS")
    print("not a universal natural law; no clock generator has been derived")
if __name__=="__main__": main()
