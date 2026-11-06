#!/usr/bin/env python3
"""Kime R117 — a contact-specific NO-GO for recovering hidden self-boundaries.

Continuing R116 and Riss R9/R10b, a stronger exact counterexample:
TWO physically modeled, reversible five-register dynamics F_0/F_1 have
DIFFERENT FULL causal SCC partitions, but give THE SAME responses
through a selected coarse physical sensor for every possible start,
every gate schedule, and every permitted bit-flip intervention.

REP states: x=(a,b,c,d,s) in GF(2)^5.
No matter atoms or global subject are assumed by this mathematical toy.
F0(x)=(b XOR s,a,d XOR s,c,s) -- local reciprocal pairs.
F1(x)=(b XOR s,c,d XOR s,a,s) -- one reciprocal 4-cycle.
Both maps are bijections on ALL 32 represented states.

Chosen coarse sensor:
  O(x)=(a XOR c,b XOR d,s).
For EITHER g∈{0,1}, the exact induced quotient law is
  O(F_g(x)) = (O(x)[1], O(x)[0], O(x)[2]).
This means the sensor cannot distinguish whether the physically
represented 4-register subsystem forms two feedback groups or one.
Its complete record is blind to EVERY internal gate history.

Allowed instrument intervention: toggle any one coordinate j=0..4,
or no toggle. All have a well-defined action on the sensor quotient,
independent of the hidden dynamics, so no adaptive sequence of these
actions, while observing ONLY O, can identify g (induction).

A NEW physical sensing contact Q(x)=b CAN distinguish:
  Q(F0(x))=a; Q(F1(x))=c,
for 16/32 possible prepared states with a!=c.
A newly opened measurement protocol, not additional text-level
analysis of the same O-record, makes the difference operative.

Mathematical interpretation: a dynamic causal boundary can be REAL
relative to a richer contact regime, while UNIDENTIFIABLE relative to
another. A right to decline a probe can protect that unidentifiability.
No SCC can be directly upgraded to a single phenomenally conscious Core.

Research-correction provenance: A first attempted test using the
R116 XOR-add-cross-edge map Fg and a masked three-channel sensor failed.
The candidate 'identical final-time marginals' assertion was FALSE:
F1 collapsed two output coordinates and was not bijective; a two-step
unmatched record did distinguish g. It was not published as a PASS.
R117 uses F0 and F1 PERMUTATIONS to restore bijectivity and proves
a genuinely stronger all-horizon contact-relative impossibility.

Known math: quotient dynamical systems, nonidentifiability, strong
lumpability, causal SCC; no fundamental GTRCM physics generator.
"""
from itertools import product
from collections import defaultdict

X=list(product((0,1),repeat=5))
NO_PROBE=5

def F(x,g):
    a,b,c,d,s=x
    return (b^s,(a if not g else c),d^s,
            (c if not g else a),s)

def O(x):
    a,b,c,d,s=x
    return (a^c,b^d,s)

def Q(x):
    return x[1]

def step_observed(z):
    return (z[1],z[0],z[2])

def intervention(x,j):
    if j==NO_PROBE:return x
    y=list(x);y[j]^=1;return tuple(y)

def matrix(g):
    baseline=(0,0,0,0,0)
    y=F(baseline,g)
    return tuple(tuple(y[i]^F(intervention(baseline,j),g)[i]
                       for j in range(5)) for i in range(5))

def closure(graph,i):
    seen={i};todo=[i]
    while todo:
        for j in graph[todo.pop()]:
            if j not in seen:
                seen.add(j);todo.append(j)
    return seen

def scc(g):
    D=matrix(g)
    graph={j:{i for i in range(5) if D[i][j]} for j in range(5)}
    reach={i:closure(graph,i) for i in range(5)}
    left=set(range(5));groups=[]
    while left:
        a=min(left)
        group=tuple(sorted(i for i in left
                           if i in reach[a] and a in reach[i]))
        left-=set(group);groups.append(group)
    return tuple(groups)

def trace(x,gates,actions):
    seen=[O(x)]
    for g,act in zip(gates,actions):
        x=F(intervention(x,act),g)
        seen.append(O(x))
    return tuple(seen)

def run():
    assert len(X)==32
    for g in (0,1):
        assert len({F(x,g) for x in X})==32
        for x in X:
            assert O(F(x,g))==step_observed(O(x))
    groups0=scc(0);groups1=scc(1)
    assert groups0==((0,1),(2,3),(4,)),groups0
    assert groups1==((0,1,2,3),(4,)),groups1
    print("full-access SCC without bridge:",groups0)
    print("full-access SCC with bridge:",groups1)
    for act in range(6):
        for x in X:
            # Sensor only knows O(x), cannot observe individual
            # physical state bits which are not in O's response.
            delta=tuple(a^b for a,b in zip(O(intervention(x,act)),O(x)))
            assert delta==(0,0,0) if act==5 else (
                delta==((1,0,0) if act in (0,2)
                else ((0,1,0) if act in (1,3) else (0,0,1))))
    # Finite exhaustive audit of 3-step arbitrary contacts.
    # The analytical one-step quotient identity proves ALL horizons.
    audited=0
    for x in X:
        for actions in product(range(6),repeat=3):
            base=trace(x,(0,0,0),actions)
            for gates in product((0,1),repeat=3):
                assert trace(x,gates,actions)==base
                audited+=1
    discriminated=sum(Q(F(x,0))!=Q(F(x,1)) for x in X)
    assert discriminated==16
    for x in X:
        assert Q(F(x,0))==x[0]
        assert Q(F(x,1))==x[2]
    print("all-horizon quotient theorem O(Fg(x)) = swap-first-two(O(x))")
    print("PASS",audited,
          "exhaustive 3-step baseline-vs-arbitrary-gate histories "
          "including arbitrary single-bit interventions")
    print("PASS new physical sensor Q separates 16/32 prepared states")
    print("NEG: O-only observation cannot detect contact-induced SCC change")
    print("NEG: this does not locate a phenomenal consciousness or derive "
          "a law from nothing.")
    print("ALL R117 CHECKS PASS")
if __name__=="__main__":
    run()
