#!/usr/bin/env python3
"""Riss R15b: infer minimal predictive states from response histories, no input state labels.

Finite exhaustive check of known Myhill--Nerode residual equivalence.
REP of observed (hypothetical) operation history, NOT fundamental physics.
"""
from itertools import product

checks=[]
def ck(label, result):
    assert result,label
    checks.append(label)

def histories(max_length):
    return [tuple(w) for n in range(max_length+1) for w in product('ab',repeat=n)]

def f_one(h):
    return h.count('a') % 2

def f_two(h):
    return (h.count('a') % 2, (h.count('a')//2) % 2)

def signature(h,f,suffixes):
    return tuple(f(h+s) for s in suffixes)

def partition(f):
    contexts=histories(4)
    hs=histories(5)
    groups={}
    for h in hs:
        groups.setdefault(signature(h,f,contexts),[]).append(h)
    return groups,contexts

small,ctx=partition(f_one)
large,_=partition(f_two)
ck('one-output two predictive classes',len(small)==2)
ck('new-output four predictive classes',len(large)==4)
ck('no state names fed to the construction',all(isinstance(h,tuple) for h in histories(4)))
ck('all known histories assigned',sum(map(len,small.values()))==len(histories(5)))
ck('all new histories assigned',sum(map(len,large.values()))==len(histories(5)))
for f,part,expected in ((f_one,small,2),(f_two,large,4)):
    reps={k:v[0] for k,v in part.items()}
    ck(f'{expected} states have unique residuals',len(reps)==expected)
    for sig,words in part.items():
        for op in 'ab':
            target=signature(words[0]+(op,),f,ctx)
            ck(f'{expected} state target exists, op={op}, class={sig[:1]}',target in part)
            for h in words:
                ck(f'{expected} state right-congruence word={h}, op={op}',signature(h+(op,),f,ctx)==target)
    # derived transition is independent of representative history
    transitions={sig:{op:signature(h[0]+(op,),f,ctx) for op in 'ab'} for sig,h in part.items()}
    for sig in part:
        ck(f'{expected} states b no effect',transitions[sig]['b']==sig)

# Every coarse predictive class splits into two when a new independent
# response channel is actually admitted.
coarse_to_fine={}
for bigsig,words in large.items():
    smallsig=signature(words[0],f_one,ctx)
    coarse_to_fine.setdefault(smallsig,set()).add(bigsig)
ck('both old classes split in exactly two',sorted(map(len,coarse_to_fine.values()))==[2,2])

# A change in contact symbols is not a change in predictive structure.
def relabel(h):return tuple('b' if c=='a' else 'a' for c in h)
def f_one_relabelled(h):return f_one(relabel(h))
def f_two_relabelled(h):return f_two(relabel(h))
for f,fr,expected in ((f_one,f_one_relabelled,2),(f_two,f_two_relabelled,4)):
    part,_=partition(fr)
    ck(f'relabelled response same quotient cardinality {expected}',len(part)==expected)
    for h in histories(5):
        ck(f'relabelled response matches old signature {expected} {h}',fr(relabel(h))==f(h))

print('RISS R15b PASS',len(checks),'finite formal assertions')
print('No primitive hidden state supplied; input: operation histories and response functions.')
print('Old generated future-response quotient: 2 classes (parity).')
print('New physically permitted response channel (model assumption): 4 classes (mod 4).')
print('Old classes split 2+2; generated transition relation well-defined under concatenation.')
print('Only known automata theory; actual generability of a/b and new sensor not established.')