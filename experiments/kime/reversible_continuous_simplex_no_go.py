#!/usr/bin/env python3
"""Kime R48. Reversible stochastic evolution with a stochastic inverse
must be a permutation of the FINITE simplex's extreme points.

If T_t is continuous in t, T_0=I, all T_t and T_{-t} stochastic,
and T_{s+t}=T_s T_t, then T_t is a continuous path in a finite
permutation group and is constant: T_t=I for all t.

This is KNOWN convex-geometry mathematics, used by Hardy 2001/2003,
Dakić/Brukner 2011, Baez Network Theory and Ding & Rhee (2013).
GTRCM does not assume a simplex in ontology, and this result does
NOT forbid classical continuous reversible Hamiltonian dynamics on
an infinite-dimensional (continuous) phase space.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import exp,isclose
from sympy import Matrix
from collections import Counter

def stochastic_rows(n):
    return [t for t in product((F(0),F(1,2),F(1)),repeat=n)
            if sum(t)==1]

def is_stochastic(A):
    return all(sum(A.row(i))==1 and all(x>=0 for x in A.row(i))
               for i in range(A.rows))

def is_permutation(A):
    return all(sorted(list(A.row(i)))==[0]*(A.rows-1)+[1]
               for i in range(A.rows))

def main():
    tested=0
    inverse_positive=0
    for n in (2,3):
        rows=stochastic_rows(n)
        hist=Counter()
        for r in product(rows,repeat=n):
            A=Matrix(r)
            if not is_stochastic(A):raise AssertionError
            hist["all"]+=1
            if A.det()==0:continue
            hist["invertible"]+=1
            inv=A.inv()
            if is_stochastic(inv):
                assert is_permutation(A)
                inverse_positive+=1
                hist["bi_stochastic_inverse"]+=1
            elif is_permutation(A):
                raise AssertionError("permutation inverse invalid")
            tested+=1
        assert hist["bi_stochastic_inverse"]==len(list(permutations(range(n))))
        print('n=',n,'row stochastic enumeration:',dict(hist))
    # Finite-state CTMC with nonzero transition activity has an
    # invertible real matrix P(t) but not a STOCHASTIC inverse.
    for t in (.01,.1,1.0,3.0):
        u=exp(-2*t)
        p=(1+u)/2
        q=(1-u)/2
        assert isclose(p+q,1)
        determinant=p*p-q*q
        assert isclose(determinant,u)
        negative_inverse_offdiag=-q/determinant
        assert negative_inverse_offdiag<0
        print('finite two-response mixing: t=',t,
              'Pdiag=',f'{p:.12g}',
              'Poff=',f'{q:.12g}',
              'inverse Poff=',f'{negative_inverse_offdiag:.12g}')
    print('PASS: every enumerated finite simplex automorphism permutes the pure vertices.')
    print('DER: a continuous reversible connected 1-parameter stochastic GROUP on a fixed finite simplex is trivial.')
    print('LIMIT: fixed finite simplex, affine dynamics, global inverse positive for all'
          ' preparations, fixed effect space and exact reversibility ASSUMED.')
if __name__=='__main__':main()
