#!/usr/bin/env python3
"""Kime R67: an elementary conditional Born q=2 selector from
noncontextuality of a FIXED projector across two orthonormal contexts.

ASSUME a 3D real/complex Hilbert vector psi=(3,4,0)/5 and *candidate*
p_q(outcome_i|basis) = |<e_i|psi>|^q / sum_j |<e_j|psi>|^q, q>0.
Context B=(e1,e2,e3) -> amplitudes (3,4,0)/5.
Context B'=(e1,(e2+e3)/sqrt2,(e2-e3)/sqrt2):
  amplitudes (3,2sqrt2,2sqrt2)/5.
They share THE SAME event projector P1=|e1><e1|.
Noncontextuality p_q(P1|B)=p_q(P1|B') demands
    4^q = 2*(2sqrt2)^q, or 2^(2q)=2^(1+1.5q)
which has unique q=2 for positive q. Then both yield p(P1)=9/25.
This is a KNOWN type of Gleason/Born conditional reasoning; here
the power-law family, Hilbert basis, orthogonality, measurement context
and probability normalization are all GIVEN. Nothing produces Hilbert
from P0/P1a, and actual selected JA is still open.
"""
import sympy as s
from math import sqrt,isclose
from itertools import product
import numpy as np

def pq(v,q):
    w=[abs(x)**q for x in v]
    return [x/sum(w) for x in w]

def main():
    q=s.symbols('q',real=True,positive=True)
    e1=s.Matrix([1,0,0])
    psi=s.Matrix([s.Rational(3,5),s.Rational(4,5),0])
    old=s.eye(3)
    rot=s.Matrix([[1,0,0],[0,1/s.sqrt(2),1/s.sqrt(2)],
                  [0,1/s.sqrt(2),-1/s.sqrt(2)]])
    assert rot.T*rot==s.eye(3)
    assert rot[:,0]==old[:,0]==e1
    before=old.T*psi
    after=rot.T*psi
    assert before==s.Matrix([s.Rational(3,5),s.Rational(4,5),0])
    assert after==s.Matrix([s.Rational(3,5),2*s.sqrt(2)/5,2*s.sqrt(2)/5])
    # exact relation, solve logarithms (base2):
    # 2q = 1 + 3q/2 => q = 2.
    assert s.solve(2*q-(1+s.Rational(3,2)*q),q)==[2]
    count=0
    for qv in (.5,1,1.5,2,3,4,8):
        pA=pq((3,4,0),qv)[0]
        pB=pq((3,2*sqrt(2),2*sqrt(2)),qv)[0]
        if qv==2:
            assert isclose(pA,pB,abs_tol=1e-13)
            assert isclose(pA,9/25,abs_tol=1e-13)
        else:
            assert not isclose(pA,pB,rel_tol=1e-6)
        print('q=',qv,'P1 in context B=',round(pA,12),
              'P1 in context Bprime=',round(pB,12),
              'absolute mismatch=',round(abs(pA-pB),12))
        count+=1
    print('PASS exact symbolic unique q=2 in power-law hypothesis +',count,'numerical checks')
    print('IMPORTANT: probability noncontextuality for same projector'
          ' != hidden-variable deterministic noncontextuality.')
    print('LIMIT: Hilbert geometry and q-power ansatz ASSUMED, no quantum Born GEN from ontology.')
if __name__=='__main__':main()
