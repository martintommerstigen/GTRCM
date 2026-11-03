#!/usr/bin/env python3
"""Roger R43: Ordering as a physical relation, not a universal time label.

All 4!=24 event orders using EXACT R39 physical reversible gates:
  RW: live two-bond rewiring;
  H0: live local reversible H;
  S : physical observer XOR-register reads always-live edge (0,3);
  C : observer register controls a live two-bond rewire.
Evaluate each four-contact program on all 4096 source+observer worlds.
Every program is individually a bijection, but distinct orderings lead to
different causal results despite same set of operations and state space.

Enumerate unique composite maps and source-probe witnesses. A purely
cyclic relabeling of the clock PHASE with CONJUGATED world dynamics
can leave trajectory physics invariant, but reordering noncommuting
physical contacts is not a coordinate-only transformation.

No external world-time law derived. This is classical reversible
noncommutative event order in an observer-embedded finite model.
"""
from itertools import permutations
from collections import defaultdict,Counter
import hashlib,json
import roger_r39_observer_as_physical_actor_2026_11_03 as r39

N=r39.EXTENDED
OPS={
    "R":lambda u:r39.free_rewire(u),
    "H":lambda u:r39.free_H(u,0),
    "S":lambda u:r39.sense(u,"local_shared_relation"),
    "C":lambda u:r39.controlled_rewire(u)
}
LABELS=tuple(OPS)
ORDERS=tuple(permutations(LABELS))
assert len(ORDERS)==24
def apply(u,order):
    for a in order:u=OPS[a](u)
    return u
def observer(u):return r39.part(u)[1]
def topology(u):return r39.topology(r39.part(u)[0])
def nodeparity(u):return (r39.part(u)[0]&r39.NODEMASK).bit_count()&1

def main():
    reference=tuple("RHSC")
    ref_results=[apply(u,reference) for u in range(N)]
    assert len(set(ref_results))==N
    all_maps=defaultdict(list)
    outcomes=[]
    for order in ORDERS:
        vals=[apply(u,order) for u in range(N)]
        assert len(set(vals))==N
        assert all(nodeparity(i)==nodeparity(o) for i,o in enumerate(vals))
        # Exact digest is just a convenient key: verify tuple equality
        # if any hash collision is ever suspected.
        fingerprint=hashlib.sha256(b"".join(int(v).to_bytes(2,"little") for v in vals)).hexdigest()
        for prior in all_maps[fingerprint]:
            assert prior["values"]==vals
        all_maps[fingerprint].append({"order":"".join(order),"values":vals})
        changes=sum(vals[i]!=ref_results[i] for i in range(N))
        observer_changes=sum(observer(vals[i])!=observer(ref_results[i]) for i in range(N))
        topo_changes=sum(topology(vals[i])!=topology(ref_results[i]) for i in range(N))
        a,b=0,1<<r39.V
        va,vb=vals[a],vals[b]
        outcomes.append({
            "event_order":"".join(order),
            "states_different_from_RHSC":changes,
            "observer_register_different_from_RHSC":observer_changes,
            "topology_different_from_RHSC":topo_changes,
            "hidden_mediator_pair_observer_values":[observer(va),observer(vb)],
            "hidden_mediator_pair_topology_values":[topology(va),topology(vb)],
            "hidden_mediator_pair_both_detected_and_actuated":
                observer(va)!=observer(vb) and topology(va)!=topology(vb),
        })
    equivalence=[sorted({entry["order"] for entry in group})
                 for group in all_maps.values()]
    equivalence=sorted(equivalence,key=lambda x:(-len(x),x))
    assert sum(map(len,equivalence))==24
    assert len(all_maps)>1
    original=next(x for x in outcomes if x["event_order"]=="RHSC")
    assert original["hidden_mediator_pair_both_detected_and_actuated"]
    # Read before a hidden difference has become locally exposed.
    early=next(x for x in outcomes if x["event_order"]=="SRHC")
    assert early["hidden_mediator_pair_observer_values"]==[0,0]
    assert early["hidden_mediator_pair_topology_values"]==[1,1]
    detected=sum(x["hidden_mediator_pair_both_detected_and_actuated"] for x in outcomes)
    if detected<1:raise AssertionError("No actual observer feedback")
    assert all(0<=x["states_different_from_RHSC"]<=N for x in outcomes)
    assert all(x["states_different_from_RHSC"]==0 for x in outcomes
            if x["event_order"] in equivalence[[ "RHSC" in grp for grp in equivalence].index(True)])
    result={
        "status":"REP/DER/DEM/NEG: order as noncommuting physical influence, no universal fundamental clock",
        "extended_physical_source_observer_states":N,
        "selected_gate_labels":list(LABELS),
        "all_event_orders":24,
        "all_full_world_program_evaluations":24*N,
        "distinct_full_four_contact_maps":len(all_maps),
        "exactly_equivalent_order_sets":equivalence,
        "orders_where_hidden_history_couples_to_observer_AND_changes_topology":detected,
        "explicit_contrast":{
           "prepared_feedback_order":original,
           "early_sensing_no_feedback_order":early
        },
        "full_order_audit":outcomes,
        "conclusion":"Relative before/after contact is physically consequential when the gates do not commute. Arbitrary clock names or syntactic reorderings of the same noncommuting contacts are not equivalent physical descriptions.",
        "open":"where the event scheduler originates, if contacts are physically local and resource-accounted, how relative physical clocks synchronize, whether nature implements any of these binary gates"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R43 NONCOMMUTING EVENT ORDER AND PHYSICAL OBSERVER AUDIT PASS")

if __name__=="__main__":main()
