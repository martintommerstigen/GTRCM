"""Relational reference-process comparisons, exact rationals.
The probe is stipulated independent and physically additional to the toy graph;
its rate is relational to candidate edge hazard lambda.
"""
from collections import Counter
from fractions import Fraction as F
from math import sqrt

# Explicitly duplicated minimal witness to avoid importing exhaustive scripts.
A=frozenset(((0,1),(0,2),(0,3),(0,4),(1,2),(2,3),(2,4)))
B=frozenset(((0,1),(0,2),(0,3),(0,4),(1,2),(2,3),(3,4)))
def elig(G):
 d=Counter(x for e in G for x in e)
 return [e for e in G if d[e[0]]<5 and d[e[1]]<5]
def born(G,e):
 n=max(max(x) for x in G)+1
 return G|frozenset(((e[0],n),(e[1],n)))
def pp(G,fn):
 a=elig(G); c=Counter(fn(born(G,e)) for e in a)
 return {k:F(v,len(a)) for k,v in c.items()}
def race(G,fn,clock=F(1)):
 p=pp(G,fn)
 return sum((weight*clock/(clock+size) for size,weight in p.items()),F(0)),p
for fn in [lambda G:len(elig(G)),lambda G:sum(0 in e for e in elig(G))]:
 pA,countsA=race(A,fn);pB,countsB=race(B,fn)
 print('DISTS', {str(k):str(v) for k,v in countsA.items()}, {str(k):str(v) for k,v in countsB.items()})
 print('CLOCK', pA, pB, 'difference',pA-pB)
assert race(A,lambda G:len(elig(G)))[0]==F(11,35)
assert race(B,lambda G:len(elig(G)))[0]==F(11,70)
assert race(A,lambda G:sum(0 in e for e in elig(G)))[0]==F(19,28)
assert race(B,lambda G:sum(0 in e for e in elig(G)))[0]==F(23,35)
print('opt_global_ref_rate',(30*sqrt(6)-36)/19)
print('opt_local_ref_rate',2*sqrt(3))
print('PASS')
