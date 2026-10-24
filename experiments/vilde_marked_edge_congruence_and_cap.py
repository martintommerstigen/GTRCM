#!/usr/bin/env python3
"""Exact one-step coarse quotient of a marked old edge under copy-birth;
strong-lumpability failure under a degree cap, even on reachable 2-trees.
A finite toy theorem and falsifier; NOT Eira B203 re-execution.
"""
from collections import Counter,defaultdict
from fractions import Fraction

U,V=0,1

def sig(edges):
    N=defaultdict(set)
    for a,b in edges:N[a].add(b);N[b].add(a)
    return (len(edges),len(N[U]),len(N[V]),len(N[U]&N[V]))

def birth(edges,e,n):
    a,b=e
    return frozenset(set(edges)|{tuple(sorted((a,n))),tuple(sorted((b,n)))})

def eligible(edges,cap):
    d=Counter(z for edge in edges for z in edge)
    return [e for e in edges if d[e[0]]<cap and d[e[1]]<cap]

def distribution(edges,cap=None):
    n=1+max(max(z) for z in edges)
    allowable=list(edges if cap is None else eligible(edges,cap))
    if not allowable:return {}
    counts=Counter(sig(birth(edges,e,n)) for e in allowable)
    return {s:Fraction(count,len(allowable)) for s,count in counts.items()}

def expected_by_formula(s):
    m,du,dv,c=s
    return {(m+2,du+1,dv+1,c+1):Fraction(1,m),
            (m+2,du+1,dv,c):Fraction(du-1,m),
            (m+2,du,dv+1,c):Fraction(dv-1,m),
            (m+2,du,dv,c):Fraction(m-du-dv+1,m)}

def normalize(d):return {k:v for k,v in d.items() if v}

states={frozenset(((0,1),(0,2),(1,2)))}
count=0
for n in range(3,8):
    for edges in states:
        assert distribution(edges)==normalize(expected_by_formula(sig(edges)))
        count+=1
    states={birth(edges,e,n) for edges in states for e in edges}

A=frozenset(((0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4),(3,5),(4,5)))
B=frozenset(((0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(2,5),(3,4),(4,5)))
assert sig(A)==sig(B)==(9,2,3,1)

states={frozenset(((0,1),(0,2),(1,2)))}
for n in range(3,6):
    states={birth(edges,e,n) for edges in states for e in eligible(edges,5)}
assert A in states and B in states

p=distribution(A,5);q=distribution(B,5)
assert p!=q
TV=sum(abs(p.get(k,0)-q.get(k,0)) for k in set(p)|set(q))/2
assert TV==Fraction(1,6)

def F(s):
    m,du,dv,c=s
    return Fraction(4+2*c-du-dv,2*m)

EA=sum(F(s)*v for s,v in p.items())
EB=sum(F(s)*v for s,v in q.items())
assert EA==Fraction(1,33) and EB==Fraction(3,88)
assert EB-EA==Fraction(1,264)
print('PASS; reachable base graphs tested:',count)
print('Same marked-edge signature:',sig(A))
print('A:',dict(sorted(p.items())))
print('B:',dict(sorted(q.items())))
print('TV=',TV,'expected focus A=',EA,'B=',EB,'difference=',EB-EA)
print('NEG: physical extra constraints can destroy coarse strong lumpability.')
