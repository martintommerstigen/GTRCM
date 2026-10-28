#!/usr/bin/env python3
"""Exact THREEWAY+REFERENCE local event race: both q-fronts continue, physical
sender can saturate, selected receiver edge can disappear, and local clock ticks.
Vilde copy-birth, Truls q-critical model, Inger Lise q-path access, Selje embodied
measuring. Conditional REP; no claimed physical law generation.
"""
from fractions import Fraction
from math import factorial
def hit(q,right_birth,left_birth,signal,reference):
    r,l,s,c=(Fraction(x) for x in
             (right_birth,left_birth,signal,reference))
    p=Fraction(0)
    # m available signal edges from ONE physical sender, initial m=q-2.
    for m in range(1,q-1):
        p=(s*m+r*p)/(r+l+s*m+c)
    return p
def no_reference_anchored(q,lam,signal):
    fail=Fraction(1)
    for m in range(1,q-1):
        fail*=Fraction(lam,lam+signal*m)
    return 1-fail
def main():
    for q in range(2,17):
        for law,L in (('uniform',1),('free_port',factorial(q))):
            p=hit(q,L,L,1,1)
            no_ref=hit(q,L,L,1,0)
            anchored=hit(q,L,0,1,0)
            assert 0<=p<=no_ref<=anchored<=1
            assert anchored==no_reference_anchored(q,L,1)
            bound=Fraction((q-2)*(q-1),4*L) if L else Fraction(1)
            if law=='free_port':
                assert p<=bound
            print('PASS',q,law,'clocked_twofront',p,float(p),
                  'unclocked_twofront',no_ref,
                  'anchored_one_front',anchored)
    print('PASS exact two-live-front physical sensor/clock and asymptotic bounds')
if __name__=='__main__':main()
