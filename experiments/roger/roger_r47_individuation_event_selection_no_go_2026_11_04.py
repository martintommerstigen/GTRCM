#!/usr/bin/env python3
"""GTRCM Roger R47 — laws of individuation and the missing 'actual JA'.

Source lineage: Martin's 'noe for noe' and no absolute micro, Eik R38/R39
anonymous reversible contacts and macro participant birth, Andreas G19
uniqueness-under-assumptions ≠ unique source law.

Pre-given 4 *temporary* carriers on K4, each with a visible bit v_i and an
unseen present reservoir bit r_i. For each of 16 LOCAL, S4-equivariant,
reversible, deterministic candidate laws U_f:
  k_i = sum_{j != i} r_j
  v_i' = v_i XOR (r_i AND f(k_i))
  r_i' = r_i,  f: {0,1,2,3}->{0,1}.
Operations at different i commute because they only read unchanged r.
Reversible U_f^2=I. Label names are pure gauge. But f is NOT determined.

Eight laws have f(3)=1 and yield v=0000 -> v'=1111 when r=1111,
hence all satisfy a 'full macro birth/death' witness with 4 fixed carriers.
Eight laws produce different operational predictions at r-count=1,2,3.
The S4 anonymous quotient has 35 states, yet observable birth alone does
NOT select a unique law.

Independent no-go (group stabilizer):
Fully homogeneous v=r=0 is fixed by every S4 relabeling, hence an S4-
equivariant deterministic map cannot output exactly one *labeled* visible
participant: an output with one hot v has nontrivial orbit (size four).
A stochastic S4-equivariant Markov kernel can instead assign an equal
probability to each one-hot output, or mix one-hot and two-hot orbits with
arbitrary parameter alpha in [0,1]. Symmetry does not select alpha.
A physical asymmetry (e.g. one-hot r) can select which vertex becomes
visible, but then the selector is already contained in the current world.

All outcomes are conditional finite REP, not the event law of nature.
No universal relativity, quantum Born rule or emergent true geometry.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, ceil, log2
import json

N=4
PERMS=tuple(permutations(range(N)))
STATES=tuple(product((0,1),repeat=2*N))
V0=(0,)*N
R0=(0,)*N
R1=(1,)*N
ALL_ZERO=V0+R0
EIK_PARITY_MASK=0b1010
MAJORITY_MASK=0b1100


def law(s:tuple[int,...],mask:int)->tuple[int,...]:
    v=s[:N];r=s[N:]
    out=[]
    for i in range(N):
        count=sum(r[j] for j in range(N) if j!=i)
        control=r[i]&((mask>>count)&1)
        out.append(v[i]^control)
    return tuple(out)+r


def relabel(s,p):
    v=s[:N];r=s[N:]
    v2=[0]*N;r2=[0]*N
    for i in range(N):
        v2[p[i]]=v[i];r2[p[i]]=r[i]
    return tuple(v2+r2)


def canon(s):
    return min(relabel(s,p) for p in PERMS)


def q(s):
    return sum(s[:N]),sum(s[N:])


def anonymous_counts(s):
    return tuple(sum(1 for i in range(N) if (s[i],s[N+i])==(v,r))
                 for v,r in product((0,1),repeat=2))


def operational_signature(mask):
    results={}
    for k in range(1,5):
        s=V0+(1,)*k+(0,)*(N-k)
        assert sum(s[N:])==k
        results[str(k)]=sum(law(s,mask)[:N])
    return results


def min_closed_refinement(mask):
    """Exact one-step closure of q(v-count,r-count) under an involution U."""
    original=[q(s) for s in STATES]
    target=[q(law(s,mask)) for s in STATES]
    # The pair of present and one-step future q is itself closed under U:
    # (q(s),q(Us)) -> (q(Us),q(s)).
    key=[(original[i],target[i]) for i in range(len(STATES))]
    classes=sorted(set(key))
    assert len(set(original))==25
    assert all((q(law(s,mask)),q(law(law(s,mask),mask)))
               ==(b,a) for s,(a,b) in zip(STATES,key))
    return len(classes),[(a,b) for a,b in classes]


def point_fixed_under_group(s):
    return all(relabel(s,p)==s for p in PERMS)


def stochastic_weight(s,alpha:Fraction):
    """An S4-equivariant but parameter-undetermined possible outcome kernel."""
    v=s[:N];r=s[N:]
    if r!=R0:
        return Fraction(0)
    k=sum(v)
    if k==1:
        return alpha/Fraction(comb(N,1))
    if k==2:
        return (1-alpha)/Fraction(comb(N,2))
    return Fraction(0)


def audit():
    assert len(STATES)==256
    assert len(PERMS)==24
    orbits={canon(s) for s in STATES}
    assert len(orbits)==comb(7,4)==35

    per_law={}
    maps={}
    all_checks=0
    for mask in range(16):
        images=set()
        orbit_next={}
        for s in STATES:
            t=law(s,mask)
            images.add(t)
            assert law(t,mask)==s
            assert t[N:]==s[N:]
            for p in PERMS:
                assert law(relabel(s,p),mask)==relabel(t,p)
                all_checks+=1
            a,b=canon(s),canon(t)
            if a in orbit_next:
                assert orbit_next[a]==b
            else:
                orbit_next[a]=b
        assert images==set(STATES)
        assert len(orbit_next)==35
        fingerprint=tuple(orbit_next[a] for a in sorted(orbits))
        maps[mask]=fingerprint
        birth=(law(V0+R1,mask)[:N]==R1)
        death=(law(R1+R1,mask)[:N]==V0)
        sig=operational_signature(mask)
        closed,keys=min_closed_refinement(mask)
        per_law[str(mask)]={
            "law_mask_binary":format(mask,"04b"),
            "full_four_macro_birth":birth,
            "full_four_macro_death":death,
            "from_unindividuated_r0_no_spontaneous_birth":
                law(ALL_ZERO,mask)==ALL_ZERO,
            "preparation_response_visible_count_for_reservoir_k_1_to_4":sig,
            "anonymous_orbits":35,
            "initial_visible_count_and_reservoir_count_classes":25,
            "minimum_response_closed_classes_for_this_two_count_probe":closed,
        }

    assert len(set(maps.values()))==16
    full_birth=[m for m in range(16) if per_law[str(m)]["full_four_macro_birth"]]
    assert len(full_birth)==8
    assert all(per_law[str(m)]["full_four_macro_death"] for m in full_birth)
    signature_to_mask={tuple(operational_signature(m)[str(k)] for k in range(1,5)):m for m in full_birth}
    assert len(signature_to_mask)==8
    assert EIK_PARITY_MASK in full_birth and MAJORITY_MASK in full_birth

    # Demonstrate two equally anonymous reversible laws that agree on full
    # macro birth but differ after an actually different reservoir preparation.
    eik_sig=operational_signature(EIK_PARITY_MASK)
    alt_sig=operational_signature(MAJORITY_MASK)
    assert eik_sig=={"1":0,"2":2,"3":0,"4":4},eik_sig
    assert alt_sig=={"1":0,"2":0,"3":3,"4":4},alt_sig

    # A physical 3-preparation audit k=1,2,3 identifies the unknown mask
    # within the *chosen eight-law family* if and only if the source
    # reservoir can actually be prepared as requested.
    for kset in combinations((1,2,3),2):
        outcomes={tuple(operational_signature(m)[str(k)] for k in kset)
                  for m in full_birth}
        assert len(outcomes)==4
    all_three={tuple(operational_signature(m)[str(k)] for k in (1,2,3))
               for m in full_birth}
    assert len(all_three)==8
    # 3 binary outcomes required to distinguish eight alternatives.
    assert ceil(log2(8))==3

    # Markov closure: simply knowing how many v and r are present is not
    # enough in Eik's chosen parity response rule.
    a=(1,0,0,0)+(1,1,0,0)
    b=(0,0,1,0)+(1,1,0,0)
    assert q(a)==q(b)==(1,2)
    assert q(law(a,EIK_PARITY_MASK))==(1,2)
    assert q(law(b,EIK_PARITY_MASK))==(3,2)
    # Pairing one next response restores closure in this involutive toy
    # law, even when the two-count projection itself is NOT closed.
    eik_closed,_=min_closed_refinement(EIK_PARITY_MASK)
    assert 25<eik_closed<=35

    # The fully anonymous world is fixed under all S4 relabelings.
    assert point_fixed_under_group(ALL_ZERO)
    fixed=[s for s in STATES if point_fixed_under_group(s)]
    assert len(fixed)==4
    one_hot=[s for s in STATES if s[N:]==R0 and sum(s[:N])==1]
    two_hot=[s for s in STATES if s[N:]==R0 and sum(s[:N])==2]
    assert len(one_hot)==4 and len(two_hot)==6
    assert all(not point_fixed_under_group(s) for s in one_hot)
    # Group stabilizer: deterministic equivariant map F of fixed s0 must
    # have fixed F(s0); one-hot is not invariant under S4.
    impossible_singleton=all(not point_fixed_under_group(s) for s in one_hot)
    assert impossible_singleton

    # An equivariant stochastic kernel CAN have random one-/two-hot
    # realizations. Different alpha remain equally symmetric.
    alpha_tests={}
    for alpha in (Fraction(0),Fraction(1,4),Fraction(1,2),
                  Fraction(3,4),Fraction(1)):
        masses={s:stochastic_weight(s,alpha) for s in STATES}
        assert sum(masses.values())==1
        for s in STATES:
            for p in PERMS:
                assert masses[s]==masses[relabel(s,p)]
        support=sum(1 for v in masses.values() if v!=0)
        alpha_tests[str(alpha)]={
            "nonzero_outcomes":support,
            "P_one_participant":str(sum(masses[s] for s in one_hot)),
            "P_two_participants":str(sum(masses[s] for s in two_hot)),
        }

    # A different deterministic equivariant law can create ALL FOUR
    # visible participants from the homogeneous state without naming a
    # preferred carrier: this is not forbidden by symmetry.
    def uniform_flip(s):
        return tuple(1-x for x in s[:N])+s[N:]
    assert uniform_flip(ALL_ZERO)==R1+R0
    assert all(uniform_flip(uniform_flip(s))==s for s in STATES)
    assert all(uniform_flip(relabel(s,p))==relabel(uniform_flip(s),p)
               for s in STATES for p in PERMS)

    # A one-hot reservoir is a present asymmetry; local S4-covariant
    # visible activation selects EXACTLY that carrier, rather than
    # importing a privileged name through the mathematical label.
    one_hot_seed=(1,0,0,0)
    seed=V0+one_hot_seed
    seed_born=law(seed,1)
    assert seed_born[:N]==one_hot_seed
    assert all(law(relabel(seed,p),1)==relabel(seed_born,p) for p in PERMS)

    result={
      "classification":"REP/DER/DEM/NEG. No verified GR/QM/SM or actual event selector generated.",
      "source":"Eik R39 scale_relative_participant_birth.py, verified distinct follow-up",
      "fine_states":len(STATES),"anonymous_permutation_orbits":35,
      "full_equivariance_checks_all_16_laws":all_checks,
      "all_16_laws_are_bijective_involutions":True,
      "all_16_laws_distinct_on_anonymous_quotient":True,
      "full_macro_birth_and_death_compatible_laws":len(full_birth),
      "masks_of_birth_compatible_laws":full_birth,
      "chosen_example_eik_parity":per_law[str(EIK_PARITY_MASK)],
      "chosen_alternative_majority":per_law[str(MAJORITY_MASK)],
      "minimum_physically_prepared_source_probes_to_identify_eight_laws":3,
      "information_lower_bound_bits":3,
      "two_count_macro_closure_failure_witness":{
          "input_a":list(a),"input_b":list(b),
          "same_initial_observations":q(a),
          "different_later_observations":[q(law(a,EIK_PARITY_MASK)),
                                           q(law(b,EIK_PARITY_MASK))],
          "eik_model_minimum_closed_count_probe_classes":eik_closed,
        },
      "symmetry_stabilizer_no_go":{
          "fully_symmetric_initial_state":list(ALL_ZERO),
          "S4_fixed_fine_states":len(fixed),
          "one_visible_participant_outputs":len(one_hot),
          "one_visible_participant_is_not_symmetry_fixed":True,
          "deterministic_equivariant_one_hot_birth_from_fully_homogeneous_state_impossible":True,
          "simultaneous_four_birth_permitted":True
        },
      "equivariant_stochastic_selector_parameter_not_determined_by_symmetry":alpha_tests,
      "present_one_hot_reservoir_as_causal_symmetry_breaker":{
          "initial_visible_count":0,
          "initial_reservoir_seed_count":1,
          "after_visible_count":sum(seed_born[:N]),
          "label_equivariant":True,
        },
      "limits":[
         "Fixed K4 of four carriers and binary reservoirs were pre-given.",
         "The family of 16 gate functions is an investigator-chosen REP.",
         "Reversible and S4-equivariant does not automatically select a physical JA event.",
         "All four full-birth transitions have actual r=1111 in the current physical state.",
         "The stochastic alpha families are mathematical symmetry-allowed kernels, not a quantum Born rule.",
         "The choice among many permitted laws needs additional physically discriminating structure, observed source law or a justified event-selection principle.",
         "Analytic q(v_count,r_count) is not an installed physical sensor.",
      ]
    }
    print(json.dumps(result,sort_keys=True,indent=2,ensure_ascii=False))
    print("R47 ALL INDIVIDUATION EVENT-SELECTION NO-GO CHECKS PASS")


if __name__=="__main__":
    audit()
