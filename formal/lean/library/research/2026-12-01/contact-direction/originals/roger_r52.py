#!/usr/bin/env python3
"""Roger R52 — birth of gauge-invariant individuation by closing a contact.

Connect Eik R34 (new local contact can create effective macro relations),
Eik R81 (2-cochain / phase holonomy from local comparisons), and Andreas
G30 (prepared same-baseline intervention needed to identify edges).

Four initially anonymous physical contact sites with a Z4 phase frame.
An oriented chain of THREE real connections has no loops. All 4^3=64
assignments of edge phase comparisons are related by local changes of
phase frame: there is ONE gauge-invariant equivalence class. Adding
ONE physical connection to close the square produces 4^4=256 possible
phase-comparison assignments but FOUR gauge-invariant loop holonomies:
    F = A01 + A12 + A23 + A30 mod4.

All 4^4 gauge transforms and all 4^4 assignments: 65,536 checks.
At a selected fixed tree-configuration, varying just the NEW edge
comparison yields all four F values without altering old comparisons.

However, if the observer cannot physically distinguish orientation
of the square, reflection identifies F with -F; then only THREE
unoriented classes {0},{2},{1,3} survive in Z4. This is a distinct
physical-access assumption (selective indifference), not deleting
a true invariant by mathematical fiat.

No "new carrier" is created; one new contact makes previously
gauge-indifferent comparisons form a potentially operative cycle
difference. This is conditional gauge/cochain algebra, NOT generated
Maxwell electromagnetism, physical Weyl action or fundamental 4D.
"""
from collections import Counter
from itertools import product
import json

N=4
ORDER=4
EDGES=((0,1),(1,2),(2,3),(3,0))
G=list(product(range(ORDER),repeat=N))
ALL_EDGE=list(product(range(ORDER),repeat=len(EDGES)))
TREE=list(product(range(ORDER),repeat=3))

def change(a,lam,edges=EDGES):
    return tuple((value+lam[i]-lam[j])%ORDER for value,(i,j) in zip(a,edges))

def loop_holonomy(a):
    assert len(a)==4
    return sum(a)%ORDER

def orientation_reverse(a):
    return tuple((-x)%ORDER for x in reversed(a))

def orientation_rotate(a):
    return a[1:]+a[:1]

def verify():
    # Local frame relabeling is a mathematical gauge *only if* physically
    # unobservable; physical operators must transform along with it.
    invariant=0
    for a in ALL_EDGE:
        for lam in G:
            assert loop_holonomy(change(a,lam))==loop_holonomy(a)
            invariant+=1
    assert invariant==65536

    pure_gradients={change((0,0,0,0),lam) for lam in G}
    assert len(pure_gradients)==64
    assert all(loop_holonomy(a)==0 for a in pure_gradients)
    assert set(a for a in ALL_EDGE if loop_holonomy(a)==0)==pure_gradients

    tree_orbits={}
    for a in TREE:
        gauge_orbit={change(a,lam,EDGES[:3]) for lam in G}
        assert gauge_orbit==set(TREE)
        tree_orbits[a]=len(gauge_orbit)
    assert set(tree_orbits.values())=={64}

    unassigned=set(ALL_EDGE)
    cycles=[]
    while unassigned:
        point=min(unassigned)
        orb={change(point,lam) for lam in G}
        assert len(orb)==64
        assert len({loop_holonomy(t) for t in orb})==1
        unassigned-=orb
        cycles.append((point,orb))
    assert len(cycles)==4
    assert sorted(loop_holonomy(x[0]) for x in cycles)==list(range(ORDER))

    # The one physical contact to close the square is a new OPERATIVE
    # interaction, not a new fundamental carrier of four sites.
    for a3 in TREE:
        values=[loop_holonomy(a3+(new_contact,)) for new_contact in range(ORDER)]
        assert sorted(values)==[0,1,2,3]

    # Handedness is a separate physical difference only if actual channels
    # can individuate an orientation for the observer. Otherwise F~(-F).
    for a in ALL_EDGE:
        assert loop_holonomy(orientation_rotate(a))==loop_holonomy(a)
        assert loop_holonomy(orientation_reverse(a))==(-loop_holonomy(a))%ORDER
        assert orientation_reverse(orientation_reverse(a))==a
    oriented_classes={loop_holonomy(a) for a in ALL_EDGE}
    unoriented_classes={
        tuple(sorted({loop_holonomy(a),(-loop_holonomy(a))%ORDER}))
        for a in ALL_EDGE
    }
    assert oriented_classes=={0,1,2,3}
    assert unoriented_classes=={(0,),(1,3),(2,)}

    result={
       "status":"PASS conditional contact-scale gauge-holonomy individuation, REP/DER/DEM/NEG",
       "phase_comparison_group":"Z4",
       "physical_participant_sites_assumed":4,
       "tree_physical_contact_count":3,
       "cycle_contact_count_after_single_new_relation":4,
       "tree_possible_edge_assignments":len(TREE),
       "tree_gauge_orbits":1,
       "tree_gauge_orbit_size":64,
       "cycle_possible_edge_assignments":len(ALL_EDGE),
       "cycle_gauge_orbits":len(cycles),
       "cycle_gauge_orbit_size":64,
       "all_exact_gauge_invariance_checks":invariant,
       "all_prepared_tree_states_with_new_contact_examined":len(TREE)*ORDER,
       "oriented_holonomy_values":sorted(oriented_classes),
       "unoriented_holonomy_equivalence_classes":sorted(unoriented_classes),
       "gauge_invariant_individuation_birth":"Adding one physically accessible closed-cycle contact converts a single tree-gauge class into four possible oriented loop holonomy classes, or three if orientation is not individually accessible.",
       "critical_physical_preconditions":[
          "actual phase-comparison channel exists on each connected edge",
          "the new edge itself becomes physically accessible rather than a mere graph drawing",
          "source-to-source comparisons preserve relevant phase continuity across loop",
          "an observer can actually register the loop response; mathematical F alone is not a real installed sensor",
          "distinguishing F=1 from F=3 requires physically individuated orientation or another asymmetric reference"
       ],
       "not_claimed":[
          "phase values or Z4 group generated from GTRCM P0-P11",
          "loop F is gravitational curvature or electromagnetic field strength in nature",
          "four spacetime dimensions derived from the presence of a loop",
          "physical symmetry breaking or natural JA selected"
       ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R52 NEW CONTACT -> GAUGE INDIVIDUATION EXACT PASS")

if __name__=="__main__":
    verify()
