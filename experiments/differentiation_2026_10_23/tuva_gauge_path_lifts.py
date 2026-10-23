#!/usr/bin/env python3
"""Tuva: arbitrary equivariant quotient dynamics and path comparison.
Exact F2 finite tests; no claim about physical generation of links.
"""
from itertools import product
B=(0,1)
def xor(xs):
    v=0
    for x in xs:v^=x
    return v
def add(x,y):return tuple(a^b for a,b in zip(x,y))
def d(a,edges):return tuple(a[u]^a[v] for u,v in edges)
def gauge(a,p,u,edges):return add(a,u),add(p,d(u,edges))
def edge_relations(a,p,edges):return add(p,d(a,edges))
def lift(a,p,edges,f,k):
    r=edge_relations(a,p,edges)
    na=add(a,k(r))
    return na,add(f(r),d(na,edges))
def paths(n,edges,x,y):
    adj={i:[] for i in range(n)}
    for j,(a,b) in enumerate(edges):
        adj[a].append((b,j));adj[b].append((a,j))
    out=[]
    def visit(v,seen,chosen):
        if v==y:
            out.append(tuple(chosen));return
        for nxt,j in adj[v]:
            if nxt not in seen:visit(nxt,seen|{nxt},chosen+(j,))
    visit(x,{x},())
    return out
def test_graph(n,edges):
    m=len(edges)
    states_a=list(product(B,repeat=n))
    states_p=list(product(B,repeat=m))
    zero=lambda r:(0,)*n
    same=lambda r:r
    flip=lambda r:add(r,(1,)+(0,)*(m-1))
    cut=lambda r:add(r,d((1,)+(0,)*(n-1),edges))
    erase=lambda r:(0,)*m
    adaptive=lambda r:((xor(r)),)+(0,)*(n-1)
    for f,k in ((same,zero),(flip,zero),(cut,zero),(erase,zero),(same,adaptive)):
        for a,p,u in product(states_a,states_p,states_a):
            ag,pg=gauge(a,p,u,edges)
            left=lift(ag,pg,edges,f,k)
            na,np=lift(a,p,edges,f,k)
            assert left==gauge(na,np,u,edges)
            assert edge_relations(na,np,edges)==f(edge_relations(a,p,edges))
    count=0
    for a,p,u in product(states_a,states_p,states_a):
        ta,tp=gauge(a,p,u,edges)
        for x in range(n):
            for y in range(x+1,n):
                ps=paths(n,edges,x,y)
                old=[a[x]^a[y]^xor(p[j] for j in path) for path in ps]
                new=[ta[x]^ta[y]^xor(tp[j] for j in path) for path in ps]
                assert old==new
                for i in range(len(ps)):
                    for j in range(i+1,len(ps)):
                        exclusive=set(ps[i])^set(ps[j])
                        assert old[i]^old[j]==xor(p[e] for e in exclusive)
                count+=1
    return n,m,count
def main():
    triangle=[(0,1),(1,2),(0,2)]
    square=[(0,1),(1,2),(2,3),(0,3)]
    for n,edges in ((3,triangle),(4,square)):
        print('arbitrary gauge-equivariant f lift; path checks:',test_graph(n,edges))
    # Two edge toggles form one cut; staging them exposes intermediate H.
    p=(0,0,0)
    cut=d((1,0,0),triangle)
    assert cut==(1,0,1)
    after_one=add(p,(1,0,0))
    after_both=add(p,cut)
    assert (xor(p),xor(after_one),xor(after_both))==(0,1,0)
    # Path endpoints 0,2; two routes distinguish a single nontrivial flux.
    ps=paths(3,triangle,0,2)
    assert set(ps)=={(0,1),(2,)}
    p=(0,0,1)
    assert set(xor(p[i] for i in path) for path in ps)=={0,1}
    print('Atomic vs staged cut: 0->1->0; path comparisons: 0 vs 1')
    print('PASS')
if __name__=='__main__':main()
