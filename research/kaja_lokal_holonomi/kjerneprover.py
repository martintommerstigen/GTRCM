#!/usr/bin/env python3
"""Kaja: REP/DER checks of relational comparison holonomy; not a GTRCM GEN."""
from itertools import combinations, product
from collections import Counter
from math import comb

def parts(n,E):
    p=list(range(n))
    def r(i):
        while p[i]!=i:i=p[i]
        return i
    for a,b in E:
        x,y=r(a),r(b)
        if x!=y:p[y]=x
    return len({r(i) for i in range(n)})

def residual(n,E,d,q):
    adj=[[] for _ in range(n)]
    for (a,b),v in zip(E,d):
        adj[a].append((b,v))
        adj[b].append((a,-v))
    t=[None]*n
    for s in range(n):
        if t[s] is not None:continue
        t[s]=0
        todo=[s]
        for x in todo:
            for y,z in adj[x]:
                if t[y] is None:
                    t[y]=(t[x]+z)%q
                    todo.append(y)
    return tuple((v-(t[b]-t[a]))%q for (a,b),v in zip(E,d))

def audit(n,q):
    U=list(combinations(range(n),2))
    graphs=assignments=0
    for mask in range(1<<len(U)):
        E=[e for i,e in enumerate(U) if (mask>>i)&1]
        c=parts(n,E)
        hist=Counter(residual(n,E,d,q) for d in product(range(q),repeat=len(E)))
        assert len(hist)==q**(len(E)-n+c)
        assert set(hist.values())=={q**(n-c)}
        graphs+=1
        assignments+=q**len(E)
    return graphs,assignments

def hol(d,q=5):
    # ordered edges (0,1),(0,2),(1,2)
    return (d[0]+d[2]-d[1])%q

def false_positive(e):
    # each oriented-edge readout has independent +1 error
    return 3*e-5*e*e+3*e**3

def main():
    d=(1,2,2)
    assert hol(d)==1
    for g in product(range(5),repeat=3):
        d2=((d[0]+g[1]-g[0])%5,
            (d[1]+g[2]-g[0])%5,
            (d[2]+g[2]-g[1])%5)
        assert hol(d2)==1
    for n in range(1,5):
        graphs,assignments=audit(n,3)
        print(n,graphs,assignments)
    assert (hol((1,1,1)),hol((1,3,2)))==(1,0)
    assert abs(false_positive(.1)-.253)<1e-12
    e3=sum(comb(3,k)*.1**k*.9**(3-k) for k in (2,3))
    assert abs(false_positive(e3)-.080145856)<1e-12
    print('PASS: gauge, exhaustive flatness, independent-error controls')

if __name__=='__main__':main()
