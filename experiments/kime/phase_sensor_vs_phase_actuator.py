#!/usr/bin/env python3
"""Kime R30: registering change vs physically changing its course.

Chosen 6-state CTMC model. Perfect phase-sensitive readout is an idealized
non-invasive observational access (not proved physically realizable).
Contrast with R27 gated ACTUATOR which genuinely changes generator K.
Gauge NEG: clockwise sign is not invariant without a material orientation
reference; p->-p relabel exchanges forward/backward rates.
"""
from fractions import Fraction as F
from itertools import product

def idx(m,p):return 3*m+p
def qgen(a,b,e):
    Q=[[F(0) for _ in range(6)] for _ in range(6)]
    for m,p in product(range(2),range(3)):
        i=idx(m,p)
        for j,rate in ((idx(m,(p+1)%3),a),(idx(m,(p-1)%3),b),(idx(1-m,p),e)):
            Q[i][j]+=rate
        Q[i][i]=-(a+b+e)
    return Q
def phase_inversion(i):
    return idx(i//3,(-i%3)%3)

def main():
    e=F(1,2); L=F(6)
    A=qgen(F(4),F(1),e)
    B=qgen(F(1),F(4),e)
    for i,j in product(range(6),repeat=2):
        assert A[i][j]==B[phase_inversion(i)][phase_inversion(j)]
    # Observable m,phase distinguishes the two physically oriented channels
    # given fixed calibrated phase labels. Source prepared at m=0,p=0.
    source=idx(0,0)
    P_A=[[F(int(i==j))+A[i][j]/L for j in range(6)] for i in range(6)]
    P_B=[[F(int(i==j))+B[i][j]/L for j in range(6)] for i in range(6)]
    assert P_A[source][idx(0,1)]==F(2,3)
    assert P_B[source][idx(0,1)]==F(1,6)
    assert P_A[source][idx(0,2)]==F(1,6)
    assert P_B[source][idx(0,2)]==F(2,3)
    for P in (P_A,P_B):
        assert sum(P[source][idx(1,p)] for p in range(3))==F(1,12)
        assert sum(P[source][idx(0,p)] for p in range(3))==F(11,12)
    print('phase-labelled next-step P(phase +1, same m):',P_A[source][idx(0,1)],P_B[source][idx(0,1)])
    print('phase-labelled next-step P(phase -1, same m):',P_A[source][idx(0,2)],P_B[source][idx(0,2)])
    print('macro-only next-step P(m flip) both:',F(1,12))
    print('PASS: extra phase sensor distinguishes rates but does NOT change macro process')
    print('PASS: unanchored phase sign relabel p->-p interchanges clockwise/anticlockwise')
    print('NEG: non-invasive sensor access and ACTUATOR-caused change must be audited separately')
    print('LIMIT: perfect physical orientation-calibrated phase readout is assumed, not derived')
if __name__=='__main__':main()
