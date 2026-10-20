#!/usr/bin/env python3
"""Finite active-measurement recurrence and population turnover.
Conditional REP/DER/NEG, not generated physics. Python stdlib only.
"""
from fractions import Fraction as F

def game(B, rewards):
    S={('R',e) for e in range(B+1)} | {('G',e) for e in range(B+1)}
    S|={('M',e,h) for e in range(B) for h in (0,1)}
    edges={}
    for e in range(B+1):
        edges['R',e]=[{('R',e)}]  # safe idle, not renewal
        if e: edges['R',e].append({('M',e-1,0),('M',e-1,1)})
        edges['G',e]=[{('R',e)}]
    for e in range(B):
        for h in (0,1):
            edges['M',e,h]=[{('G',min(B,e+r)) for r in rewards}]
    goals={('G',e) for e in range(B+1)}
    return S,edges,goals

def predecessor(A,edges):
    return {s for s,choices in edges.items() if any(ch<=A for ch in choices)}

def buchi(B,rewards):
    S,E,G=game(B,rewards);Z=set(S)
    while True:
        target=G & predecessor(Z,E);Y=set()
        while True:
            N=Y|target|predecessor(Y,E)
            if N==Y:break
            Y=N
        if Y==Z:return Z
        Z=Y

def matrix(B,p):
    Q=[[F(0) for j in range(B)] for i in range(B)]
    for e in range(1,B+1):
        for r,pr in ((0,1-p),(2,p)):
            ep=min(B,e-1+r)
            if ep>=1:Q[e-1][ep-1]+=pr
    return Q

def survival(B,p,N):
    Q=matrix(B,p);v=[F(0)]*(B-1)+[F(1)]
    for _ in range(N):
        v=[sum(v[i]*Q[i][j] for i in range(B)) for j in range(B)]
    return sum(v)

def lifespan(B,p):
    q=1-p
    if q==0:return float('inf')
    d=F(0);total=F(0)
    for _ in range(B):
        d=(1+p*d)/q;total+=d
    return total

def main():
    tests=0
    def check(v):
        nonlocal tests
        assert v
        tests+=1
    p=F(3,4);q=1-p
    for B in range(1,9):
        check(('R',B) in buchi(B,(1,2)))
        check(('R',B) not in buchi(B,(0,2)))
        check(('R',B) not in buchi(B,(0,)))
        check(survival(B,p,B-1)==1)
        check(survival(B,p,B)==1-q**B)
        check(lifespan(B,p)<float('inf'))
    check(2*p>1)
    check(lifespan(3,p)==72)
    check(lifespan(2,p)==20)
    check(lifespan(4,p)==232)
    Q=matrix(3,p)
    check(sum(Q[0])==p and all(sum(r)<=1 for r in Q))
    check(abs(float(survival(3,p,10))-.8918237686157227)<1e-12)
    check(abs(float(survival(3,p,50))-.5013630529355129)<1e-12)
    check(abs(float(survival(3,p,100))-.24406225564006823)<1e-12)
    check(survival(3,p,500)<F(1,1000))
    for N in range(1,31):
        check(survival(3,p,N)<=(1-q**3)**(N//3))
    P=[r.copy() for r in Q]
    P[0][2]+=q  # NEW full reserve member after depletion
    pi=[F(1,18),F(4,18),F(13,18)]
    check(all(sum(r)==1 for r in P))
    check(all(sum(pi[i]*P[i][j] for i in range(3))==pi[j] for j in range(3)))
    check(q*pi[0]==F(1,72))
    check(q*pi[0]==1/lifespan(3,p))
    check(-1+2*p-p*pi[2]+3*q*pi[0]==0)
    assert tests==92,tests
    print("PASS 92 checks")
    print("p=3/4 B=3 lifetime",lifespan(3,p))
    print("survival after 10/50/100/500",[float(survival(3,p,N)) for N in (10,50,100,500)])
    print("population stationary",pi,"replacement flux",q*pi[0])

if __name__=="__main__":main()
