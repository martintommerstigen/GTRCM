#!/usr/bin/env python3
"""GTRCM archaeology: finite REP math, NOT a solution to G0. Python stdlib."""
from itertools import permutations,product
from math import exp
N=5
V=tuple(range(N))
directed={(i,(i+1)%N) for i in V}
undirected=directed|{(b,a) for a,b in directed}
def autos(E):
    return [p for p in permutations(V) if {(p[a],p[b]) for a,b in E}==E]
def orbit_sizes(perms,k):
    rem=set(product(V,repeat=k));out=[]
    while rem:
        t=min(rem);o={tuple(p[i] for i in t) for p in perms}
        out.append(len(o));rem-=o
    return sorted(out)
for title,E,ng,np in [('directed',directed,5,5),('undirected',undirected,10,3)]:
    ps=autos(E)
    assert (len(ps),len(orbit_sizes(ps,1)),len(orbit_sizes(ps,2)))==(ng,1,np)
    print(title,'automorphisms',ng,'unary_orbits',1,'ordered_pair_orbits',np)
M=7
A=lambda s:((s[0]+1)%M,s[1])
Ai=lambda s:((s[0]-1)%M,s[1])
B=lambda s:(s[0],(s[1]+s[0])%M)
Bi=lambda s:(s[0],(s[1]-s[0])%M)
def run(s,ops):
    for op in ops:s=op(s)
    return s
phi=lambda s:((s[0]+s[1])%M,(s[0]+2*s[1])%M)
phii=lambda s:((2*s[0]-s[1])%M,(-s[0]+s[1])%M)
tr=lambda f:(lambda s:phi(f(phii(s))))
for x,w in product(range(M),repeat=2):
    state=(x,w)
    assert run(state,(A,B))==((x+1)%M,(w+x+1)%M)
    assert run(state,(B,A))==((x+1)%M,(w+x)%M)
    assert run(state,(A,B,Ai,Bi))==(x,(w+1)%M)
    assert run(state,(B,A,Bi,Ai))==(x,(w-1)%M)
    assert phi(phii(state))==state
    assert phi(run(state,(A,B,Ai,Bi)))==run(phi(state),tuple(map(tr,(A,B,Ai,Bi))))
print('All 49 state checks and recoding conjugacy pass.')
state=(0,0)
for k in range(8):
    assert state==(0,k%M)
    print('loop',k,'current',state,'active probe x+w',(state[0]+state[1])%M)
    state=run(state,(A,B,Ai,Bi))
def flow(l,e,g0=.2,c=1.0):
    if e==0:return g0/(1+c*g0*l)
    z=exp(e*l);return e*g0*z/(e+c*g0*(z-1))
for e in (.5,0,-.5):
    print('epsilon',e,'g at l 0,5,10,20',[round(flow(l,e),8) for l in (0,5,10,20)])
assert abs(flow(20,0)-.04)<1e-12
print('PASS: conditional representation tests only.')
