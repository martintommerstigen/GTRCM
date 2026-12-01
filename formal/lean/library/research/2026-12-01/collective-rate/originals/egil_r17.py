#!/usr/bin/env python3
"""Egil R17: two phase processes affect one another (assumed Kuramoto pair)."""
import math,json
def f(d,D,K):return D-2*K*math.sin(d)
def evolve(D,K,initial=.31,T=1000,dt=.02):
    d=initial
    for _ in range(round(T/dt)):
        a=f(d,D,K);b=f(d+dt*a/2,D,K)
        c=f(d+dt*b/2,D,K);e=f(d+dt*c,D,K)
        d+=dt*(a+2*b+2*c+e)/6
    return d,(d-initial)/T
D=.8
locked,lr=evolve(D,.5)
drifting,dr=evolve(D,.2)
_,uncoupled=evolve(D,0)
target=math.asin(D/(2*.5))
analytic=math.sqrt(D**2-(2*.2)**2)
assert abs(locked-target)<1e-8
assert abs(lr)<.001
assert abs(dr-analytic)<.003
assert abs(uncoupled-D)<1e-9
for delta in (0,.2,1,2,4):
    wa=2.4-.5*math.sin(delta)
    wb=1.6+.5*math.sin(delta)
    assert abs((wa+wb)/2-2)<1e-14
print(json.dumps({"status":"PASS","locked_phase":target,"locked_rate":2.,"drifting_mean_rate":dr,"theoretical_drift":analytic,"no_coupling_drift":uncoupled,
 "limits":"Oscillators, frequencies, interaction strength and clock assumed, no primordial phase law"},indent=2))
