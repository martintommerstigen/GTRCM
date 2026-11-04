#!/usr/bin/env python3
"""Kime R90: physical positivity LIMITS the correlated-instrument
loophole from R88; calibrations can sometimes rule it out.

Fix independent Bernoulli error reference q0(z)=eps^k(1-eps)^(n-k),
0<eps<1/2. An n-way-only noise perturbation preserving EVERY proper
noise marginal has the unique form
  qtheta(z)=q0(z)+theta (-1)^sum(z) / 2^n
by the n-bit Walsh/kernel result Kime R47.

For theta>=0 only ODD-parity error patterns shrink; the tight
positivity condition is
  theta <= 2^n min_{odd k} eps^k(1-eps)^(n-k).
Since eps<1/2, max odd k = n for odd n, =n-1 for even n.
theta_max=2^n*eps^kstar*(1-eps)^(n-kstar).

For Kime R88 delta-source + independent noise versus delta=0-source
+ hidden n-way apparatus noise, exact passive equivalence requires
 theta_required=(1-2eps)^n [exp(2^n delta t_first)-1].
The alternative is valid within THIS MODEL if and only if
theta_required <= theta_max. Thus the source-only n-body effect can
be TOO STRONG to explain by a qtheta instrument with identical
all-proper noise calibrations. This is a conditional, positive
exclusion, not an assertion that every sensor noise mechanism is excluded.

Check n=3..7 and eps in {.1,.2,.3,.4}; boundaries, normalization,
proper marginals, and positivity explicitly. No physical sensor
error rates or δ values were observed in real nature.
"""
from math import exp, log,isclose
from itertools import product
from collections import defaultdict

def base(n,eps):
    return [eps**z.bit_count()*(1-eps)**(n-z.bit_count())
            for z in range(1<<n)]
def perturbed(n,eps,theta):
    b=base(n,eps)
    return [b[z]+theta*((-1)**z.bit_count())/(1<<n)
            for z in range(1<<n)]
def theta_max(n,eps):
    kstar=n if n%2 else n-1
    return (1<<n)*eps**kstar*(1-eps)**(n-kstar)
def required(n,eps,delta,first):
    return (1-2*eps)**n*(exp((1<<n)*delta*first)-1)
def delta_max(n,eps,first):
    v=(1-2*eps)**n
    return log(1+theta_max(n,eps)/v)/((1<<n)*first)

def marginal(q,mask):
    out=defaultdict(float)
    for z,p in enumerate(q):out[z&mask]+=p
    return out

def main():
    tests=0
    for n,eps in product(range(3,8),(.1,.2,.3,.4)):
        maxv=theta_max(n,eps)
        b=base(n,eps)
        inside=perturbed(n,eps,maxv*.999999)
        boundary=perturbed(n,eps,maxv)
        outside=perturbed(n,eps,maxv*1.000001)
        assert min(inside)>0
        assert min(boundary)>-2e-15
        assert min(outside)<0
        assert isclose(sum(inside),1,abs_tol=1e-12)
        for subset in range(1,(1<<n)-1):
            a=marginal(b,subset);q=marginal(inside,subset)
            assert all(isclose(a[z],q[z],abs_tol=2e-14) for z in a)
            tests+=1
        t=.1
        dmax=delta_max(n,eps,t)
        assert isclose(required(n,eps,dmax,t),maxv,rel_tol=1e-10)
        assert required(n,eps,dmax*.9,t)<maxv
        assert required(n,eps,dmax*1.1,t)>maxv
        print('n',n,'eps',eps,'theta physical upper=',round(maxv,9),
              'delta max for t_first=.1=',round(dmax,9))
    n=3;eps=.2;t=.1
    for delta in (.01,.3,.5):
        theta=required(n,eps,delta,t)
        allowed=theta<=theta_max(n,eps)
        full=perturbed(n,eps,theta)
        assert (min(full)>=-1e-15)==allowed
        print('n=3 eps=.2 delta',delta,'required theta',round(theta,9),
              'smallest instrument probability',round(min(full),9),
              'physical permitted=',allowed)
    assert required(3,.2,.3,.1)<theta_max(3,.2)
    assert required(3,.2,.5,.1)>theta_max(3,.2)
    print('PASS',tests,'exact proper-marginal bounds and physical positivity exclusions.')
    print('CONDITIONAL JA/NEI: positivity can exclude THIS instrument-alias family'
          ' at sufficiently strong observed n-way parity.')
    print('LIMIT: all-proper noise calibration, fixed independent q0 baseline,'
          ' n-way-only noise perturbation, same source timing physically assumed.')
if __name__=='__main__':main()
