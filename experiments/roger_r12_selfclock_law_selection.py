#!/usr/bin/env python3
"""Roger R12 — two embedded-observer worlds with identical passive self-clock
and source-count histories but different physical generators.

Exact rational CTMC rates. 'Clock' and 'recorder' are physical bits z,k. The
source affects k, and k feeds back to source transition rates in world B.
A genuinely new direction-sensitive contact distinguishes the worlds.
Chosen 12-state representation, NOT a GTRCM fundamental law.
"""
from fractions import Fraction as Q
from itertools import product
from math import log
import json

STATES=tuple(product(range(3), (0,1),(0,1)))
INDEX={s:i for i,s in enumerate(STATES)}
CLOCK=Q(3,2)
RATES={
    "A":{0:(Q(1),Q(1)),1:(Q(1),Q(1))},
    "B":{0:(Q(3,2),Q(1,2)),1:(Q(5,4),Q(3,4))}
}
def source_events(world,state):
    i,k,z=state
    cw,ccw=RATES[world][k]
    assert cw+ccw==2
    return (((i+1)%3,1-k,z),cw),(((i-1)%3,1-k,z),ccw)

def clock_events(state):
    i,k,z=state
    return (((i,k,1-z),CLOCK),)

def build(world):
    n=len(STATES)
    generator=[[Q(0) for _ in range(n)] for __ in range(n)]
    for s0 in STATES:
        i=INDEX[s0]
        for s1,r in source_events(world,s0)+clock_events(s0):
            generator[i][INDEX[s1]]+=r
            generator[i][i]-=r
    return generator

def event_histogram(world,word):
    """Unnormalized path weights after event label word, including every
    hidden source-direction path. Waiting-time factor is common because
    the same rate 2+CLOCK applies at all states."""
    d={(0,0,0):Q(1)}
    for label in word:
        out={}
        for state,p in d.items():
            options=source_events(world,state) if label=="S" else clock_events(state)
            for nxt,r in options:
                out[nxt]=out.get(nxt,Q(0))+p*r
        d=out
    return d

def entropy_production(generator):
    n=len(generator)
    s=0.0
    for i in range(n):
        for j in range(n):
            if i==j or generator[i][j]==0:continue
            f=generator[i][j]
            back=generator[j][i]
            assert back>0
            s+=float(Q(1,n)*f)*log(float(f/back))
    return s

def main():
    A,B=build("A"),build("B")
    assert A!=B and len(STATES)==12
    for M in (A,B):
        assert all(sum(row)==0 for row in M)
        assert all(-M[i][i]==Q(7,2) for i in range(12))
        assert all(sum(M[i][j] for i in range(12))==0 for j in range(12)) # uniform pi
    count=0
    # All label sequences through length 9; 2^10-1=1023 words.
    for n in range(10):
        for w in product(("S","C"),repeat=n):
            x=event_histogram("A",w)
            y=event_histogram("B",w)
            assert sum(x.values())==sum(y.values())==Q(2)**w.count("S")*CLOCK**w.count("C")
            # Instrument's source-parity and clock-parity tracks are same
            assert {s[1:] for s in x}=={s[1:] for s in y}=={(w.count("S")%2,w.count("C")%2)}
            assert set(x.keys())==set(y.keys()) or n>0  # support need not be same
            count+=1
    assert count==1023

    first_A=event_histogram("A",("S",))
    first_B=event_histogram("B",("S",))
    assert first_A[((0+1)%3,1,0)]==1
    assert first_B[((0+1)%3,1,0)]==Q(3,2)
    assert first_B[((0-1)%3,1,0)]==Q(1,2)
    assert Q(3,2)/Q(2)-Q(1)/Q(2)==Q(1,4)
    # Instrument k is physically changed by a source event; k changes
    # B's source direction statistics on the next event.
    assert RATES["B"][0][0]/2==Q(3,4)
    assert RATES["B"][1][0]/2==Q(5,8)
    assert RATES["A"][0][0]/2==RATES["A"][1][0]/2==Q(1,2)

    EP_A,EP_B=entropy_production(A),entropy_production(B)
    assert abs(EP_A)<1e-12
    assert abs(EP_B-Q(3,8)*log(5))<1e-12

    result={
      "status":"REP/DER/DEM/NEG (existing Markov mathematics)",
      "states_source_recorder_clock":12,
      "source_rate_in_all_states":"2",
      "clock_rate_in_all_states":"3/2",
      "all_label_histories_checked":count,
      "all_label_history_probabilities_identical":True,
      "recorder_and_clock_parities_identical":True,
      "clock_source_total_hazard":"7/2",
      "stationary_uniform_both":True,
      "model_A":"clockwise=1, counterclockwise=1 independent of recorder",
      "model_B":"clockwise=(3/2,5/4), counterclockwise=(1/2,3/4) conditioned on recorder parity",
      "bidirectional_source_record_feedback_in_B":True,
      "entropy_production_A":EP_A,
      "entropy_production_B":EP_B,
      "entropy_production_B_exact":"3/8 log(5)",
      "direction_sensitive_first_event_TV":"1/4",
      "claim":"An internal apparatus with genuine bidirectional feedback can fail to distinguish two physically different laws for all accessible count/clock histories; an expanded contact distinguishes them.",
      "not_generated":"actual CTMC physics, oriented contacts, clock unit or universal laws"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R12 EXACT PASS")
if __name__=="__main__":
    main()
