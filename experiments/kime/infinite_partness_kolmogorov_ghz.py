#!/usr/bin/env python3
"""Kime R63: finite R37/R46 'all proper parts hide a whole' needs
reexamination when the number of parts is infinite.

CLASSICAL:
For an infinite sequence of bits, a projectively consistent family
of ALL finite JOINT distributions uniquely determines a probability
measure on the product/cylinder sigma-algebra (Kolmogorov extension,
standard Borel conditions). No invisible extra classical distribution
within that sigma-algebra can be postulated with equal all marginals.
Example: 1/2 delta(all-zero) + 1/2 delta(all-one).

QUANTUM:
For finite N, GHZ+ and GHZ- are orthogonal, share all proper reduced
states, and differ under global X^{tensor N}. As N grows, for any FIXED
finite k, k-local reduced state is the SAME mixture. Thus both
sequences define the same limit state on the quasi-local C*-algebra.
The growing X^{tensor N} is NOT a fixed quasi-local observable under
the operator-norm inductive limit, so its distinction does not survive
as a fixed physical finite-access comparison.

Does NOT prove the cosmos has infinitely many discrete qubits or that
any nonlocal observable is unreal. Hilbert structure, tensor product,
state-space completion and algebraic topology all ASSUMED.
"""
from itertools import combinations,product
from fractions import Fraction as F
from math import sqrt
import numpy as np

def classical_finite(n,subset):
    # Restrict mixture of allzeros/allones from global n to subset,
    # probability over every pattern.
    return {v:(F(1,2) if v==(0,)*len(subset)
                 or v==(1,)*len(subset) else F(0))
            for v in product((0,1),repeat=len(subset))}

def ghz(n,sign):
    psi=np.zeros(1<<n,complex)
    psi[0]=1/sqrt(2); psi[-1]=sign/sqrt(2)
    return psi

def reduced(psi,n,keep):
    rest=tuple(i for i in range(n) if i not in keep)
    m=np.transpose(psi.reshape((2,)*n),keep+rest)
    a=m.reshape(1<<len(keep),1<<len(rest))
    return a@a.conj().T

def main():
    checks=0
    for n in range(3,12):
        plus,minus=ghz(n,1),ghz(n,-1)
        assert abs(np.vdot(plus,minus))<1e-13
        assert abs(np.vdot(plus,plus)-1)<1e-13
        # Test all finite JOINT k-local contexts with k<=4, but k<n.
        count=0
        for k in range(1,min(n-1,4)+1):
            for keep in combinations(range(n),k):
                rp=reduced(plus,n,keep)
                rm=reduced(minus,n,keep)
                expected=np.zeros((1<<k,1<<k),complex)
                expected[0,0]=expected[-1,-1]=.5
                assert np.max(abs(rp-rm))<1e-12
                assert np.max(abs(rp-expected))<1e-12
                patterns=classical_finite(n,keep)
                assert sum(patterns.values())==1
                assert patterns[(0,)*k]==patterns[(1,)*k]==F(1,2)
                checks+=1;count+=1
        # Full N-way X coherence is +/-1
        assert abs(np.vdot(plus,plus[::-1])-1)<1e-13
        assert abs(np.vdot(minus,minus[::-1])+1)<1e-13
        print('N=',n,'fixed/proper local joint contexts tested=',count,
              'full X^N expectations (+1,-1); same all fixed local marginals')
    print('PASS',checks,'classical/quantum finite consistency checks')
    print('CLASSICAL: Kolmogorov ensures unique infinite measure on product sigma algebra.')
    print('QUANTUM: both GHZ phase sequences converge to the same quasi-local state.')
    print('LIMIT: no claim that a hypothetical globally nonlocal comparison could not'
          ' distinguish finite N; no proof about cosmological beyond-horizon physics.')
if __name__=='__main__':main()
