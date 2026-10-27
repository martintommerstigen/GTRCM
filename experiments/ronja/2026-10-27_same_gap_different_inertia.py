#!/usr/bin/env python3
"""Ronja 2026-10-27: same rest-phase gap, different dispersive inertia.

U_ab(k)=S(k)R(a)S(k)R(b), S=diag(exp(ik),exp(-ik)).
cos(omega)=cos(a)cos(b)cos(2k)-sin(a)sin(b).
For 0<a+b<pi/2:
  omega(0)=a+b
  omega''(0)=4 cos(a)cos(b)/sin(a+b).
Both versions have two nearest-neighbor shift layers per step, the
same internal 2-component Hilbert dimension, norm, and rest-phase U(0)
if a+b matches. Yet omega'' differs. This is an explicit finite
conditional obstacle to identifying rest frequency with inertia.
It does not refute physics or generate mass from GTRCM.
"""
import math
import numpy as np

def R(x):
    return np.array([[math.cos(x),-math.sin(x)],
                     [math.sin(x),math.cos(x)]],complex)

def U(k,a,b):
    S=np.diag([np.exp(1j*k),np.exp(-1j*k)])
    return S@R(a)@S@R(b)

def omega(k,a,b):
    return math.acos(math.cos(a)*math.cos(b)*math.cos(2*k)
                     -math.sin(a)*math.sin(b))

def check():
    rows=[]
    for a,b in ((.1,.5),(.3,.3)):
        gap=a+b
        curvature=4*math.cos(a)*math.cos(b)/math.sin(gap)
        assert abs(omega(0,a,b)-gap)<1e-14
        assert np.max(abs(U(0,a,b)-R(gap)))<1e-14
        for k in np.linspace(-math.pi,math.pi,171):
            op=U(k,a,b)
            assert np.max(abs(op.conj().T@op-np.eye(2)))<3e-15
            assert abs(np.trace(op).real/2-math.cos(omega(k,a,b)))<2e-14
            e=np.linalg.eigvals(op)
            w=omega(k,a,b)
            ans=np.array([np.exp(1j*w),np.exp(-1j*w)])
            assert min(np.max(abs(e-ans)),np.max(abs(e-ans[::-1])))<2e-13
        h=.0001
        second=(omega(h,a,b)-2*omega(0,a,b)+omega(-h,a,b))/h**2
        assert abs(second-curvature)<1e-6
        rows.append((a,b,gap,curvature,gap*curvature/4))
    assert rows[0][2]==rows[1][2]
    assert abs(rows[0][3]-rows[1][3])>.25
    for a,b,gap,curv,I in rows:
        print(f"R({a:.2f})R({b:.2f}) rest_gap={gap:.8f} curvature={curv:.9f} I={I:.9f}")
    print("PASS same rest gap, same U(0), same support cone, distinct curvature")
    print("NEG one measured oscillation gap does not identify inertia proxy")
    print("OPEN independent dynamical law, physical calibration, interactions")

if __name__=="__main__":check()
