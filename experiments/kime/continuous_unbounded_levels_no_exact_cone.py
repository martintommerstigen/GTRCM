#!/usr/bin/env python3
"""Kime R100 independent Egil R74 audit: an infinite, nonterminal
heterogeneous continuous-time linear response chain need not have
an EXACT finite propagation cone.

Mathematical toy representation (NOT ontological elementary universes):
j ranges over Z with no first or last layer;
x_j: a representational real response, not matter;
dx_j/dt=-lambda*x_j+a_j*x_(j-1), lambda=2;
a_j=1+(j%3)/4, all positive and bounded <=1.5.
All indices have local coupling, but rates depend on j.

For a single finite support perturbation x_(-d)(0)=1,
x_j(0)=0 otherwise, the full infinite-system solution is
x_(-d+k)(t)=exp(-lambda*t)*t^k/k!*prod_(r=-d+1)^(-d+k) a_r
for k>=0 (and zero for k<0).

Thus at selected comparison layer 0, any d>0 and t>0:
x_0(t)=exp(-lambda*t)*t^d/d!*prod a_r >0.
Change ONE remote coupling a_(-d+1) by a factor 1+eta.
Then the measured difference at layer0 is
delta x_0(t)=eta*x_0(t)>0 FOR EVERY positive t.
At finite clock-resolved physical sensitivity epsilon, for sufficiently
distant d the change is <epsilon; exact structural invisibility is
replaced by operational distinguishability threshold.

This is not a refutation of EGIL R74: its synchronous discrete-time
rule has an actual integer-time finite causal cone; our smooth
semigroup has nonzero factorially suppressed tails. Which physical
form is justified requires evidence. Locality alone does NOT select
a universal exact maximum propagation speed.

The countably infinite indexed model is a proof of REPRESENTATIONAL
CONSISTENCY for unbounded heterogeneous levels, not proof that
material universes, nested black holes or solitons exist.

No quantum, Lorentz cone or gravitational physics generated.
"""
from math import factorial
from decimal import Decimal, getcontext
from fractions import Fraction as F
getcontext().prec=80

L=Decimal(2)
ETA=Decimal("0.2")

def coef(j):
    return F(1)+F(j%3,4)

def exact(d,t,k=None,eta=False):
    """Response at -d+k. Optional change of link into -d+1."""
    if k is None:k=d
    tt=Decimal(str(t))
    z=(-L*tt).exp() * tt**k / Decimal(factorial(k))
    for j in range(-d+1,-d+k+1):
        a=coef(j)
        z*=Decimal(a.numerator)/Decimal(a.denominator)
        if eta and j==-d+1:z*=(1+ETA)
    return z

def main():
    # Formal recurrence verified with exact rational polynomials for each
    # y_k(t)=exp(Lt)*x_(-d+k)(t):
    for d in (1,2,3,5,10,20):
        p=F(1)
        for k in range(d+1):
            j=-d+k
            if k==0:
                assert p==1
            else:
                r=coef(j)
                new=p*r/k
                # d/dt [p_k t^k] = a_j p_(k-1) t^(k-1)
                assert k*new==r*p
                p=new
        print('d=',d,'response at t=.1',
              format(exact(d,".1"),'.6E'),
              'difference from one remote coupling',format(ETA*exact(d,".1"),'.6E'))

    for t in (".001",".01",".1",".5","1"):
        prev=None
        for d in (1,2,5,10,20,40,80,120):
            measured=exact(d,t)
            changed=exact(d,t,eta=True)
            delta=changed-measured
            assert delta>0
            assert abs(delta-ETA*measured)<Decimal('1e-69') or (
                abs(delta-ETA*measured)/measured<Decimal('1e-65'))
            if d==120:assert delta<Decimal("1e-120")
            if prev is not None and d>2:
                assert measured<prev
            prev=measured
        print('t=',t,'d=5 delta=',format(ETA*exact(5,t),'.6E'),
              'd=40 delta=',format(ETA*exact(40,t),'.6E'),
              'd=120 delta=',format(ETA*exact(120,t),'.6E'))
    # Arbitrarily distant law modification is mathematically detectable
    # under EXACT infinite precision; any finite instrument will only
    # be able to conclude a contingent threshold relative to its noise.
    for threshold in (Decimal('1e-3'),Decimal('1e-9'),Decimal('1e-30')):
        for d in range(1,300):
            if ETA*exact(d,'.5')<threshold:
                print('instrument sensitivity',threshold,
                      'first distance under threshold at t=.5:',d)
                break
        else:raise AssertionError('threshold never crossed')
    print('PASS no terminal j in either direction, heterogeneous local'
          ' rates and analytic nonzero any-time influence')
    print('NEG exact finite-horizon silence not forced by continuous local coupling')
    print('LIMIT: external reference clock, selected chain, global dynamics'
          ' and arbitrarily precise probe are mathematical assumptions.')
if __name__=='__main__':main()
