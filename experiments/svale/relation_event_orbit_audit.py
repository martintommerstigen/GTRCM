#!/usr/bin/env python3
"""Count equivalence classes of RELATIONAL CONTACTS, not 'objects'.

Presentation slots are disposable indices. Event orbit = edges under
graph automorphisms; non-event absent links are only in the analytic comparison
and are not assumed physical dormant things. Chosen edge addition represents an
actual physical contact, not a generated microscopic law.
"""
from itertools import combinations,permutations
from collections import Counter

def edges(n):return tuple(combinations(range(n),2))
def normlink(a,b):return (min(a,b),max(a,b))
def automorphisms(n,A):
    A=set(A)
    return [p for p in permutations(range(n)) if
            {normlink(p[a],p[b]) for a,b in A}==A]
def edge_orbits(n,A):
    A=set(A)
    if not A:return ()
    autos=automorphisms(n,A)
    unvisited=set(A); classes=[]
    while unvisited:
        e=min(unvisited)
        group={normlink(p[e[0]],p[e[1]]) for p in autos}
        assert group<=unvisited
        classes.append(tuple(sorted(group)))
        unvisited-=group
    return tuple(sorted(classes))
def roles(n,A):
    return len(edge_orbits(n,A))
def bitgraph(n,mask):
    E=edges(n)
    return {e for j,e in enumerate(E) if mask>>j&1}
counts=Counter();witness={}
for n in (3,4,5):
    E=set(edges(n));C=Counter();examples={}
    for m in range(1<<len(E)):
        A=bitgraph(n,m);old=roles(n,A)
        for e in E-A:
            new=roles(n,A|{e})
            cat=("increased" if new>old else "decreased" if new<old else "same")
            C[cat]+=1
            examples.setdefault(cat,(tuple(sorted(A)),e,old,new))
    assert sum(C.values())==len(E)*(1<<(len(E)-1))
    print("n",n,"events",sum(C.values()),"edge-role changes",dict(C))
    for cat,v in examples.items():print(" n",n,cat,v)
    counts[n]=C
assert counts[4]["decreased"]>0 and counts[5]["decreased"]>0

# Exact edge additions in cyclic relation field C4.
C4={(0,1),(1,2),(2,3),(0,3)}
d1=(0,2); d2=(1,3)
assert (roles(4,C4),roles(4,C4|{d1}),roles(4,C4|{d1,d2}))==(1,2,1)
print("C4 rim/chord relation-ROLE ORBITS: 1 -> 2 -> 1")
print("PASS all 3-,4-,5-slot graphs: 'what exists as a distinct relation-role' changes nonmonotonically")
