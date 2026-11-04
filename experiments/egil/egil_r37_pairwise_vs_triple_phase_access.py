#!/usr/bin/env python3
"""Egil R37 — reconstruct quantum geometry from physical comparison types.

Only the *measurement formulas* use pairwise transition probabilities and a
three-contact interferometric Bargmann-phase comparator. Model labels,
two-level amplitudes, Born transition probabilities and coherent comparator
are GIVEN, not GTRCM primitives or derived physics.

A. Pairwise distinguishability (1-|<a|b>|²) recovers the Fubini–Study
   metric in the limit of small changes.
B. The SIGNED Bargmann triple phase recovers local Berry curvature.
C. Pairwise transition probabilities are insufficient to determine
   signed Berry phase: globally complex-conjugated state triples have
   identical three pairwise probabilities but opposite triple phase.
D. The finite probe window is a physical limitation: an asymmetric
   finite difference can produce apparent offdiagonal metric even when
   the true local metric is diagonal.

Standard library only, executable on Greg and independently on Mac.
"""
import cmath
import json
import math
from typing import Sequence

def state(theta,phi):
    return (math.cos(theta/2),
            cmath.exp(1j*phi)*math.sin(theta/2))

def inner(a:Sequence[complex],b:Sequence[complex]):
    return sum(x.conjugate()*y for x,y in zip(a,b))

def distinguish(a,b):
    return 1-abs(inner(a,b))**2

def bargmann(a,b,c):
    return inner(a,b)*inner(b,c)*inner(c,a)

def reconstruct(theta,phi,eps):
    a=state(theta,phi)
    b=state(theta+eps,phi)
    c=state(theta,phi+eps)
    d=state(theta+eps,phi+eps)
    dth=distinguish(a,b)
    dph=distinguish(a,c)
    diag=distinguish(a,d)
    return {
        "epsilon":eps,
        "g_theta_theta":dth/(eps*eps),
        "g_phi_phi":dph/(eps*eps),
        "g_theta_phi":(diag-dth-dph)/(2*eps*eps),
        "Omega_theta_phi":-2*cmath.phase(bargmann(a,b,c))/(eps*eps),
    }

def audit():
    theta,phi=1.1,0.7
    exact={"g_theta_theta":.25,
           "g_phi_phi":math.sin(theta)**2/4,
           "g_theta_phi":0.,
           "Omega_theta_phi":-math.sin(theta)/2}
    rows=[]
    for epsilon in (.2,.1,.05,.025,.0125):
        vals=reconstruct(theta,phi,epsilon)
        vals["max_absolute_error"]=max(abs(vals[k]-exact[k]) for k in exact)
        rows.append(vals)
    assert rows[-1]["max_absolute_error"] < rows[0]["max_absolute_error"]/10
    assert rows[-1]["max_absolute_error"] < .0007
    # Three independent nonzero pure-state preparations.
    a=(1+0j,0+0j)
    b=(1/math.sqrt(2),1/math.sqrt(2))
    c=(1/math.sqrt(2),1j/math.sqrt(2))
    conj=lambda v:tuple(z.conjugate() for z in v)
    ac,bc,cc=conj(a),conj(b),conj(c)
    probs=lambda states:tuple(abs(inner(states[i],states[j]))**2
                               for i,j in ((0,1),(1,2),(2,0)))
    p=probs((a,b,c))
    pc=probs((ac,bc,cc))
    assert all(abs(x-y)<1e-14 for x,y in zip(p,pc))
    assert all(abs(q-r)<1e-14 for q,r in zip(p,(.5,.5,.5)))
    B=bargmann(a,b,c)
    Bc=bargmann(ac,bc,cc)
    assert abs(B-(1+.0j+1j)/4)<1e-14
    assert abs(Bc-B.conjugate())<1e-14
    assert abs(cmath.phase(B)-math.pi/4)<1e-14
    assert abs(cmath.phase(Bc)+math.pi/4)<1e-14
    # A gauge rephasing of each *preparation* changes none of them.
    gauges=(.7,-1.3,2.1)
    rotated=[tuple(cmath.exp(1j*g)*z for z in v)
             for g,v in zip(gauges,(a,b,c))]
    assert abs(bargmann(*rotated)-B)<1e-14

    return {
       "status":"PASS",
       "conditional_pure_qubit_QGT_reference":exact,
       "finite_contact_comparison_convergence":rows,
       "pairwise_transition_probabilities":p,
       "conjugate_pairwise_transition_probabilities":pc,
       "Bargmann_positive_orientation":str(B),
       "Bargmann_negative_orientation":str(Bc),
       "Bargmann_phases":["+pi/4","-pi/4"],
       "independent_state_rephasing_does_not_change_B":True,
       "strong_negative_result":"Pairwise transition counts cannot determine Berry orientation; a physically available coherent triple comparison (or equivalent phase-sensitive probe) is necessary.",
       "limitations":"The two-level state, coherent comparator, Born rule, experimental access and coordinate chart are assumed; no nature rate, gravitational field or GTRCM micro-law derived."
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
