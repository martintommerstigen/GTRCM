#!/usr/bin/env python3
"""Kime R83: Predictive identity FROM OBSERVABLE CONTINUATION tests,
not from a list of pre-given hidden state objects.

Assume a binary observation sequence h. An oracle decides the
physical/model acceptance of a full sequence w:
 L={w: w contains no "11" and number of "1" bits is even}.
For history h, its residual response is the function
   R_h(s)=1 iff h+s in L, for all possible future probes s.
Define h~h' iff ALL future probes have same responses.
This is the classical Myhill-Nerode theorem / derivative automaton.
The algorithm only queries observable membership of concatenated
histories; it is not fed hidden states or a transition graph.

A bounded test repertoire S_len <=k can yield different quotient
class count from full access. We derive exact minimal full 5 states
by characterizing a sufficient 5-valued residual summary after
empirical quotient detection. No GTRCM physical alphabet, actual
JA selection, or autonomous probe emergence is thereby derived.
"""
from itertools import product,combinations
from collections import defaultdict

def words(n):
    return ["".join(t) for k in range(n+1) for t in product("01",repeat=k)]
def accepts(s):
    return "11" not in s and s.count("1")%2==0
def future_signature(history,suffixes):
    return tuple(int(accepts(history+s)) for s in suffixes)
def after_label(h):
    if "11" in h:return ("dead",)
    return (h.count("1")%2, h.endswith("1"))

def main():
    histories=words(7)
    ncounts=[]
    for k in range(0,9):
        futures=words(k)
        groups=defaultdict(list)
        for h in histories:
            groups[future_signature(h,futures)].append(h)
        ncounts.append(len(groups))
        print("max future length",k,"observable histories",len(histories),
              "residual classes",len(groups),"future probes",len(futures))
        assert len(groups)<=5
    assert ncounts[-1]==5
    assert ncounts[-1]>=ncounts[0]
    futures=words(8)
    groups=defaultdict(list)
    for h in histories:groups[future_signature(h,futures)].append(h)
    # Output only representative histories, not hidden pre-given states.
    reps=sorted((min(cls,key=lambda s:(len(s),s)) for cls in groups.values()),
                key=lambda s:(len(s),s))
    print("five observable representatives:",reps)
    assert len(reps)==5
    # Every pair has a finite future that physically discriminates acceptance:
    for a,b in combinations(reps,2):
        witnesses=[s for s in futures if accepts(a+s)!=accepts(b+s)]
        assert witnesses
        print("separate",repr(a),repr(b),"by future suffix",repr(witnesses[0]))
    # Independent constructed verifier of the five-remainder theorem:
    # every h has a pair (dead or parity and trailing-one),
    # sufficient for all future words, independent of h length.
    by_labeled_summary=defaultdict(set)
    for h in histories:
        by_labeled_summary[after_label(h)].add(future_signature(h,futures))
    assert len(by_labeled_summary)==5
    assert all(len(v)==1 for v in by_labeled_summary.values())
    # Closure test: transition on adding 0/1 depends only on residual class,
    # never arbitrary choice of h representative.
    for cls in groups.values():
        for event in "01":
            signatures={future_signature(h+event,futures) for h in cls}
            assert len(signatures)==1
    print("PASS all",len(histories),"observable history traces; ",
          "minimal predictive quotient has five states, transitions well-defined")
    print("Representation independence: class names/relabelings do not matter.")
    print("LIMIT: event alphabet, oracle and suffix availability were ASSUMED.")
if __name__=='__main__':main()
