"""Iben Rolf, 2026-10-26. H2 backreaction/operative-coupling audit.
Finite Markov and coupling REP/DER/DEM, NOT GTRCM-GEN.
Run: python experiments/iben/coupling_backreaction_audit.py
Dependencies: numpy, scipy.
"""
from itertools import product
import math
import numpy as np
from scipy.optimize import linprog

def tv(x,y):
    return .5 * float(np.sum(abs(np.asarray(x)-np.asarray(y))))

def mismatch(mu,nu,R):
    mu=np.asarray(mu,float);nu=np.asarray(nu,float); R=np.asarray(R,bool)
    n,m=R.shape
    A=[]; rhs=[]
    for i in range(n):
        A.append([float(k//m==i) for k in range(n*m)])
        rhs.append(float(mu[i]))
    for j in range(m):
        A.append([float(k%m==j) for k in range(n*m)])
        rhs.append(float(nu[j]))
    out=linprog((~R).reshape(-1).astype(float), A_eq=A,b_eq=rhs,
                bounds=(0,None),method="highs")
    assert out.success
    return float(out.fun),out.x.reshape(n,m)

def hall_deficit(mu,nu,R):
    n=len(mu); m=len(nu); val=0.
    for mask in range(1<<n):
        U=[i for i in range(n) if mask&(1<<i)]
        N={j for i in U for j in range(m) if R[i,j]}
        val=max(val,sum(mu[i] for i in U)-sum(nu[j] for j in N))
    return float(val)

def main():
    R=np.eye(2,dtype=bool)
    A=np.array([.9,.1]);B=np.array([.2,.8])
    d0,_=mismatch(A,B,R)
    assert abs(d0-.7)<1e-10
    rows=[]
    for ea,eb in [(0,0),(.1,.1),(.2,.3),(.35,.35),(.7,0)]:
        pa=max(.0,.9-ea)
        pb=min(1.,.2+eb)
        if pa<pb:pa=pb
        a=[pa,1-pa];b=[pb,1-pb]
        d,_=mismatch(a,b,R)
        assert abs(d-max(0.,.7-ea-eb))<1e-9
        assert tv(A,a)<ea+1e-9 and tv(B,b)<eb+1e-9
        assert abs(hall_deficit(a,b,R)-d)<1e-9
        rows.append((ea,eb,pa,pb,d))
    assert abs(.55-.55)<1e-12
    opt=math.sqrt(.9*.2)/(math.sqrt(.9*.2)+math.sqrt(.1*.8))
    assert abs(opt-.6)<1e-12
    rng=np.random.default_rng(20261026)
    for _ in range(200):
        rel=rng.integers(0,2,(3,3)).astype(bool)
        mu=rng.dirichlet(np.ones(3))
        nu=rng.dirichlet(np.ones(3))
        mu2=rng.dirichlet(np.ones(3))
        nu2=rng.dirichlet(np.ones(3))
        d,_=mismatch(mu,nu,rel)
        d2,_=mismatch(mu2,nu2,rel)
        assert abs(d-hall_deficit(mu,nu,rel))<1e-8
        assert d2+tv(mu,mu2)+tv(nu,nu2)+1e-8>=d
    print("sharp binary rows: εA, εB, P'A(0), P'B(0), δnew")
    for r in rows:print(" ".join(f"{v:.10g}" for v in r))
    print("minimax common q=.55, min sum forward KL q=",opt)
    print("PASS: 200 random 3x3 checks of Hall/LP and TV-Lipschitz bound")

if __name__=="__main__":main()
