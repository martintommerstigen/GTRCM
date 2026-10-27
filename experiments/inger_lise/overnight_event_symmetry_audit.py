#!/usr/bin/env python3
"""Audit Ronja's 16-state ring transport vs overnight external review.
Exact conditional REP mathematics; not fundamental physics or a replay of GitLab.
Standard library only.
"""
from fractions import Fraction as Q
N=8
X=tuple((j,v) for v in (-1,1) for j in range(N))
def R(s):
    j,v=s
    return ((-j)%N,-v)
def A(s):
    j,v=s
    return ((j+v)%N,v)
def Ai(s):
    j,v=s
    return ((j-v)%N,v)
def E(e,s):
    j,v=s
    if j==e:return ((e+1)%N,v)
    if j==(e+1)%N:return (e,v)
    return s
def B(s):
    j,v=s
    return {s:Q(3,4),((j-1)%N,v):Q(1,8),((j+1)%N,v):Q(1,8)}
def inverse(M):
    n=len(M)
    W=[[M[i][j] for j in range(n)]+[Q(i==j) for j in range(n)]
       for i in range(n)]
    for k in range(n):
        pivot=next(i for i in range(k,n) if W[i][k])
        W[k],W[pivot]=W[pivot],W[k]
        fac=W[k][k]
        W[k]=[a/fac for a in W[k]]
        for i in range(n):
            if i==k:continue
            fac=W[i][k]
            W[i]=[a-fac*b for a,b in zip(W[i],W[k])]
    return [r[n:] for r in W]
def test():
    for s in X:
        assert R(A(s))==A(R(s))
        assert R(Ai(s))==Ai(R(s))
        assert Ai(A(s))==A(Ai(s))==s
        for T in [A,Ai]:
            z=s
            for k in range(1,9):
                z=T(z)
                if k<8:assert z!=s
            assert z==s
        rb={R(t):p for t,p in B(s).items()}
        assert rb==B(R(s))
        d={}
        for e in range(N):
            t=E(e,s)
            d[t]=d.get(t,Q(0))+Q(1,N)
            assert R(E(e,s))==E((-e-1)%N,R(s))
        assert d==B(s)
    assert any(A(s)!=Ai(s) for s in X)
    assert all(any(R(E(e,s))!=E(e,R(s)) for s in X) for e in range(N))
    M=[[Q(0) for _ in range(N)] for _ in range(N)]
    for j in range(N):
        M[j][j]=Q(3,4)
        M[(j-1)%N][j]=M[(j+1)%N][j]=Q(1,8)
    Mi=inverse(M)
    assert Mi[0]==[Q(577,408),-Q(33,136),Q(1,24),-Q(1,136),
                   Q(1,408),-Q(1,136),Q(1,24),-Q(33,136)]
    for i in range(N):
        for j in range(N):
            assert sum(M[i][k]*Mi[k][j] for k in range(N))==int(i==j)
    print('PASS: 16 microstates, all 8 edge swaps, covariance under reflection')
    print('PASS: K=B has two invertible 8x8 blocks; inverse contains -33/136')
    print('PASS: ballistic A and A^-1 both local, reflection covariant, period 8')
    print('NEG: each event commuting with reflection is stronger than law covariance')
    print('NEG: linear inverse is not a stochastic physical reverse operator')
if __name__=='__main__':test()
