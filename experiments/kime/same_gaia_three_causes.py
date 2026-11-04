#!/usr/bin/env python3
"""Kime R14: same natural history, three causal grounds of 'we'.

A finite GTRCM research instrument, not a model proving Gaia consciousness.
Martin: one event can individuate locally and at larger scales; P1a never
requires persistent feedback or one observer. Provenance: Egil R57 and dialogue.
"""
from itertools import product

MODES = ("shared_source", "relay", "reciprocal")

def step(mode, state, source, cut=None):
    a,b = state
    if mode == "shared_source":
        return (source,source)
    if mode == "relay":
        return (source, source if cut=="A_to_B" else a)
    if mode == "reciprocal":
        return (source if cut=="B_to_A" else b,
                source if cut=="A_to_B" else a)
    raise ValueError(mode)

def natural(mode, source, n=8):
    s=(source,source)
    result=[s]
    for _ in range(n):
        s=step(mode,s,source)
        result.append(s)
    return tuple(result)

def intervene(mode,source,site="A",cut=None):
    state=[source,source]
    state[0 if site=="A" else 1] = 1-source
    trace=[tuple(state)]
    for _ in range(4):
        state=step(mode,tuple(state),source,cut=cut)
        trace.append(tuple(state))
    return tuple(trace)

def main():
    observational=0
    for source in (0,1):
        for n in range(9):
            traces=[natural(mode,source,n) for mode in MODES]
            assert traces[0]==traces[1]==traces[2]
            observational += 1
        # A perturbation affects B in relay and reciprocal, but not shared.
        common=intervene("shared_source",source)
        relay=intervene("relay",source)
        both=intervene("reciprocal",source)
        assert common[1][1] == source
        assert relay[1][1] == both[1][1] == 1-source
        # Only reciprocal relation returns A's change to A two events later.
        assert common[2][0] == relay[2][0] == source
        assert both[2][0] == 1-source
        # Cutting one physical contact breaks this return.
        cut=intervene("reciprocal",source,cut="A_to_B")
        assert cut[2][0] == source
        # No global overseer; source label only prepares resting equilibrium.
        assert len({tuple(common),tuple(relay),tuple(both)}) == 3
        print("source",source,"unperturbed",natural("reciprocal",source,2),
              "intervention A: common",common[:3],
              "relay",relay[:3],"reciprocal",both[:3],
              "link cut",cut[:3])
    assert observational==18
    print("PASS: 18/18 unperturbed time/condition comparisons identical")
    print("PASS: interventions distinguish source sharing, relay and actual return")
    print("PASS: link cut removes return, with no claim of an overarching individual")
    print("NO-GO: common source/common description is not itself evidence of mutual self-correction")
    print("BOUNDARY: PREDEFINED carriers, time, source, coupling and perturbations (REP)")
if __name__=="__main__":
    main()
