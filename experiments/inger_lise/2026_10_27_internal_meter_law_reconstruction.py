#!/usr/bin/env python3
"""Conditional law learning from INSIDE a local 3D gauge Hamiltonian.
The physical meter X interacts through g X E_edge; its measured cubic
short-time displacement determines a finite Fourier law (assumed degree).
This does not derive fundamental GTRCM time/space, GR, or Born probability.
Requires numpy, scipy.
"""
import math
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp

L=3;verts=list(product(range(L),repeat=3));where={r:i for i,r in enumerate(verts)}
V=len(verts);M=3*V
links={(r,a):3*where[r]+a for r in verts for a in range(3)}
def shift(r,a):
    q=list(r);q[a]=(q[a]+1)%L;return tuple(q)
B=np.zeros((V,M),int);C=np.zeros((M,M),int)
for r in verts:
    for a in range(3):
        e=links[(r,a)];B[where[r],e]-=1;B[where[shift(r,a)],e]+=1
    for j,(a,b) in enumerate(((0,1),(1,2),(2,0))):
        f=3*where[r]+j
        for e,z in ((links[(r,a)],1),(links[(shift(r,a),b)],1),
                    (links[(shift(r,b),a)],-1),(links[(r,b)],-1)):C[e,f]+=z
assert np.array_equal(B@C,np.zeros((V,M),int))
eps,Omega,g=1.7,1.1,.3
assert Omega**2>eps*g*g
true=np.array([.28,.11,.035,.013]);degree=len(true)
angles=np.arange(1,degree+1)*math.pi/(degree+1)
def initial(theta):
    y=np.zeros(2*M+2);y[0]=theta;return y
def H(y,a):
    A=y[:M];E=y[M:2*M];X,P=y[-2:]
    n=np.arange(1,len(a)+1);F=C.T@A
    return (E@E/(2*eps)+np.sum(a[None,:]*(1-np.cos(F[:,None]*n)))+
            (P*P+Omega**2*X*X)/2+g*X*E[0])
def dynamics(t,y,a):
    A=y[:M];E=y[M:2*M];X,P=y[-2:]
    n=np.arange(1,len(a)+1);F=C.T@A
    wf=np.sum((n*a)[None,:]*np.sin(F[:,None]*n),axis=1)
    out=np.zeros_like(y)
    out[:M]=E/eps;out[0]+=g*X
    out[M:2*M]=-C@wf
    out[-2]=P;out[-1]=-Omega**2*X-g*E[0]
    return out
def actual_x3(theta,a):
    return -g*dynamics(0,initial(theta),a)[M]
def finite_meter(theta,a,T=.004):
    start=initial(theta)
    sol=solve_ivp(lambda t,y:dynamics(t,y,a),(0,T),start,
                  method="DOP853",rtol=2e-13,atol=1e-14,dense_output=True)
    assert sol.success
    ge=max(max(abs(B@sol.sol(s)[M:2*M])) for s in np.linspace(0,T,11))
    he=max(abs(H(sol.sol(s),a)-H(start,a)) for s in np.linspace(0,T,11))
    assert ge<3e-10 and he<3e-10
    return 6*sol.y[-2,-1]/T**3
def reconstruct(readings):
    n=np.arange(1,degree+1)
    return np.array([2/(k*(degree+1)*4*g)*
      sum(readings[j-1]*math.sin(k*angles[j-1]) for j in range(1,degree+1))
      for k in n])
expected=np.array([actual_x3(t,true) for t in angles])
assert np.max(abs(reconstruct(expected)-true))<1e-14
measured=np.array([finite_meter(t,true) for t in angles])
recovered=reconstruct(measured)
assert np.max(abs(recovered-true))<2e-7
print("PASS exact coefficients:",reconstruct(expected))
print("PASS measured finite-time coefficients:",recovered)
for th in (.34,.88,1.73,2.55):
    pred=actual_x3(th,reconstruct(expected))
    measured=finite_meter(th,true)
    assert abs(pred-measured)<1e-4
    print("PASS HOLDOUT",th,pred,measured)
expanded=np.r_[true,np.zeros(6)]
expanded[-1]=.017
for th in angles:
    assert abs(H(initial(th),expanded)-H(initial(th),true))<1e-13
    assert abs(actual_x3(th,expanded)-actual_x3(th,true))<1e-13
blind=math.pi/20
assert abs((actual_x3(blind,expanded)-actual_x3(blind,true))-.204)<1e-13
print("NEG blind higher harmonic, equal training E and X3,",
      "novel holdout difference",actual_x3(blind,expanded)-actual_x3(blind,true))
print("OPEN how physical event repertoire bounds allowed harmonics")
