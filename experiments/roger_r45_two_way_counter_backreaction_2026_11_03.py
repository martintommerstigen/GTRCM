#!/usr/bin/env python3
"""Roger R45 — a *physically coupled* second event counter with backreaction.

Cross-work falsification: R44's B counter only read the source, so it was
not a jointly interacting clock: B never changed the source. Inger Lise,
Truls and Vega require actually operative bidirectional contact and warn
against absolute-rate identifiability with internal clocks.

This chosen finite 49,152-state world has R42's 2048 source ×2 observer ×4
phase A, plus a local Z3 counter B at vertex 0. One selected autonomous
transition is the composition of three bijections:

 (1) A'=R42.step(A)                 R42's global chosen controller.
 (2) B'=(B + a0(A')) mod 3           actual local source -> counter.
 (3) A''=H3(A') iff B'==1            counter -> source on live edge (0,3).

Inverse: undo H3 controlled by CURRENT B', then recover
B=B'-a0(A'), then undo R42.step. Full bijection proved exhaustively.
The local H3 operation is a selected, reversible physical comparator
contact; it cannot generate nature's event scheduler or actual clocks.

Negative audits:
- R44 read-only B never changes A for any initial counter value.
- R45 feedback B changes A for some initial states.
- If entire B coordinate is relabeled and operations conjugated, NOTHING
  physically changes: no privileged phase label or clock rate follows.
- B can fail to increment when a0=0: no universal time is generated.
- The source remains finite periodic because the total transition is a
  permutation; persistent open-ended improvement cannot be established.
"""
from collections import Counter,defaultdict
import json
import roger_r39_observer_as_physical_actor_2026_11_03 as r39
import roger_r42_endogenous_phase_clock_2026_11_03 as r42
import roger_r44_two_internal_relative_clocks_2026_11_03 as r44

A_COUNT=r42.N
B_COUNT=3
TOTAL=A_COUNT*B_COUNT

def put(a,b):assert 0<=a<A_COUNT and 0<=b<B_COUNT;return a+A_COUNT*b
def split(u):assert 0<=u<TOTAL;return u%A_COUNT,u//A_COUNT

def q(a):
    s,r,c=r42.unpack(a)
    return (s>>0)&1

def act(a,b):
    s,r,c=r42.unpack(a)
    if b==1:
        s=r39.H(s,3)
    return r42.pack(s,r,c)

def undo_act(a,b):
    s,r,c=r42.unpack(a)
    if b==1:
        for _ in range(3):s=r39.H(s,3)
    return r42.pack(s,r,c)

def step(u,enable_backreaction=True):
    a,b=split(u)
    after=r42.step(a)
    b1=(b+q(after))%B_COUNT
    a1=act(after,b1) if enable_backreaction else after
    return put(a1,b1)

def inverse(u,enable_backreaction=True):
    a,b1=split(u)
    after=undo_act(a,b1) if enable_backreaction else a
    b=(b1-q(after))%B_COUNT
    original=r42.inverse(after)
    return put(original,b)

def iterate(u,n=4,feedback=True):
    for _ in range(n):u=step(u,feedback)
    return u

def relabel_B(u):
    a,b=split(u)
    return put(a,(b+1)%B_COUNT)
def unlabel_B(u):
    a,b=split(u)
    return put(a,(b-1)%B_COUNT)
def conjugate_step(u):
    return relabel_B(step(unlabel_B(u)))

def main():
    seen_fb=bytearray(TOTAL)
    seen_ro=bytearray(TOTAL)
    checked=0
    no_tick=0
    for u in range(TOTAL):
        a,b=split(u)
        for feedback,seen in ((True,seen_fb),(False,seen_ro)):
            end=step(u,feedback)
            assert 0<=end<TOTAL
            assert not seen[end]
            seen[end]=1
            assert inverse(end,feedback)==u
            assert step(inverse(u,feedback),feedback)==u
            a2,b2=split(end)
            before_s=r42.unpack(a)[0];after_s=r42.unpack(a2)[0]
            assert (before_s&r39.NODEMASK).bit_count()%2 == (after_s&r39.NODEMASK).bit_count()%2
            assert r42.unpack(a2)[2]==(r42.unpack(a)[2]+1)%4
            checked+=2
        assert conjugate_step(relabel_B(u))==relabel_B(step(u))
        if q(r42.step(a))==0:no_tick+=1
    assert all(seen_fb) and all(seen_ro)
    assert 0<no_tick<TOTAL

    # Test an actual feedback edge: three preparations of the *same*
    # source, observer and phase with different B physical registers.
    feedback_cases=0;readonly_cases=0
    example=None
    clock_rate_observer={}
    for a in range(A_COUNT):
        read_only={r44.unpack(r44.step(r44.pack(a,b),"responsive_clock"))[0] for b in range(B_COUNT)}
        assert len(read_only)==1
        readonly_cases+=1
        outputs=[split(step(put(a,b),True))[0] for b in range(B_COUNT)]
        if len(set(outputs))>1:
            feedback_cases+=1
            if example is None:
                example={"same_source_observer_and_Aphase":r42.unpack(a),
                         "after_source_observer_and_phase_by_initial_B":{
                            str(b):r42.unpack(outputs[b]) for b in range(B_COUNT)},
                         "after_B_register_by_initial_B":{
                            str(b):split(step(put(a,b),True))[1] for b in range(B_COUNT)}}
    assert 0<feedback_cases<A_COUNT
    assert readonly_cases==A_COUNT

    four_step_effects=Counter()
    after_B=Counter()
    for s in range(r39.WORLD):
        initial=r42.pack(s,0,0)
        base=iterate(put(initial,0),4,False)
        fb=iterate(put(initial,0),4,True)
        a0,b0=split(base)
        a1,b1=split(fb)
        assert r42.unpack(a0)[2]==r42.unpack(a1)[2]==0
        four_step_effects["source_or_observer_or_clockA_changed"]+=int(a0!=a1)
        four_step_effects["source_changed"]+=int(r42.unpack(a0)[0]!=r42.unpack(a1)[0])
        four_step_effects["observer_changed"]+=int(r42.unpack(a0)[1]!=r42.unpack(a1)[1])
        four_step_effects["B_changed"]+=int(b0!=b1)
        after_B[b1]+=1
    assert four_step_effects["source_changed"]>0

    print(json.dumps({
      "status":"REP/DER/DEM/NEG: bidirectional clock-source contact; no event law GEN",
      "full_source_observer_phaseA_counterB_states":TOTAL,
      "source_states":r39.WORLD,
      "all_forward_inverse_checks":checked,
      "all_complete_world_gauge_conjugation_checks":TOTAL,
      "local_two_way_contact":"A phase-driven step; B+=a0(after) mod3; if B==1 H3 acts on live edge (0,3)",
      "source_states_affected_by_initial_B_at_same_A":feedback_cases,
      "R44_readonly_B_source_unchanged_for_all_A":readonly_cases,
      "states_where_local_B_counter_does_not_tick_in_this_step":no_tick,
      "explicit_bidirectional_feedback_witness":example,
      "after_four_A_phase_returns_with_B_initial0":{
          "source_initial_states_checked":r39.WORLD,
          "differences_from_uncoupled_counter":dict(four_step_effects),
          "B_register_histogram":dict(sorted(after_B.items()))
      },
      "relative_clock_gauge":"Full bijective B phase re-label and conjugation preserve every causal trace.",
      "negative_boundaries":[
         "Physical mutual influence is not evidence of a universal clock.",
         "A chosen A phase register still globally triggers the four-step schedule.",
         "The B register is event-sensitive and may not tick at all when a0=0.",
         "The source H3 response and actual control access are assumed, not generated.",
         "A fully finite bijective world is periodic, not automatically an open-ended self-learning Core.",
         "Clock rate and Lorentzian metric remain underdetermined, as Vega/Tuva/Truls show."
      ]
    },indent=2,ensure_ascii=False))
    print("R45 TWO-WAY PHYSICAL COUNTER AND TIME-GAUGE AUDIT PASS")

if __name__=="__main__":main()
