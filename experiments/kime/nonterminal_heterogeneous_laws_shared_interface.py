#!/usr/bin/env python3
"""Kime R101: No single SAME physical law is required to have
consistent finite operational comparisons at every level in Z.

Mathematical CONSISTENCY countermodel only:
each level j in Z has a different effective state space/dynamics
chosen by j modulo 3:
  0: a continuous-angle oscillator (S1), observed yes p=(1+cos(w_j s_j))/2;
  1: a 2-state CTMC flip process, observed p=(1-exp(-2 r_j s_j))/2;
  2: a nonlinear positive relaxation dx/ds=-g_j*x^3,
     x(0)=1, observed yes probability x(s_j)/2.
Local clock s_j = alpha_j * t is a comparison convention, not a
claimed universal master clock. Different effective physics occur
on arbitrarily positive and negative j, no first/last j.
Each level exports only a binary PROBE interface but its internal
laws, state spaces, path regularity and dynamics need not be shared.

For an arbitrary finite observed set C, choose independent local
interfaces (extra assumption) and define a joint distribution as
product of all Bernoulli factors. Consistent projection to subsets
is automatic. Thus the same SHARED INTERFACE and consistency
condition does not force the same physical laws across regimes.

This does NOT imply real nested universes exist, or model actual
couplings across them. No physical evidence follows from logical
compatibility. Independence here is a toy simplification; if a
physical cross-regime contact is present, it requires a joint law.
"""
from itertools import combinations,product
from math import cos,exp,sqrt,pi,isclose
from fractions import Fraction as F

def clock(j,t):
    return (F(1)+F(abs(j)%7,5))*t

def response(j,t):
    s=clock(j,t)
    if j%3==0:
        w=1+(abs(j)%5)
        p=(1+cos(w*s))/2
    elif j%3==1:
        r=.2+(abs(j)%11)/10
        p=(1-exp(-2*r*s))/2
    else:
        gamma=.5+(abs(j)%13)/10
        x=1/sqrt(1+2*gamma*s)
        p=x/2
    assert 0<=p<=1
    return p

def table(indices,t):
    out={}
    for seq in product((0,1),repeat=len(indices)):
        weight=1.
        for j,a in zip(indices,seq):
            p=response(j,t)
            weight*=p if a else 1-p
        out[seq]=weight
    assert isclose(sum(out.values()),1,abs_tol=2e-12)
    return out

def restrict(full,indices,subset):
    p=[indices.index(j) for j in subset]
    return {seq:sum(w for bigger,w in full.items()
                    if all(bigger[p[k]]==seq[k] for k in range(len(subset))))
            for seq in product((0,1),repeat=len(subset))}

def main():
    inds=tuple(range(-5,6))
    seen=0
    for t in (.01,.1,.5,1.7):
        whole=table(inds,t)
        for count in range(0,5):
            for subset in combinations(inds,count):
                projected=restrict(whole,inds,subset)
                independent=table(subset,t)
                assert all(isclose(projected[s],independent[s],rel_tol=1e-10,
                                   abs_tol=2e-13) for s in projected)
                seen+=1
        print('clock comparison t=',t,
              'p(-3) oscillator=',round(response(-3,t),8),
              'p(-2) CTMC=',round(response(-2,t),8),
              'p(-1) relaxation=',round(response(-1,t),8))
    assert seen==4*sum(__import__('math').comb(11,k) for k in range(5))
    # Invariance under arbitrary finite relabeling of actual observed
    # source INDICES (no assumption that the unobserved laws change).
    for order in ((-3,-2,-1),(-1,-3,-2),(4,-6,5)):
        p=table(order,.25)
        alternative=tuple(reversed(order))
        q=table(alternative,.25)
        for seq,w in p.items():
            assert isclose(w,q[tuple(reversed(seq))],rel_tol=1e-12)
    print('PASS',seen,'proper finite context marginal consistency checks')
    print('Mathematically coherent nonteminal index set with'
          ' distinct internal laws and shared narrow observation interface.')
    print('LIMIT: indexing j, law assignment, clock ratio, and independent'
          ' joint preparation were assumed, NOT P0-generated reality.')
if __name__=='__main__':main()
