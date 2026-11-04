#!/usr/bin/env python3
"""Egil R32 — clock-chart flatness versus physically nontrivial phase comparisons.

GTRCM context: 'noe for noe', change in different phases, no persistence
requirement. All entities, contact ports and matrices here are explicitly
chosen representations. Nothing in this script is a primordial micro-law.

(1) Scalar rate-ratio comparisons r_ij = c_j / c_i automatically have
    trivial product around every closed chain. Such a clock atlas cannot
    *by itself* generate physical loop curvature or a Berry phase.
(2) A Z12 operational comparison field may have gauge-invariant loop
    response under local reference changes. The response is a physical
    hypothesis, not a consequence of the clock ratio.
(3) Two reversible unitary contacts with the same initial preparation
    have different measurable consequences when their order is reversed.
(4) The Bargmann three-comparison phase is invariant under arbitrary
    independent rephasing of its three state representatives, but not
    zero in general; its magnitude depends on a still freely specified
    physical relative phase.

Dependencies: Python>=3.10 and sympy.
"""
from fractions import Fraction as F
from itertools import permutations, product
import json
import sympy as s


def audit_scalar_clock_ratios():
    rates=(F(2,3),F(5,4),F(7,3),F(9,5))
    checks=0
    for length in (2,3,4):
        for vertices in permutations(range(4),length):
            cycle=vertices+vertices[:1]
            outcome=F(1)
            for i,j in zip(cycle,cycle[1:]):
                outcome *= rates[j]/rates[i]
            assert outcome==1
            checks+=1
    assert checks==60
    return {"positive_rates":list(map(str,rates)),
            "checked_closed_clock_chains":checks,
            "all_loop_products":"1, by telescoping, for any positive c_i",
            "consequence":"scalar rate charts have no nontrivial path holonomy on their own"}


def audit_z12_loop():
    n=12
    cycle=((0,1),(1,2),(2,3),(3,0))
    phases=(1,3,4,5)
    base=sum(phases)%n
    assert base==1
    checks=0
    distinct_fields=set()
    for a,b,c,d in product(range(n),repeat=4):
        gauge=(a,b,c,d)
        shifted=tuple((q+gauge[j]-gauge[i])%n
                      for (i,j),q in zip(cycle,phases))
        assert sum(shifted)%n==base
        distinct_fields.add(shifted)
        checks+=1
    assert checks==n**4
    assert len(distinct_fields)==n**3
    reverse=(-base)%n
    assert reverse==11
    assert base not in (0,reverse)
    return {"phase_group":"Z12 chosen, not derived",
            "initial_directed_phase_comparisons":phases,
            "gauge_invariant_loop_phase_units":base,
            "reversed_loop_phase_units":reverse,
            "independent_rephasings_checked":checks,
            "distinct_representatives_for_same_loop":len(distinct_fields),
            "qualifier":"nontrivial loop response requires a physically accessible closing contact"}


def prob_overlap(ket,bra):
    z=(bra.conjugate().T*ket)[0]
    return s.simplify(s.conjugate(z)*z)


def audit_unitary_order():
    root=s.sqrt(2)
    H=s.Matrix([[1,1],[1,-1]])/root
    S=s.diag(1,s.I)
    I=s.eye(2)
    assert s.simplify(H.conjugate().T*H-I)==s.zeros(2)
    assert s.simplify(S.conjugate().T*S-I)==s.zeros(2)
    start=s.Matrix([1,0])
    plus=H*start
    U=H*S
    V=S*H
    assert U!=V
    pu=prob_overlap(U*start,plus)
    pv=prob_overlap(V*start,plus)
    assert pu==1 and pv==s.Rational(1,2)
    W=s.simplify(U*V.conjugate().T)
    assert s.simplify(W.conjugate().T*W-I)==s.zeros(2)
    assert s.simplify(W-I)!=s.zeros(2)
    return {"physical_contacts":["Hadamard","quarter-turn phase"],
            "preparation":"ket0",
            "measurement":"X-plus response",
            "H_after_S_probability":str(pu),
            "S_after_H_probability":str(pv),
            "same_available_contacts_but_order_matters":True,
            "scope":"standard assumed quantum contact rules, NOT derived from GTRCM"}


def bargmann(states):
    a,b,c=states
    inner=lambda x,y:(x.conjugate().T*y)[0]
    return s.simplify(inner(a,b)*inner(b,c)*inner(c,a))


def audit_bargmann():
    e0=s.Matrix([1,0])
    plus=s.Matrix([1,1])/s.sqrt(2)
    c=s.Matrix([1,s.I])/s.sqrt(2)
    B=bargmann((e0,plus,c))
    assert s.simplify(B-(1+s.I)/4)==0
    gauges=(s.pi/3,-s.pi/5,s.pi/8)
    transformed=tuple(s.exp(s.I*a)*v for a,v in zip(gauges,(e0,plus,c)))
    assert s.simplify(bargmann(transformed)-B)==0
    reversed_B=bargmann((e0,c,plus))
    assert s.simplify(reversed_B-s.conjugate(B))==0
    values=[]
    for theta in (s.pi/3,s.pi/2,2*s.pi/3):
        v=s.Matrix([1,s.exp(s.I*theta)])/s.sqrt(2)
        amp=s.simplify(bargmann((e0,plus,v)))
        gamma=s.simplify(s.arg(amp))
        values.append({"chosen_relative_phase":str(theta),
                       "gauge_invariant_triangle_phase":str(gamma),
                       "positive_interferometric_response":
                           str(s.simplify((1+s.cos(gamma))/2))})
        assert s.simplify(gamma-theta/2)==0
    assert len(set(v["gauge_invariant_triangle_phase"] for v in values))==3
    return {"triangle_B":str(B),"phase_rad":"pi/4",
            "under_independent_local_rephasing":"invariant",
            "under_path_orientation_reversal":"phase sign reverses",
            "three_physically_different_phase_inputs":values,
            "missing":"physical origin of Hilbert amplitudes, their contact comparisons and the selected phase"}


def run():
    return {"status":"PASS",
            "clock_flatness":audit_scalar_clock_ratios(),
            "contact_loop":audit_z12_loop(),
            "contact_order":audit_unitary_order(),
            "triangular_phase":audit_bargmann(),
            "interpretation":"A purely relational clock-ratio atlas has identically flat loops, while a physically specified phase transport or noncommuting contact can carry measurable path dependence.",
            "priority":"Known gauge and Berry/quantum mathematics, not a claimed new theorem.",
            "not_derived":"EM U(1), SU(2), general relativity, Born from P0/P1a, measured coupling strengths or actual physical event law."}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
