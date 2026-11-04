#!/usr/bin/env python3
"""Kime R11 — an unstable repeated readout can be a genuine transient.

GTRCM P1a/P5 (Martin): a distinction does not require prolonged persistence.
Finite constructed Boolean REP, not physical Gaia/biology proof.
"""
from itertools import product

PREPS=tuple(product((0,1),repeat=3))

def channel(state, phase):
    a,b,c=state
    return a ^ b ^ c ^ phase

def downstream(state, phase, connected=True):
    """A one-contact downstream bit; resets afterward, so need not persist."""
    return channel(state,phase) if connected else 0

def stable_filter(state):
    values=tuple(channel(state,t%2) for t in range(4))
    return len(set(values))==1

def main():
    # Under R10's constant-preparation stability protocol, EVERY physically
    # responding channel is deferred; it alternates with a contact phase.
    deferred=[s for s in PREPS if not stable_filter(s)]
    assert len(deferred)==8
    # Once phase (as a physical comparison) is available, the changing
    # channel is fully regular and delivers an independent composite
    # distinction relative to the base-only a channel.
    phase_corrected={
        (a,channel((a,b,c),phase)^phase)
        for a,b,c in PREPS for phase in (0,1)
    }
    assert len(phase_corrected)==4

    # All 8 state preparations: the phase perturbation does cause a real
    # downstream response DIFFERENCE, even though the channel was classified
    # 'unstable' by the earlier comparator.
    genuine=0
    for state in PREPS:
        out0=downstream(state,0,connected=True)
        out1=downstream(state,1,connected=True)
        assert out0 != out1
        genuine+=1
        # Negative control: disconnect the contact; consequence vanishes.
        assert downstream(state,0,False)==downstream(state,1,False)==0

    # A pulse can appear and disappear within two operations.
    # Persistence is not an admission criterion for P1a individuation.
    s=(0,0,0)
    one_shot=(downstream(s,0),downstream(s,1),downstream(s,0))
    assert one_shot==(0,1,0)

    print("unstable under fixed-state repeat comparator:",len(deferred),"/8")
    print("physically causally distinguishable phase interventions:",genuine,"/8")
    print("with phase reference, accessible distinctions vs base alone: 4 vs 2")
    print("broken contact negative control: 8/8 PASS")
    print("one-shot downstream response:",one_shot)
    print("NEG: rejection as 'unstable' is not physical NEI; comparator may be wrong")
    print("LIMIT: phase/contact and state carriers are prechosen, not generated")
if __name__=="__main__":
    main()
