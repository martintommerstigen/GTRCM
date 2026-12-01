#!/usr/bin/env python3
"""Exact active-quotiont theorem for cap=4 copy-birth, with full-graph checks.
Model provenance: Vilde Rolf's copy-birth 2-tree, not a physics GEN.
"""
from collections import Counter, deque
from itertools import permutations
from fractions import Fraction

CAP = 4
def degrees_edges(graph):
    d=Counter(v for e in graph for v in e)
    eligible=[e for e in sorted(graph) if d[e[0]]<CAP and d[e[1]]<CAP]
    return d,eligible

def birth(graph,e):
    n=1+max(max(x) for x in graph)
    a,b=e
    return frozenset(set(graph)|{tuple(sorted((a,n))),tuple(sorted((b,n)))})

def active(graph):
    d,eligible=degrees_edges(graph)
    u=sorted(v for v in d if d[v]<CAP)
    ix={v:i for i,v in enumerate(u)}
    return tuple(d[v] for v in u),tuple(sorted((ix[a],ix[b]) for a,b in eligible))

def canon(degrees,edges):
    degrees=tuple(degrees);edges=set(edges);best=None
    for p in permutations(range(len(degrees))):
        if tuple(degrees[i] for i in p)!=tuple(sorted(degrees)):continue
        ix={p[i]:i for i in range(len(degrees))}
        E=tuple(sorted(tuple(sorted((ix[a],ix[b]))) for a,b in edges))
        candidate=(tuple(sorted(degrees)),E)
        if best is None or candidate<best:best=candidate
    return best

def quotient_children(state):
    d,ed=state;result=[]
    for a,b in ed:
        dn=list(d);dn[a]+=1;dn[b]+=1;dn.append(2)
        keep=[i for i,z in enumerate(dn) if z<CAP]
        ix={z:i for i,z in enumerate(keep)}
        E=set(ed)|{(a,len(d)),(b,len(d))}
        en=tuple(sorted(tuple(sorted((ix[u],ix[v]))) for u,v in E if u in ix and v in ix))
        result.append(canon(tuple(dn[i] for i in keep),en))
    return result

def verify():
    root=frozenset(((0,1),(0,2),(1,2)))
    q=deque([canon(*active(root))]);seen=set(q);transitions={}
    while q:
        s=q.popleft()
        transitions[s]=quotient_children(s)
        for t in transitions[s]:
            if t not in seen:seen.add(t);q.append(t)
    assert len(seen)==5 and sum(not v for v in transitions.values())==1
    ordered=sorted(seen)
    assert sorted(len(v) for v in transitions.values())==[0,2,3,3,5]
    current={root}
    for n in range(3,11):
        for graph in current:
            d,elig=degrees_edges(graph);s=canon(*active(graph))
            assert sum(CAP-degree for degree in d.values())==6
            assert len(graph)==2*n-3
            actual=Counter(canon(*active(birth(graph,e))) for e in elig)
            assert actual==Counter(transitions[s]),(n,s,actual,transitions[s])
        print('full_graph_check',n,'states',len(current))
        current={birth(g,e) for g in current for e in degrees_edges(g)[1]}
    for i,s in enumerate(ordered):
        outgoing=Counter(ordered.index(t) for t in transitions[s])
        print('quotient_class',i,'degrees',s[0],'eligible',s[1],'to',dict(outgoing))
    for theta in (-2,-1,0,1,2):
        a=Fraction(6)**theta;b=Fraction(9)**theta
        death5=b/(4*a+b)
        death6=4*a*b/((4*a+b)*(2*a+b))
        viable=8*a*a/((4*a+b)*(2*a+b))
        assert death5+death6+viable==1
        print('theta',theta,'dead5',death5,'dead6',death6,'viable',viable)
    print('PASS exact: five classes and four directed nontrivial transitions; independent full-graph micro audit')
if __name__=='__main__':verify()
