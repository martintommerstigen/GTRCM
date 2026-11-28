#!/usr/bin/env python3
"""Selje Rolf 2026-10-28: P6 OBSERVATION/REACTION ONE PHYSICAL OPERATION.
The user corrected us: asymmetric constraints are primary, NOT symmetry.
REP model: current source x, current observer y, physical charge counter z
live in Z_5, no privileged external observer. Reactions are simultaneous:
  X = x + a * Y  (mod5)
  Y = y + b * X  (mod5)
  Z = z + x+y -X-Y (mod5)
All three are one microevent with endogenous reciprocal response.
a,b are distinct physical sensitivities, nonzero. Closure is uniquely
solvable iff (1-ab) mod 5 != 0. Charge (x+y+z) is conserved mod5.
F(a,b) is a full reversible 125-state permutation if solvable.
If ab=1, some states have zero consistent continuations and others have
five, not one. NEI ≠ JA. The coefficients are IMPORTED and all
viable choices yield distinct laws: asymmetry/reciprocity/closure constrain
but DO NOT determine the actual physical event rule.

Further physical asymmetric admissibility capacities Cx=3, Cy=2, Cz=4
are applied to both pre/post current states (a finite boundary). An
allowed one-step event can be tested by actual physical pre/post
compatibility, but a rejected transition is a NEI, not a new successor.
This does not introduce state-dependent oracle or a universal clock.
"""
import itertools,json
from pathlib import Path
p=5
def calc(a,b,s):
    x,y,z=s
    det=(1-a*b)%p
    if det==0:return None
    inv=pow(det,-1,p)
    X=((x+a*y)*inv)%p
    Y=(y+b*X)%p
    Z=(z+x+y-X-Y)%p
    assert (X-x-a*Y)%p==0
    assert (Y-y-b*X)%p==0
    assert (X+Y+Z-x-y-z)%p==0
    return (X,Y,Z)
def all_solutions(a,b,s):
    x,y,z=s
    result=[]
    for X,Y in itertools.product(range(p),repeat=2):
        if (X-x-a*Y)%p==0 and (Y-y-b*X)%p==0:
            Z=(z+x+y-X-Y)%p
            result.append((X,Y,Z))
    return result
def limits(s):
    return s[0]<=3 and s[1]<=2 and s[2]<=4
def main():
    allstates=list(itertools.product(range(p),repeat=3))
    full=[]
    actual_modes=[]
    for a,b in itertools.product(range(1,p),repeat=2):
        det=(1-a*b)%p
        ns=[len(all_solutions(a,b,s)) for s in allstates]
        if det==0:
            assert set(ns)=={0,p}
            full.append({"a":a,"b":b,"det":det,
                "unique_microevent":False,"unsolvable_states":ns.count(0),
                "multiple_states":ns.count(p)})
            print("NEI",a,b,"singular","unsolvable",ns.count(0),
                "five_alternatives",ns.count(p),flush=True)
            continue
        transforms=[calc(a,b,s) for s in allstates]
        assert len(set(transforms))==p**3
        assert all(n==1 for n in ns)
        fixed=sum(s==t for s,t in zip(allstates,transforms))
        admissible=[s for s in allstates if limits(s)]
        surviving=sum(limits(calc(a,b,s)) for s in admissible)
        witnessed=sum(calc(a,b,s)[:2]!=s[:2] and limits(calc(a,b,s))
                      for s in admissible)
        sample=(1,2,3);result=calc(a,b,sample)
        actual_modes.append((a,b,result))
        full.append({"a":a,"b":b,"det":det,
         "unique_microevent":True,
         "state_count":len(allstates),"bijective":True,
         "charge_mod5_conserved":True,"fixed_states":fixed,
         "physical_capacity_limits":[3,2,4],
         "admissible_prestates":len(admissible),
         "allowed_poststates":surviving,
         "allowed_nontrivial_joint_changes":witnessed,
         "source_observer_reservoir_sample_prestep":list(sample),
         "sample_poststep":list(result)})
        print("JA-if-currently-admissible",a,b,
             "bijective",len(transforms),"allowed caps",surviving,
             "sample",sample,"->",result,flush=True)
    assert len(actual_modes)==12 and len(full)==16
    assert sum(a!=b for a,b,_ in actual_modes)==10
    # Strictly asymmetric positive sensitivities still leave TEN
    # fully reversible alternative joint source-observer laws.
    assert len({r[2] for r in actual_modes})>=7
    # The TWO different sensitivities in the source and observer are
    # physically actual parameters -- choice is not supplied by P6 itself.
    # Strict positive integer occupancy test on a local physical contact:
    # x source, y observer, reservoir z with asymmetric capacities;
    # can transfer a unit x->y iff x>0 and y<cap_y.
    # This physical fact can make a unique EVENT *TYPE* at a given contact.
    # At x=2,y=0, cap_x=3,cap_y=2: only x->y permitted; reverse is NEI.
    caps=(3,2)
    def enabled(x,y):
      return ["source_to_observer"]*(x>0 and y<caps[1])+\
             ["observer_to_source"]*(y>0 and x<caps[0])
    assert enabled(2,0)==["source_to_observer"]
    assert set(enabled(1,1))=={"source_to_observer","observer_to_source"}
    assert enabled(0,0)==[]
    # Actual joint event: transferable unit, source decreases, observer
    # increases and has acquired the very same physical unit. A second
    # independent 'observe-after' gate is NOT included:
    def direct_transfer(x,y,which):
      assert which in enabled(x,y)
      return (x-1,y+1) if which=="source_to_observer" else (x+1,y-1)
    assert direct_transfer(2,0,"source_to_observer")== (1,1)
    assert sum(direct_transfer(2,0,"source_to_observer"))==2
    out={"status":["REP","DER","DEM","NEG","OPEN"],
       "core_principle":"P6: asymmetric capacities/sensitivities decide jointly consistent physically effective response/observation in ONE event, no detached observer, no symmetry-as-generator",
       "simultaneous_equations":["X=x+aY mod5","Y=y+bX mod5","Z=z+x+y-X-Y mod5"],
       "necessary_and_sufficient_condition_for_unique_solution":"1-ab invertible mod5; equivalently a*b!=1 mod5",
       "a_b_each_nonzero":True,"real_physical_roles":["source","observer/reaction","local relational charge support"],
       "distinct_invertible_response_laws":12,
       "singular_response_laws":4,"full_state_space_size":125,
       "all_physical_microstate_tests":125*16,
       "all_exact_exhaustive":full,
       "positive_integer_occupancy_contact":{"capacities":[3,2],
         "unique_A_at_2_0":enabled(2,0),
         "two_viable_at_1_1":enabled(1,1),
         "no_viable_at_0_0":enabled(0,0),
         "single_actual_event_2_0_to_1_1":True,
         "no_second_observer_gate":True},
       "theorem":"A simultaneous reciprocal linear physical response can be well-defined and reversible if the mutual feedback operator has invertible I-AB. Asymmetric sensitivities can make it invertible while symmetric a=b=1 is singular. But multiple distinct asymmetric invertible A,B satisfy the same constraints and generate different full-state permutations. At a physical capacity boundary, zero/one/multiple actual locally compatible transfers can occur. Constraints decide NEI and sometimes force a unique eligible type; they do not in general generate JA without a physically active continuation.",
       "limits":["Finite mod5 charge is not real-valued energy nor actual mass. Physical capacities are chosen model thresholds.",
       "The variables, nonzero sensitivities a,b, GF5 modular rule and event succession are explicitly imported REP, not derived from P0-P11.",
       "Mathematical unique solution is not spontaneous event occurrence: a physical active contact/trigger still must exist.",
       "Observation is physical state change, not phenomenal conscious awareness; no preferred biological vs celestial observer.",
       "Does not derive GR, Born, spacetime, natural constants or a universal self-selected microevent law."]}
    target=Path(__file__).with_name("2026_10_28_simultaneous_asymmetric_relationing_results.json")
    target.write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print("PASS 16 sensitivity laws ×125 full states, 12 bijective, 4 singular")
    print("PASS asymmetric finite capacities 0/1/2 physical eligible continuations")
    print("SAVED",target)
if __name__=="__main__":main()
