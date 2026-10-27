#!/usr/bin/env python3
"""Ronja 2026-10-27: local unitary walk, Dirac limit and mass-proxy mismatch.

All of Hilbert space, complex amplitudes, normalized probability, graph,
global sequence index, coin angle and homogeneous coin are REPRESENTATION.
The model does NOT derive fundamental GTRCM laws or the Born rule.

U(k)=diag(exp(ik),exp(-ik)) R(theta), R a real planar rotation.
cos omega = cos(theta) cos(k).
omega(0)=theta; omega''(0)=cot(theta), so
I=omega(0)*omega''(0)=theta*cot(theta) < 1 (0<theta<pi/2).
For Dirac sqrt(theta^2+k^2), I=1 (units with graph cone speed 1).
The exact graph cone is one edge per event, but the maximum
group speed is cos(theta). These are DIFFERENT physical probes.
"""
import math
import numpy as np

def step(psi,theta):
    c,s=math.cos(theta),math.sin(theta)
    phi=np.empty_like(psi)
    phi[:,0]=c*psi[:,0]-s*psi[:,1]
    phi[:,1]=s*psi[:,0]+c*psi[:,1]
    out=np.zeros_like(psi)
    out[1:,0]=phi[:-1,0]
    out[:-1,1]=phi[1:,1]
    J=abs(phi[:-1,0])**2-abs(phi[1:,1])**2
    return out,J

def omega(theta,k):
    return math.acos(math.cos(theta)*math.cos(k))

def test():
    n=257
    psi=np.zeros((n,2),complex)
    center=n//2
    psi[center]=[math.sqrt(.3),math.sqrt(.7)*1j]
    theta=math.pi/6
    for t in range(30):
        rho=np.sum(abs(psi)**2,axis=1)
        nxt,J=step(psi,theta)
        rho2=np.sum(abs(nxt)**2,axis=1)
        div=np.zeros(n)
        div[:-1]-=J
        div[1:]+=J
        assert np.max(abs(rho2-rho-div))<8e-16
        assert abs(float(np.sum(rho2))-1)<3e-14
        assert all(abs(int(x)-center)<=t+1 for x in np.nonzero(rho2>1e-28)[0])
        psi=nxt
    for theta in (0,.02,.1,math.pi/6,.7,math.pi/2):
        c,s=math.cos(theta),math.sin(theta)
        R=np.array([[c,-s],[s,c]],complex)
        for k in np.linspace(-math.pi,math.pi,113):
            S=np.diag([np.exp(1j*k),np.exp(-1j*k)])
            U=S@R
            assert np.max(abs(U.conj().T@U-np.eye(2)))<1e-14
            assert abs(float(np.real(np.trace(U))/2)-math.cos(theta)*math.cos(k))<2e-14
            eig=np.linalg.eigvals(U)
            ans=np.array([np.exp(1j*omega(theta,k)),
                          np.exp(-1j*omega(theta,k))])
            assert min(np.max(abs(eig-ans)),np.max(abs(eig-ans[::-1])))<1e-13
    for theta in (.05,.1,math.pi/12,math.pi/6,math.pi/4):
        gap=omega(theta,0.)
        h=.00015
        c_num=(omega(theta,h)-2*gap+omega(theta,-h))/h**2
        curvature=1/math.tan(theta)
        assert abs(c_num-curvature)<1e-4
        I=gap*curvature
        assert 0<I<1
        print("theta",round(theta,9),"gap",round(gap,9),
              "curvature",round(curvature,9),
              "gap*curvature",round(I,9),
              "max_group_speed",round(math.cos(theta),9))
    q=.7;mu=.4
    expected=math.hypot(q,mu)
    errors=[]
    for eps in (.4,.2,.1,.05,.025):
        val=omega(mu*eps,q*eps)/eps
        error=abs(val-expected)
        errors.append(error)
        print("continuum_eps",eps,"relative Dirac error",round(error,11))
    assert all(errors[i]>errors[i+1] for i in range(4))
    assert 3.85<errors[2]/errors[3]<4.15
    print("PASS exact U(2) spectrum, local continuity, strict cone, Dirac limit")
    print("NEG gap*curvature=theta*cot(theta) !=1 except continuum limit")
    print("OPEN coin law, real time, 3D, GR, Born, SM, and measured physical mass")

if __name__=="__main__":
    test()
