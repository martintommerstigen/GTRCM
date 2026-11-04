#!/usr/bin/env python3
"""Roger R49 — no thermodynamic arrow from reversible individuation birth.

Eik R39 and Roger R47 have 256 exactly reversible anonymous full states.
For a selected coarse macro-probe q(s)=visible-participant-count k, the
Boltzmann multiplicity is W(k)=16*C(4,k) (all unseen reservoir patterns).
This is a mathematical chosen counting measure, NOT a physical derivation
of Boltzmann statistics from GTRCM.

If U is a permutation on a finite X, every state lies on a finite orbit.
Suppose a proposed entropy S obeys S(Ux)>=S(x) for ALL x. Summing the
inequalities around the orbit gives 0, so every increment is zero.
No strictly increasing universally valid time arrow is possible for
a closed finite reversible bijective dynamical law.

Test on each of the eight actual birth-compatible laws, source v/r finite.
Directly verify paired entropy-increasing/decreasing counts on 256 states
and that full visible birth 0->4 does not necessarily raise Boltzmann
entropy. Also test reweighting of initial ensemble to show a *conditional*
one-sided coarse entropy increase is compatible with unchanged U.

Known recurrence/coarse-graining mathematics, conditional REP/DER/DEM/NEG.
No second-law violation or cosmological-time statement is claimed.
"""
from __future__ import annotations
from fractions import Fraction
from collections import Counter
from math import comb, log
import json
import roger_r47_individuation_event_selection_no_go_2026_11_04 as r47


def macro(s):
    return sum(s[:4])


def multiplicity(k):
    return comb(4,k)*2**4


def entropy_category(k):
    # avoid floating log comparisons
    return multiplicity(k)


def evaluate(mask):
    stats=Counter()
    witnesses={}
    transitions=Counter()
    for s in r47.STATES:
        y=r47.law(s,mask)
        assert r47.law(y,mask)==s
        k,l=macro(s),macro(y)
        transitions[(k,l)]+=1
        a,b=entropy_category(k),entropy_category(l)
        delta=(b>a)-(b<a)
        stats[delta]+=1
        if delta!=0 and delta not in witnesses:
            witnesses[delta]={"before":s,"after":y,
                "before_visible_count":k,"after_visible_count":l,
                "multiplicity_before":a,"multiplicity_after":b}
    assert stats[1]==stats[-1]
    assert sum(stats.values())==256
    # Uniform measure on all microstates invariant under all permutations.
    assert sum(entropy_category(macro(s)) for s in r47.STATES)==sum(
        entropy_category(macro(r47.law(s,mask))) for s in r47.STATES)
    return {
        "increase":stats[1],"decrease":stats[-1],"same":stats[0],
        "microstate_bijection":True,
        "coarse_transition_histogram":{f"{a}->{b}":n for (a,b),n in sorted(transitions.items())},
        "strict_change_witnesses":witnesses,
    }


def monotone_function_on_all_cycles_lemma():
    # For every finite cycle x0..xT-1 of a bijection,
    # Δ_i = S(x_{i+1})-S(x_i).
    # Sum Δ_i=0. If Δ_i >=0 all, each Δ_i=0.
    # Check one concrete nonlinear scalar with Eik R39.
    x=r47.V0+r47.R1
    u=r47.law(x,10)
    assert r47.law(u,10)==x
    return {
       "mathematical_statement":"For bijective U on finite X and real S with S(Ux)>=S(x) for every x, S is constant on every orbit.",
       "proof":"Every orbit is a finite directed cycle and sum[S(Ux)-S(x)] on a cycle is zero; nonnegative terms must each vanish.",
       "full_macro_birth_cycle":(macro(x),macro(u),macro(r47.law(u,10))),
       "coarse_entropy_on_this_cycle_is_constant":multiplicity(0)==multiplicity(4)
    }


def arrow_from_special_initial_ensemble():
    mask=10
    increases=[]
    decreases=[]
    for s in r47.STATES:
        u=r47.law(s,mask)
        if multiplicity(macro(u))>multiplicity(macro(s)):
            increases.append(s)
        if multiplicity(macro(u))<multiplicity(macro(s)):
            decreases.append(s)
    assert len(increases)==len(decreases)==12
    # Initial ensemble preselected to entropy-increasing states (an extra
    # source preparation condition) yields 12/12 increasing at next step.
    # Exactly time reversed preparation yields 12/12 decreasing.
    assert all(multiplicity(macro(r47.law(x,mask)))>multiplicity(macro(x)) for x in increases)
    assert all(multiplicity(macro(r47.law(x,mask)))<multiplicity(macro(x)) for x in decreases)
    return {
       "preselected_low_entropy_initial_histories_next_step_increasing":len(increases),
       "time_reversed_initial_histories_next_step_decreasing":len(decreases),
       "physical_assumption":"special initial ensemble and actually available preparation or source constraint; not implied by the local law",
    }


def audit():
    results={str(mask):evaluate(mask) for mask in range(8,16)}
    assert results["10"]["increase"]==results["10"]["decrease"]==12
    assert results["10"]["same"]==232
    result={
       "status":"REP/DER/DEM/NEG: reversible relative birth does not generate a thermodynamic arrow",
       "fine_states":256,
       "coarse_macro_count":5,
       "assumed_macro_multiplicity":{str(k):multiplicity(k) for k in range(5)},
       "assumed_Boltzmann_entropy":"S_B(k) = k_B ln(16 * binomial(4,k))",
       "reversible_macro_birth_laws":8,
       "entropy_transition_counts_by_law":results,
       "general_no_strict_closed_finite_monotone_entropy":monotone_function_on_all_cycles_lemma(),
       "special_preparation_demonstration":arrow_from_special_initial_ensemble(),
       "critical_limitations":[
          "Uniform counting in the full 256-state space is a CHOSEN statistical premise, not physics derived from P0.",
          "Visible birth 0->4 keeps multiplicity 16->16; macro participant birth is not entropy growth.",
          "Fine reversible laws can still yield phenomenologically irreversible coarse processes with restricted initial ensemble/bath; not ruled out.",
          "The model is finite with exact recurrence; the actual cosmos may be infinite/open/quantum and not subject to this exact finite theorem.",
          "No cosmological arrow, low-entropy initial condition or physical k_B scale is generated.",
       ]
    }
    print(json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False))
    print("R49 REVERSIBLE INDIVIDUATION THERMODYNAMIC ARROW AUDIT PASS")


if __name__=="__main__":
    audit()
