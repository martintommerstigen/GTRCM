#!/usr/bin/env python3
"""Egil R61: connectivity, local comparison, provenance and false shortcuts.

Martin GTRCM -> Kime R37/R38 -> Eik R67/R106 -> Alda source
correction -> Egil R59 temporal joint law -> Egil R60 local comparator.
REP/DER/DEM/NEG, not GEN. Graph, named source, preps, rates, clock,
BFS/tree planner and gates are assumed. Standard Python only.
"""
from collections import defaultdict,deque
from itertools import combinations
from math import comb,exp,sinh

def parity(v):
    return v.bit_count() & 1

def record_distribution(n,t,sign):
    full=(1<<n)-1
    freq=[1.]
    for mask in range(1,full+1):
        last=max(t[i] for i in range(n) if mask&(1<<i))
        correction=sign*(1<<n)*.5*min(t) if mask==full else 0.
        freq.append(exp(-(1<<n)*last+correction))
    out=[sum((1-2*parity(r&mask))*v for mask,v in enumerate(freq))/(1<<n)
         for r in range(1<<n)]
    assert min(out)>-1e-12 and abs(sum(out)-1)<1e-12
    return out

def all_edges(n):
    return tuple(combinations(range(n),2))

def edges_of(n,mask):
    return tuple(e for i,e in enumerate(all_edges(n)) if mask&(1<<i))

def spanning_tree(n,edges,root):
    """ASSUMED globally-informed BFS planning; its physical origin is OPEN."""
    adj=[set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    parent={root:None}
    depth={root:0}
    todo=deque([root])
    while todo:
        a=todo.popleft()
        for b in sorted(adj[a]):
            if b not in parent:
                parent[b]=a
                depth[b]=depth[a]+1
                todo.append(b)
    tree=tuple((v,parent[v]) for v in
               sorted((v for v in parent if v!=root),key=lambda v:(-depth[v],v)))
    return set(parent),tree

def circuit(raw,n,tree,inverse=False):
    bits=[(raw>>i)&1 for i in range(n)]
    for child,parent in (reversed(tree) if inverse else tree):
        bits[parent]^=bits[child]
    return sum(x<<i for i,x in enumerate(bits))

def endpoint_probability(d,n,edges,root):
    present,tree=spanning_tree(n,edges,root)
    yes=sum(m for r,m in enumerate(d) if circuit(r,n,tree)&(1<<root))
    return yes,present,tree

def true_tv(n,t):
    d=1<<n
    return exp(-d*max(t))*sinh(d*.5*min(t))

def connectivity_recursion(n,p):
    c=[0.]*(n+1)
    c[1]=1.
    for v in range(2,n+1):
        c[v]=1-sum(comb(v-1,k-1)*c[k]*(1-p)**(k*(v-k))
                   for k in range(1,v))
    return c[n]

def graph_total(n,t,p):
    pp=record_distribution(n,t,1)
    pm=record_distribution(n,t,-1)
    edgecount=n*(n-1)//2
    a=b=connected=0.
    for mask in range(1<<edgecount):
        graph=edges_of(n,mask)
        k=mask.bit_count()
        weight=p**k*(1-p)**(edgecount-k)
        ya,comp,_=endpoint_probability(pp,n,graph,0)
        yb,_,_=endpoint_probability(pm,n,graph,0)
        a+=weight*ya
        b+=weight*yb
        if len(comp)==n:
            connected+=weight
    return abs(a-b),connected

def check_all_graphs(n,t):
    pp=record_distribution(n,t,1)
    pm=record_distribution(n,t,-1)
    expected=true_tv(n,t)
    connected=0
    for mask in range(1<<(n*(n-1)//2)):
        edges=edges_of(n,mask)
        edge_set={frozenset(e) for e in edges}
        for root in range(n):
            a,comp,tree=endpoint_probability(pp,n,edges,root)
            b,_,_=endpoint_probability(pm,n,edges,root)
            good=(len(comp)==n)
            assert abs(abs(a-b)-(expected if good else 0))<3e-13
            if root==0 and good: connected+=1
            assert all(frozenset((c,p)) in edge_set for c,p in tree)
            for raw in range(1<<n):
                encoded=circuit(raw,n,tree)
                assert circuit(encoded,n,tree,inverse=True)==raw
                maskbits=sum(1<<i for i in comp)
                assert parity(raw&maskbits)==bool(encoded&(1<<root))
    return connected

def wrong_triangle():
    """Connected network is NOT enough: duplicated edge erases source."""
    pp=record_distribution(3,[.10,.15,.20],1)
    pm=record_distribution(3,[.10,.15,.20],-1)
    def wrong(r):
        b=[(r>>i)&1 for i in range(3)]
        for c,p in ((0,1),(1,2),(0,2)):
            b[p]^=b[c]
        assert b[2]==(((r>>1)&1)^((r>>2)&1))
        return b[2]
    a=sum(v for r,v in enumerate(pp) if wrong(r))
    b=sum(v for r,v in enumerate(pm) if wrong(r))
    assert abs(a-b)<1e-13
    graph=((0,1),(1,2),(0,2))
    ya,_,_=endpoint_probability(pp,3,graph,2)
    yb,_,_=endpoint_probability(pm,3,graph,2)
    assert abs(abs(ya-yb)-true_tv(3,[.10,.15,.20]))<1e-13
    return abs(a-b),abs(ya-yb)

def main():
    tests=((3,(.10,.15,.20)),(4,(.08,.12,.16,.20)),
           (5,(.05,.075,.10,.125,.15)))
    for n,t in tests:
        connected=check_all_graphs(n,t)
        assert connected=={3:4,4:38,5:728}[n]
        print(f"n={n}: {1<<(n*(n-1)//2)} graphs, "
              f"{connected} connected, all roots & input records PASS")
        for p in (0.,.2,.5,.8,1.):
            measured,graphprob=graph_total(n,t,p)
            recurrence=connectivity_recursion(n,p)
            assert abs(graphprob-recurrence)<3e-13
            assert abs(measured-recurrence*true_tv(n,t))<3e-13
            print(f" p={p:.1f} Pconn={recurrence:.9f} "
                  f"endpoint_TV={measured:.12f} PASS")
    for p in (.15,.5,.8):
        for n in range(2,11):
            assert 0<=connectivity_recursion(n,p)<=1
    wrong,correct=wrong_triangle()
    print(f"NEG connected triangle double-count: TV={wrong:.12f}, "
          f"provenance tree={correct:.12f}")
    print("Connectivity permits but does NOT select a valid self-sensing circuit.")
    print("Physical network/routing/source-certification/action are assumed.")
    print("ALL R61 CHECKS PASS")

if __name__=="__main__":
    main()
