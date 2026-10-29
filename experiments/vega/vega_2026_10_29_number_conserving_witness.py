#!/usr/bin/env python3
"""Exhaustive 8-state number-conserving source/representation/bath contacts.

The chosen integer N=x+r+b is NOT an empirically derived energy. A blank
representation can copy a source excitation *without changing source* only
if a prepared bath excitation is available. Distinct reversible laws may
agree on every continuation accessible from both prepared blank readings.
"""
from itertools import product, permutations
from math import factorial
BITS=(0,1)
S=tuple(product(BITS,repeat=3))
SECTORS={n:tuple(s for s in S if sum(s)==n) for n in range(4)}
assert [len(SECTORS[n]) for n in range(4)]==[1,3,3,1]

def all_rules():
    for p1,p2 in product(permutations(SECTORS[1]),permutations(SECTORS[2])):
        t={SECTORS[0][0]:SECTORS[0][0],SECTORS[3][0]:SECTORS[3][0]}
        t.update(zip(SECTORS[1],p1))
        t.update(zip(SECTORS[2],p2))
        yield t

def iterate(T,s,k):
    for _ in range(k):s=T[s]
    return s

allT=list(all_rules())
assert len(allT)==factorial(3)**2==36
assert all(len(set(t.values()))==8 for t in allT)
assert all(sum(s)==sum(t[s]) for t in allT for s in S)

# Registered copying for both source preparations, with CURRENT physical
# source unchanged and a PREPARED bath one and blank representation zero.
def reads(t):
    return t[(0,0,1)]==(0,0,1) and t[(1,0,1)]==(1,1,0)
selected=[t for t in allT if reads(t)]
assert len(selected)==4

def involutive(t):return all(t[t[s]]==s for s in S)
involutions=[t for t in selected if involutive(t)]
assert len(involutions)==2

# Law A does not touch the two remaining N=1 source/meter contacts.
# Law B transposes those two contact configurations.
A=next(t for t in involutions if all(t[s]==s for s in SECTORS[1]))
B=next(t for t in involutions if any(t[s]!=s for s in SECTORS[1]))
assert A!=B

# Even complete, continuously available full-register tracking of either
# specified blank-prepared source gives identical infinite periodic paths.
for x in BITS:
    initial=(x,0,1)
    for k in range(100):
        assert iterate(A,initial,k)==iterate(B,initial,k)

# A new physically prepared cross-regime state of N=1 distinguishes them.
found=next(s for s in SECTORS[1] if A[s]!=B[s])
assert A[found]!=B[found]

# Necessary relative resource in this selected strict additive N-regime:
# start with x=1,r=0,b=0, preserve source x=1, demand r'=1,
# then x'+r'+b'>=2 > N(initial)=1, impossible.
assert sum((1,0,0))==1
assert all(sum((1,1,b))>1 for b in BITS)
# With bath one, the same faithful recording is possible, and four complete
# laws realize it. Prepared bath=1 is a necessary local excitation resource.
assert (1,1,0) in [t[(1,0,1)] for t in selected]

# Involution means the uniform 8-state deterministic Markov kernel has
# microscopic detailed balance: P(s,t)=P(t,s) for every fullstate pair.
for t in involutions:
    assert all(int(t[s]==u)==int(t[u]==s) for s in S for u in S)

# The selected non-involutive rules can be distinguished already after two
# contacts at x=1; the involutive subset instead has infinite prep alias.
noninvolutive=[t for t in selected if not involutive(t)]
assert len(noninvolutive)==2
assert all(iterate(t,(1,0,1),2)!=(1,0,1) for t in noninvolutive)

print('PASS: 36 strict integer-N-conserving 3-bit reversible contact laws')
print('PASS: 4 laws share both source-preserving prepared blank recordings')
print('PASS: 2 selected laws are involutive with uniform detailed balance')
print('PASS: these 2 differ physically but share ALL prepared full-state histories')
print('PASS: a new physically preparable N=1 contact would distinguish them')
print('PASS: one bath token needed to copy source excitation at fixed source/N')
print('NEG: neither additive conservation nor detailed balance selects an event law')
print('CAUTION: selected bits, bath resource and law family are REP, not physics GEN')
print('differentiating N=1 input:',found,'A->',A[found],'B->',B[found])
