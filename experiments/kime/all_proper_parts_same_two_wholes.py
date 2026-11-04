#!/usr/bin/env python3
"""Kime R37: two DIFFERENT global continuous-time jump laws have exactly
the SAME full process law on EVERY proper subset of n response coordinates.

For each nonempty subset S of {1..n}, flip all bits in S at constant rate
lambda_plus(S) = 1+1/2*(-1)^|S|, or
lambda_minus(S)= 1-1/2*(-1)^|S|.
All rates positive, both global processes exist, are ergodic and reversible
under uniform stationary distribution. Every projected proper nonempty
subset T gets all nonempty projected flip events U subset T at exactly
rate 2^(n-|T|), in BOTH global laws, because the alternating sum over
unobserved coordinates cancels. However the n-way joint events differ.
This is textbook linear marginal underdetermination, not new mathematics
or a proof that our physical cosmos has other universes.
"""
from fractions import Fraction as F
from itertools import combinations
from math import exp,isclose

def rates(n,sign):
    return {S:F(1)+F(sign,2)*(-1 if S.bit_count()%2 else 1)
            for S in range(1,1<<n)}

def marg_rate(r,T,U):
    return sum((v for S,v in r.items() if S & T == U), F(0))

def main():
    total_checks=0
    for n in range(3,9):
        plus=rates(n,1); minus=rates(n,-1)
        assert all(v>0 for v in plus.values())
        assert all(v>0 for v in minus.values())
        assert plus!=minus
        checked=0
        for T in range(1,(1<<n)-1):
            projected=[U for U in range(1,1<<n) if U&T==U]
            for U in projected:
                rp=marg_rate(plus,T,U)
                rm=marg_rate(minus,T,U)
                expected=F(2**(n-T.bit_count()))
                assert rp==rm==expected,(n,T,U,rp,rm,expected)
                checked+=1
        formula=3**n-2**(n+1)+1
        assert checked==formula,(checked,formula)
        total_checks+=checked
        # Full parity flips for every odd-cardinality event S, all states:
        hplus=sum(v for S,v in plus.items() if S.bit_count()%2==1)
        hminus=sum(v for S,v in minus.items() if S.bit_count()%2==1)
        assert hplus==F(2**(n-2))
        assert hminus==F(3*2**(n-2))
        # Exact local individual law: flip rate=2^(n-1), both.
        for i in range(n):
            T=1<<i
            assert marg_rate(plus,T,T)==marg_rate(minus,T,T)==2**(n-1)
        print('n',n,'all proper-context projected rate constraints',checked,
              'PASS; full parity flip hazard plus/minus',hplus,hminus)
    assert total_checks==sum(3**n-2**(n+1)+1 for n in range(3,9))
    print('TOTAL exact proper-context comparisons:',total_checks)
    print('n=3 parity-flip after t=0.1: plus %.12f minus %.12f'%(
        (1-exp(-.4))/2,(1-exp(-1.2))/2))
    print('These are two POSITIVE globally valid laws with EVERY proper restriction identical.')
    print('NEG: full knowledge of all proper part laws need not identify n-way contact dynamics.')
    print('Neither model violates detailed balance; nonuniqueness is not hidden dissipation.')
    print('LIMIT: n bits, subset simultaneous flips and chosen rate family REP; no fundamental physics GEN.')
if __name__=='__main__':main()
