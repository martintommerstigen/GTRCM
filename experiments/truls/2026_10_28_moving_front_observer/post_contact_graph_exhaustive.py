#!/usr/bin/env python3
"""Independent full physical graph / port audit of an actual meter event.
Sources: Vilde birth grammar, Truls K=2q, Inger Lise q-power path and embedded meter.
No invisible observer: prepared source and receiving bit are physical model registers.
A contact consumes one available port at both endpoints, and writes one bit.
This is a different (explicit) signal grammar from edge-readout without port cost.
"""
from itertools import combinations
from collections import Counter
import json

def construct(q,k):
    n=2*q+2+k
    G=[set() for _ in range(n)]
    for v in range(n):
        for u in range(max(0,v-q),v):
            G[u].add(v);G[v].add(u)
    d=[len(x) for x in G]
    return G,d

def eligible(G,d,q):
    K=2*q
    # q-cliques of q-th path must be contained in a window of q+1 positions
    ans=set()
    for lo in range(len(G)):
        for nodes in combinations(range(lo,min(len(G),lo+q+1)),q):
            if all(d[v]<K for v in nodes) and all(v in G[u] for ix,u in enumerate(nodes) for v in nodes[ix+1:]):
                ans.add(nodes)
    return tuple(sorted(ans))

def renew_right(G,d,q):
    n=len(G);G.append(set())
    for u in range(n-q,n):
        G[u].add(n);G[n].add(u);d[u]+=1
    d.append(q)

def simulate(q,k,j):
    G,d=construct(q,k); n=len(G); sender=q-1; receiver=n-q+j-1
    assert len(eligible(G,d,q))==2
    assert receiver in G[sender] and d[sender]==2*q-1 and d[receiver]==2*q-j
    assert 1<=j<=q-2-k
    # Actual existing edge used; independent resource/connection token consumed.
    # No new adjacency is invented, but port allocations change physical degree.
    d[sender]+=1;d[receiver]+=1
    source_bit=1;receiver_register=0
    receiver_register ^= source_bit
    assert receiver_register==1
    history=[len(eligible(G,d,q))]
    births=0
    while eligible(G,d,q):
        e=eligible(G,d,q)
        assert len(e)==1 and e[0]==tuple(range(len(G)-q,len(G))), (q,k,j,births,e)
        renew_right(G,d,q);births+=1
        history.append(len(eligible(G,d,q)))
        assert births<=q
    assert births==j-1, (q,k,j,births,history)
    assert d[sender]==2*q and receiver_register==1
    return dict(q=q,k=k,receiver_port_rank=j,births_after_contact=births,active_qcliques_sequence=history)
def main():
    output=[];T=Counter()
    for q in range(3,18):
        for k in range(q-2):
            for j in range(1,q-k-1):
                rec=simulate(q,k,j);output.append(rec);T[q]+=1
    path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/post_contact_graph_exhaustive.json'
    with open(path,'w') as f:json.dump(dict(witnesses=len(output),per_q=dict(T),samples=output[0:15],last=output[-5:]),f,indent=2)
    print('PASS post-contact full graph witnesses',len(output),'by_q',dict(T))
    print('max observed subsequent births',max(t['births_after_contact'] for t in output))
    print('SAVED',path)
if __name__=='__main__':main()
