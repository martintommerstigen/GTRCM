#!/usr/bin/env python3
"""Ronja 2026-10-27: independent dynamic spectral sum rule for Inger Lise's
autonomous mobile-cycle Hamiltonian. Python + numpy. REP/DER/DEM, not GEN.

Credit: Inger Lise's private branch 'inger-lise/clock-comparison-feedback-2026-10-26'
and Sigrid's underlying cycle; independently reconstruct the equilibrium
Hessian and derive the *next*, strictly signed O(tau^2) response term.

For Hyy positive, HyX=h and relaxed curvature HXX=h^T Hyy^-1 h,
write K=My^-1/2 Hyy My^-1/2, eigenvalues lambda_i>0 and
c_i=(eigenbasis)^T My^-1/2 h. With s=omega^2<lambda_min:
  D_X(s)=tau-s*Mapp(s), Mapp(s)=M0+sum c_i²/[lambda_i(lambda_i-s)].
  Meff=Mapp(0), A=sum c_i²/lambda_i³>0,
  s=tau/Meff - (A/Meff³) tau²+O(tau³), s<tau/Meff.
Nothing here determines the microscopic dynamics, spin-2 gravity,
Born probabilities, or the source's universal gravitational response.
"""
import numpy as np
N=8; G=3/5; HCOUP=1/5
B=np.zeros((N,N))
for e in range(N):
    B[e,e]=1;B[(e+1)%N,e]=-1
L=B@B.T;one=np.ones(N);P=np.outer(one,one)/N
b0=np.zeros(N);b0[0]=1
bp=np.zeros(N);bp[1:3]=[2,-2]
bpp=np.zeros(N);bpp[:3]=[-8,4,4]
z0=HCOUP*((b0-one/N)/(1-G*G)+one/N)
J2=2-2*HCOUP*z0[0]
hy=np.zeros((2*N+1,2*N+1))
hy[:N,:N]=L+P
hy[:N,N:2*N]=-G*B
hy[N:2*N,:N]=-G*B.T
hy[N:2*N,N:2*N]=np.eye(N)
hy[N:2*N,-1]=-2*HCOUP*b0
hy[-1,N:2*N]=-2*HCOUP*b0
hy[-1,-1]=4+3*J2-2*HCOUP*z0[0]
hxy=np.zeros(2*N+1)
hxy[N:2*N]=-HCOUP*bp
hxy[-1]=-2*HCOUP*(bp@z0)
hxx=-HCOUP*(bpp@z0)
assert min(np.linalg.eigvalsh(hy))>.05
assert abs(hxx-hxy@np.linalg.solve(hy,hxy))<1e-12

def probe(m,tau):
    M=np.r_[np.ones(N),np.full(N,m),[1.]]
    k=hy/np.sqrt(M[:,None]*M[None,:])
    lam,V=np.linalg.eigh(k)
    c=V.T@(hxy/np.sqrt(M))
    mass_eff=1+sum(c*c/lam**2)
    A=sum(c*c/lam**3)
    assert abs(mass_eff-(1+63/512+m*25/32))<2e-12
    Kfull=np.zeros((2*N+2,2*N+2))
    Kfull[:-1,:-1]=hy
    Kfull[-1,:-1]=hxy;Kfull[:-1,-1]=hxy
    Kfull[-1,-1]=hxx+tau
    mf=np.r_[M,1.]
    s=np.linalg.eigvalsh(Kfull/np.sqrt(mf[:,None]*mf[None,:]))[0]
    mapp=1+sum(c*c/(lam*(lam-s)))
    assert abs(s*mapp-tau)<5e-12
    first=tau/mass_eff
    second=first-A*tau*tau/mass_eff**3
    lower=tau/(1+(mass_eff-1)/(1-first/min(lam)))
    assert lower<s<first
    assert abs(s-second)<abs(s-first)
    return mass_eff,A,min(lam),s,first,second,lower

if __name__=='__main__':
    for m in (1,2,4):
        for tau in (.001,.0001,.00001):
            me,A,gap,s,first,second,lower=probe(m,tau)
            print('m',m,'tau',tau,'M_eff',round(me,10),
                  'A',round(A,9),'soft',format(s,'.12g'),
                  '1st',format(first,'.12g'),
                  '2nd',format(second,'.12g'),
                  'bound',format(lower,'.12g'))
    print('PASS: 9 full-matrix holdouts with positive spectral sum-rule')
    print('NEG: one static source and rest clock do not determine inertia')
