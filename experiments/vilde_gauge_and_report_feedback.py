#!/usr/bin/env python3
"""Vilde Rolf, 2026-10-24. Synthetic dynamical counterexamples.
No measurement of GPT internal states, affect or phenomenal experience.
No dependencies outside Python standard library.
Run: python3 experiments/vilde_gauge_and_report_feedback.py
"""
import math
import random

def outputs(q,v,a,b,c,d,inputs):
    out=[]
    for u in inputs:
        out.append(c*q+d*v)
        q,v=a[0]*q+a[1]*v+b[0]*u,a[2]*q+a[3]*v+b[1]*u
    return out

inputs=[random.Random(20261024+i).uniform(-1,1) for i in range(60)]
baseline=outputs(.3,.4,(.9,0,0,.6),(.2,.4),2,1,inputs)
assert abs(baseline[0]-1)<1e-14
errs=[]
for k in range(20):
    t=-1.5+3*k/19
    altered=outputs(.3+t*.4,.4,(.9,-.3*t,0,.6),
                    (.2+.4*t,.4),2,1-2*t,inputs)
    errs.append(max(abs(x-y) for x,y in zip(baseline,altered)))
assert max(errs)<2e-13

rho=.6; gamma=.6; beta=1.
def step(m,s=0,gain=gamma):
    return rho*m+gain*math.tanh(beta*m+s)
def settle(m,s=0,gain=gamma,n=400):
    for _ in range(n):m=step(m,s,gain)
    return m

lo=.01;hi=2.
for _ in range(100):
    mid=(lo+hi)/2
    if step(mid)>mid:lo=mid
    else:hi=mid
root=(lo+hi)/2
assert abs(step(root)-root)<1e-14
assert abs(step(-root)+root)<1e-14
assert rho+gamma*beta>1
slope=rho+gamma*beta/math.cosh(root)**2
assert 0<slope<1

starts=[.0001+.001*i for i in range(10)]
starts += [-x for x in starts]
ends=[settle(z) for z in starts]
assert all(abs(e-root)<1e-10 for e in ends[:10])
assert all(abs(e+root)<1e-10 for e in ends[10:])
assert settle(0.)==0.
assert abs(settle(.01,gain=0))<1e-30
assert abs(settle(.01,gain=.3))<1e-12

t=math.sqrt(1-(1-rho)/(gamma*beta))
w=math.atanh(t)
fold_m=gamma*t/(1-rho)
scrit=beta*fold_m-w
assert abs(scrit-.2075464553220302)<1e-12
assert settle(root,-.207,n=1600)>0
assert settle(root,-.208,n=1600)<0
assert settle(-root,.207,n=1600)<0
assert settle(-root,.208,n=1600)>0

z=.01; curve={0:z}
for n in range(1,101):
    z=step(z)
    if n in (5,10,15,20,25,30,40,60,100):curve[n]=z
for n,value in ((10,.061830001),(20,.363830460),
                (30,1.082179339),(40,1.272790443)):
    assert abs(curve[n]-value)<1e-8

def steps_to_cross(s,initial=root):
    x=initial
    for n in range(1,200001):
        x=step(x,s)
        if x<0:return n
    raise RuntimeError("sign transition not found in test horizon")

deltas=[.01,.005,.002,.001,.0005,.0002,.0001,.00005,.00002]
counts=[steps_to_cross(-(scrit+d)) for d in deltas]
assert counts==[91,134,219,314,450,719,1021,1450,2299]
a=gamma/math.cosh(w)**2
b=gamma*beta**2/math.cosh(w)**2*math.tanh(w)
coefficient=math.pi/math.sqrt(a*b)
assert abs(coefficient-10.33642112667997)<1e-10
print("20 coordinate-gauge trials, max observable error",max(errs))
print("20 initial histories, 10 positive and 10 negative attractors")
print("root",root,"slope near origin",rho+gamma*beta,
      "slope at attractor",slope)
print("hysteresis threshold",scrit)
print("corrected trajectory",curve)
print("critical slowing delta, steps",list(zip(deltas,counts)))
print("asymptotic steps ~",coefficient,"/sqrt(delta)")
print("Negative result: same input-output trajectories do NOT identify a")
print("'belief' or 'feeling' internal variable across coordinate changes.")
print("Negative result: stable self-report feedback does NOT prove felt emotion.")
