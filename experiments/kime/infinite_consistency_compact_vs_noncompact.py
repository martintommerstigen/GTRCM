#!/usr/bin/env python3
"""Kime R105 — ACTUAL infinity is not just a larger finite number:
global indefinite consistency requires mathematical hypotheses.

Two non-terminal, genuinely infinite mathematical constructions.

A. Compact local choice space, no preferred first/last level:
  indices j in Z, local binary RELATIONAL constraints
  x_(j+1) != x_j for ALL j.
  At every finite window [-N,N], exactly 2 assignments satisfy all
  local comparisons (two alternating patterns). They project into
  the same two globally bi-infinite patterns. No terminal j exists.
  This illustrates Kőnig/compactness under finite local alternatives
  and closed local constraints.

B. Noncompact alternative space:
  select one unbounded positive integer m and require m > n for
  ALL nonnegative integer n, with every finite subset of conditions
  satisfiable (take m=1+max n) but all impossible simultaneously.
  This is a textbook failure of the finite intersection property
  in noncompact N. No infinity-valued physical 'm' thereby exists.

Thus:
  [for every finite test set there exists a compatible response]
does NOT, in general, imply
  [one possible physical reality realizes all infinitely many tests].
The implication holds under EXTRA COMPACTNESS / finite branching
compatibility premises, not from GTRCM ontology alone.

Neither structure proves physical universes nested without end,
nor proves all logically available universes realized.
"""
from itertools import product
from math import isclose

def alternating_window(N,seed):
    return {j:(seed+(j+N))%2 for j in range(-N,N+1)}

def global_two_sided(seed,j):
    return (seed+j)%2

def finite_noncompact_witness(requirements):
    return 1+max(requirements,default=-1)

def main():
    # Every finite window has exactly two compatible 0/1 patterns.
    for N in range(1,1200):
        a=alternating_window(N,0)
        b=alternating_window(N,1)
        assert len(a)==len(b)==2*N+1
        assert all(a[j]!=a[j+1] and b[j]!=b[j+1]
                   for j in range(-N,N))
        assert all(a[j]!=b[j] for j in a)
        # compare to one global bi-infinite pattern modulo global bit
        # anchor at j=0, avoid assuming a canonical absolute 0/1.
        shift=a[0]
        assert all(a[j]==global_two_sided(shift,j) for j in a)
        assert all(b[j]==global_two_sided(1-shift,j) for j in b)
    for N in (1,2,3,4,5):
        assignments=[v for v in product((0,1),repeat=2*N+1)
                     if all(v[i]!=v[i+1] for i in range(2*N))]
        assert len(assignments)==2
    # For any finite requirements m>n there is a witness, but no
    # finite natural m satisfies ALL m>n (take n=m).
    checks=0
    for N in range(0,5000):
        requirements=range(N+1)
        candidate=finite_noncompact_witness(requirements)
        assert candidate==N+1
        assert all(candidate>n for n in requirements)
        checks+=1
    for m in (0,1,2,10,100,10**20):
        assert not (m>m)
    print('PASS 1199 double-sided infinite-chain window constraints,'
          ' 5 exhaustive finite windows, and',checks,'finite N witnesses')
    print('FINITE-BRANCHING: two compatible full bi-infinite patterns;'
          ' no first/last j; continuation possible without a smallest piece.')
    print('NONCOMPACT: every finite m>n family satisfiable; whole infinite'
          ' constraint system has NO natural-number m.')
    print('OPEN/ONT: whether physical reality is a compact observable'
          ' possibility space, or any particular infinite family, is extra.')
if __name__=='__main__':main()
