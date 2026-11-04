#!/usr/bin/env python3
"""Kime R22: an unchanged observable need not mean slow or no change.

CTMC 3-state ring assumed, NOT an ontological three-particle model. Uses
exact rational path probabilities for a restricted measurement partition.
Sources: GTRCM P0-P11, Egil R15 aliasing, stochastic thermo Schnakenberg.
"""
from fractions import Fraction as F
from itertools import product
from math import log, isclose

N=3
def trans_prob(p):
    return tuple(tuple(
        p if j==(i+1)%N else 1-p if j==(i-1)%N else F(0)
        for j in range(N)) for i in range(N))

def obs(word,p):
    T=trans_prob(p)
    v=[F(1,3) if (i==0)==bool(word[0]) else F(0) for i in range(N)]
    for y in word[1:]:
        v=[sum(v[i]*T[i][j] for i in range(N))
            if (j==0)==bool(y) else F(0) for j in range(N)]
    return sum(v)

def main():
    paths=0
    p=F(4,5); q=F(1,5)
    for n in range(1,11):
        for w in product((0,1),repeat=n):
            assert obs(w,p)==obs(w,q),(w,obs(w,p),obs(w,q))
            paths+=1
    assert paths==2046
    # CTMC rate ring clock is an assumed regime; both rows exit at total 5.
    rate_candidates=((4.,1.),(2.5,2.5),(1.,4.))
    measurements=[]
    for a,b in rate_candidates:
        pi=[1/3]*3
        stationary=[pi[(i-1)%3]*a+pi[(i+1)%3]*b-pi[i]*(a+b)
                    for i in range(3)]
        assert max(map(abs,stationary))<1e-12
        edge_current=(a-b)/3
        entropy_prod=(a-b)*log(a/b) # k_B per assumed time
        measurements.append((a,b,a+b,edge_current,entropy_prod))
    assert isclose(measurements[0][2],measurements[1][2])
    assert isclose(measurements[0][4],3*log(4),rel_tol=1e-12)
    assert measurements[1][3]==measurements[1][4]==0
    assert isclose(measurements[2][3],-measurements[0][3])
    assert isclose(measurements[2][4],measurements[0][4])
    print('exact limited-observer word histories compared under reversed currents:',paths)
    print('a,b,activity,current_per_edge,entropy_production_per_time')
    for m in measurements: print(' '.join(f'{v:.12g}' for v in m))
    print('PASS: equal static distribution and activity can conceal nonzero irreversible flux')
    print('PASS: opposite current directions are indistinguishable to observation 0-vs-other')
    print('LIMIT: three represented states, chosen measurement, Markov property and rates assumed.')
if __name__=="__main__":main()
