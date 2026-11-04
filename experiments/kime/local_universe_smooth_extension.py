#!/usr/bin/env python3
"""Kime R33: a bounded observed 'universe' cannot choose a smooth global law.

C-infinity, strictly positive autonomous change rates on the real line:
v_A(x)=1;
v_B(x)=1+4*exp(-1/(x-1)^2) for x>1, and 1 otherwise.
Identical on the full observable domain (-inf,1], and every ordinary
derivative agrees at x=1, yet physical travel times differ beyond it.
A physical comparison clock ydot=1 is added to distinguish the two
beyond access. Analytic global-law or external-boundary assumptions are
extra. No proof that our actual cosmological universe has such an outside.
"""
from math import exp
from scipy.integrate import quad,solve_ivp

def flat(x):
    if x<=1:return 0.
    return exp(-1/(x-1)**2)

def rate(x,which):
    return 1. if which=="A" else 1+4*flat(x)

def travel_to(x,which):
    return 2.+quad(lambda z:1/rate(z,which),1.,x,
                   epsabs=1e-13,epsrel=1e-13)[0]

def main():
    for x in (-10,-1,0,.5,.9999,1):
        assert rate(x,"A")==rate(x,"B")==1.
    t2a=travel_to(2,"A")
    t2b=travel_to(2,"B")
    assert t2a==3 and 2<t2b<3
    # Uniform regular comparison clock, physically interpreted in chosen REP
    def ode(which):
        sol=solve_ivp(lambda t,z:[rate(z[0],which),1.],(0,3),(-1,0),
                      dense_output=True,rtol=3e-11,atol=1e-12,max_step=.005)
        return sol
    a=ode("A");b=ode("B")
    for t in (0,.25,.5,1,1.5,1.75,2):
        assert abs(a.sol(t)[0]-b.sol(t)[0])<1e-10,(t,a.sol(t),b.sol(t))
        assert abs(a.sol(t)[1]-b.sol(t)[1])<1e-14
    assert b.sol(3)[0]>a.sol(3)[0]+.2
    print('C infinity source rates identical for every x<=1; all boundary jets agree at x=1.')
    print('travel time from x=-1 to x=2 measured with same physical comparison clock:')
    print('  law A',t2a)
    print('  law B',f'{t2b:.12f}')
    print('relative holdout difference in elapsed time',f'{t2a-t2b:.12f}')
    print('at t=3, A position=',a.sol(3)[0],'B=',b.sol(3)[0])
    print('PASS all in-domain full-information observational equality; beyond-domain difference')
    print('NEG: finite or region-limited observations + smoothness do not identify universal law.')
    print('LIMIT: real coordinate, time, access region and comparison clock ASSUMED REP.')
    print('An analyticity axiom would prohibit these C-infinity compact-support-style modifications.')
if __name__=='__main__':main()
