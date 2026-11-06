#!/usr/bin/env python3
"""Riss R11d: conditional-variance theorem for physical probe aliasing.

For p_{beta,gamma}(theta) proportional to exp(beta*cos(theta)+gamma*cos(2theta))
on S^1, let m1=E[cos theta], m2=E[cos(2theta)]. Then along the curve
m1 constant, dm2/dgamma = Var(Y) - Cov(X,Y)^2/Var(X) > 0,
where X=cos theta, Y=2X^2-1. Strict positivity follows from strict
Cauchy-Schwarz because Y is not affine in X on a positive-measure interval.

Interpretation: all SINGLE charge-one Wilson loop expectations on open
2D compact U(1) are unchanged along a continuum of local actions, while
charge-two loops distinguish those actions. This is known exponential-family
and covariance algebra applied to a chosen gauge theory, not new GTRCM
microphysics or 3+1D SU(3) confinement.
"""
import math
from scipy.integrate import quad
from scipy.optimize import brentq

CHECKS=[]
def check(name,condition):
    assert bool(condition),name
    CHECKS.append(name)

def moments(beta,gamma):
    w=lambda t: math.exp(beta*math.cos(t)+gamma*math.cos(2*t))
    Z=quad(w,-math.pi,math.pi,epsabs=1e-12,epsrel=1e-12)[0]
    return [quad(lambda t,k=k: math.cos(k*t)*w(t),-math.pi,math.pi,epsabs=1e-12,epsrel=1e-12)[0]/Z for k in (1,2,3,4)]

def hessian(beta,gamma):
    c1,c2,c3,c4=moments(beta,gamma)
    vx=(1+c2)/2-c1*c1
    vy=(1+c4)/2-c2*c2
    cov=(c1+c3)/2-c1*c2
    return vx,vy,cov

def beta_for_fixed_first_moment(first,gamma):
    return brentq(lambda b:moments(b,gamma)[0]-first,-20.,20.,xtol=2e-14)

def run():
    fixed=moments(2.,0.)[0]
    solutions=[]
    for gamma in (-.6,-.4,0.,.2,.4,.8,1.):
        b=beta_for_fixed_first_moment(fixed,gamma)
        c1,c2,_,_=moments(b,gamma)
        vx,vy,cov=hessian(b,gamma)
        determinant=vx*vy-cov*cov
        derivative=vy-cov*cov/vx
        check(f"curve well-posed at gamma {gamma}",vx>0 and abs(c1-fixed)<1e-12)
        check(f"strictly positive full covariance Hessian at gamma {gamma}",determinant>0)
        check(f"positive conditional derivative at gamma {gamma}",derivative>0.07)
        h=1e-4
        bp=beta_for_fixed_first_moment(fixed,gamma+h)
        bm=beta_for_fixed_first_moment(fixed,gamma-h)
        finite=(moments(bp,gamma+h)[1]-moments(bm,gamma-h)[1])/(2*h)
        check(f"derivative matches two-sided numerical control at gamma {gamma}",abs(finite-derivative)<3e-7)
        beta_deriv=-cov/vx
        finite_beta=(bp-bm)/(2*h)
        check(f"compensating beta derivative matches at gamma {gamma}",abs(finite_beta-beta_deriv)<3e-7)
        solutions.append((gamma,b,c2,derivative))
    for i in range(1,len(solutions)):
        check(f"higher response strictly grows along fixed lower response interval {i}",solutions[i][2]>solutions[i-1][2])
    base=next((g,b,c,d) for g,b,c,d in solutions if g==0)
    alt=next((g,b,c,d) for g,b,c,d in solutions if g==.4)
    check("baseline action is exactly beta 2",abs(base[1]-2.)<1e-12)
    check("calibrated alternative action differs by more than 0.3",abs(alt[1]-base[1])>0.3)
    check("charge-two observable distinguishes physical models by more than 0.09",alt[2]-base[2]>.09)
    for area in range(1,61):
        # Equality of any *single* q=1 loop expectation is exact in mathematical model.
        check(f"charge-one loop expectation match A={area}",abs(moments(base[1],0.)[0]**area-moments(alt[1],.4)[0]**area)<5e-13)
    print("GTRCM R11d conditional-variance theorem: positive throughout tested curve")
    for g,b,c2,d in solutions:print(f"gamma={g:+.2f} beta={b:.12f} c1={fixed:.12f} c2={c2:.12f} dm2/dgamma|m1={d:.12f}")
    print("RISS R11d PASS",len(CHECKS),"assertions")
    print("THEOREM: along any fixed m1 in (-1,1), increasing gamma increases m2 strictly for every finite positive density in this exponential family")
    print("LIMIT: gauge symmetry, positive local action, and all single fundamental Wilson loop means do not fix action; multi-loop correlations may distinguish")
if __name__=='__main__':run()
