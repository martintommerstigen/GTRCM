#!/usr/bin/env python3
"""Connected sectors: exact IR cone, k4 correction, and source nonuniversality.
Status: REP/DER/DEM/NEG, not generative GTRCM physics.
Python standard library, NumPy, SciPy. Deterministically repeatable.
"""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh
import random

def solve(A,b):
    a=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    n=len(a)
    for k in range(n):
        p=next(i for i in range(k,n) if a[i][k])
        a[k],a[p]=a[p],a[k]
        z=a[k][k];a[k]=[v/z for v in a[k]]
        for i in range(n):
            if i==k:continue
            z=a[i][k];a[i]=[v-z*w for v,w in zip(a[i],a[k])]
    return [r[-1] for r in a]

def laplacian(n,edges):
    C=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,j,k in edges:
        k=F(k);C[i][i]+=k;C[j][j]+=k;C[i][j]-=k;C[j][i]-=k
    return C

def theory(m,t,C):
    n=len(m);m=list(map(F,m));t=list(map(F,t))
    a=sum(t)/sum(m)
    f=[t[i]-a*m[i] for i in range(n)]
    assert sum(f)==0
    G=[[C[i][j]+F(1,n) for j in range(n)] for i in range(n)]
    u=solve(G,f)
    assert sum(u)==0
    assert [sum(C[i][j]*u[j] for j in range(n)) for i in range(n)]==f
    beta=sum(f[i]*u[i] for i in range(n))/sum(m)
    assert beta>=0
    return a,beta,u

def check_graph(m,t,edges):
    n=len(m);C=laplacian(n,edges)
    a,beta,_=theory(m,t,C)
    Cf=np.array([[float(x) for x in row] for row in C])
    mf=np.array([float(x) for x in m]);tf=np.array([float(x) for x in t])
    spec=eigh(Cf,np.diag(mf),eigvals_only=True)
    assert abs(spec[0])<1e-9 and spec[1]>1e-6
    errors=[]
    for k in [0.3,0.15,0.075,0.0375]:
        ell=4*np.sin(k/2)**2
        eig=eigh(Cf+np.diag(tf)*ell,np.diag(mf),eigvals_only=True)
        errors.append(abs(eig[0]-(float(a)*ell-float(beta)*ell**2)))
    assert errors[2]<errors[0] or errors[0]<2e-8
    return a,beta,Cf,mf,tf,errors

def main():
    rng=random.Random(20261027)
    tested=0;strict=0
    for n in range(2,9):
        for _ in range(30):
            edges=[(i,rng.randrange(i),F(rng.randint(1,8),rng.randint(1,4))) for i in range(1,n)]
            for i in range(n):
                for j in range(i):
                    if rng.random()<.23:
                        edges.append((i,j,F(rng.randint(1,8),rng.randint(1,4))))
            m=[F(rng.randint(1,9),rng.randint(1,5)) for _ in range(n)]
            t=[F(rng.randint(1,9),rng.randint(1,5)) for _ in range(n)]
            a,beta,*_=check_graph(m,t,edges)
            assert a>0 and beta>=0
            strict+=int(beta>0);tested+=1
    assert tested==210
    print('PASS 210 connected graphs; strict beta>0:',strict)
    a,beta,Cf,mf,tf,_=check_graph([F(1)]*2,[F(1),F(4)],[(0,1,F(3))])
    assert (a,beta)==(F(5,2),F(3,8))
    assert a/F(12)+beta==F(7,12)
    for k in [0.4,0.2,0.1,0.05]:
        ell=4*np.sin(k/2)**2
        eig=eigh(Cf+np.diag(tf)*ell,np.diag(mf),eigvals_only=True)[0]
        predicted=float(a)*ell-float(beta)*ell**2
        print('k',k,'omega_low_squared',eig,'relative_approx_error',abs(eig-predicted)/eig)
    k=.1;ell=4*np.sin(k/2)**2
    analytic=3+2.5*ell-np.sqrt(9+2.25*ell**2)
    assert abs(analytic-eigh(Cf+np.diag(tf)*ell,np.diag(mf),eigvals_only=True)[0])<1e-13
    C2=laplacian(4,[(0,1,F(3)),(2,3,F(3))])
    C2=np.array([[float(x) for x in row] for row in C2])
    assert np.sum(abs(eigh(C2,np.eye(4),eigvals_only=True))<1e-10)==2
    for k in (.01,.005):
        ell=4*np.sin(k/2)**2
        low=eigh(C2+np.diag([1.,4.,1.,9.])*ell,np.eye(4),eigvals_only=True)[:2]/ell
        assert abs(low[0]-2.5)<1e-3 and abs(low[1]-5)<1e-3
    print('PASS disconnected graph: two different gapless cones')
    C3=np.array([[2.,-2.,0.],[-2.,5.,-3.],[0.,-3.,3.]])
    t3=np.array([1.,4.,9.]);m3=np.array([2.,1.,3.])
    a3=float(sum(t3)/sum(m3))
    b3=theory([F(2),F(1),F(3)],[F(1),F(4),F(9)],laplacian(3,[(0,1,F(2)),(1,2,F(3))]))[1]
    assert b3==F(145,108)
    gap=np.linalg.eigvalsh(C3)[1]
    assert float(b3)<=sum((t3-a3*m3)**2)/(gap*sum(m3))+1e-12
    for ell in [1e-3,1e-4,1e-5]:
        observed=ell*np.linalg.inv(C3+np.diag(t3)*ell)
        assert np.max(abs(observed-1/sum(t3)))<.003*ell/1e-3
    print('PASS common rank-one IR pole; source couplings remain arbitrary')
    Q1=((F(0),F(1)),(-F(1),F(0)))
    Q2=((F(0),F(1,2)),(-F(2),F(0)))
    P=tuple(tuple(sum(Q2[i][k]*Q1[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    assert P==((F(-1,2),F(0)),(F(0),F(-2)))
    for n,E in [(1,2),(2,8),(4,128),(8,32768)]:
        assert ((-F(2))**n)**2/2==E
    print('PASS external switching Floquet NEG: each frozen coupling is stable but cycle grows')
    print('NEG common cone does not imply Lorentz exactness, gravity universality or quantum Born')
if __name__=='__main__':main()
