#!/usr/bin/env python3
"""Roger R38 — 'micro relative to whom?' operational individuation audit.

A same fully physical (REP) R31 world has 5 source bits, 5 mediator bits and
one topology bit (2^11 = 2048 states). Six labeled, reversible possible
actions: H_e (the local Eik-conjugate gate) on each of 5 actually live edges,
plus 2-switch rewiring of two actual bonds. These actions are assumed
accessibility, NOT derived from GTRCM P0-P11 or natural physics.

For each chosen observer/probe q: X->O and chosen accessible action family A,
the coarsest exactly response-closed refinement of q is computed by repeated
partition refinement:
   x~0 y <=> q(x)=q(y)
   x~(n+1)y <=> x~n y and (forall a in A) F_a(x)~n F_a(y).
This is classical automata minimization (Moore/Nerode, not new mathematics).

Different observers and interfaces need not inherit the same individuation.
An exact macro parity variable can be dynamically closed even when a richer
observable is NOT; topological rewiring destroys the old staggered invariant.
"""
from collections import defaultdict,Counter
from itertools import product
import json

V=5
E=5
OLD=((0,4),(1,3))
NEW=((0,1),(3,4))
SHARED=((0,2),(0,3),(1,2))
GRAPHS=(OLD+SHARED,NEW+SHARED)
NBIT=(1<<V)-1
TBIT=1<<(V+E)
N=1<<(V+E+1)
CHI=(1<<2)|(1<<3)|(1<<4) # bipartite colouring of R31's G0

def h(s,k):
    assert 0<=k<E and 0<=s<N
    top=int(bool(s&TBIT))
    u,v=GRAPHS[top][k]
    a=(s>>u)&1;b=(s>>v)&1;m=(s>>(V+k))&1
    active=1^a^b
    if active:
        if m:s^=(1<<u)|(1<<v)
        s^=1<<(V+k)
    return s

def rewire(s):return s^TBIT
ACTIONS=tuple([("H"+str(i),lambda s,i=i:h(s,i)) for i in range(E)]
                +[("switch",rewire)])

def q(s,name):
    nodes=s&NBIT
    if name=="parity":return nodes.bit_count()&1
    if name=="topology":return bool(s&TBIT)
    if name=="parity_topology":return (nodes.bit_count()&1,int(bool(s&TBIT)))
    if name=="node_count":return nodes.bit_count()
    if name=="staggered_count":return (nodes^CHI).bit_count()
    if name=="count_topology":return nodes.bit_count(),int(bool(s&TBIT))
    if name=="one_node":return nodes&1
    if name=="edge_relation_03":return (nodes&1)^((nodes>>3)&1)
    if name=="one_mediator":return (s>>V)&1
    if name=="all_nodes":return nodes
    if name=="all_nodes_topology":return nodes,int(bool(s&TBIT))
    if name=="full":return s
    raise ValueError(name)

def compress(sigs):
    keys={};out=[]
    for sig in sigs:
        if sig not in keys:keys[sig]=len(keys)
        out.append(keys[sig])
    return out,len(keys)

def refine(states,observable,acts):
    # Finite exact reachable-response partition for chosen operational repertoire.
    pos={x:i for i,x in enumerate(states)}
    successors=[[pos[f(x)] for x in states] for _,f in acts]
    classes,n0=compress([q(x,observable) for x in states])
    levels=[n0]
    while True:
        refined,n=compress([tuple([classes[i]]+
                  [classes[succ[i]] for succ in successors])
                   for i in range(len(states))])
        if n==levels[-1]:
            # Refinement never merges existing classes. Equal class count
            # therefore proves no further split; verify each action below.
            break
        assert n>levels[-1] and n<=len(states)
        classes=refined
        levels.append(n)
        assert len(levels)<=len(states)+1
    # Strong full equality for every pair of (current state, action): outputs
    # agree in their partition iff their current observed class agrees.
    witness=None
    for arr in successors:
        targets={}
        for i,cls in enumerate(classes):
            t=classes[arr[i]]
            if cls not in targets:targets[cls]=t
            else:assert targets[cls]==t
    return {
        "initial_classes":n0,
        "closed_classes":levels[-1],
        "rounds_to_closure":len(levels)-1,
        "progression":levels,
        "max_class_size":max(Counter(classes).values()),
        "fraction_states_not_singular":sum(v for v in Counter(classes).values() if v>1)/len(states),
        "initially_closed":len(levels)==1
    }

def one_step_failure(states,observable,acts):
    for name,f in acts:
        first={}
        for x in states:
            a=q(x,observable);b=q(f(x),observable)
            if a in first and first[a][0]!=b:
                return {"action":name,"same_initial_probe":a,
                        "before_state_a":first[a][1],"before_state_b":x,
                        "after_probe_a":first[a][0],"after_probe_b":b}
            first.setdefault(a,(b,x))
    return None

def staged_witness():
    # Both initial worlds G0 have an exactly invariant staggered_count under
    # every old H contact. The same states, after physical rewire AND H,
    # can yield different outputs of that very probe.
    by_charge=defaultdict(dict)
    for s in range(TBIT): # topology 0 only
        charge=q(s,"staggered_count")
        for i in range(E):
            dest=q(h(rewire(s),i),"staggered_count")
            entry=by_charge[charge]
            key=i
            if key in entry and entry[key][0]!=dest:
                a=entry[key][1];b=s
                assert q(a,"staggered_count")==q(b,"staggered_count")
                assert all(q(h(a,k),"staggered_count")==charge for k in range(E))
                assert all(q(h(b,k),"staggered_count")==charge for k in range(E))
                return {"initial_same_staggered_charge":charge,
                        "state_a":a,"state_b":b,
                        "contact_after_rewire":"H"+str(i),
                        "output_a":entry[key][0],"output_b":dest,
                        "relevant_action_word":["switch","H"+str(i)]}
            entry.setdefault(key,(dest,s))
    raise AssertionError("No delayed change; investigate model premise")

def verify_local_rules():
    for s in range(N):
        assert rewire(rewire(s))==s
        for k in range(E):
            t=s
            for _ in range(4):t=h(t,k)
            assert t==s
            assert q(h(s,k),"parity")==q(s,"parity")
        assert q(rewire(s),"parity")==q(s,"parity")
        assert q(h(s,0),"topology")==q(s,"topology")
        assert q(rewire(s),"topology")!=q(s,"topology")
        if s<TBIT:
            assert all(q(h(s,k),"staggered_count")==q(s,"staggered_count")
                       for k in range(E))
    assert len({q(s,"staggered_count") for s in range(TBIT)})==6

def main():
    verify_local_rules()
    families={
      "frozen_bipartite_H":(range(TBIT),ACTIONS[:-1]),
      "fixed_existing_topology_H":(range(N),ACTIONS[:-1]),
      "H_and_reversible_topology_change":(range(N),ACTIONS),
      "single_local_common_edge_H3_and_change":(range(N),(ACTIONS[3],ACTIONS[-1])),
      "passive_no_interventions":(range(N),())
    }
    observables=("parity","topology","parity_topology","node_count",
                  "staggered_count","count_topology","one_node",
                  "edge_relation_03","one_mediator","all_nodes",
                  "all_nodes_topology","full")
    summaries={}
    for key,(states,acts) in families.items():
        items={}
        for observation in observables:
            audit=refine(list(states),observation,acts)
            audit["first_step_hidden_context_witness"]=one_step_failure(states,observation,acts)
            items[observation]=audit
        summaries[key]=items
    fixed=summaries["frozen_bipartite_H"]
    mutable=summaries["H_and_reversible_topology_change"]
    assert fixed["staggered_count"]["initially_closed"]
    assert fixed["staggered_count"]["closed_classes"]==6
    assert mutable["parity"]["initially_closed"]
    assert mutable["parity"]["closed_classes"]==2
    assert mutable["topology"]["initially_closed"]
    assert mutable["topology"]["closed_classes"]==2
    assert mutable["parity_topology"]["initially_closed"]
    assert mutable["parity_topology"]["closed_classes"]==4
    assert not mutable["staggered_count"]["initially_closed"]
    assert not mutable["node_count"]["initially_closed"]
    assert summaries["passive_no_interventions"]["node_count"]["closed_classes"]==6
    witness=staged_witness()
    result={
       "status":"conditional REP/DER/DEM/NEG; deterministic finite automaton partition theory, no fundamental scale GEN",
       "physical_model":"R31 five live nodes, five live mediator registers, one real topology bit",
       "states":N,
       "actions":["H0","H1","H2","H3","H4","switch"],
       "observer_individuation_definition":"smallest exact future-response partition containing the currently available probe observations, for the available physically accessible action words",
       "critical_caveats":[
          "A quantized bit-graph and investigator-selected reversible interventions are assumed, not derived from GTRCM",
          "A galactic-scale object is not a known observer with a set of controllable H actions",
          "An exact coarse closure is a limited operational law, not a complete model of physical reality",
          "Changing probe, observation timing, interventions or access changes which states can count as distinct",
          "Moore/Nerode refinement is established mathematics, not new math"
       ],
       "repertoire_results":summaries,
       "two_step_old_protected_new_exposed_witness":witness
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R38 RELATIVE-SCALE COMPLETE PARTITION-REFINEMENT PASS")

if __name__=="__main__":main()
