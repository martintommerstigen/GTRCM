#!/usr/bin/env python3
"""Roger R55 — reversible, gauge-covariant source memory resolves R54's
phase-decorated local shortcut's unresolved path choice.

Start with four existing physical Z4 comparisons on a square. They may
have gauge-invariant nonzero curvature F. Two physical paths both create
a possible new 0-2 comparison, but differ by F (Roger R54).

Add ONLY current physical degrees (no ontic creation):
  a: four existing comparison phases, Z4^4
  d: latent gauge-invariant diagonal-offset register, Z4
  e: edge-active flag, Z2
  b: path-memory register, Z2, selected by the *current full world*.

Total 4^5 * 2^2 = 4096 full states.

Let p1(a)=A01+A12, F(a)=p1-p3. An active edge's physical phase is
  A02 = p1(a)+d  mod4.

The selected candidate action U is
  e' = 1-e,
  d' = d - (1-2e) * b * F(a)  mod4,
  a'=a, b'=b.

U is an INVOLUTION and gauge-covariant: U^2=I for all 4096 states,
because the sign changes when e toggles. Under all 256 local phase-frame
changes the old edge comparisons and physical active A02 transform
covariantly while d,e,b stay gauge invariant.

From an inactive e=0,d=0, b=0 activates A02=p1;
b=1 activates A02=p3. The actual choice lives as a present
physical difference b, and can be retained through the reversible
contact. Nonflat phase holonomy is not forced to zero. But b and
its influence are ASSUMED; this does not generate a unique JA.

The update uses the full loop F: it is a conceptual reversible
COMPLETION, not a device-level proof of a strictly nearest-neighbour
local mechanism, energetics or sensor. To make it a physical GTRCM
contact, the loop comparison itself must be transported/mediated
through real accessible contacts.
"""
from collections import Counter
from itertools import product
import json

N=4
PHASES=4
SQUARE=((0,1),(1,2),(2,3),(0,3))
ALL_A=tuple(product(range(PHASES),repeat=4))
GAUGES=ALL_A
TOTAL=len(ALL_A)*PHASES*2*2

def gauge_a(a,lam):
    return tuple((a[j]+lam[u]-lam[v])%PHASES
                 for j,(u,v) in enumerate(SQUARE))

def p1(a):
    return (a[0]+a[1])%PHASES

def p3(a):
    return (a[3]-a[2])%PHASES

def flux(a):
    return (p1(a)-p3(a))%PHASES

def active_edge_phase(s):
    a,d,e,b=s
    if not e:return None
    return (p1(a)+d)%PHASES

def U(s):
    a,d,e,b=s
    assert a in ALL_A and d in range(PHASES) and e in (0,1) and b in (0,1)
    return a,(d-(1-2*e)*b*flux(a))%PHASES,1-e,b

def gauge(s,lam):
    a,d,e,b=s
    return gauge_a(a,lam),d,e,b

def check_exact():
    involutions=0
    equivariances=0
    compatibility=0
    by_flux=Counter()
    by_path=Counter()
    for a in ALL_A:
        for d,e,b in product(range(PHASES),(0,1),(0,1)):
            state=(a,d,e,b)
            dest=U(state)
            assert U(dest)==state
            assert dest[0]==a and dest[3]==b and dest[2]==1-e
            involutions+=1
            # Physical active diagonal transforms as a 0->2 edge under
            # source local phase-gauge changes, not like d.
            for lam in GAUGES:
                transformed=U(gauge(state,lam))
                expected=gauge(dest,lam)
                assert transformed==expected
                if active_edge_phase(dest) is not None:
                    assert active_edge_phase(transformed)==(
                        active_edge_phase(dest)+lam[0]-lam[2])%PHASES
                equivariances+=1
        start0=(a,0,0,0)
        start1=(a,0,0,1)
        end0=U(start0);end1=U(start1)
        assert end0[2]==end1[2]==1
        assert active_edge_phase(end0)==p1(a)
        assert active_edge_phase(end1)==p3(a)
        assert U(end0)==start0 and U(end1)==start1
        assert (active_edge_phase(end0)-active_edge_phase(end1))%4==flux(a)
        by_flux[flux(a)]+=1
        by_path[(active_edge_phase(end0),active_edge_phase(end1))]+=1
        compatibility+=2
    assert involutions==TOTAL
    assert equivariances==TOTAL*len(GAUGES)
    assert compatibility==512
    assert by_flux==Counter({0:64,1:64,2:64,3:64})

    a=(0,0,0,3)
    assert flux(a)==1
    birth_a=U((a,0,0,0))
    birth_b=U((a,0,0,1))
    assert active_edge_phase(birth_a)==0
    assert active_edge_phase(birth_b)==3
    assert U(birth_a)==(a,0,0,0)
    assert U(birth_b)==(a,0,0,1)
    return {
        "status":"PASS constructive REP/DER/DEM, NOT physical GEN",
        "full_physical_model_states":TOTAL,
        "all_inverse_checks":involutions,
        "all_gauge_covariance_checks":equivariances,
        "inactive_to_active_preparations_checked":compatibility,
        "cycle_holonomy_histogram":dict(sorted(by_flux.items())),
        "involution":"U(a,d,e,b)=(a,d-(1-2e)bF(a) mod4,1-e,b)",
        "active_new_edge_phase":"A02 = A01+A12+d mod4",
        "nonflat_example":{
            "source_square_phases":list(a),
            "F":flux(a),
            "path0_new_edge_phase":active_edge_phase(birth_a),
            "path1_new_edge_phase":active_edge_phase(birth_b),
            "different_physical_present_path_register":True,
            "full_inverse_deactivation_restores_source":True
        },
        "what_is_actually_resolved":"Old curvature is retained; a present physical path bit makes the candidate edge phase deterministic in the FULL world and reversible, while remaining gauge covariant.",
        "what_is_not_resolved":[
            "the physical origin or actualization of b",
            "strictly nearest-neighbour realizability of comparing flux around the loop",
            "sensor/clock/provenance/energy cost of moving information around the loop",
            "why this selected involution is the real law of nature",
            "generation of quantum amplitudes, Born rule, GR or 3+1D from P0-P11"
        ]
    }

if __name__=="__main__":
    print(json.dumps(check_exact(),indent=2,ensure_ascii=False))
    print("R55 REVERSIBLE GAUGE-COVARIANT PATH MEMORY RESOLUTION PASS")
