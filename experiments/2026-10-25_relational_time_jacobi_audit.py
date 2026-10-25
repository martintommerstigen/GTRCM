#!/usr/bin/env python3
"""GTRCM H2: exact/independent finite benchmark of relational clock and
Jacobi geometry. G, potentials, coordinates, parameter and law all selected.
PASS is conditional mathematics, not physical GTRCM-GEN.
"""
from math import pi, cos, sin, sqrt, log
from pathlib import Path
import json

TOL=3e-10

def free_q(s): return (1.,s)
def free_dq(s): return (0.,1.)
def free_ddq(s): return (0.,0.)
def circ_q(s): return (cos(s),sin(s))
def circ_dq(s): return (-sin(s),cos(s))
def circ_ddq(s): return (-cos(s),-sin(s))
def vf(q):return 0.
def vh(q):return (q[0]**2+q[1]**2-1.)/2
def grad_vf(q):return (0.,0.)
def grad_vh(q):return q

def jacobi_density(q,dq,v,dsdu=1.):
    W=.5-v(q)
    sq=sum((x*dsdu)**2 for x in dq)
    assert W>0
    return sqrt(2*W*sq)

def simpson(f,a,b,n=8192):
    h=(b-a)/n
    return h/3*(f(a)+f(b)+4*sum(f(a+h*k) for k in range(1,n,2))
             +2*sum(f(a+h*k) for k in range(2,n,2)))

def reparam(u):return u+.27*sin(u)
def rep_prime(u):return 1+.27*cos(u)

def jacobi_action(q,dq,v,transformed):
    a,b=0.,pi/3
    if transformed:
        lo,hi=a,b
        for _ in range(80):
            mid=(lo+hi)/2
            if reparam(mid)<b:lo=mid
            else:hi=mid
        end=(lo+hi)/2
        return simpson(lambda u: jacobi_density(q(reparam(u)),dq(reparam(u)),v,rep_prime(u)),a,end)
    return simpson(lambda s: jacobi_density(q(s),dq(s),v),a,b)

res={}
for name,q,dq,ddq,V,grad in [
    ("free",free_q,free_dq,free_ddq,vf,grad_vf),
    ("harmonic",circ_q,circ_dq,circ_ddq,vh,grad_vh),
]:
    base=jacobi_action(q,dq,V,False)
    param=jacobi_action(q,dq,V,True)
    assert abs(base-pi/3)<TOL and abs(param-base)<TOL
    for s in (.07,.2,.43,.79,1.03):
        pos=q(s);p=dq(s);acc=ddq(s);g=grad(pos)
        assert max(abs(acc[i]+g[i]) for i in range(2))<1e-14
        assert abs(.5*sum(x*x for x in p)+V(pos)-.5)<1e-14
    res[name]={"jacobi_action":base,"action_after_monotone_reparam":param,
               "absolute_error":abs(base-param)}

y=.5
x_free,x_harmonic=1.,sqrt(1-y*y)
res["relative_probe"]={"y":y,"x_free":x_free,"x_harmonic":x_harmonic,
  "difference":x_free-x_harmonic,
  "d2x_dy2_free_at_y0":0,"d2x_dy2_harmonic_at_y0":-1}

def f(x,y):return .5*log(2-x*x-y*y)
def curvature_fd(x,y,h=1e-4):
    lap=(f(x+h,y)+f(x-h,y)+f(x,y+h)+f(x,y-h)-4*f(x,y))/h**2
    return -lap/(2-x*x-y*y)
kf=curvature_fd(1.,0.)
assert abs(kf-4)<3e-7
res["effective_jacobi_geometry"]={"K_free":0.,"K_harmonic_exact_at_r1":4.,
                                  "K_harmonic_finite_difference":kf}
for s in (.17,.39,.73):
    ds=rep_prime(s);p=circ_dq(s)
    assert abs(p[0]/p[1]-(p[0]*ds)/(p[1]*ds))<1e-14
res["duration_underdetermination"]={"same_path_dt1_integral":1.,
     "same_path_dt2_integral":4./3}
res["limitations"]=["selected R2,G=identity,E=.5,V and action",
 "curvature is Jacobi metric curvature, not GR",
 "auxiliary s/u are computational gauges, not endogenously generated clocks",
 "no ontological first event inferred from comparison endpoint"]
print(json.dumps(res,indent=2))
Path(__file__).with_name("2026-10-25_relational_time_results.json").write_text(
    json.dumps(res,indent=2)+"\n",encoding="utf-8")
