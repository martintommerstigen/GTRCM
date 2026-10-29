#!/usr/bin/env python3
"""2026-10-29 Vega: relative physical comparator tradeoff, exact checks.

Separate from the full-world no-go. The reference clock retains an explicitly
chosen hazard when only source-side hazards vary. Such a restriction is an
extra REP assumption, not an ontic absolute clock or a GTRCM derivation.
"""
from fractions import Fraction as F
from math import sqrt, isclose

# The physical starting preparation in Vega's 2026-10-28 four-state model.
# Source, clock A, clock B and loss have current hazards (1,1,2,1).
H = F(5)
c = F(3,2)


def q(beta,candidate_scale):
    return F(beta)/(F(beta)+H*F(candidate_scale))


def tv(beta):
    return abs(q(beta,1)-q(beta,c))


def analytic_gradient_sign(beta):
    # Sign of dTV/d beta for c>1, H>0:
    #   sign(c*H**2-beta**2), from differentiating exact rational expression.
    return (c*H*H>beta*beta)-(c*H*H<beta*beta)

# Difference at yesterday's beta=1 is exact and physically conditional.
assert q(F(1),1)==F(1,6)
assert q(F(1),c)==F(2,17)
assert tv(F(1))==F(5,102)

# Differentiation yields unique maximum beta*=H*sqrt(c), with
# TVmax=(sqrt(c)-1)/(sqrt(c)+1) and equal-prior one-race success
# 0.5*(1+TVmax). This maximum is not a universal environmental optimum.
beta_opt=float(H)*sqrt(float(c))
tv_opt=(sqrt(float(c))-1)/(sqrt(float(c))+1)
assert isclose(tv(F(1)),5/102)
assert isclose(abs(float(q(beta_opt,1))-float(q(beta_opt,c))),tv_opt,rel_tol=1e-12)
for i in range(1,1201):
    beta=F(i,50)
    assert float(tv(beta))<=tv_opt+1e-14
    delta=F(1,100000)
    if beta-delta>0 and abs(float(beta)-beta_opt)>float(delta):
        slope=(tv(beta+delta)-tv(beta-delta))/(2*delta)
        assert (slope>0)-(slope<0)==analytic_gradient_sign(beta)

# A different measurement criterion has a different design optimum.
# Estimating theta=log(c) LOCALLY from one Bernoulli event has
# Fisher information q(theta)*(1-q(theta)), maximized at beta=c*H.
# At theta=0 (the base model), beta_Fisher=H, NOT the pairwise TV optimum.
def local_fisher(beta,scale):
    prob=q(beta,scale)
    return prob*(1-prob)

assert local_fisher(H,F(1))==F(1,4)
assert local_fisher(c*H,c)==F(1,4)
assert local_fisher(F(1),F(1))==F(5,36)
for i in range(1,1201):
    beta=F(i,50)
    assert local_fisher(beta,F(1))<=F(1,4)

# A co-scaled reference remains completely blind, all beta>0.
for beta in (F(1,10000),F(1),F(5),F(1000)):
    q1=beta/(beta+H)
    q2=c*beta/(c*beta+c*H)
    assert q1==q2

# Excessively fast reference hides source-side distinctions, though it
# produces a visible event at every physical race with high probability.
assert tv(F(1,10000))<tv(F(1))
assert tv(F(100000))<tv(F(1))

print('PASS: physical first-event reference 1/6 versus 2/17; TV=5/102')
print('PASS: unique pairwise-TV optimizer beta*=H sqrt(c) =', format(beta_opt,'.12f'))
print('PASS: TVmax =', format(tv_opt,'.12f'), 'equal-prior success =',format((1+tv_opt)/2,'.12f'))
print('PASS: local-Fisher optimizer beta*=H=5 at theta=0, differs from pairwise-TV objective')
print('PASS: rational derivative sign, 1200 rational beta points, limits and co-scaled negative control')
print('OPEN: beta, preparation, clock coupling, observer and token cost are chosen REP')
