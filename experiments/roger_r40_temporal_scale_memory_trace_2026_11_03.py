#!/usr/bin/env python3
"""Roger R40 — NO absolute temporal grain: an embedded observer can store
a physical trace of source dynamics that vanish at a coarser sample cadence.

Use the SAME selected 2048-state R31/R38/R39 reversible H local event.
H_e^4=identity on the original finite source world. Therefore a spectator
sampling only the source at times separated by four H_e contacts sees no
change. Yet a physically represented 2-bit observer register can be coupled
reversibly to local q(s)=a0 after each H0 event, with memory update
    r -> (r + q(s)) mod 4
and a physically reversible inverse r -> (r - q(s)) mod 4.

After four H0 contacts the original physical source state returns EXACTLY
to initial, but the observer memory registers r have shifted by 2 for
precisely the states with equal H0 endpoints. That is a present physical
trace of historical relations, not a stored past existing separately.

Exact tests of all 2048 physical source states and 8192 embedded states;
classical reversible logic, assumed observer/readout and external contact
cadence. This is not a fundamental generated law or galactic consciousness.
"""
from collections import Counter
import json

V=5
E=5
G0=((0,4),(1,3),(0,2),(0,3),(1,2))
G1=((0,1),(3,4),(0,2),(0,3),(1,2))
EDGES=(G0,G1)
S_COUNT=1<<(V+E+1)
T_BIT=1<<(V+E)
NODEMASK=(1<<V)-1
MEMORY_MOD=4
FULL=S_COUNT*MEMORY_MOD

def topo(s):return int(bool(s&T_BIT))
def source_bits(s):return s&NODEMASK
def H(s,k=0):
    a,b=EDGES[topo(s)][k]
    x=(s>>a)&1
    y=(s>>b)&1
    m=(s>>(V+k))&1
    active=1^x^y
    if active:
        if m:s^=(1<<a)|(1<<b)
        s^=1<<(V+k)
    return s

def probe(s,kind):
    if kind=="node0":return s&1
    if kind=="shared_relation":return (s&1)^((s>>3)&1)
    if kind=="node_parity":return source_bits(s).bit_count()&1
    if kind=="topology":return topo(s)
    raise ValueError(kind)

def pack(s,r):return s+r*S_COUNT
def unpack(u):return u%S_COUNT,u//S_COUNT

def source_contact(u,k=0):
    s,r=unpack(u)
    return pack(H(s,k),r)

def reversible_memory(u,kind,direction=1):
    s,r=unpack(u)
    return pack(s,(r+direction*probe(s,kind))%MEMORY_MOD)

def recorded_four_contacts(u,kind):
    for _ in range(4):
        u=source_contact(u,0)
        u=reversible_memory(u,kind,1)
    return u

def undo_recorded_four_contacts(u,kind):
    for _ in range(4):
        u=reversible_memory(u,kind,-1)
        for _ in range(3):
            u=source_contact(u,0)
    return u

def static_four_samples(u,kind):
    for _ in range(4):
        u=reversible_memory(u,kind,1)
    return u

def main():
    for s in range(S_COUNT):
        x=s
        for _ in range(4):x=H(x)
        assert x==s
    counts={}
    for kind in ("node0","shared_relation","node_parity","topology"):
        hist=Counter()
        for s in range(S_COUNT):
            end=recorded_four_contacts(pack(s,0),kind)
            sx,r=unpack(end)
            assert sx==s
            hist[r]+=1
            # Four samples of an UNCHANGING system leave the two-bit
            # memory unchanged (4*q(s)=0 mod 4).
            assert static_four_samples(pack(s,0),kind)==pack(s,0)
            # Source before and after never differ in ANY physical bit.
            assert H(H(H(H(s))))==s
        counts[kind]=dict(sorted(hist.items()))
    assert counts["node0"]=={0:1024,2:1024}
    assert counts["shared_relation"]=={0:1024,2:1024}
    assert counts["node_parity"]=={0:2048}
    assert counts["topology"]=={0:2048}

    # Strong observer-in-physics: the entire composite, including physical
    # source and reversible observer memory, has an explicit physical inverse.
    for u in range(FULL):
        for kind in ("node0","shared_relation","node_parity","topology"):
            c=recorded_four_contacts(u,kind)
            assert 0<=c<FULL
            assert undo_recorded_four_contacts(c,kind)==u
    for s in range(S_COUNT):
        a,b=EDGES[topo(s)][0]
        same=((s>>a)&1)==((s>>b)&1)
        end=recorded_four_contacts(pack(s,0),"node0")
        assert unpack(end)==(s,2 if same else 0)

    # Endpoints of G0 edge H0 are (0,4). These two worlds have the same
    # source probe at initial AND after the full four-contact cycle,
    # but are distinguishable through the embodied observer's local history.
    a=0
    b=1<<4
    assert probe(a,"node0")==probe(b,"node0")==0
    assert probe(H(H(H(H(a)))),"node0")==probe(H(H(H(H(b)))),"node0")==0
    ua=recorded_four_contacts(pack(a,0),"node0")
    ub=recorded_four_contacts(pack(b,0),"node0")
    assert unpack(ua)==(a,2)
    assert unpack(ub)==(b,0)

    # Distinct mediator history is *not automatically* visible to this
    # one-bit sensor or this four-event cadence; counterexample to magical
    # "any trace reveals everything".
    other=1<<V # H0 mediator bit differs from a but endpoints still equal.
    assert probe(a,"node0")==probe(other,"node0")
    assert unpack(recorded_four_contacts(pack(other,0),"node0"))==(other,2)

    result={
      "status":"REP/DER/DEM/NEG; coarse temporal aliasing + physically stored reversible observer trace",
      "same_R31_source_states":S_COUNT,
      "extended_source_and_two_bit_observer_states":FULL,
      "all_source_states_period_4_H0":True,
      "all_extended_state_reversible_forward_inverse_checks":FULL*4,
      "observer_local_sensors_four_event_memory_outcome_counts":counts,
      "exact_relation":"For H0: r_after=(r_before+2*I[endpoint_a_bit==endpoint_b_bit]) mod 4, while EVERY source bit returns",
      "witness":{
         "source_A_before":a,"source_B_before":b,
         "same_initial_and_final_node0":0,
         "source_A_after_four":unpack(ua)[0],
         "source_B_after_four":unpack(ub)[0],
         "physical_observer_memory_A_after_four":unpack(ua)[1],
         "physical_observer_memory_B_after_four":unpack(ub)[1],
         "both_full_source_states_returned_exactly":True
      },
      "negative_controls":[
         "An end-of-block source snapshot is identical even though four events happened",
         "A four-sample static world leaves the two-bit sensor unchanged",
         "A global parity or topology-only periodic sensor records no difference",
         "A local node0 recorder distinguishes an equal vs unequal source-pair, but not all possible mediator histories"
      ],
      "physics_limit":[
         "Four contacts are scheduled externally in this chosen REP; source clock is not generated",
         "Two-bit reversible counter memory is chosen, not a physical galaxy or human consciousness",
         "The observer must be truly coupled and must pay energy/resources in a real implementation",
         "This is finite classical automata and temporal aliasing, not relativity or quantum mechanics"
      ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R40 EMBEDDED OBSERVER TIME-SCALE ALIAS AND TRACE EXACT PASS")

if __name__=="__main__":main()
