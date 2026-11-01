#!/usr/bin/env python3
"""R8: Current contact difference causes a REVERSIBLE local change of the
operative response-law bit. The former law survives as physical record.

Entire 6-bit closed-world update is bijective. The contact is computed
from two CURRENT physical source bits, no analyst-provided success label.
The reversible feedback gates and what counts as 'law' are assumed REP.

For prepared witness M=0, ready C=0:
    if (A xor B) == 1: L' = R, M' = L
    otherwise:        L' = L, M' = 0
A,B and R are present participants and physically unaltered.
No microscopic strict attractor; permutation consists of fixed points
and 3-cycles. The selected 'law' is transient and need not persist.
"""
from __future__ import annotations
from itertools import product
from collections import Counter
from pathlib import Path
import json

def update(state):
    """Six actual bits: source A/B, current law L, reference R, record M, contact C."""
    a,b,l,r,m,c=state
    # Create local contact trigger from ACTUAL source differences.
    c ^= a
    c ^= b
    if c:
        # Three reversible, controlled XOR contacts, with source in model.
        m ^= l
        l ^= m
        l ^= r
    # Restore contact readiness after changing participants' real registers.
    c ^= b
    c ^= a
    return (a,b,l,r,m,c)

def all_states():
    return list(product((0,1),repeat=6))

def invert(state):
    a,b,l,r,m,c=state
    c ^= a
    c ^= b
    if c:
        l ^= r
        l ^= m
        m ^= l
    c ^= b
    c ^= a
    return (a,b,l,r,m,c)

def enumerate_cycles(states):
    pending=set(states)
    cyc=[]
    while pending:
        first=min(pending)
        seen=[]
        s=first
        while s not in seen:
            assert s in pending
            pending.remove(s);seen.append(s)
            s=update(s)
        assert s==first
        cyc.append(tuple(seen))
    return Counter(len(x) for x in cyc)

def run(out="r8_endogenous_contact_records.json"):
    states=all_states()
    transformed=[update(x) for x in states]
    assert len(states)==len(set(transformed))==64
    assert all(invert(update(s))==s for s in states)
    cycles=enumerate_cycles(states)
    assert cycles==Counter({1:40,3:8}),cycles

    actual=[]
    for a,b,l,r in product((0,1),repeat=4):
        prep=(a,b,l,r,0,0)
        final=update(prep)
        if a^b:
            assert final==(a,b,r,r,l,0)
        else:
            assert final==prep
        actual.append({'initial':[a,b,l,r,0,0],
                       'actual':[int(x) for x in final],
                       'contact_difference':a^b,
                       'new_law_selected_by_local_reference':bool(a^b)})

    # With source and R held fixed and real contact, two different prepared
    # laws become identical *under projection to L'* but their full records
    # remain distinguishable. This forbids cost-free erasure in a bijection.
    for r in (0,1):
        one=update((0,1,0,r,0,0))
        two=update((0,1,1,r,0,0))
        assert one[2]==two[2]==r
        assert one[4]!=two[4] and one!=two
    # Local 'law' is only temporarily selected: run each possible initial
    # world state three times; true 3-cycles re-expose its original bit.
    for s in states:
        t=s
        for i in range(3):
            t=update(t)
        assert t==s
    # IMPORTANT: this constructed permutation is one particular reversible
    # event network, NOT a general consequence of P0-P11.

    data={
       'status':'REP/DER/DEM, not unique natural law selection',
       'six_physical_registers':['sourceA','sourceB','current_L','neighbor_R',
                                  'record_M','temporary_contact_C'],
       'full_state_count':len(states),
       'unique_full_state_outputs':len(set(transformed)),
       'every_inverse_verified':True,
       'cycle_length_counts':{str(k):v for k,v in sorted(cycles.items())},
       'all_states_period_divides_3':True,
       'prepared_experiments':actual,
       'operational_consequences':[
          'Active local difference triggers changing law L to neighbor R, without outside selection score.',
          'Old L survives in actually written register M when the active event takes place.',
          'No active source difference leaves selected L unchanged in clean preparation.',
          'Exactly same projected final law can hide different globally recoverable histories.',
          'Finite autonomous bijection has periodic full-world states, not a strict irreversible global attractor.'
       ],
       'theorem':'A bijective closed whole-world transition cannot map K independent initially distinct physical law candidates to the same full final microstate. If an observed subsystem has become the same law and source/preparation is identical, complementary degrees must remain distinct. For uniform K initial options, conditional hidden record capacity at least log2(K) bits; record may be distributed/correlational, not necessarily a local durable bit.',
       'assumptions':[
          'Physical source bits and accessible reference R are selected model components.',
          'Local XOR comparison and controlled reversible feedback are a CHOSEN micro-law, not derived from P0.',
          'Counterfactual prepared states are different possible experimental preps, not coexisting universes.',
          'Individual transient differences require no persistence.',
          'No 3+1, GR, Born rule, physical heat or numeric fundamental coupling generated.'
       ]
    }
    Path(out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    print('PASS: 64/64 bijective, inverse exactly recovered.')
    print('PASS: 16 clean preparations; active difference transfers the law and writes old law into memory.')
    print('PASS: 40 fixed microstates, 8 three-cycles; no strict full-world attractor.')
    print('PASS: one independent law bit retained when projected law is selected.')
    return data

if __name__=='__main__':run()
