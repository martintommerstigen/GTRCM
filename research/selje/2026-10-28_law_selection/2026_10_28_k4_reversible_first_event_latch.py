#!/usr/bin/env python3
"""Physically labeled first-event witness (selected REP) on Truls K4.

Initial world (source position p=0, physical GF2 edge archive m,
physical clock bit c=0, physically PREPARED outcome register w=0).
A single physical bond event changes p and edge bit while also writing
the local port label to w=1..3. One clock flip c=1 writes w=4.
These finite port processes each have an explicit one-step inverse;
the marker can be erased again by inverse, so indefinite persistence
is NOT demonstrated. Readout and prep energetics remain extra assumptions.
The full 64-state source+archive+clock chain is microreversible under
Truls's generator BEFORE adding the latch; no global detailed balance
is claimed for the gated preparation/readout protocol.

A source event and a clock event can be locally recorded without a
simulation's external first-passage oracle, but the physically available
observer/latch is now explicit as a selected role.
"""
from pathlib import Path
from fractions import Fraction as F
import itertools,json
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def rates(mask,eta):
    alpha=F(4,5)/(1+2*eta)
    ans=[]
    for i in range(3):
        A=sum(int(mask>>j&1)*int(bool(set(E[i])&set(E[j])))
              for j in range(6) if j!=i)
        ans.append(alpha*(1+eta*A))
    ans.append(F(3))
    return ans
def forward(state,label):
    p,mask,c,w=state
    assert p==0 and c==0 and w==0
    if label<3:return E[label][1],mask^(1<<label),c,label+1
    if label==3:return p,mask,1,4
    raise ValueError
def inverse(state):
    p,mask,c,w=state
    assert 1<=w<=4
    if w<4:
        i=w-1
        assert p==E[i][1] and c==0
        return (0,mask^(1<<i),c,0)
    assert p==0 and c==1
    return (p,mask,0,0)
def main():
    tests=0;output=[]
    for eta in (F(0),F(1,10),F(1),F(2)):
        for mask in range(64):
            s=(0,mask,0,0)
            events=[forward(s,i) for i in range(4)]
            assert len(set(events))==4
            for t in events:
                assert inverse(t)==s
                tests+=1
            rs=rates(mask,eta)
            P=[r/sum(rs) for r in rs]
            assert all(r>0 for r in rs) and sum(P)==1
            if mask in (0,56):
                output.append({"eta":str(eta),"mask":mask,
                  "four_physical_latch_outcome_probabilities":[str(v) for v in P],
                  "four_physical_witness_states":[list(v) for v in events]})
    assert tests==4*64*4
    path=Path(__file__).with_name("2026_10_28_k4_reversible_first_event_latch_results.json")
    path.write_text(json.dumps({"status":["REP","DER","DEM","NEG","OPEN"],
       "test_count":tests,"data":output,
       "inverse":"event one-step inverse returns token, archive, clock, and witness to prep",
       "limits":"Full readable stable memory and real energy budget not established; finite outcome register is physically posited."},indent=2))
    print("PASS",tests,"explicit 4-way local event inverses; prepped real witness outcomes")
    print("SAVED",path)
if __name__=="__main__":main()
