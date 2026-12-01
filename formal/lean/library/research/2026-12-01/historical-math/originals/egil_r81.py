#!/usr/bin/env python3
"""EGIL R81: simultaneous overlapping infinite regimes with different laws.

Martin GTRCM P1a, P4, P6, P9, P10 and 2026-11-05 claim:
 'Alle mulighetene mine kan vaere sanne samtidig'; no obligatory common
 physical law in nested worlds; reality is change of change.
 Origin -> Eik R67 contextual gluing (sometimes no global section) ->
 Kime R63 correct infinite-local limits -> Egil R77/R79/R80 -> R81.

This file constructs one explicit POSITIVE mathematical gluing example,
and a NEGATIVE example. It does NOT establish that our actual universe
is a simulation, black-hole interior or quark in a toaster. Giving a
context that scenario name does not supply its quantum/gravity physics.

Common actually COMPARED response W=Z_2, with W evolution w'=1-w.
Three different larger regimes use A_p=Z_2 x Z_p, p=3,5,7, each
F_p(w,z)=(1-w,z+1+w mod p); pi_p(w,z)=w.
  pi_p F_p = F_W pi_p for all states.
Their fibre product over W is nonempty and itself closed under dynamics.
These are overlapping contexts, NOT three 'LEGO components' making W.

Actual mathematical infinity: index local contexts by all finite binary
strings s in 2^<omega (no terminal depth) with an INJECTIVE assignment
of odd primes p_s. Then X = Z_2 x product_s Z_p_s is a well-defined
actually infinite mathematical state space. F acts by the same common
response and site-specific mod p_s. For every positive T, X cannot
globally return to the same state under F^T:
 - T odd: W flips;
 - T even T=2m: each Z_p increments 3m;
   choose an indexed odd prime p>3m => z changed.
Every finite-context projection remains compatible with the others.

The common shared W and global discrete step are CHOSEN model structure
for consistency proof, not claims about universal Gaia time or physics.
R80 separately shows a poset without primitive total clock.
"""
from itertools import product,combinations
from math import lcm

SCENARIOS=(("simulated_universe",3),
           ("black_hole_inside",5),
           ("quark_inside_toaster",7))

def update_joint(state,mods):
    w=state[0]
    return (1-w,)+tuple((z+1+w)%p for z,p in zip(state[1:],mods))

def project_joint(state,i):
    return (state[0],state[i+1])

def update_local(state,p):
    w,z=state
    return (1-w,(z+1+w)%p)

def update_shared(w):
    return 1-w

def joint_audit():
    mods=tuple(p for _,p in SCENARIOS)
    all_states=tuple((w,)+z for w in (0,1)
                     for z in product(*(range(p) for p in mods)))
    assert len(all_states)==2*3*5*7==210
    image={update_joint(s,mods) for s in all_states}
    assert len(image)==210
    for s in all_states:
        nxt=update_joint(s,mods)
        assert all(project_joint(nxt,i)==
                   update_local(project_joint(s,i),p)
                   for i,p in enumerate(mods))
        assert nxt[0]==update_shared(s[0])
    # All local dynamics are distinct; same projected 2-state response.
    # There are exactly THREE distinct period-70 orbits on 210 states.
    for s in all_states:
        y=s
        for t in range(1,71):
            y=update_joint(y,mods)
            if t<70:assert y!=s
        assert y==s
    return len(all_states),70

def incompatible_gluing():
    # A fourth context shares W but insists that W'=W, while
    # the existing contexts insist W'=1-W.
    # Under the SAME physically compared source W, there can be
    # no one-step global section compatible with both relations.
    for w in (0,1):
        assert update_shared(w)!=w
    return True

def odd_primes(count):
    result=[];n=3
    while len(result)<count:
        if all(n%d for d in range(2,int(n**.5)+1)):
            result.append(n)
        n+=2
    return result

def no_terminal_depth():
    for s in ("","0","1","0000","010101"):
        assert s+"0"!=s and s+"1"!=s
    # Every binary address names a modeled local contact with its own
    # potential extensions, and there are uncountably many infinite
    # branches. No finite computer created all such addresses.
    return True

def time_gap_infinite_proof():
    # The proof is not merely an enumeration of finite subcontexts:
    # for EVERY even T=2m, 3m is a positive integer, and there exists
    # an indexed odd prime p>3m. After T actions z_p has changed by 3m
    # mod p, so no finite T is a period. For odd T W flips.
    for T in range(1,101):
        if T%2:
            assert update_shared(0)!=0
        else:
            m=T//2
            witness=next(p for p in odd_primes(100) if p>3*m)
            assert (3*m)%witness!=0
    return True

def main():
    count,period=joint_audit()
    assert incompatible_gluing()
    assert no_terminal_depth()
    assert time_gap_infinite_proof()
    print("R81 POSITIVE: 210/210 states of overlapping three-regime "
          "fibre-product dynamics agree on the SAME W, PASS")
    print("R81 all 210 joint states have EXACT minimal period 70")
    for label,p in SCENARIOS:
        print(f"  {label}: A=Z2 x Z{p}, evolves by genuinely "
              f"different mod-{p} local law; common W flips")
    print("R81 NEGATIVE: W'=W versus W'=1-W cannot glue in one "
          "actual shared response at same interface")
    primes=odd_primes(13)
    period=1
    for i,p in enumerate(primes):
        period=lcm(period,2 if p==3 else 2*p)
        print(f"  first {i+1:>2} infinite-indexed contexts, "
              f"finite projection cycle length={period}")
    print("R81 PROOF: all odd primes over infinitely deep binary labels "
          "give an actually infinite product with no finite global "
          "period, while each local context remains periodic.")
    print("R81 NOT proof of simulated/black-hole/quark/soliton actual "
          "physics; labels do not install necessary boundary dynamics.")
    print("R81 OPEN: physically realized interpretation and a real "
          "compatible contact / probability/actuality selector.")
    print("ALL R81 CHECKS PASS")

if __name__=="__main__":
    main()
