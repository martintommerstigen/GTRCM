#!/usr/bin/env python3
"""Egil R55 — many effective conservation sectors from local contact constraints.

Inspired by, but NOT IDENTICAL to, the experiment/model:
Datla et al., Nature Physics 22,355–361 (2026), DOI 10.1038/s41567-026-03183-w.
Their Rydberg gauge model has specified physical geometry, charge sectors
and boundary conditions; our simpler test uses an OPEN 1D binary row
with virtual boundary values 0,0.

Chosen local rule: swap unlike adjacent binary grades x_i,x_(i+1)
IFF the two outer grades x_(i-1),x_(i+2) are equal.
The physical-model extension at endpoints is ASSUMED x_-1=x_N=0.
This is a reversible rule for state graph access, and all edges are
undirected. No event-time law or quantum amplitudes are specified.

Enumerate every microstate for n=4..12 (2**n = up to 4096);
construct accessible transition graph by exhaustive BFS;
check conserved:
- number of 1s;
- domain walls INCLUDING virtual boundary 0s (critical);
- all access-graph fragments (connectivity components).
Then verify that these two coarse conserved labels do NOT usually
identify all dynamically disconnected fragments.
A 2-state fragment gives exact conditional Hamiltonians H=g X,
H=2g X with same allowed transitions, different measured outcomes.

No fundamental atoms/nodes, 'persistence to count' or experimentally
measured rates are derived. Coordinates are REP, not ontology.
"""
from collections import Counter,defaultdict
from itertools import product
import json,math

def neighbours(x):
    n=len(x)
    for i in range(n-1):
        if x[i]==x[i+1]:continue
        left=x[i-1] if i else 0
        right=x[i+2] if i+2<n else 0
        if left==right:
            y=list(x);y[i],y[i+1]=y[i+1],y[i]
            yield tuple(y)

def charges(x):
    return (sum(x),sum(a!=b for a,b in zip((0,)+x,x+(0,))))

def components(n):
    nodes=set(product((0,1),repeat=n))
    comps=[]
    while nodes:
        start=min(nodes)
        todo=[start]
        nodes.remove(start)
        comp={start}
        while todo:
            x=todo.pop()
            for y in neighbours(x):
                assert x in set(neighbours(y)),(x,y)
                assert charges(x)==charges(y),(x,y,charges(x),charges(y))
                if y in nodes:
                    nodes.remove(y)
                    comp.add(y)
                    todo.append(y)
        comps.append(frozenset(comp))
    assert sum(map(len,comps))==2**n
    return comps

def audit():
    rows=[]
    weak_label_witness=None
    two_state=None
    for n in range(4,13):
        cs=components(n)
        frozen=sum(len(c)==1 for c in cs)
        largest=max(map(len,cs))
        by_charge=defaultdict(list)
        for comp in cs:
            sig=charges(next(iter(comp)))
            assert all(charges(s)==sig for s in comp)
            by_charge[sig].append(comp)
            if len(comp)==2 and two_state is None:
                two_state=sorted(comp)
        for sig,sect in by_charge.items():
            if len(sect)>1 and weak_label_witness is None:
                weak_label_witness={
                   "n":n,"coarse_conserved_labels":sig,
                   "same_coarse_charge_but_disconnected_states":
                       [list(min(sect[0])),list(min(sect[1]))],
                   "different_dynamical_frags":True
                }
        rows.append({
          "n":n,"fine_represented_states":2**n,
          "connected_access_fragments":len(cs),
          "frozen_states":frozen,
          "frozen_fraction_of_microstates":frozen/(2**n),
          "fraction_of_fragments_frozen":frozen/len(cs),
          "largest_access_fragment_size":largest,
          "number_charge_plus_domain_wall_labels":len(by_charge),
          "additional_fragment_count_not_resolved_by_those_labels":
             len(cs)-len(by_charge)})
    assert rows[0]["connected_access_fragments"]==10
    assert rows[-1]["connected_access_fragments"]==493
    assert rows[-1]["number_charge_plus_domain_wall_labels"]==43
    assert rows[-1]["frozen_states"]==305
    assert two_state is not None
    assert weak_label_witness is not None
    # Same access graph but different contact frequency coupling:
    # H = g X, with initially one side of a 2-state fragment;
    # P(to-other at t)=sin²(g t), which is not fixed by connectivity.
    t=math.pi/4
    p1=math.sin(t)**2
    p2=math.sin(2*t)**2
    assert abs(p1-0.5)<1e-14
    assert abs(p2-1)<1e-14
    return {
       "status":"PASS","models":rows,
       "simplified_assumed_contact":"swap adjacent unlike bits iff their two outer bits match, boundary 0",
       "same_coarse_conserved_quantities_distinct_fragments":weak_label_witness,
       "two_state_fragment":two_state,
       "quantum_contact_strength_no_go":{
            "chosen_model":"coherent H=g X on a 2-state access fragment",
            "dimensionless_time":str(t),
            "g_over_g0_equals_1_transition_probability":p1,
            "g_over_g0_equals_2_transition_probability":p2,
            "same_access_and_same_fragment":True
       },
       "link_to_real_physics":"Nature Physics 2026 Rydberg experimental fragmentation shows kinetic constraints can have locally observable consequences. Our simplified graph does not reproduce their full measured Hamiltonian or boundary sectors.",
       "missing":"Actual kinetic coupling/phase rates, Hilbert/Born, physical probes, gauge conditions, Lorentz gravity; arbitrary model choice does not generate a complete GTRCM law."}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
