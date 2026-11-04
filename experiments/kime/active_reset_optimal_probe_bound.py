#!/usr/bin/env python3
"""Kime R87: design active same-baseline source-reset discrimination
after Egil R59/Kime R86; compare full noise-blind passive inference.

Source XOR CTMC with all-proper marginal flip hazard h=2^(n-1),
therefore for sensor i read at time t:
 P(x_i(t)=1 | x_i(0)=0)=(1-exp(-2^n t))/2.
If a physical same-baseline source RESET to 0 at tau<t, source model:
 p_src=(1-exp(-2^n (t-tau)))/2.
Correlated-instrument alternative from R86 with static source and
pre-sampled apparatus noise from UNRESET protocol:
 p_inst=(1-exp(-2^n t))/2.
Difference Δp=(exp(-2^n(t-tau))-exp(-2^n t))/2 >0, growing with tau.
The two mechanisms were completely identical for all passive
and time-programmed XOR controls of R86.

For a registered binary result Y, independent flip error eps:
 p_obs=eps+(1-2eps)*p; detection gap = abs(1-2eps)*Δp.
With erasure probability 1-s, CONDITION on retained samples and
use Bernoulli-threshold at midpoint of p_obs source/inst.
Hoeffding for each law: error<=exp(-m Δ_obs²/2) after m
retained INDEPENDENT prepared trials. Thus m >=
2log(1/alpha)/Δ_obs² guarantees per-hypothesis error<=alpha.
Expected number of total attempts is m/s for independent erasure.
Exact binomial tails are computed independently; bound is conservative.

This is a test DESIGN INSIDE ASSUMED model, not a real world
measurement or new universal GTRCM JA physical selection.
"""
from math import exp, log, ceil
from scipy.stats import binom
from itertools import product
import numpy as np

def probs(n,t,tau):
    assert 0<tau<t
    k=1<<n
    q=(1-exp(-k*t))/2
    p=(1-exp(-k*(t-tau)))/2
    return p,q,q-p

def exact_error_after_m(m,p,q):
    assert p<q
    midpoint=(p+q)/2
    # decide instrument if observed proportion > midpoint,
    # source otherwise. For m trials threshold k/m>mid.
    k=int(np.floor(m*midpoint))
    return float(binom.sf(k,m,p)),float(binom.cdf(k,m,q))

def main():
    n=3;t=.15
    delta_prev=0
    for tau in (.01,.05,.1,.12,.125,.14,.149):
        p,q,gap=probs(n,t,tau)
        assert gap>delta_prev
        delta_prev=gap
        print('tau',tau,'P1 source',round(p,9),'instrument',round(q,9),
              'gap',round(gap,9))
    tau=.125
    p,q,gap=probs(n,t,tau)
    assert abs(p-.090634623)<1e-8
    assert abs(q-.349402894)<1e-8
    alpha=.05
    for eps,survival in product((0,.05,.1,.25,.5),(.5,.8,1)):
        gap_observed=abs(1-2*eps)*gap
        if gap_observed==0:
            assert eps==.5
            print('eps=.5: no discrimination even with unlimited samples')
            continue
        p_obs=eps+(1-2*eps)*p
        q_obs=eps+(1-2*eps)*q
        retained=ceil(2*log(1/alpha)/gap_observed**2)
        e1,e2=exact_error_after_m(retained,p_obs,q_obs)
        assert e1<=alpha and e2<=alpha,(eps,retained,e1,e2)
        print('eps',eps,'survival',survival,
              'retained N',retained,
              'mean attempted N',round(retained/survival,2),
              'actual exact error under each model',round(e1,9),round(e2,9))
    print('PASS source-reset analytical discrimination and exact binomial-tail checks.')
    print('The controlled reset can reveal law origin that no passive timeline distinguishes.')
    print('SOURCE RESET is non-invertible, may backreact on apparatus; actual experimental'
          ' validity requires verifying those causal facts and same baseline.')
if __name__=='__main__':main()
