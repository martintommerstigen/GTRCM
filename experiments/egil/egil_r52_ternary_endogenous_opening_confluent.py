#!/usr/bin/env python3
"""Egil R52 — constructive counterexample to a *universal* AB6 no-go.

Chosen representation: 4 anonymous local coordinates with THREE grades
{0,1,2}, NO pre-built edge list and a COMMON threshold rule at each
coordinate. A local allowed event increments that coordinate by 1 iff:
  0 -> 1 when at least a OTHER coordinates already have grade 2;
  1 -> 2 when at least b OTHER coordinates have positive grade;
  2 is terminal.
Here a,b are threshold parameters in 0..4.

Each allowed local event strictly raises sum(grades); all sequences
therefore terminate within <=8 steps. All enablement predicates are
monotone under other events. Enabled operations on distinct coordinates
cannot disable each other and commute as actual increments; hence
local confluence and, by termination, global confluence.

EXHAUSTIVE:
  25 threshold combinations, 81 source states and all branch choices,
  S4 relabeling for each rule/state and each available event,
  every endogenously opened other event,
  all possible terminal outcomes for every start state.
No scheduler assumed for terminal result, but the *event history, rate and
intermediate measurements* remain model- and scheduler-dependent.

This is NOT fundamental anti-LEGO physics: 4 coords, 3 grades, threshold
family and asynchronous event semantics are all analyst-supplied REP.
"""
import json
from itertools import product,permutations
from collections import Counter
from functools import lru_cache

STATES=tuple(product(range(3),repeat=4))
PERMS=tuple(permutations(range(4)))

def gamma(s,a,b):
    n2=sum(z==2 for z in s)
    npos=sum(z>0 for z in s)
    return tuple(i for i,x in enumerate(s) if
        (x==0 and n2>=a) or
        (x==1 and npos-1>=b))

def event(s,i):
    assert s[i]<2
    out=list(s);out[i]+=1
    return tuple(out)

def permute(s,p):
    out=[None]*4
    for old,new in enumerate(p):out[new]=s[old]
    return tuple(out)

def all_sinks(a,b):
    @lru_cache(maxsize=None)
    def sinks(s):
        ops=gamma(s,a,b)
        if not ops:return frozenset([s])
        results=set()
        for i in ops:
            y=event(s,i)
            assert sum(y)==sum(s)+1
            assert sum(y)<=8
            results.update(sinks(y))
        return frozenset(results)
    return sinks

def count_histories(a,b,start):
    @lru_cache(maxsize=None)
    def paths(s):
        ops=gamma(s,a,b)
        return 1 if not ops else sum(paths(event(s,i)) for i in ops)
    return paths(start)

def run():
    counts=Counter()
    w=None
    multi_history_example=None
    all_rules_opening=[]
    model_endpoints={}
    for a,b in product(range(5),repeat=2):
        counts["rules"]+=1
        sinks=all_sinks(a,b)
        has_open=False
        opening_in_rule=0
        count_unique=0
        for s in STATES:
            counts["preparations"]+=1
            targets=sinks(s)
            assert len(targets)==1
            t=next(iter(targets))
            assert not gamma(t,a,b)
            assert sum(t)>=sum(s)
            count_unique+=1
            ops=gamma(s,a,b)
            before=set(ops)
            for i in ops:
                y=event(s,i)
                new=set(gamma(y,a,b))-before-{i}
                if new:
                    opening_in_rule+=1
                    has_open=True
                    counts["openings"]+=1
                    assert all(event(y,j)[j]>y[j] for j in gamma(y,a,b))  # no reverse; a further step at i is allowed
                    assert s not in sinks(y)
                    if w is None and (a,b)==(1,1) and s==(1,1,0,0):
                        w={"a":a,"b":b,"initial":s,
                           "Gamma_initial":ops,"event":i,
                           "next":y,"Gamma_after":gamma(y,a,b),
                           "newly_opened_indices":sorted(new),
                           "terminal_from_initial":t}
            for p in PERMS:
                ps=permute(s,p)
                assert set(gamma(ps,a,b))=={p[i] for i in ops}
                counts["S4_access_covariance"]+=1
                assert sinks(ps)==frozenset({permute(t,p)})
                counts["S4_terminal_covariance"]+=1
                for i in ops:
                    assert event(ps,p[i])==permute(event(s,i),p)
                    counts["S4_event_covariance"]+=1
        if has_open:
            counts["rules_with_opening"]+=1
            all_rules_opening.append([a,b,opening_in_rule])
        model_endpoints[(a,b)]=count_unique
        if (a,b)==(1,1):
            start=(1,1,0,0)
            dest=next(iter(sinks(start)))
            assert dest==(2,2,2,2)
            histories=count_histories(a,b,start)
            assert histories>1
            multi_history_example={"initial":start,
                "unique_terminal":dest,"number_different_legal_event_histories":histories,
                "initial_event_set":gamma(start,a,b)}
    assert counts["rules"]==25 and counts["preparations"]==2025
    assert counts["S4_access_covariance"]==25*81*24
    assert counts["S4_terminal_covariance"]==25*81*24
    assert w is not None and multi_history_example is not None
    return {
       "status":"PASS","counts":dict(counts),
       "each_of_2025_rule_state_pairs_has_unique_fine_terminal":True,
       "all_rules_terminate_in_at_most_eight_events":True,
       "all_25_rules_scheduler_independent_at_endpoint":True,
       "witness_genuinely_new_enabled_event":w,
       "witness_many_legal_event_histories":multi_history_example,
       "opening_threshold_rules":all_rules_opening,
       "proof":"Strictly increasing grade sum gives termination; thresholds and all coordinates are monotone under other increments, so jointly enabled distinct events commute; global normal-form confluence follows.",
       "AB6_no_go_limitation":"Binary two-state self-reversal was a representation artifact; three grades permit new openings without immediate reverse and without external endpoint scheduler.",
       "still_missing":"No physical reason for grades, thresholds a/b, actual event timings, or a specific stochastic/deterministic selector. Unique endpoint is not unique complete physical history."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,ensure_ascii=False))
