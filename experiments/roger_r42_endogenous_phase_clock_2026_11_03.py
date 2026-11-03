#!/usr/bin/env python3
"""Roger R42: Physical schedule-as-state, not a fundamental external clock.

Extend the EXACT R31/R39 source S (2,048 states) and one-bit reversible
observer R (2) with an internal four-phase register C in Z4. The full world
has 16,384 states. A SINGLE autonomous permutation U is defined:

  phase=0: physically rewire two existing live bonds (RW);
  phase=1: source local H0 on currently active live bond;
  phase=2: observer senses XOR across always-live bond (0,3);
  phase=3: controlled RW if observer's one-bit register is 1;
  phase advances c->c+1 modulo 4.

U is bijective and has an explicit inverse for EVERY state. Its four-step
return map for c=0 equals R39's scripted physical observer feedback, now
with no per-step analyst choice of which gate to invoke.

NEG: an INTERNAL preset clock is not a generated self-selected event law.
The update U and its repeated invocation are given from outside physics;
this is reversible autonomous control in a selected finite representation,
not fundamental time emergence, quantum Page-Wootters or galactic agency.

Related known techniques: autonomization of controlled reversible
automata, Shepherd/Franz/Werner PRL 97 020502 (2006); conditional time in
Page-Wootters differs fundamentally (entangled quantum stationary state).
"""
import json
from collections import Counter,defaultdict
import roger_r39_observer_as_physical_actor_2026_11_03 as r39

WORLD=r39.WORLD
PHASES=4
N=WORLD*2*PHASES
def pack(s,r,phase):
    assert 0<=s<WORLD and r in (0,1) and 0<=phase<PHASES
    return s+WORLD*(r+2*phase)
def unpack(u):
    assert 0<=u<N
    s=u%WORLD;r=(u//WORLD)&1;phase=u//(2*WORLD)
    return s,r,phase

def step(u):
    s,r,c=unpack(u)
    if c==0:
        s=r39.RW(s)
    elif c==1:
        s=r39.H(s,0)
    elif c==2:
        r^=r39.local_shared_edge(s)
    elif c==3:
        if r:s=r39.RW(s)
    return pack(s,r,(c+1)%4)

def inverse(u):
    s,r,next_phase=unpack(u)
    c=(next_phase-1)%4
    if c==0:s=r39.RW(s)
    elif c==1:
        for _ in range(3):s=r39.H(s,0)
    elif c==2:r^=r39.local_shared_edge(s)
    elif c==3:
        if r:s=r39.RW(s)
    return pack(s,r,c)

def power(u,k):
    for _ in range(k):u=step(u)
    return u

def orbit_statistics():
    seen=bytearray(N)
    hist=Counter();clock_offsets=Counter()
    for seed in range(N):
        if seen[seed]:continue
        members=[]
        u=seed
        while not seen[u]:
            seen[u]=1;members.append(u)
            u=step(u)
        assert u==seed
        assert len(members)%PHASES==0
        hist[len(members)]+=1
        clock_offsets[unpack(seed)[2]]+=1
    assert sum(size*count for size,count in hist.items())==N
    return dict(sorted(hist.items())),len(hist),sum(hist.values()),dict(clock_offsets)

def main():
    images=bytearray(N)
    invariants=Counter()
    for u in range(N):
        v=step(u)
        assert inverse(v)==u
        assert step(inverse(u))==u
        assert images[v]==0
        images[v]=1
        a,b,c=unpack(u);x,y,z=unpack(v)
        assert (a&r39.NODEMASK).bit_count()%2==(x&r39.NODEMASK).bit_count()%2
        assert z==(c+1)%PHASES
        invariants["source_parity_preserved"]+=1
    assert all(images)
    hist,period_types,norbits,offsets=orbit_statistics()

    # Exhaustive equivalence of the old manual R39 protocol to the
    # four successive autonomous transitions at phase zero.
    for s in range(WORLD):
        for r in (0,1):
            old=r39.execute(r39.put(s,r),["RW","H0",
                 "S_local_shared_relation","C_RW"])
            src,mem=r39.part(old)
            assert power(pack(s,r,0),4)==pack(src,mem,0)
    oldA=0;oldB=1<<r39.V
    a=power(pack(oldA,0,0),4)
    b=power(pack(oldB,0,0),4)
    sa,ra,ca=unpack(a);sb,rb,cb=unpack(b)
    assert (ra,rb)==(0,1)
    assert (r39.topology(sa),r39.topology(sb))==(1,0)
    assert (ca,cb)==(0,0)

    # Four phases represented physically, but nothing in this setup
    # derives why this precise cycle of four controls exists.
    # Counterexample: independent clock/phase sectors can preserve
    # incompatible meanings of "a four-step event" even in same world.
    result={
      "status":"REP/conditional DER/DEM/NEG: finite autonomous reversible control, not physical GEN",
      "full_world_states":N,
      "source_states":WORLD,
      "observer_register_states":2,
      "internal_clock_phases":PHASES,
      "all_step_forward_inverse_checks":2*N,
      "all_source_parity_checks":N,
      "all_clock_phases_advance_as_world_state":True,
      "all_4096_phase_zero_four_step_compositions_match_R39":True,
      "same_source_local_rules_as_R31_R39":True,
      "full_autonomous_orbit_period_histogram":hist,
      "different_orbit_period_sizes":period_types,
      "number_of_full_world_orbits":norbits,
      "original_hidden_mediator_pair_after_four_ticks":{
         "worldA_source":sa,"worldB_source":sb,
         "observerA":ra,"observerB":rb,
         "topologyA":r39.topology(sa),"topologyB":r39.topology(sb),
         "both_clock_phase":0
      },
      "negative_boundaries":[
        "clock update itself is a CHOSEN global step permutation",
        "phase order and initial phase are physical assumptions; no natural trigger generated",
        "all full-world trajectories ultimately repeat: no irreversible open-ended learning",
        "a four-phase finite classical controller is not an internal quantum clock",
        "observer control of four-endpoint rewire has been assumed, not physically built"
      ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R42 PHYSICAL CLOCK AND OBSERVER AUTONOMIZATION PASS")

if __name__=="__main__":main()
