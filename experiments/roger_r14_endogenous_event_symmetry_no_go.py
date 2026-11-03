#!/usr/bin/env python3
"""Roger R14 — no single event from a fully symmetric physically closed state.

A finite group-equivariant selection theorem illustrated by COMPLETE exhaustive
checks, including physically internal memory and reversible updates.
This is standard group-action mathematics (REP/DER/DEM/NEG), not a
new fundamental GTRCM microevent law.
"""
from itertools import permutations, product
from fractions import Fraction
import json

STATES=("U","L","R")       # U: completely symmetric physical current state.
EVENTS=("left","right","both","none")
MEMORIES=(0,1)             # Memory clock is a physically embedded register.
STATES_MEM=tuple(product(STATES,MEMORIES))

def swap_state(x):
    return {"U":"U","L":"R","R":"L"}[x]

def swap_event(e):
    return {"left":"right","right":"left","both":"both","none":"none"}[e]

def swap_memstate(x):
    return swap_state(x[0]),x[1]

def eq_maps(domain,codomain,domain_action,codomain_action):
    for output in product(codomain,repeat=len(domain)):
        f=dict(zip(domain,output))
        if all(f[domain_action(x)]==codomain_action(f[x]) for x in domain):
            yield f

def permutations_equivariant(domain,action):
    for image in permutations(domain):
        f=dict(zip(domain,image))
        if all(f[action(x)]==action(f[x]) for x in domain):
            yield f

def all_integer_symmetric_distributions(N):
    """Distribution p with N weighted ticks, p(left)=p(right)."""
    out=[]
    for l in range(N//2+1):
        for b in range(N-2*l+1):
            n=N-2*l-b
            out.append((l,l,b,n))
    return out

def ternary_action(x):
    if x=="U":return "U"
    return "E"+str((int(x[1])+1)%3)
def ternary_event_action(x):
    if x in ("all","none"):return x
    return "e"+str((int(x[1])+1)%3)

def main():
    # Deterministic equivariant selectors: symmetric input cannot choose
    # an asymmetric singleton event. BOTH/NONE are invariant.
    fs=list(eq_maps(STATES,EVENTS,swap_state,swap_event))
    assert len(fs)==8                     # 2 fixed choices * 4 for L
    assert {f["U"] for f in fs}=={"both","none"}
    assert not any(f["U"] in {"left","right"} for f in fs)
    # If physical rules force exactly ONE site event, there is NO
    # total equivariant deterministic f: X -> {left,right}.
    assert len(list(eq_maps(STATES,("left","right"),swap_state,swap_event)))==0

    # A symmetry-breaking physical bit carries the asymmetry; equivariance
    # is restored because under relabelling BOTH the bit and event flip.
    assert sum(f["L"]=="left" and f["R"]=="right" for f in fs)==2
    # No full-world deterministic, equivariant dynamical step (including
    # physically embedded clock bits) can turn U into L/R.
    eq_perms=list(permutations_equivariant(STATES_MEM,swap_memstate))
    assert len(eq_perms)==16              # 2! * 2! * 2^2
    invariant=set(x for x in STATES_MEM if swap_memstate(x)==x)
    assert invariant=={("U",0),("U",1)}
    for F in eq_perms:
        assert all(F[x] in invariant for x in invariant)
        # Repeated reversible updates cannot escape symmetric microstates.
        for x in invariant:
            z=x
            for _ in range(20):
                z=F[z]
                assert z in invariant
    assert len(list(permutations_equivariant(STATES,swap_state)))==2
    # No need for reversibility; any equivariant update maps fixed points
    # into fixed points.
    all_dynamical=list(eq_maps(STATES,STATES,swap_state,swap_state))
    assert len(all_dynamical)==3
    assert all(F["U"]=="U" for F in all_dynamical)

    # A stochastic, symmetry-covariant kernel CAN select an asymmetric
    # singleton in each individual outcome, with symmetric ensemble.
    z2_distributions=all_integer_symmetric_distributions(6)
    assert len(z2_distributions)==16
    exactly_one=[d for d in z2_distributions if d[2]==d[3]==0]
    assert exactly_one==[(3,3,0,0)]
    assert [Fraction(z,6) for z in exactly_one[0]]==[
        Fraction(1,2),Fraction(1,2),Fraction(0),Fraction(0)]
    # But the Markov sampling rule IS an additional assumption.

    # Repeat for rotation group C3. The same result is not a special
    # accident of reflection / binary bits.
    ternary_states=("U","E0","E1","E2")
    ternary_events=("e0","e1","e2","all","none")
    fs3=list(eq_maps(ternary_states,ternary_events,
                    ternary_action,ternary_event_action))
    assert len(fs3)==10                  # 2 invariant choices * 5 orbit choices
    assert {f["U"] for f in fs3}=={"all","none"}
    assert not list(eq_maps(ternary_states,("e0","e1","e2"),
                            ternary_action,ternary_event_action))
    # All C3-invariant rational kernels with denominator 6 for U.
    dist3=[]
    for a in range(3):
        for b in range(7-3*a):
            n=6-3*a-b
            dist3.append((a,a,a,b,n))
    assert len(dist3)==12
    exactly_one3=[d for d in dist3 if d[3]==d[4]==0]
    assert exactly_one3==[(2,2,2,0,0)]
    assert [Fraction(x,6) for x in exactly_one3[0]]==[
        Fraction(1,3)]*3+[Fraction(0)]*2

    result={
        "status":"REP/DER/DEM/NEG; known group-equivariant fixed-point theorem",
        "Z2_domain_states":len(STATES),
        "Z2_all_raw_deterministic_maps":len(EVENTS)**len(STATES),
        "Z2_equivariant_deterministic_selectors":len(fs),
        "Z2_at_symmetric_state_only":["both","none"],
        "Z2_exactly_one_deterministic_choices":0,
        "Z2_equivariant_reversible_6_state_dynamics_with_memory":len(eq_perms),
        "Z2_any_of_16_reversible_dynamics_can_break_symmetric_state":False,
        "Z2_equivariant_state_maps_not_required_bijective":len(all_dynamical),
        "Z2_symmetric_random_unique_event":[str(Fraction(1,2))]*2,
        "C3_equivariant_deterministic_selectors":len(fs3),
        "C3_exactly_one_deterministic_choices":0,
        "C3_symmetric_random_unique_event":[str(Fraction(1,3))]*3,
        "interpretation":"Source+instrument+memory inside whole state do not bypass a deterministic equivariant unique-event no-go at a symmetry-fixed physical state. Need a real asymmetry, stochastic choice, joint symmetric event or no event.",
        "not_generated":"the stochastic distribution, origin of asymmetric physical memory, whether world has exact symmetries, physical local event constraints"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R14 ALL EXACT SYMMETRY CHECKS PASS")
if __name__=="__main__":
    main()
