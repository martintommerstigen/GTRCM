#!/usr/bin/env python3
"""Egil R62: source-preserving local pair merges without a chosen scheduler.

Martin GTRCM -> Eik R34/R35/R106 -> Kime R37/R38 ->
Egil R59/R60/R61 -> this R62. Finite REPRESENTATION, NOT GEN physics.
Sources, contacts, provenance, actual-event rights and rate law assumed.
Run with Python standard library only.
"""
from functools import lru_cache
from itertools import combinations,permutations
from math import ceil,log2,exp

def graph_edges(n,mask):
    return tuple(e for i,e in enumerate(combinations(range(n),2))
                 if mask&(1<<i))

def connected_components(n,edges):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v);adj[v].add(u)
    unseen=set(range(n))
    parts=[]
    while unseen:
        seed=min(unseen);front=[seed];included={seed};unseen.remove(seed)
        while front:
            u=front.pop()
            for v in adj[u]:
                if v in unseen:
                    unseen.remove(v);included.add(v);front.append(v)
        parts.append(sum(1<<i for i in included))
    return tuple(sorted(parts))

def contact(a,b,edges):
    # Allowed only if a real representation-edge spans the clusters.
    return any(((a>>u)&1 and (b>>v)&1) or
               ((b>>u)&1 and (a>>v)&1) for u,v in edges)

def enabled(state,edges):
    return ((i,j) for i,j in combinations(range(len(state)),2)
            if contact(state[i],state[j],edges))

def merge(state,i,j):
    a,b=state[i],state[j]
    assert not a&b
    return tuple(sorted([v for k,v in enumerate(state) if k not in (i,j)]
                        +[a|b]))

def all_maximal_orders(n,edges):
    """Count all possible terminal histories, not just one planned tree."""
    first=tuple(1<<i for i in range(n))
    @lru_cache(None)
    def go(state):
        assert sum(v.bit_count() for v in state)==n
        assert sum(state)==(1<<n)-1
        options=list(enabled(state,edges))
        if not options:
            return frozenset((state,)),1
        terminals=set()
        count=0
        for i,j in options:
            a,b=state[i],state[j]
            # Source certificates guarantee disjointness. The parity
            # output of an actual local XOR merge is independent of order.
            assert not a&b
            for r in range(1<<n):
                a_bit=(a&r).bit_count()&1
                b_bit=(b&r).bit_count()&1
                assert (a_bit^b_bit)==(((a|b)&r).bit_count()&1)
            resulting,histories=go(merge(state,i,j))
            terminals.update(resulting)
            count+=histories
        return frozenset(terminals),count
    states,count=go(first)
    return states,count,go.cache_info().currsize

def exhaustive(n):
    for graphmask in range(1<<(n*(n-1)//2)):
        edges=graph_edges(n,graphmask)
        target=connected_components(n,edges)
        terminals,histories,count=all_maximal_orders(n,edges)
        assert terminals==frozenset((target,)),(n,graphmask)
        assert histories>=1 and count>=1
        if n==4 and len(edges)==6:
            assert histories==18
        if n==5 and len(edges)==10:
            assert histories==180
    return 1<<(n*(n-1)//2)

def relabel_audit(n):
    checked=0
    for mask in range(1<<(n*(n-1)//2)):
        edges=graph_edges(n,mask)
        orig=connected_components(n,edges)
        for p in permutations(range(n)):
            newedges=tuple(tuple(sorted((p[a],p[b]))) for a,b in edges)
            new=connected_components(n,newedges)
            mapped=tuple(sorted(sum(1<<p[i] for i in range(n)
                                  if part&(1<<i)) for part in orig))
            assert mapped==new
            checked+=1
    return checked

def nonassociative_negative():
    nand=lambda a,b: 1-(a&b)
    x=(0,0,1)
    left=nand(nand(x[0],x[1]),x[2])
    right=nand(x[0],nand(x[1],x[2]))
    assert (left,right)==(0,1)
    # The NAND-output can be computed in a reversible fresh target:
    for a in (0,1):
        for b in (0,1):
            for target in (0,1):
                output=target^nand(a,b)
                assert (output^nand(a,b))==target
    return left,right

def duplicate_source_negative():
    n=3
    times=(.1,.15,.2)
    def distribution(sign):
        moments={0:1.}
        for mask in range(1,8):
            t=max(times[i] for i in range(n) if mask&(1<<i))
            moments[mask]=exp(-8*t+(sign*4*min(times) if mask==7 else 0))
        return [sum((1-2*((r&mask).bit_count()&1))*v
                    for mask,v in moments.items())/8 for r in range(8)]
    a,b=distribution(1),distribution(-1)
    for missing in range(n):
        for copied in range(n):
            if missing==copied: continue
            def copy_channel(p):
                out=[0.]*8
                for r,m in enumerate(p):
                    y=(r&~(1<<missing))|(((r>>copied)&1)<<missing)
                    out[y]+=m
                return out
            assert sum(abs(x-y) for x,y in
                       zip(copy_channel(a),copy_channel(b)))/2<1e-13

def main():
    for n in (3,4,5):
        count=exhaustive(n)
        print(f"n={n}: all {count} graphs, ALL local merge orders PASS")
    for n in (3,4):
        print(f"n={n}: {relabel_audit(n)} relabel checks PASS")
    full4=tuple(combinations(range(4),2))
    full5=tuple(combinations(range(5),2))
    _,h4,_=all_maximal_orders(4,full4)
    _,h5,_=all_maximal_orders(5,full5)
    assert (h4,h5)==(18,180)
    print(f"K4: {h4} distinct orders, >= {ceil(log2(h4))} log bits")
    print(f"K5: {h5} distinct orders, >= {ceil(log2(h5))} log bits")
    a,b=nonassociative_negative()
    print(f"NEG reversible NAND-gate order: {a} versus {b}")
    duplicate_source_negative()
    print("NEG copied source is not a new independently individuated input")
    print("PASS macro XOR result confluent for all maximal local merge orders")
    print("OPEN actual event scheduler, arity, source tags, carrier, probability")
    print("ALL R62 CHECKS PASS")

if __name__=="__main__":
    main()
