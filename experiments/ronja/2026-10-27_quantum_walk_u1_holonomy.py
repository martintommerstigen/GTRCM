#!/usr/bin/env python3
"""Ronja 2026-10-27: conditional U(1) link covariance and ring holonomy.

On an ALREADY CHOSEN 1D ring quantum walk, local phases transform
psi'_x=e^(i alpha_x) psi_x and link A'_x=A_x+alpha_(x+1)-alpha_x.
Covariant shift transports + amplitude x->x+1 with e^(i A_x)
and - amplitude x+1->x with e^(-i A_x). Onsite real R(theta_x)
commutes with scalar local phase. Consequently U[A']G=GU[A].

Phi=sum_x A_x modulo 2pi is gauge invariant. For uniform theta and
uniform link A_x=Phi/N, cos omega_n = cos theta cos(2pi*n/N+Phi/N).
This gives a gauge invariant loop spectral response within the
chosen Hilbert/QW representation, not Maxwell, charge generation,
GR, metric, or a GTRCM-primitive gauge field.
"""
import math
import numpy as np

def step(psi,theta,A):
    n=len(A)
    c=np.cos(theta);s=np.sin(theta)
    phi=np.empty_like(psi)
    phi[:,0]=c*psi[:,0]-s*psi[:,1]
    phi[:,1]=s*psi[:,0]+c*psi[:,1]
    out=np.zeros_like(psi)
    for j in range(n):
        nxt=(j+1)%n
        out[nxt,0]=np.exp(1j*A[j])*phi[j,0]
        out[j,1]=np.exp(-1j*A[j])*phi[nxt,1]
    J=abs(phi[:,0])**2-abs(np.roll(phi[:,1],-1))**2
    return out,J

def operator(theta,A):
    n=len(A)
    M=np.zeros((2*n,2*n),complex)
    for col in range(2*n):
        basis=np.zeros((n,2),complex)
        basis.flat[col]=1
        M[:,col]=step(basis,theta,A)[0].flatten()
    return M

def main():
    rng=np.random.default_rng(20261027)
    n=12
    theta=rng.uniform(-.9,.9,n)
    A=rng.uniform(-1,1,n)
    alpha=rng.uniform(-5,5,n)
    psi=rng.standard_normal((n,2))+1j*rng.standard_normal((n,2))
    psi/=np.linalg.norm(psi)
    g=np.exp(1j*alpha)
    A2=A+np.roll(alpha,-1)-alpha
    before,J=step(psi,theta,A)
    after,J2=step(g[:,None]*psi,theta,A2)
    err=np.max(abs(after-g[:,None]*before))
    assert err<2e-14
    assert np.max(abs(J-J2))<2e-14
    assert abs(np.sum(A2)-np.sum(A))<3e-14
    op=operator(theta,A)
    assert np.max(abs(op.conj().T@op-np.eye(2*n)))<1e-14
    for _ in range(32):
        psi=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
        psi/=np.linalg.norm(psi)
        T=rng.uniform(-1.3,1.3,n)
        A=rng.uniform(-2,2,n)
        rho=np.sum(abs(psi)**2,axis=1)
        out,J=step(psi,T,A)
        rho2=np.sum(abs(out)**2,axis=1)
        assert np.max(abs(rho2-rho-(np.roll(J,1)-J)))<1e-15
    theta0=.34
    phases=[]
    for Phi in (0,.7,math.pi):
        T=np.full(n,theta0)
        A=np.full(n,Phi/n)
        w=np.sort(np.angle(np.linalg.eigvals(operator(T,A))))
        pred=[]
        for m in range(n):
            omega=math.acos(math.cos(theta0)*math.cos(2*math.pi*m/n+Phi/n))
            pred += [omega,-omega]
        assert np.max(abs(w-np.sort(pred)))<4e-14
        phases.append(w)
    difference=np.max(abs(phases[0]-phases[1]))
    assert difference>.01
    print("PASS local U(1) link covariance: max error",err)
    print("PASS local probability continuity and global unitarity")
    print("PASS ring eigenphase spectrum with Wilson loop Phi")
    print("Phi=0 vs Phi=.7 max spectral phase displacement",difference)
    print("NEG spatial gauge covariance does not derive Maxwell dynamics")

if __name__=="__main__":main()
