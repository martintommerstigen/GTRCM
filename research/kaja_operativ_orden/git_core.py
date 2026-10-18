#!/usr/bin/env python3
"""GTRCM REP: state-relative operation order, active distinctions and archive.
Finite toy only; all operations are stipulated. No ontological generation.
"""
from itertools import product
from collections import deque
from math import log2

S=list(product(range(2), repeat=3))  # (a,b,m)
def A(s):
    a,b,m=s;return (1-a,b,m)
def B(s):
    a,b,m=s;return (a,b^int(m==0 or a==1),m)
def W(s):
    a,b,m=s;return (a,b,int(a==1 and b==0 or m==1))
OPS={'A':A,'B':B,'W':W}
def run(s,w):
    for op in w:s=OPS[op](s)
    return s
def obs(s):return s[:2]
def words(n):
    return [()] + [w for k in range(1,n+1) for w in product('AB',repeat=k)]
def partition(n):
    d={}
    for s in S:
        signature=tuple(tuple(obs(run(s,w[:j])) for j in range(len(w)+1)) for w in words(n))
        d.setdefault(signature,[]).append(s)
    return list(d.values())
def reach(s):
    seen={s};pending=deque([s])
    while pending:
        v=pending.popleft()
        for fn in OPS.values():
            w=fn(v)
            if w not in seen:seen.add(w);pending.append(w)
    return seen

def record_and_restore(s):
    e=0
    s=A(s);s=B(s)
    e ^= s[1] # reversible classical copy into an initially cleared e
    s=B(s);s=A(s)
    return s,e

for s in S:
    assert A(A(s))==B(B(s))==s
    assert W(W(s))==W(s)
u=(1,0,0);t=W(u)
assert t==(1,0,1) and obs(u)==obs(t)
for w in ('','A','B','BA'):
    assert obs(run(u,w))==obs(run(t,w))
assert obs(run(u,'AB'))==(0,1) and obs(run(t,'AB'))==(0,0)
assert [len(partition(n)) for n in range(4)]==[4,6,8,8]
for a,b in product(range(2),repeat=2):
    assert run((a,b,0),'AB')==run((a,b,0),'BA')
    assert obs(run((a,b,1),'AB'))!=obs(run((a,b,1),'BA'))
# Operators that touch the same a-coordinate can commute nevertheless.
def C(s):return (s[0]^1,s[1]^1,s[2])
assert all(C(A(s))==A(C(s)) for s in S)
assert record_and_restore(u)==(u,1)
assert record_and_restore(t)==(t,0)
assert (len(reach(u)),len(reach(t)))==(8,4)
# Noisy binary record with unbiased prior: mutual information is 1-h2(e).
def h2(p):
    if p in (0,1):return 0.0
    return -p*log2(p)-(1-p)*log2(1-p)
assert abs(1-h2(0.1)-0.5310044064107188)<1e-12
print('PASS: 8 full states, 4/6/8 probe-equivalence classes,')
print('classical history-conditioned noncommutativity, restored specimen,')
print('one-bit external record, 8->4 reachable reduction, noisy record.')
