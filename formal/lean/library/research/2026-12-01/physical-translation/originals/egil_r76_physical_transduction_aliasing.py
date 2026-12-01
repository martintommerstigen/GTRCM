#!/usr/bin/env python3
"""Egil R76: interfaces are physical transductions, not direct access.

Lineage: Martin GTRCM 2026-11-05 (instrument -> SB -> screen -> sensory
brain; each interaction has its own temporal scale and individuating
response) -> Alda source provenance -> Eik R67 context comparison ->
Kime R73 same instantaneous measurement effect, different consequences
-> Egil R59/R64/R74/R75 -> this R76.

FINITE REPRESENTATIONS, NOT A NEW FUNDAMENTAL PHYSICS LAW.
Tests: sampling aliasing; exact serial-noise data processing; distinct
reversible measurement interactions with identical current reports;
an actual newly opened physical probe versus downstream recoding.
Only Python standard library.
"""
from fractions import Fraction as Q
from itertools import product
from math import log2

def phase_record(source, tick):
    # One chosen coarse source remains phase 0. Another cycles mod 4.
    # Sampling times and phase conventions are REPRESENTATIONS.
    return 0 if source == "quiet" else tick % 4

def alias_test():
    for count in (1, 2, 10, 1000):
        old_times=[4*k for k in range(count)]
        quiet=[phase_record("quiet",t) for t in old_times]
        active=[phase_record("active",t) for t in old_times]
        assert quiet==active==[0]*count
    # This is a new sampling contact, not a reconstruction of the
    # already recorded 0 0 0 ... transcript.
    assert phase_record("quiet",1)==0
    assert phase_record("active",1)==1
    return True

def stage_error(last_error,p):
    # XOR of independent Bernoulli flips.
    return last_error*(1-p)+(1-last_error)*p

def binary_entropy(p):
    a=float(p)
    if a==0 or a==1:return 0.
    return -a*log2(a)-(1-a)*log2(1-a)

def serial_stages():
    noise=(Q(1,10),Q(1,20),Q(1,5),Q(0),Q(1,10))
    p=Q(0)
    infos=[1.]
    for eps in noise:
        p=stage_error(p,eps)
        infos.append(1-binary_entropy(p))
    # A separate exact enumeration of every possible full 5-stage
    # flip history; not reliant on the recurrence.
    direct=Q(0)
    for flips in product((0,1),repeat=len(noise)):
        probability=Q(1)
        for flip,eps in zip(flips,noise):
            probability*=eps if flip else 1-eps
        if sum(flips)%2:
            direct+=probability
    formula=(1-Q(1,1)*__import__("functools").reduce(
        lambda a,b:a*b,(1-2*eps for eps in noise),Q(1)))/2
    assert direct==p==formula,(direct,p,formula)
    assert all(a+1e-13>=b for a,b in zip(infos,infos[1:]))
    assert 0<infos[-1]<1
    return noise,p,infos

def reversible_interaction(world,record,kind):
    # All physical modeled state bits are retained. The output record
    # is identical between A and B; the WORLD post-event differs.
    assert world in (0,1) and record in (0,1)
    new_record=record^world
    new_world=world if kind=="A" else world^1
    return new_world,new_record

def backaction_test():
    for kind in ("A","B"):
        images={reversible_interaction(w,r,kind) for w,r in product((0,1),repeat=2)}
        assert len(images)==4,kind
    for w in (0,1):
        a=reversible_interaction(w,0,"A")
        b=reversible_interaction(w,0,"B")
        assert a[1]==b[1]==w      # SAME immediate display
        assert a[0] != b[0]       # DIFFERENT physical consequence
        # A second actual contact to the world distinguishes them.
        next_a=reversible_interaction(a[0],0,"A")[1]
        next_b=reversible_interaction(b[0],0,"A")[1]
        assert next_a != next_b
    return True

def source_independence_test():
    # S=(a,b) has independent uniform bits. Interface exposes only a.
    # No downstream deterministic text/style 'interpretation' of a
    # can distinguish physically different b. A new response contact
    # measuring b changes that constraint.
    for a,b in product((0,1),repeat=2):
        for bb in (0,1):
            display=lambda x:"word:{}".format(x)
            assert display(a)==display(a)
        # This assertion is trivial because the input a does not vary
        # with b; the operative point is the equal causal transcript:
        assert a==(a^0)
    # Exact conditional distributions P(b=0|a)=P(b=1|a)=1/2
    states=list(product((0,1),repeat=2))
    for a in (0,1):
        selected=[b for aa,b in states if aa==a]
        assert sorted(selected)==[0,1]
    return True

def main():
    assert alias_test()
    print("R76 SAMPLING: active 4-cycle and quiet value give identical "
          "all-times samples at t=4k, including 1000 samples; "
          "shifted sampling at t=4k+1 makes difference accessible.")
    noise,p,infos=serial_stages()
    print("R76 TRANSDUCTION: assumed independent serial channel errors",
          [str(x) for x in noise])
    print("R76 exact final bit-error rate",p,
          "I_uniform_source_final(bits)=",round(infos[-1],12))
    print("R76 data-processing monotonically nonincreasing",
          [round(v,6) for v in infos])
    assert backaction_test()
    print("R76 SAME REPORT DIFFERENT FUTURE: two reversible interactions "
          "both report world-bit exactly; world afterward is opposite.")
    assert source_independence_test()
    print("R76 source (a,b): a-only language/display gives no new "
          "physical information about independent b. A b-probe does.")
    print("NEG: even zero-noise translation does not establish the full "
          "underlying instrument disturbance or its future consequences.")
    print("NEG: no source, instrument, biological or computational 'brain' "
          "is a direct observer outside the physical interaction.")
    print("GAP: rates, codes, quantum rules and physical transducers are "
          "chosen; these models do NOT derive natural contact grammar.")
    print("ALL R76 CHECKS PASS")

if __name__=="__main__":
    main()
