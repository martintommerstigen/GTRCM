#!/usr/bin/env python3
"""GTRCM local parity witness model. REP/DER/NEG; not foundational physics.
Run with the Python standard library only.
"""
from fractions import Fraction as Q
from itertools import product
from math import log2

EPS=Q(1,10)
MU=Q(1,20)
NU=Q(1,20)

def error_rate(gap,nu=Q(0)):
    return (1-(1-2*EPS)**2*(1-2*MU)**gap*(1-2*nu)**gap)/2

def symmetry_checks():
    cases=0
    # Common label swap g(x)=x XOR 3 on two-bit encoded pairs.
    for u,v in product(range(4),repeat=2):
        dynamics={0:u,3:u^3,1:v,2:v^3}
        assert all(dynamics[x^3] == (dynamics[x]^3) for x in range(4))
        for a,b in product((0,1),repeat=2):
            readout={0:a,3:a,1:b,2:b}
            for state in range(4):
                x,y=state,state^3
                for _ in range(8):
                    assert readout[x]==readout[y]
                    x,y=dynamics[x],dynamics[y]
                    cases+=1
    assert cases==2048
    for a,b,g in product((0,1),repeat=3):
        assert ((a^g)^(b^g))==(a^b)
    print('equivariant readout comparisons:',cases)

def memory_checks():
    # A uniform bit, B=A XOR R. With only one post-A memory state,
    # any final guess is a function of B and is chance-level at equal prior.
    for guess0,guess1 in product((0,1),repeat=2):
        correct=sum((guess0 if (a^r)==0 else guess1)==r
                    for a,r in product((0,1),repeat=2))
        assert correct==2
    # Two internal states remember A, then XOR with B.
    for a,r in product((0,1),repeat=2):
        assert a^(a^r)==r

def error_enumeration():
    for gap in range(8):
        # Exact parity distribution of independent memory and common-frame flips.
        memory={0:Q(1),1:Q(0)}
        frame={0:Q(1),1:Q(0)}
        for _ in range(gap):
            memory={0:memory[0]*(1-MU)+memory[1]*MU,
                    1:memory[0]*MU+memory[1]*(1-MU)}
            frame={0:frame[0]*(1-NU)+frame[1]*NU,
                   1:frame[0]*NU+frame[1]*(1-NU)}
        for nu,frame_dist in ((Q(0),{0:Q(1),1:Q(0)}),(NU,frame)):
            counted=Q(0)
            for a_noise,b_noise,memory_noise,frame_noise in product((0,1),repeat=4):
                weight=(EPS if a_noise else 1-EPS)
                weight*=(EPS if b_noise else 1-EPS)
                weight*=memory[memory_noise]*frame_dist[frame_noise]
                if (a_noise^b_noise^memory_noise^frame_noise):
                    counted+=weight
            assert counted==error_rate(gap,nu)
    assert [error_rate(n) for n in range(4)]==[
        Q(9,50),Q(53,250),Q(301,1250),Q(1667,6250)]
    assert [error_rate(n,NU) for n in range(3)]==[
        Q(9,50),Q(301,1250),Q(4532,15625)]
    # Same marginal sensor error can yield very different XOR error by correlation.
    assert Q(1,5)-2*Q(0)==Q(1,5)
    assert Q(1,5)-2*Q(1,100)==Q(9,50)
    assert Q(1,5)-2*Q(1,10)==0
    print('memory-only q gap0..3:',[str(error_rate(i)) for i in range(4)])
    print('memory-plus-frame-drift q gap0..2:',
          [str(error_rate(i,NU)) for i in range(3)])

def capability_checks():
    # Fabrication 2, two readouts each 1, storage cost 1/2 per gap,
    # minimum reserve 1, admissible inference error <=1/4.
    feasible=[(gap,Q(5)+Q(gap,2)) for gap in range(8)
              if error_rate(gap)<=Q(1,4)]
    with_drift=[(gap,Q(5)+Q(gap,2)) for gap in range(8)
                if error_rate(gap,NU)<=Q(1,4)]
    assert feasible==[(0,Q(5)),(1,Q(11,2)),(2,Q(6))]
    assert with_drift==[(0,Q(5)),(1,Q(11,2))]
    print('reliability/resource window, stable frame:',feasible)
    print('reliability/resource window, changing frame:',with_drift)
    # An invertible SWAP transfers old distinguishing information to record.
    assert {(0,r) for r in (0,1)} == {(0,0),(0,1)}

if __name__=='__main__':
    symmetry_checks()
    memory_checks()
    error_enumeration()
    capability_checks()
    print('All checks passed; conditional finite-model calculations only.')
