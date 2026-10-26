#!/usr/bin/env python3
"""Ronja — observed history refines operational identities, not ontology.

Status: REP / DER / DEM / NEG. Exact finite exhaustive enumeration,
for the SAME prior 256-state bijective F; j is a passive observed
output in the chosen representation. All trajectories have period 8.

Define x ~=_j y if pi(F^n(x)) == pi(F^n(y)) for every n>=0.
For this finite F with F^8=id, it suffices to inspect 8 positions.
There are exactly 144 distinguishable output-stream classes:
  128 singleton fine states and 16 8-state classes, total 256.
This is a quotient relative to a PARTICULAR PASSIVE OBSERVER.
An intervention that changes v, m, e, or F may split classes.

A finite observation window of length <=7 always leaves at least one
pair of different future position trajectories indistinguishable.
Length 8 determines the entire future position trajectory because
the full state cycle already repeats then. It does NOT recover all
256 microscopic states, only their 144 observable j-stream classes.

This is a controlled operational illustration that more observed
history can refine individuation but does not magically reveal
inaccessible hidden distinctions, nor generate genuine learning.
"""
from itertools import product
from collections import Counter, defaultdict

N=8
STATES=tuple(product(range(N),(-1,1),(0,1),range(N)))


def F(s):
    j,v,m,e=s
    if m:
        j=(j+v)%N
    elif j==e:
        j=(e+1)%N
    elif j==(e+1)%N:
        j=e
    m ^= int(j in (e,(e+1)%N))
    return j,v,m,(e+v)%N


def observed_trace(start, steps):
    x=start
    trace=[]
    for _ in range(steps):
        trace.append(x[0])
        x=F(x)
    return tuple(trace)


def main():
    traces={x:observed_trace(x,8) for x in STATES}
    groups=defaultdict(set)
    for x,w in traces.items():
        groups[w].add(x)
    assert len(groups)==144
    classes=Counter(map(len,groups.values()))
    assert classes=={1:128,8:16}
    assert sum(k*v for k,v in classes.items())==256

    for k in range(1,9):
        observed=defaultdict(set)
        for full_word in groups:
            observed[full_word[:k]].add(full_word)
        ambiguous=sum(1 for outputs in observed.values()
                      if len(outputs)>1)
        assert len(observed)==(8,24,72,88,104,120,136,144)[k-1]
        assert ambiguous==(8 if 3<=k<=7 else (24 if k==2 else (8 if k==1 else 0)))
        print(f"observations={k}, available history classes={len(observed)}, "
              f"ambiguous current histories={ambiguous}")

    # An explicit 7-step indistinguishable pair differs at step 8.
    prefix=(0,)*7
    a=prefix+(1,)
    b=prefix+(7,)
    assert a in groups and b in groups
    assert observed_trace(next(iter(groups[a])),7)==prefix
    assert observed_trace(next(iter(groups[b])),7)==prefix

    # No new passive distinctions are available after 8 readings:
    for x in STATES:
        assert observed_trace(x,16)==traces[x]+traces[x]

    print("PASS: 144 exact j-history operative classes out of 256 full states")
    print("PASS: 128 singleton classes; 16 permanently 8-way aliased classes")
    print("PASS: horizon 8 is sufficient and necessary for all 8-step futures")
    print("NEG: the observed history cannot reveal every micro difference")
    print("OPEN: effect of an internally included active probe and its costs")


if __name__=="__main__":
    main()
