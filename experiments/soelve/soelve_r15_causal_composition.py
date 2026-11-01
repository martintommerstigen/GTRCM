#!/usr/bin/env python3
"""R15: causal access from compositions of reversible local changes.

Inputs: actual reversible contact interactions are GIVEN as a representation.
No particle, field, primitive spacetime metric, globally flowing time or
direct nonlocal coupling is put in. Physical register identities remain REP.
A and B are local XOR contacts; order distinguishes downstream consequences.
"""
from itertools import product
from collections import deque
from pathlib import Path
import json

def gate(bits,i):
    b=list(bits)
    b[i+1]^=b[i]
    return tuple(b)

def run_word(bits,word):
    for i in word:
        bits=gate(bits,i)
    return bits

def minimal_reach(n):
    start=(1,)+(0,)*(n-1)
    q=deque([(start,0)])
    seen={start}
    while q:
        state,length=q.popleft()
        if state[-1]:
            return length,len(seen)
        for i in range(n-1):
            s=gate(state,i)
            if s not in seen:
                seen.add(s)
                q.append((s,length+1))
    raise AssertionError("Last response unreachable")

def test():
    all_states=list(product((0,1),repeat=3))
    assert len({gate(s,0) for s in all_states})==8
    assert len({gate(s,1) for s in all_states})==8
    assert all(gate(gate(s,0),0)==s for s in all_states)
    assert all(gate(gate(s,1),1)==s for s in all_states)
    # The chosen local meeting order is physical: A then B vs B then A.
    differing=[]
    for s in all_states:
        ab=run_word(s,(0,1))
        ba=run_word(s,(1,0))
        assert ab[:2]==ba[:2]
        assert (ab[2]^ba[2])==s[0]
        differing.append(ab!=ba)
        # A B A B is an effective, mediated CNOT(source -> follower).
        comm=run_word(s,(0,1,0,1))
        assert comm==(s[0],s[1],s[2]^s[0])
    assert sum(differing)==4
    # Actual physical witness W is changed by local endpoint->witness XOR.
    initial=(1,0,0)
    ab=run_word(initial,(0,1))
    ba=run_word(initial,(1,0))
    witness_ab=0^ab[2]
    witness_ba=0^ba[2]
    assert (witness_ab,witness_ba)==(1,0)

    rows=[]
    for n in range(2,9):
        steps,visited=minimal_reach(n)
        assert steps==n-1
        initial=(1,)+(0,)*(n-1)
        forward=run_word(initial,tuple(range(n-1)))
        reverse=run_word(initial,tuple(reversed(range(n-1))))
        assert forward[-1]==1
        if n>2:assert reverse[-1]==0
        rows.append({"representational_channels":n,
                     "minimal_contact_events":steps,
                     "BFS_visited_states":visited})
    return {
      "status":"REP / exact DER + finite DEM; not physical spacetime GEN",
      "local_events":"CNOT_{i->i+1} local to two adjacent chosen response channels",
      "full_three_channel_states_checked":8,
      "ordered_composition_responses_differ":4,
      "commutator":"ABAB: (x,w,y) -> (x,w,y XOR x), returning intermediary w",
      "physical_local_witness_readout":{"AB":witness_ab,"BA":witness_ba},
      "derived_causal_contact_depth":rows,
      "mechanism":"Longer response can arise by composing strictly local events; a causal orientation in observable response follows ACTUAL contact order and prep, not from graph distance as primitive.",
      "restrictions":[
       "Identities of chosen channels and local CNOT contact law are model assumptions.",
       "Sequence is physical input/history, not derived from P0; inverse orders exist.",
       "Minimal event depth is not measured metric duration or relativistic lightcone.",
       "The algebra also works classically, so does not yield Born or quantum phases."
      ]}
def main():
    result=test()
    out=Path(__file__).with_name("r15_local_causal_composition.json")
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS R15: all 8 states, 4 ordering-sensitive.")
    print("PASS R15: commutator acts on follower with intermediary restored.")
    print("PASS R15: exact BFS contact depth n-1 for n=2..8.")
    return result
if __name__=="__main__":main()
