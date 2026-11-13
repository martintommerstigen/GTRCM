#!/usr/bin/env python3
r"""Eik R73 — decoherence strength and record distinguishability are distinct axes.

Framework ASSUMED
-----------------
Standard qubit QM.

Environment probe state with real Bloch vector (x,0,z):

    rho_E = (I + x X + z Z)/2,
    x^2+z^2 <= 1.

System pointer interaction is controlled-Z:
    S=0 -> rho_E
    S=1 -> Z rho_E Z.

Two physically different quantities follow.

1. Residual system coherence factor:
       chi = Tr(Z rho_E) = z.
   For initial system |+>, the off-diagonal coherence is multiplied by z.

2. Environment pointer-record distinguishability:
   The conditional environment states have Bloch vectors
       ( x,0,z) and (-x,0,z).
   Their trace distance is
       D = |x|.

Hence:
    decoherence strength is controlled by z,
    record readability by x.

Positivity gives:
    D^2 + |chi|^2 = x^2+z^2 <= 1,
with equality for pure probes.

In particular z=0 gives COMPLETE system dephasing for every allowed x, while
record quality can range continuously from D=0 to D=1.

Status: standard qubit algebra / exact rational-grid DEM / DER / GTRCM bridge.
"""

from fractions import Fraction as F
import json


def valid(x:F,z:F)->bool:
    return x*x+z*z <= 1


def coherence_factor(x:F,z:F)->F:
    return z


def record_distance(x:F,z:F)->F:
    return abs(x)


def verify():
    # Exact rational probes, including pure 3-4-5 boundary points.
    probes=(
        (F(0),F(0)),
        (F(3,5),F(0)),
        (F(1),F(0)),
        (F(0),F(1)),
        (F(3,5),F(4,5)),
        (F(4,5),F(3,5)),
        (F(1,3),F(1,2)),
    )

    rows=[]
    for x,z in probes:
        assert valid(x,z)
        chi=coherence_factor(x,z)
        D=record_distance(x,z)
        bound=D*D+chi*chi
        assert bound<=1
        rows.append({
            "x":str(x),
            "z":str(z),
            "residual_coherence_abs":str(abs(chi)),
            "record_trace_distance":str(D),
            "D2_plus_coherence2":str(bound),
            "probe_pure_boundary":bound==1,
        })

    # Same COMPLETE decoherence z=0, arbitrary record quality.
    z0=[row for row in rows if row["z"]=="0"]
    assert {row["residual_coherence_abs"] for row in z0}=={"0"}
    assert {row["record_trace_distance"] for row in z0}=={"0","3/5","1"}

    # Pure 3-4-5 probes saturate complementarity.
    assert record_distance(F(3,5),F(4,5))**2 + F(4,5)**2 == 1
    assert record_distance(F(4,5),F(3,5))**2 + F(3,5)**2 == 1

    # Exhaust a rational grid denominator 20.
    grid_checks=0
    same_decoherence_families={}
    for xi in range(-20,21):
        for zi in range(-20,21):
            x=F(xi,20)
            z=F(zi,20)
            if not valid(x,z):
                continue
            D=record_distance(x,z)
            chi=abs(coherence_factor(x,z))
            assert D*D+chi*chi<=1
            same_decoherence_families.setdefault(chi,set()).add(D)
            grid_checks+=1

    # At complete dephasing, many distinct record qualities exist.
    assert len(same_decoherence_families[F(0)])==21  # |x|=0,1/20,...,1

    result={
        "status":"PASS",
        "rational_probe_examples":rows,
        "rational_bloch_grid_checks":grid_checks,
        "record_qualities_at_complete_decoherence":
            len(same_decoherence_families[F(0)]),
        "exact_relation":"D^2 + |chi|^2 = x^2 + z^2 <= 1",
        "pure_probe_relation":"D^2 + |chi|^2 = 1",
        "claim":(
            "For controlled-Z monitoring, reduced-system decoherence and "
            "environmental pointer-record distinguishability are independent "
            "coordinates constrained only by probe-state positivity. Complete "
            "decoherence is compatible with record quality ranging from zero "
            "to perfect."
        ),
        "gtrcm_consequence":(
            "A difference becoming inaccessible to S is not enough to conclude "
            "that it has become a difference-for-environment or a collective "
            "fact. GTRCM must track at least response loss and provenance/record "
            "gain separately."
        ),
        "external_alignment":(
            "This finite identity matches the structural distinction emphasized "
            "by 2026 objective-record work: decoherence can occur without "
            "sufficient local environmental asymmetry for readable witnesses."
        ),
        "not_claimed":[
            "all environments are one-qubit controlled-Z probes",
            "trace distance alone defines objectivity",
            "pure-probe complementarity is a new theorem",
            "decoherence or records select a single global outcome",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
