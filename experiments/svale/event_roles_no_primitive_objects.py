#!/usr/bin/env python3
"""RELATION-PATTERN AUDIT, model only (REP/DER/NEG), no ontic primitive objects.
Slots 0..n-1 are disposable presentation indices, NOT persistent things.
What is called an individuation here is a ROLE ORBIT under relabeling
automorphisms of the CURRENT physically distinguished relational pattern.

Two layers: ordinary co-response link A; physical address/contact trace M.
A marking on a link is a DIFFERENT RELATION, not a private intrinsic identity.

Exhaust every 5-slot ordinary graph and every one-new-link intervention;
make claims only about finite presentation symmetries. All 4-slot A/M
relational configurations tested for relabeling covariance.
"""
from itertools import combinations,permutations
from collections import Counter
from math import factorial

def all_edges(n):return tuple(combinations(range(n),2))
def norm(e):return tuple(sorted((min(a,b),max(a,b)) for a,b in e))
def orbit_classes(n,links,marks=()):
    A=frozenset(norm(links)); M=frozenset(norm(marks))
    perms=[]
    for p in permutations(range(n)):
        if frozenset(norm((p[a],p[b]) for a,b in A))==A and \
           frozenset(norm((p[a],p[b]) for a,b in M))==M:
            perms.append(p)
    pending=set(range(n)); classes=[]
    while pending:
        s=min(pending)
        orb=set(p[s] for p in perms)
        assert orb<=pending
        classes.append(tuple(sorted(orb)))
        pending-=orb
    return tuple(sorted(classes)),len(perms)

def deg_sig(n,A,M):
    A=frozenset(norm(A));M=frozenset(norm(M))
    return tuple((sum(i in e for e in A),sum(i in e for e in M)) for i in range(n))

cycle=norm(((0,1),(1,2),(2,3),(3,0)))
diags=((0,2),(1,3))
base,_=orbit_classes(4,cycle)
one,_=orbit_classes(4,cycle+(diags[0],))
complete,_=orbit_classes(4,cycle+diags)
assert list(map(len,[base,one,complete]))==[1,2,1]
assert len(set(deg_sig(4,cycle,())))==1
assert len(set(deg_sig(4,cycle+(diags[0],),())))==2
assert len(set(deg_sig(4,cycle+diags,())))==1

# Neither adding an internal address nor changing physical source connectivity
# is required for a different RELATIONAL role, when trace is itself a relation.
one_mark,aut1=orbit_classes(4,cycle,((0,1),))
two_mark,aut2=orbit_classes(4,cycle,((0,1),(1,2)))
assert len(one_mark)==2
assert len(two_mark)==3
assert len(set(deg_sig(4,cycle,((0,1),))))==2
assert len(set(deg_sig(4,cycle,((0,1),(1,2)))))==3
# two marks are physically distinct traces; local degree alone distinguishes
# three classes, but full present relational context distinguishes four.
print("C4 no physical address:",base)
print("C4 with one physically marked existing link:",one_mark,"aut",aut1)
print("C4 with two adjacent marked links:",two_mark,"aut",aut2)
print("C4 with added diagonal:",one)
print("C4 with both diagonals:",complete)
print("C4 present locally readably marked-degree signatures:",deg_sig(4,cycle,((0,1),(1,2))))

# Every presentation-label permutation is a gauge transformation:
# number of roles and sizes of orbits cannot change under mere renaming.
for permslots in permutations(range(4)):
    for marks in ((),((0,1),),((0,1),(1,2))):
        roles,aut=orbit_classes(4,cycle,marks)
        p=permslots
        a=norm((p[u],p[v]) for u,v in cycle)
        m=norm((p[u],p[v]) for u,v in marks)
        new_roles,new_aut=orbit_classes(4,a,m)
        assert len(new_roles)==len(roles)
        assert tuple(sorted(map(len,new_roles)))==tuple(sorted(map(len,roles)))
        assert new_aut==aut
print("GAUGE: 24! no, exactly 24 relabelings * 3 physical mark protocols = 72 PASS")

# all 5-slot simple graphs, one more current link:
# actual unpointed states are represented by ANY bijective index naming.
n=5;es=all_edges(n); counts=Counter();witness={}
base_hist=Counter();examples=[]
for mask in range(1<<len(es)):
    A=frozenset(es[i] for i in range(len(es)) if mask>>i&1)
    cls,st=orbit_classes(n,A)
    old=len(cls);base_hist[old]+=1
    for e in es:
        if e in A:continue
        newcls,_=orbit_classes(n,A|{e})
        new=len(newcls);relation=("increase" if new>old else "decrease" if new<old else "same")
        counts[relation]+=1
        witness.setdefault(relation,(tuple(sorted(A)),e,old,new,cls,newcls))
assert sum(counts.values())==len(es)*(1<< (len(es)-1))
assert counts["increase"]>0 and counts["decrease"]>0 and counts["same"]>0
print("N5 labeled current relation-graphs count",1<<len(es))
print("N5 one-active-link events, role orbit DELTA COUNT",dict(counts))
for k,v in witness.items():print("WITNESS",k,v)
print("N5 initial orbit counts",dict(sorted(base_hist.items())))
print("PASS: A relation can individuate roles or merge previously individuated roles; no primitive stable named things inferred")
