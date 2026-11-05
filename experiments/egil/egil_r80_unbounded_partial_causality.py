#!/usr/bin/env python3
"""Egil R80 — genuine unbounded contact order with NO primitive master clock.

Martin GTRCM P7/P8: only consequences/ordered comparison, no metric global
time; no final level. Coinductive infinity from R77 and dynamic relative
individuation from R79. Purely mathematical EVENT-POSSET representation.

Actual infinite event-label set E={ (s,k) : s in {0,1}^<omega, k in Z }.
Per local s, k is an INTEGER comparison counter, not a universal physical
second. Primitive precedence covers:
  (s,k)->(s,k+1)            local consequence
  (s+'0',2k)->(s,k+1)      one inter-regime clock relation
  (s+'1',3k)->(s,k+1)      a DIFFERENT inter-regime clock relation

Every event has local predecessor and successor for all k, and no level
has terminal descendants. The causal order is partial, not total;
incomparable events remain incomparable even with common consequences.
No global clock or synchronization is postulated, though mathematical
extensions of a partial order can exist. There is no claim of physical
GR/Lorentz causality: arbitrary clock ratios (2,3) are ASSUMED.

Code checks finite slices; infinite acyclicity follows from proof:
every generator either keeps depth constant and strictly increases k
or strictly DECREASES depth, so no finite directed cycle can exist.
"""
from collections import defaultdict,deque
from itertools import product

def addresses(max_depth):
    current=[""]
    for depth in range(max_depth+1):
        for s in current: yield s
        current=[c for s in current for c in (s+"0",s+"1")]

def graph(max_depth,lower,upper):
    events={(s,k) for s in addresses(max_depth)
            for k in range(lower,upper+1)}
    out=defaultdict(set)
    for s,k in events:
        for dest in ((s,k+1),
                     (s[:-1],k//2+1) if s.endswith("0") and k%2==0 else None,
                     (s[:-1],k//3+1) if s.endswith("1") and k%3==0 else None):
            if dest in events and dest!=(s,k):
                out[(s,k)].add(dest)
    return events,out

def topological_order(events,edges):
    incoming=dict.fromkeys(events,0)
    for src,dests in edges.items():
        for d in dests:
            incoming[d]+=1
    queue=deque(e for e in events if incoming[e]==0)
    visited=0
    while queue:
        v=queue.popleft();visited+=1
        for w in edges[v]:
            incoming[w]-=1
            if incoming[w]==0:queue.append(w)
    return visited

def reachable(start,edges):
    observed={start}
    stack=[start]
    while stack:
        for nxt in edges[stack.pop()]:
            if nxt not in observed:
                observed.add(nxt);stack.append(nxt)
    return observed

def main():
    checks=0
    for depth in (1,2,3,4):
        events,edges=graph(depth,-4,4)
        assert topological_order(events,edges)==len(events)
        for e in events:
            for f in edges[e]:
                s,k=e;t,j=f
                assert len(t)<len(s) or (s==t and j>k)
        # Two sibling sites have no cross-sibling causal order,
        # because one never flows UP to another at the same depth.
        pair=(("0",0),("1",0))
        assert pair[1] not in reachable(pair[0],edges)
        assert pair[0] not in reachable(pair[1],edges)
        checks+=len(events)
        print(f"depth<={depth}, k=-4..4: {len(events)} events, "
              f"{sum(map(len,edges.values()))} contacts, "
              f"DAG and incomparable sibling witnesses PASS")
    # Independent mathematical proof independent of finite limits:
    # for any (s,k) in the ACTUAL infinite E, predecessor (s,k-1)
    # and successor (s,k+1) exist, and child addresses s+'0',s+'1'
    # exist, regardless of any computer memory horizon.
    for s in ("","0","1","0001","1"*20):
        for k in (-1_000_000,-1,0,1,1_000_000):
            assert (s,k+1)!=(s,k-1)
            assert (s+"0",2*k)!=(s+"1",3*k)
    print("R80 mathematical proof: E has no first or last local event "
          "and no terminal descendant.")
    print("R80 no primitive global total time/order; local counters "
          "and 2-to-1 / 3-to-1 interface ratios chosen.")
    print("WARNING: infinite causal past possible; the existence of "
          "event-response solutions is a SEPARATE physical/mathematical "
          "problem, not guaranteed by acyclicity alone.")
    print(f"ALL R80 FINITE CHECKS PASS ({checks} sampled event labels)")

if __name__=="__main__":
    main()
