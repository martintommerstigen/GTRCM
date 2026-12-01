#!/usr/bin/env python3
"""Egil R51: AB6-family endogenously opened events versus termination/confluence.

Fully independent reconstruction of Andreas AB6, WITHOUT modifying his file.
Chosen representation: 4 binary anonymous coordinates, a common 8-bit
totalistic desired rule f(x_i, #ones_among_others), asynchronous one-coordinate
event only when it changes that coordinate.

EXHAUSTIVE:
- all 256 rules and all 16 fine states;
- all directed single-event edges, all physically hypothetical branches;
- every endogenously opened other event and its immediate reverse;
- termination (no directed cycles), full-state confluent normal forms;
- count-only (coarser) terminal agreement, and independent 5-count quotient;
- S4 equivariance of event rule.

The proof scope is THIS REP only, not a GTRCM universal no-go. Intrinsic
event rates, actual selections, and even the 4 variables are analyst-given.
"""
import json
from itertools import product,permutations
from collections import Counter
from functools import lru_cache

BITS=tuple(product((0,1),repeat=4))
PERMS=list(permutations(range(4)))

def enabled(bits,x):
    k=sum(x)
    return tuple(i for i,v in enumerate(x) if bits[(4 if v else 0)+(k-v)]!=v)

def event(x,i):
    y=list(x)
    y[i]=1-y[i]
    return tuple(y)

def reachable_terminals(edges,start):
    visited=set()
    active=set()
    cycle=False
    sink=set()
    def dfs(x):
        nonlocal cycle
        if x in active:
            cycle=True;return
        if x in visited:return
        visited.add(x)
        active.add(x)
        if not edges[x]:
            sink.add(x)
        else:
            for y in edges[x]:dfs(y)
        active.remove(x)
    dfs(start)
    return (not cycle),frozenset(sink)

def permute(x,perm):
    out=[0]*4
    for old,new in enumerate(perm):out[new]=x[old]
    return tuple(out)

def count_graph(bits):
    # Analytically derived from symmetry, independent of fine-state paths.
    out={}
    for k in range(5):
        nxt=[]
        if k<4 and bits[k]==1:nxt.append(k+1)
        if k>0 and bits[4+(k-1)]==0:nxt.append(k-1)
        out[k]=tuple(nxt)
    return out

def count_outcomes(edges,k):
    visited=set()
    active=set()
    sinks=set()
    cycle=False
    def dfs(x):
        nonlocal cycle
        if x in active:cycle=True;return
        if x in visited:return
        visited.add(x);active.add(x)
        if not edges[x]:sinks.add(x)
        for y in edges[x]:dfs(y)
        active.remove(x)
    dfs(k)
    return not cycle, frozenset(sinks)

def run():
    counts=Counter()
    macro_only_witness=None
    opening_witness=None
    all_fine_confluence_witness=None
    for bits in product((0,1),repeat=8):
        counts['rules']+=1
        E={x:tuple(event(x,i) for i in enabled(bits,x)) for x in BITS}
        edges=sum(len(E[x]) for x in BITS)
        counts['event_instantiations']+=edges
        openings=[]
        for x in BITS:
            before=set(enabled(bits,x))
            for i in before:
                y=event(x,i)
                after=set(enabled(bits,y))
                newly_opened_other=after-before-{i}
                if newly_opened_other:
                    counts['opening_events']+=1
                    openings.append((x,i,y,sorted(newly_opened_other)))
                    # Strong new theorem for this anonymous binary family:
                    # every event that opens another event also opens
                    # its own physically allowed reverse.
                    assert i in after
                    assert x in E[y]
                    counts['openings_with_immediate_reverse']+=1
        if openings:
            counts['opening_rules']+=1
            if opening_witness is None:
                opening_witness={"bits":bits,"event":openings[0]}
        # Check all fine initial preparations, including cyclic cases.
        fine=[reachable_terminals(E,x) for x in BITS]
        macro_edges=count_graph(bits)
        coarse=[count_outcomes(macro_edges,k) for k in range(5)]
        # Independent consistency: count-only coarse graph must match
        # mapped fine-state transitions for all states, not only endpoints.
        for x in BITS:
            assert set(sum(y) for y in E[x])==set(macro_edges[sum(x)])
        globally_terminating=all(t for t,sinks in fine)
        count_terminating=all(t for t,sinks in coarse)
        assert globally_terminating==count_terminating
        if globally_terminating:
            counts['globally_terminating']+=1
            fine_confluent=all(len(sinks)==1 for t,sinks in fine)
            coarse_confluent=all(len(sinks)==1 for t,sinks in coarse)
            if coarse_confluent:
                counts['macro_count_confluent']+=1
            if fine_confluent:
                counts['fine_state_confluent']+=1
                assert coarse_confluent
                if any(len(E[x])>1 for x in BITS):
                    counts['fine_confluent_with_multiple_enabled_events']+=1
                if all_fine_confluence_witness is None:
                    all_fine_confluence_witness={"bits":bits}
            elif coarse_confluent and macro_only_witness is None:
                differences=[]
                for x,(_,sinks) in zip(BITS,fine):
                    if len(sinks)>1:
                        differences.append({"initial":x,"fine_endpoints":sorted(sinks),
                                            "coarse_endpoint_counts":sorted(set(map(sum,sinks)))})
                macro_only_witness={"bits":bits,"example":differences[0]}
            if openings: counts['terminating_with_opening']+=1

        # The rule is fully anonymous/permutation-covariant.
        for x in BITS:
            base=set(enabled(bits,x))
            for p in PERMS:
                px=permute(x,p)
                assert set(enabled(bits,px))=={p[i] for i in base}
                counts['S4_access_covariance']+=1
                for i in base:
                    assert event(px,p[i])==permute(event(x,i),p)
                    counts['S4_event_covariance']+=1

    assert counts["rules"]==256
    assert counts["event_instantiations"]==8192
    assert counts["opening_rules"]==140
    assert counts["opening_events"]==1792
    assert counts["openings_with_immediate_reverse"]==1792
    assert counts["globally_terminating"]==81
    assert counts["macro_count_confluent"]==55
    assert counts["fine_state_confluent"]==12
    assert counts["fine_confluent_with_multiple_enabled_events"]==8
    assert counts["terminating_with_opening"]==0
    assert counts["S4_access_covariance"]==98304
    assert counts["S4_event_covariance"]==196608
    assert macro_only_witness is not None
    assert opening_witness is not None
    return {
      "status":"PASS","counts":dict(counts),
      "opened_event_implies_immediate_undo":"TRUE for every one of 1792 opening instantiations",
      "count_only_macro_confluent_but_fine_not":macro_only_witness,
      "one_opening_example":opening_witness,
      "example_fine_confluent":all_fine_confluence_witness,
      "why_the_no_go":"With only binary stages, the new opposite-type event opened by changing one bit is also the reverse of the just-occurred event; this produces a permitted 2-cycle. For termination, such cycles must be excluded.",
      "scope":"Only 4-bit anonymous totalistic asynchronous rule family. Repertoire opening can be terminating in a richer monotone multi-stage representation, so NO universal ontology theorem.",
      "physical_missing":"Why this anonymous rule, which physical event actually occurs, the transition rates, cost, actual sensor, and whether nature realizes any such model."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,ensure_ascii=False))
