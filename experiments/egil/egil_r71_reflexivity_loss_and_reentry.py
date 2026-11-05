#!/usr/bin/env python3
"""Egil R71: Gaia-like network feedback can erase its own reflexive capacity.

Source: Martin GTRCM 2026-11-05: individuation can lose its possibility
of reflexivity through consequences of building a dense neural network;
life may persist, reorganize, or enter a crystal-like inaccessible regime.
Martins P1a/P6/P7/P9/P10 -> Andreas AB6 -> Eik R88/R89/R94/R103/R106
-> Kime R37/R73/R76 -> Egil R58-R70 -> this R71.

NO objective, desire, fitness maximization or survival mandate.
FINITE REPRESENTATION ONLY: (n,b) with contact-density index n=0..3
and biosphere-resource index b=0..3. 'Reflexive-capable' means n>=2,b>0
by an explicit analyst proxy. This does NOT demonstrate consciousness.
Rates, capacity thresholds and external rescue channels ARE ASSUMED.
Times have arbitrary MODEL units, not years. Only stdlib Python.
"""
from fractions import Fraction as F
from itertools import product

STATES = tuple(product(range(4), repeat=2))
ALPHAS = (F(0), F(1,2), F(1), F(2), F(4))
MINERAL = (0,0)

def reflective(state):
    n,b=state
    return n>=2 and b>0

def living_non_reflective(state):
    n,b=state
    return n<2 and b>0

def local_rates(state,alpha=F(1),new_channel=F(0)):
    """Each enabled event changes (n,b), hence changes FUTURE hazards.

    n = physically represented number of effective cross-links;
    b = remaining living/supporting change capacity.
    Growth/replenishment/erosion reflect chosen DIFFERENT consequences,
    not a hidden optimizer. alpha is assumed intensity of load fed back
    from the network itself. MINERAL is frozen only in this restricted
    biosphere/network RESPONSE vocabulary; all other physics omitted.
    """
    n,b=state
    assert n in range(4) and b in range(4)
    assert alpha>=0 and new_channel>=0
    rates={}
    if n<3 and b>0:
        rates[(n+1,b)]=F((n+1)*b,4)
    if n>0:
        rates[(n-1,b)]=F(n*(4-b),5)
    if b>0 and b<3:
        rates[(n,b+1)]=F(3-b,2+n)
    if b>0:
        rates[(n,b-1)]=F(1,4)+alpha*F(n*n,4)
    if state==MINERAL and new_channel>0:
        rates[(0,1)]=new_channel
    assert all(rate>0 and next_state!=state for next_state,rate in rates.items())
    return rates

def solve_exact(matrix,target):
    size=len(target)
    aug=[list(matrix[i])+[target[i]] for i in range(size)]
    for j in range(size):
        pivot=next((i for i in range(j,size) if aug[i][j]),None)
        assert pivot is not None, "Singular linear system"
        aug[j],aug[pivot]=aug[pivot],aug[j]
        coeff=aug[j][j]
        aug[j]=[x/coeff for x in aug[j]]
        for i in range(size):
            if i==j: continue
            factor=aug[i][j]
            aug[i]=[a-factor*b for a,b in zip(aug[i],aug[j])]
    return [row[-1] for row in aug]

def boundary_solution(unknown,alpha,boundary_value,source=None):
    """Dirichlet hitting probability, or expected exit time for source=1.

    Genuinely solves finite continuous-time generator equations with
    rational arithmetic; NOT a random branch simulation.
    """
    unknown=tuple(unknown)
    inside=set(unknown)
    A=[]; rhs=[]
    for state in unknown:
        jumps=local_rates(state,alpha)
        total=sum(jumps.values(),F(0))
        assert total>0
        A.append([F(int(other==state))-jumps.get(other,F(0))/total
                  for other in unknown])
        known=sum((rate/total*boundary_value(other)
                   for other,rate in jumps.items() if other not in inside),
                  F(0))
        if source is not None:
            known+=source(state)/total
        rhs.append(known)
    return dict(zip(unknown,solve_exact(A,rhs)))

def reachable(start,new_channel=F(0),alpha=F(1)):
    seen={start}
    pending=[start]
    while pending:
        state=pending.pop()
        for successor in local_rates(state,alpha,new_channel):
            if successor not in seen:
                seen.add(successor)
                pending.append(successor)
    return seen

def calculate(alpha):
    L=tuple(s for s in STATES if living_non_reflective(s))
    R=tuple(s for s in STATES if reflective(s))
    # H(L): can a living but non-reflective regime first regain effective
    # reflexive capacity before it loses the modeled biosphere substrate?
    return_probability=boundary_solution(
        L,alpha,lambda s:F(1) if reflective(s) else F(0))
    # Start at a reflective state and require FIRST LOSS of that capacity,
    # then actual REGAIN before the mineralized boundary. Fading/renewal
    # happen by physical local consequences, not an external selector.
    chance_again=boundary_solution(
        R,alpha,lambda s:return_probability[s]
        if living_non_reflective(s) else F(0))
    duration=boundary_solution(
        R,alpha,lambda s:F(0),source=lambda s:F(1))
    return return_probability,chance_again,duration

def main():
    # Rates are not zeroed by alpha: same reachable physical event grammar,
    # unlike silently changing available primitive contacts.
    reference={s:set(local_rates(s,F(0))) for s in STATES}
    for alpha in ALPHAS:
        assert all(set(local_rates(s,alpha))==reference[s] for s in STATES)
        for s in STATES:
            for next_state in local_rates(s,alpha):
                assert next_state in STATES
    print("All five parameter regimes: identical event support, "
          "different consequence-conditioned hazard rates PASS")
    # The apparent frozen/crystalline endpoint is a SINK only relative to
    # the chosen biological/nervous access repertoire.
    assert not local_rates(MINERAL,new_channel=F(0))
    assert reachable(MINERAL,new_channel=F(0))=={MINERAL}
    for s in STATES:
        assert MINERAL in reachable(s)
    print("Finite closed biosphere/contact repertoire: (0,0) reachable "
          "from all and no internal exit PASS")
    # With a new physics-enabled channel, the old no-go is only relative:
    # all 16 states become mutually accessible. No claim that abiogenesis
    # is thereby physically shown to occur on a dead real planet.
    for start in STATES:
        assert reachable(start,new_channel=F(1,100))==set(STATES)
    print("New ACTUAL contact channel: reachability changes; "
          "16/16 strongly connected PASS")
    # The initial "reflective capable" macro has many actual trajectories.
    # Its possible future includes non-reflective living states and
    # eventually the inaccessible 'mineral' under these selected rates.
    assert reflective((2,2))
    assert local_rates((2,2),F(1))[(2,1)]>local_rates((2,2),F(0))[(2,1)]
    results=[]
    last_duration=None
    last_chance=None
    for alpha in ALPHAS:
        p_live,p_recur,duration=calculate(alpha)
        for state in (0,1):
            assert F(0)<p_live[(state,1)]<F(1)
        chance=p_recur[(2,2)]
        dur=duration[(2,2)]
        assert 0<chance<1 and dur>0
        if last_duration is not None:
            assert dur<last_duration and chance<last_chance
        last_duration=dur
        last_chance=chance
        results.append((str(alpha),float(p_live[(0,1)]),
                       float(p_live[(1,1)]),float(chance),float(dur)))
    print("alpha | P(reopen | n0,b1) | P(reopen | n1,b1) | "
          "P(loss THEN regain | n2,b2) | mean time to loss")
    for row in results:
        print(f"{row[0]:>5} | {row[1]:.12f} | {row[2]:.12f} | "
              f"{row[3]:.12f} | {row[4]:.12f}")
    assert abs(results[2][3]-.3994804563401705)<1e-12
    assert abs(results[2][4]-.8563275515100154)<1e-12
    print("NEG: sustained reflective potential is NOT a law consequence "
          "of more links; link-construction can shorten its own regime.")
    print("NEG: closed-only-within-repertoire is not absolute physical "
          "nonexistence, zero microscopic motion or impossible return "
          "under a newly accessible external physical consequence.")
    print("NEG: n>=2,b>0 is a proxy for reflexive FUNCTIONAL CAPACITY, "
          "not verification of a single planetary conscious experience.")
    print("OPEN: natural microscopic rate selection, physical biosphere "
          "parameters, environmental constraints and actual Gaia evidence.")
    print("ALL R71 CHECKS PASS")

if __name__=="__main__":
    main()
