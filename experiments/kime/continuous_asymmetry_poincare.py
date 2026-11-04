#!/usr/bin/env python3
"""Kime R32: continuous nonstationary dynamics, same emergent invariant
circle, different dimensionless physical histories even without master time.

Chosen REP: smooth cylinder S1 x R, phase phi mod 2pi, contrast q, vector
field qdot=-alpha*q, phidot=omega. Two smoothly time-reparameterized
realizations remain same orbit but have Poincare multiplier
M=exp(-2pi*alpha/omega) after an observed complete phase cycle.
Poincare multiplier invariant under smooth, invertible local coordinate
changes around q=0, but not under arbitrary singular encoding.
No global primitive clock, state or spatial dimensions are generated.
"""
from math import sin,cos,tanh,pi,exp,isclose
from scipy.integrate import solve_ivp

def simulation(alpha,omega,q0,clock_kind):
    def speed(q,phase,t):
        if clock_kind=="fixed":return 1
        if clock_kind=="phase":return 1+.3*sin(phase)
        if clock_kind=="state":return 1+.2*sin(phase)+.1*tanh(q)
        if clock_kind=="external":return 1+.25*cos(t)
        raise ValueError(clock_kind)
    def rhs(t,z):
        q,phi=z
        c=speed(q,phi,t)
        return (-alpha*c*q,omega*c)
    def event(t,z):return z[1]-2*pi
    event.terminal=True
    event.direction=1
    solution=solve_ivp(rhs,(0,80),(q0,0),events=event,
        rtol=1e-11,atol=1e-12,max_step=.025)
    assert solution.status==1,(alpha,omega,clock_kind,solution.message)
    q1=solution.y_events[0][0][0]
    return q1/q0,solution.t_events[0][0]

def main():
    checks=0
    for alpha,omega in ((1,1),(1,2),(2,1),(.2,2),(1.5,1.25)):
        exact=exp(-2*pi*alpha/omega)
        values=[]
        for q0 in (.25,.75):
            for clock_kind in ("fixed","phase","state","external"):
                M,t=simulation(alpha,omega,q0,clock_kind)
                assert isclose(M,exact,rel_tol=1e-8,abs_tol=1e-12),(M,exact)
                values.append((round(M,10),round(t,6)))
                checks+=1
        print('alpha/omega=%.6g M=%.12g time_examples=%s'%(
            alpha/omega,exact,values[:4]))
    assert checks==40
    assert not isclose(exp(-2*pi),exp(-pi))
    print('PASS',checks,'independent numerical Poincare return checks')
    print('No fixed point as long as omega != 0; at q=0 the physical pattern cycles continuously.')
    print('Same invariant limit-cycle set but different Poincare multipliers.')
    print('A positive local clock-reparameterization changes elapsed time, not the return multiplier.')
    print('LIMIT: smooth cylinder, calibrated q, phase register and vector field have been chosen.')
if __name__=='__main__':main()
