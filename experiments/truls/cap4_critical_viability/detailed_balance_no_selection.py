#!/usr/bin/env python3
"""Finite reversible lifting: detailed balance and the same stationary law
for all theta do NOT select the kinetic rate exponent. Conditional GTRCM REP/DER.
Provenance label and finite size cutoff are EXTRA model premises.
"""
from fractions import Fraction
from collections import defaultdict
from exact_cap4 import degrees_edges, birth

MAXN=8
z=Fraction(2)
root=frozenset(((0,1),(0,2),(1,2)))
layers={3:{root}}
for n in range(3,MAXN):
    layers[n+1]={birth(g,e) for g in layers[n] for e in degrees_edges(g)[1]}
states=set().union(*layers.values())
def inverse(child):
    newest=max(max(edge) for edge in child)
    old=frozenset(edge for edge in child if newest not in edge)
    incident=[edge for edge in child if newest in edge]
    assert len(incident)==2
    a,b=sorted(next(v for v in e if v!=newest) for e in incident)
    assert (a,b) in old
    return old,(a,b)
def nverts(graph):
    return 1+max(max(edge) for edge in graph)
Z=sum(z**nverts(g) for g in states)
pi={g:z**nverts(g)/Z for g in states}
assert sum(pi.values())==1
assert len(states)==199

for theta in (-2,-1,0,1,2):
    balance=defaultdict(Fraction);count=0;sample_rates=set()
    for n in range(3,MAXN):
        for x in layers[n]:
            d,allowed=degrees_edges(x)
            for e in allowed:
                y=birth(x,e)
                assert inverse(y)==(x,e)
                assert y in layers[n+1]
                r=Fraction(d[e[0]]*d[e[1]])**theta
                r_inverse=r/z
                assert pi[x]*r==pi[y]*r_inverse
                balance[x]+=pi[y]*r_inverse-pi[x]*r
                balance[y]+=pi[x]*r-pi[y]*r_inverse
                if n==4:sample_rates.add(r)
                count+=1
    assert count==198
    assert all(x==0 for x in balance.values())
    print('PASS theta',theta,'Nstates',len(states),'transitions',count,
          'Z',Z,'pi_seed',pi[root],'n4_rate_types',sorted(sample_rates))
print('PASS: identical microstate invariant measure and zero equilibrium entropy production under FIVE different positive local kinetics')
