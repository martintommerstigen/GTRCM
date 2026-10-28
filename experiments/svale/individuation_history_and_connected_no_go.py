#!/usr/bin/env python3
"""Greg exact connected-world laws, nested model closure, and physical record gate.
All are *chosen* finite representations: no physical fundamental universe defined.
"""
from itertools import permutations,product
from collections import Counter
from math import factorial
from individuation_dynamical_completion_8state import (
    N,X,h0,h1,pair,closure,normalize,first_order,is_quotient,signature,
    history_length
)
# Original imported program does a full exhaustive pass and prints analysis.
def cyclic(F):
    j=0;seen=set()
    while j not in seen:
        seen.add(j);j=F[j]
    return len(seen)==N and j==0
counts=Counter();examples={}
derangements=0;fixedzero=Counter()
for F in permutations(X):
    if all(F[i]!=i for i in X):
        derangements+=1
        cl,k=closure(F,h0)
        fixedzero[len(set(cl))]+=1
    if cyclic(F):
        cl,k=closure(F,h0)
        count=len(set(cl))
        counts[count]+=1
        examples.setdefault(count,F)
assert sum(counts.values())==factorial(7)==5040
assert derangements==14833
assert counts[2]+counts[4]+counts[8]==5040,counts
assert len(counts)>=2
print("ONE SINGLE CONNECTED 8-CYCLE",dict(sorted(counts.items())))
print("NO FIXED POINTS",derangements,dict(sorted(fixedzero.items())))

# Choose a reversible F whose physically stored current record needs five prior
# contacts (all six registered bits including present read) to predict one next bit.
F=(0,2,1,4,5,6,7,3)
assert history_length(F,h0)==5
assert len(set(closure(F,h0)[0]))==8
inv=[0]*N
for i,v in enumerate(F):inv[v]=i
def full_gate(state,record,stage,back=False):
    """One reversible meter gate: CNOT current h0 to physical record slot,
    then evolve full represented source state via F. Inversion is exact."""
    m=list(record)
    if back:
        state=inv[state]
        m[stage]^=h0[state]
    else:
        m[stage]^=h0[state]
        state=F[state]
    return state,tuple(m)
def prep(s,k=5):
    state=s
    for j in range(k):state=inv[state]
    return state
def full_history_gate(initial_state,initial_regs,k=5):
    s=initial_state; r=initial_regs
    for j in range(k):
        s,r=full_gate(s,r,j)
    r=list(r);r[k]^=h0[s]
    return s,tuple(r)
def undo_gate(s,r,k=5):
    r=list(r);r[k]^=h0[s];r=tuple(r)
    for j in reversed(range(k)):
        s,r=full_gate(s,r,j,back=True)
    return s,r
for s in X:
    for reg in product((0,1),repeat=6):
        z, r=full_history_gate(s,reg)
        assert undo_gate(z,r)==(s,reg)
# Assert full current six-bit record determines next selected-individuation
# output on all 8 initial full physical source states.
predict={}
for s in X:
    current,regs=full_history_gate(s,(0,)*6)
    actual=h0[F[current]]
    if regs in predict:assert predict[regs]==actual
    predict[regs]=actual
assert len(predict)==8
# If only five current record bits are available, cannot predict perfectly
# because signatures at k=4 are insufficient.
short_prediction={}
counterexample=None
for s in X:
    current,regs=full_history_gate(s,(0,)*6)
    short=regs[1:]
    actual=h0[F[current]]
    if short in short_prediction and short_prediction[short]!=actual:
        counterexample=(short,short_prediction[short],actual)
    short_prediction[short]=actual
assert counterexample is not None
print("MODEL F",F)
print("PHYSICAL 6-BIT CURRENT RECORD -> UNIQUE NEXT H",len(predict))
print("PHYSICAL 5-BIT RECORD -> AMBIGUOUS NEXT H",counterexample)
print("FULL REVERSIBILITY WORLD+METER CHECKS",8*64)
print("PASS: connectedness does not choose law; local model completion uses physically generated records, not ontic past")
