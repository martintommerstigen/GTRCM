#!/usr/bin/env python3
"""Kime R69. Information as a physically accessed CHANGE metric, not substance.

For positive categorical p and infinitesimal directional change dp, local
KL distinguishability has quadratic coefficient Fisher norm
F_p(dp)=sum_i dp_i^2/p_i. It is not physical mass or time.
Under a physical coarse-graining with blocks B:
 F_{C(p)}(Cdp) <= F_p(dp) (Cauchy Schwarz, data processing).
Equality iff score dp_i/p_i constant within each block.
Under pure *redescription* splitting a label p_A into weights w_i p_A
with fixed w_i, F and exact KL both remain unchanged: no new physical
information just by adding synonymous label names.

This is classic Fisher/Cencov information geometry, NOT original theorem
or a unique natural physical probability K; mapping p to actual
registered outcomes requires a physically justified preparation and probe.
"""
from fractions import Fraction as F
from itertools import product
from math import log,isclose

def fisher(p,dp):
    assert len(p)==len(dp) and sum(p)==1 and sum(dp)==0 and all(x>0 for x in p)
    return sum((q*q/r for r,q in zip(p,dp)),F(0))

def project(p,dp,blocks):
    return (tuple(sum(p[i] for i in B) for B in blocks),
            tuple(sum(dp[i] for i in B) for B in blocks))

def KL(p,q):
    return sum(a*log(float(a/b)) for a,b in zip(p,q))

def main():
    checks=0;equal=0;strict=0
    for raw in product(range(1,6),repeat=4):
        p=tuple(F(x,sum(raw)) for x in raw)
        for d in product((-2,-1,0,1,2),repeat=3):
            dp=tuple(map(F,d+(-sum(d),)))
            if max(abs(dp[i]/p[i]) for i in range(4))>F(60):continue
            fine=fisher(p,dp)
            for blocks in (((0,1),(2,3)),((0,2),(1,3)),((0,1,2),(3,))):
                C_p,C_dp=project(p,dp,blocks)
                coarse=fisher(C_p,C_dp)
                assert fine>=coarse,(p,dp,blocks,fine,coarse)
                score_constant=all(len({dp[i]/p[i] for i in B})==1
                                   for B in blocks)
                assert (fine==coarse)==score_constant
                checks+=1
                if fine==coarse:equal+=1
                else:strict+=1
    assert checks>100000
    print('exact Cauchy Schwarz data-processing comparisons',checks,
          'equal',equal,'strict loss',strict)

    p=(F(2,5),F(3,5))
    q=(F(41,100),F(59,100))
    basekl=KL(p,q)
    for m in range(1,11):
        # probability mass is physically unchanged; split only the label A
        pnew=tuple([p[0]/m]*m+[p[1]])
        qnew=tuple([q[0]/m]*m+[q[1]])
        assert isclose(KL(pnew,qnew),basekl,rel_tol=1e-12,abs_tol=1e-12)
        dp=(F(1,100),F(-1,100))
        dnew=tuple([dp[0]/m]*m+[dp[1]])
        assert fisher(pnew,dnew)==fisher(p,dp)
    print('PASS 10 exact fine-refinement Fisher identities + KL invariances')
    print('Fisher is symmetric local comparison size; does not encode orientation of temporal flow.')
    print('NEG: information geometry cannot by itself select actual stochastic event K or GR inertia.')
    print('LIMIT: already given p, dp, event alphabet and positive model probabilities REP')
if __name__=='__main__':main()
