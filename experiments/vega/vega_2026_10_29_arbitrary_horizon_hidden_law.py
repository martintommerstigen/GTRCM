#!/usr/bin/env python3
"""Vega: any finite observation depth can miss a different reversible full law.

On a physically represented finite binary register world, all local states
carry a selected mod-2 charge. Two different permutations conserve that charge,
share the EXACT full-current-state path through k events, then disagree at k+1.
This is conditional finite permutation math, not quantum or GTRCM GEN.
"""
from itertools import product

B=(0,1)

def sector(n):
    all_s=tuple(product(B,repeat=n))
    return tuple(s for s in all_s if sum(s)%2==0)

def pair(n,k):
    states=sector(n)
    N=len(states)
    assert N>=k+3
    # Ensure observer register (last physical bit) differs exactly at the
    # first discriminating outputs; none of the selected states is invented.
    lo=next(s for s in states if s[-1]==0)
    hi=next(s for s in states if s[-1]==1)
    rest=[s for s in states if s not in (lo,hi)]
    order=rest[:k+1]+[lo,hi]+rest[k+1:]
    assert len(order)==N and len(set(order))==N
    f={order[i]:order[(i+1)%N] for i in range(N)}
    g=f.copy()
    g[order[k]],g[order[k+1]]=f[order[k+1]],f[order[k]]
    # Identity on unused parity sector. All bit patterns are actual states.
    for s in product(B,repeat=n):
        if s not in f:f[s]=s;g[s]=s
    assert len(set(f.values()))==2**n
    assert len(set(g.values()))==2**n
    for s in f:
        assert sum(s)%2==sum(f[s])%2==sum(g[s])%2
    x=order[0]
    for _ in range(k):
        assert f[x]==g[x]
        x=f[x]
    assert x==order[k]
    assert f[x]==lo and g[x]==hi
    assert f[x][-1]!=g[x][-1]
    return (order[0],f,g,N)

def test(n,k):
    start,f,g,N=pair(n,k)
    x=y=start
    for t in range(1,k+1):
        x,y=f[x],g[y]
        assert x==y
    x,y=f[x],g[y]
    assert x!=y and x[-1]!=y[-1]
    return N

counts=[]
for n in range(3,9):
    N=2**(n-1)
    for k in range(1,N-2):
        counts.append((n,k,test(n,k)))
assert len(counts)==sum(2**(n-1)-3 for n in range(3,9))

# With no physically available intervention leading into the differing sector,
# no amount of repetition proves the laws equal: a disjoint inert sector can
# remain observationally unreachable. Both laws are identity on odd-parity data.
start,f,g,_=pair(4,3)
odd=next(s for s in f if sum(s)%2==1)
assert f[odd]==g[odd]==odd
for _ in range(100): odd=f[odd]
assert f[odd]==g[odd]

print('PASS: two distinct charge-preserving reversible fullworld laws')
print('PASS: identical every full register for k steps, differ at step k+1')
print('PASS: at first difference, physically present witness bit differs')
print('PASS: unreachable inert parity sector can stay identical forever')
print('PASS:',len(counts),'independent (n,k) constructions, n=3..8, k up to 2^(n-1)-3')
print('CAUTION: all bits, law permutations and event succession are assumed REP')
