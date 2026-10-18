#!/usr/bin/env python3
"""Kaja: finite-model objecthood audit; REP/DER/DEM/NEG, NOT ontological GEN."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

S=list(product(range(2), repeat=2)); ix={x:i for i,x in enumerate(S)}
O=lambda x:x[0]
P=lambda x:(x[0],x[1]^x[0])
M=lambda x:(x[0]^x[1],x[1])
I=lambda x:x

def partitions(n):
    def visit(labels,high):
        if len(labels)==n:
            yield tuple(labels)
            return
        for k in range(high+2):
            yield from visit(labels+[k],max(high,k))
    yield from visit([0],0)

def valid(q,fs):
    return all(O(S[i])==O(S[j]) and
               all(q[ix[f(S[i])]]==q[ix[f(S[j])]] for f in fs)
               for i in range(4) for j in range(i+1,4) if q[i]==q[j])

def minimum_classes(fs):
    return min(len(set(q)) for q in partitions(4) if valid(q,fs))

assert minimum_classes((I,))==2
assert minimum_classes((P,))==2
assert minimum_classes((M,))==4
assert minimum_classes((P,M))==4
assert all(M(M(x))==x for x in S)
assert M((1,1))==(0,1)
flip_both=lambda x:(1-x[0],1-x[1])
assert all(x!=flip_both(x) and (x[0]^x[1])==(flip_both(x)[0]^flip_both(x)[1]) for x in S)

counts=Counter()
funcs=[]
for t in product(range(4),repeat=4):
    f=lambda x,t=t:S[t[ix[x]]]
    counts[minimum_classes((f,))]+=1
    funcs.append(f)
assert counts=={2:64,3:96,4:96}
assert minimum_classes(funcs)==4
assert sum(counts.values())==256
print('all 256 maps:',dict(sorted(counts.items())))

for q in (F(1,20),F(1,5)):
    for k in (1,5,10):
        analytic=(1+(1-2*q)**k)/2
        independent=sum((q**sum(path)*(1-q)**(k-sum(path))
                         for path in product(range(2),repeat=k)
                         if sum(path)%2==0),F(0))
        assert analytic==independent
        print('disturbance',q,'steps',k,'retention',float(analytic))

n=7; x=1; history=[]
for t in range(n+1):
    history.append(x)
    x=((x<<1)&((1<<n)-1)) | (x>>(n-1))
assert history[0]==history[-1]
assert all(x.bit_count()==1 for x in history)
assert all(history[i]!=history[i+1] for i in range(n))
print('PASS: partitions, transitions, collective parity, moving pattern, robustness')
