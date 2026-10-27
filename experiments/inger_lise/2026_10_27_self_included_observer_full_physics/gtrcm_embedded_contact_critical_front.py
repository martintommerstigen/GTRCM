#!/usr/bin/env python3
"""
Independent GTRCM critical two-front contact audit.
Original two-front q-clique birth theorem: Truls Rolf, based on Vilde's
copy-birth grammar. This code studies a NEW PERMITTED physical event:
a sensing/contact bond between TWO already present frontier participants.
Results DER/NEG in an expanded REPRESENTATION; NOT original birth grammar.
No physical time/energy/observer is assumed to exist before distinctions.

q2-q16 deterministic exact clique and capacity audit; exhaustive q2 bond
placement and birth-only future search. Causal resource contact is internal:
both coupled tips are participants in the very graph that gets measured.
"""
from itertools import combinations
from collections import Counter,deque
import json,math
from pathlib import Path

def degrees(E):
    return Counter(u for edge in E for u in edge)

def graph_from_window(q):
    edge=set(combinations(range(q+1),2))
    window=list(range(q))
    for new in range(q+1,2*q+2):
        edge.update(tuple(sorted((u,new))) for u in window)
        window=window[1:]+[new]
    return frozenset(edge),2*q+2

def eligible(E,n,q,K):
    d=degrees(E)
    vertices=[v for v in range(n) if d[v]<K]
    adj=[set() for _ in range(n)]
    for u,v in E: adj[u].add(v);adj[v].add(u)
    # Only enumerate q-cliques in induced graph of unsaturated vertices
    available=set(vertices)
    result=[]
    def extend(clique,candidates):
        if len(clique)==q:
            result.append(tuple(clique));return
        while candidates:
            v=candidates.pop()
            extend(clique+[v],candidates & adj[v])
    extend([],available)
    return sorted(tuple(sorted(e)) for e in result)

def shortest(E,n,start,end):
    adj=[set() for _ in range(n)]
    for u,v in E:adj[u].add(v);adj[v].add(u)
    seen={start};Q=deque([(start,0)])
    while Q:
        v,d=Q.popleft()
        if v==end:return d
        for u in adj[v]:
            if u not in seen:
                seen.add(u);Q.append((u,d+1))
    return None

def birth(E,n,parent):
    newedges={(min(v,n),max(v,n)) for v in parent}
    return frozenset(E|newedges),n+1

def branch_depth_limit(E,n,q,K,max_depth=6):
    currents={(E,n)}
    counts=[]
    for depth in range(max_depth+1):
        active=sum(bool(eligible(E,n,q,K)) for E,n in currents)
        frozen=len(currents)-active
        counts.append({'births_after_probe':depth,'worlds':len(currents),
                       'frozen':frozen,'active':active})
        if active==0:return counts
        nxt=set()
        for G,k in currents:
            possible=eligible(G,k,q,K)
            if not possible:nxt.add((G,k))
            else:
                for p in possible:nxt.add(birth(G,k,p))
        currents=nxt
    return counts

def interaction_toggle(G,n,q,K,a,b,R,m):
    # FULL TWO-WAY physical toggle across an already existing graph.
    # add bond from reservoir R>=1 if absent / release bond to R+1 if present.
    # "m" stores a physical parity record. Energy H=eps*(E+R) invariant.
    bond=(min(a,b),max(a,b))
    D=degrees(G)
    if bond not in G:
        if R<1 or D[a]>=K or D[b]>=K:
            return (G,R,m)
        return (frozenset(set(G)|{bond}),R-1,m^1)
    return (frozenset(set(G)-{bond}),R+1,m^1)

summary=[]
for q in range(2,17):
    K=2*q
    E,n=graph_from_window(q)
    C=eligible(E,n,q,K)
    assert len(C)==2,(q,C)
    assert set(C[0]).isdisjoint(C[1])
    d=degrees(E)
    tips=[max(e,key=lambda v:d[v]) for e in C]
    assert all(d[v]==K-1 for v in tips)
    a,b=tips
    path=shortest(E,n,a,b)
    # A physically PRE-EXISTING observer (isolated in birth-only graph
    # structure) enters interaction with two already living front tips.
    # It is part of the entire physical configuration BEFORE contact.
    sensor=n
    full_n=n+1
    assert len(eligible(E,full_n,q,K))==2
    before=sum(K-d[v] for v in range(full_n))
    assert before==q*(q+1)+K
    G,R,m=interaction_toggle(E,full_n,q,K,a,sensor,4,0)
    assert len(eligible(G,full_n,q,K))==1
    G,R,m=interaction_toggle(G,full_n,q,K,b,sensor,R,m)
    assert m==0 and R==2
    assert len(eligible(G,full_n,q,K))==0,(q,eligible(G,full_n,q,K))
    assert sum(K-degrees(G)[v] for v in range(full_n))==before-4
    assert len(G)+R==len(E)+4
    # Exact physical reversibility: remove second contact, then first.
    G,R,m=interaction_toggle(G,full_n,q,K,b,sensor,R,m)
    assert len(eligible(G,full_n,q,K))==1
    G,R,m=interaction_toggle(G,full_n,q,K,a,sensor,R,m)
    assert (G,R,m)==(E,4,0)
    s={'q':q,'K':K,'birth_network_n':n,'preexisting_observer_id':sensor,
       'before_active_cliques':len(C),'fronts':C,
       'degree_multisets':[[d[v] for v in e] for e in C],
       'saturating_tips':tips,'distance_between_tips':path,
       'slack_before_including_observer':before,
       'slack_after_two_contacts':before-4,
       'active_after_two_contacts':0,
       'energy_counter_before':len(E)+4,
       'energy_counter_after':len(E)+2+2}
    summary.append(s)
    print(f"q={q:2d} K={K:2d} living_fronts=2 sensor={sensor} contacts=2 distance_between_tips={path} after_active=0 slack={before}->{before-4} H={len(E)+4} full_inverse=PASS")
# Exhaust ALL admissible cross-front contact bonds at q2.
q=2;K=4
E,n=graph_from_window(q)
C=eligible(E,n,q,K)
pairs=[]
for a in C[0]:
    for b in C[1]:
        bond=tuple(sorted((a,b)))
        assert bond not in E
        G,R,m=interaction_toggle(E,n,q,K,a,b,3,0)
        d=degrees(E)
        # All possible birth sequences after this ONE sensing relation.
        hist=branch_depth_limit(G,n,q,K,6)
        assert hist[-1]['active']==0,(bond,hist)
        assert hist[-1]['births_after_probe']<=2,(bond,hist)
        pairs.append({'edge':bond,'initial_tip_degrees':[d[a],d[b]],
                      'active_immediately':len(eligible(G,n,q,K)),
                      'frozen_after_at_most_births':hist[-1]['births_after_probe'],
                      'future_states_by_depth':hist})
        print('q2 cross_contact',bond,'degrees',[d[a],d[b]],
              'active_now',len(eligible(G,n,q,K)),
              'freezes_within',hist[-1]['births_after_probe'],'later births')
assert len(pairs)==4
assert [x['frozen_after_at_most_births'] for x in pairs].count(0)==1
print("PASS all 4 q2 physically eligible cross-front contact placements freeze no later than 2 additional q2 births")

# Explicit caveat: energy of BIRTH is not conserved by graph-only grammar.
for q in (2,3,4):
 E,n=graph_from_window(q)
 parent=eligible(E,n,q,2*q)[0]
 G,k=birth(E,n,parent)
 assert len(G)-len(E)==q
 print(f"RESOURCE_WARNING q={q}: birth creates {q} bonds and one node; finite reserve must pay cost or be replenished")
out={'status':'REP/DER/DEM/NEG; not GEN','source':'Truls/Vilde q-tree, independent physical contact extension',
     'general_q':summary,'q2_all_contact_choices':pairs}
path=Path(__file__).with_name('gtrcm_embedded_contact_critical_front_results.json')
path.write_text(json.dumps(out,indent=2,ensure_ascii=False))
print("PASS exact 2<=q<=16 bridge-boundary and all q2 contact futures, external passive-sensor fallacy falsified WITHIN extended graph grammar")
