#!/usr/bin/env python3
"""Kime R70: Fisher geometry, full permutation symmetry, positivity,
reversible labels and monotone relaxation STILL do not choose a unique
stochastic evolution K even modulo local clock reparametrization.

Assume p_i>0, sum_i p_i=1, Fisher metric g(v,v)=sum v_i²/p_i.
Two fully permutation-invariant potential families:
 V2=1/2 sum_i(p_i-1/3)^2, V4=1/4 sum_i(p_i-1/3)^4.
Natural gradient dissipative flows:
 dp_i/dt = -p_i(g_i - sum_j p_j g_j), g_i=dV/dp_i.
Both preserve simplex, share unique interior equilibrium p=(1/3,...),
are covariant under any relabeling and dissipate their V strictly
away from equilibrium. Their vector fields at generic p are NOT
parallel, so no common positive scalar clock rescaling identifies
trajectories. This NEG does not assert natural entropy V4 is physical.
An extra physically motivated dynamical/action/thermodynamic principle
is still needed beyond comparison geometry.
"""
from fractions import Fraction as F
from itertools import permutations
from scipy.integrate import solve_ivp
import numpy as np

def field(p,exponent):
    mean=F(1,len(p))
    gradient=[(x-mean)**(exponent-1) for x in p]
    avg=sum((x*g for x,g in zip(p,gradient)),F(0))
    vel=tuple(-x*(g-avg) for x,g in zip(p,gradient))
    assert sum(vel)==0
    diss=sum((v*g for v,g in zip(vel,gradient)),F(0))
    assert diss<=0
    return vel,diss

def integrate(p0,exponent):
    def rhs(t,p):
        g=(p-1/len(p))**(exponent-1)
        avg=np.dot(p,g)
        return -p*(g-avg)
    sol=solve_ivp(rhs,(0,30),np.array([float(x) for x in p0]),
                  t_eval=[0,.5,2,10,30],
                  rtol=1e-11,atol=1e-12)
    assert sol.success
    assert np.max(abs(sol.y.sum(axis=0)-1))<1e-10
    assert np.min(sol.y)>0
    return sol.y.T

def main():
    p3=(F(1,2),F(3,10),F(1,5))
    v23,_=field(p3,2)
    v43,_=field(p3,4)
    d3=tuple(x-F(1,3) for x in p3)
    factor=sum((x*x for x in d3),F(0))/2
    assert v43==tuple(factor*x for x in v23)
    print("SURPRISE: n=3 quartic natural gradient exactly collinear with quadratic; factor=",factor)
    p=(F(2,5),F(3,10),F(1,5),F(1,10))
    v2,der2=field(p,2)
    v4,der4=field(p,4)
    det=v2[0]*v4[1]-v2[1]*v4[0]
    assert det!=0
    permchecks=0
    for ids in permutations(range(len(p))):
        q=tuple(p[i] for i in ids)
        for exp in (2,4):
            w,_=field(q,exp)
            expected=tuple(field(p,exp)[0][i] for i in ids)
            assert w==expected
            permchecks+=1
    print('exact p',p,'v2',v2,'v4',v4)
    print('exact noncollinearity det',det)
    print('Fisher-natural V2 dissipation',der2,'V4 dissipation',der4)
    print('permutation covariance checks',permchecks)
    x=integrate(p,2)
    y=integrate(p,4)
    for t,a,b in zip((0,.5,2,10,30),x,y):
        print('t=',t,'p_V2=',tuple(round(z,9) for z in a),
              'p_V4=',tuple(round(z,9) for z in b),
              'delta_L1=',round(float(np.sum(abs(a-b))),9))
    assert np.sum(abs(x[2]-y[2]))>.01
    assert np.sum(abs(x[-1]-y[-1]))>.01
    print('PASS: 2 non-collinear physically distinct positive stochastic flows')
    print('NEG: Fisher metric plus symmetric equilibrium/relaxation not a JA selector.')
    print('LIMIT: fixed 4-outcome simplex, Fisher metric, gradient flow rule and V chosen REP.')
if __name__=='__main__':main()
