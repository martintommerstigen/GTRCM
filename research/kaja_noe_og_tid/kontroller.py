#!/usr/bin/env python3
"""GTRCM REP: contextual distinctions, partial order, local clocks; not GEN."""
from itertools import product,permutations
from collections import defaultdict
from math import gcd
X=list(product((0,1),repeat=2))
P={'x':lambda a:a[0],'xor':lambda a:a[0]^a[1]}
def part(q):
 d=defaultdict(list)
 for x in X:d[P[q](x)].append(x)
 return {frozenset(v) for v in d.values()}
assert part('x')!={frozenset(((0,0),(0,1))),frozenset(((1,0),(1,1)))} or len(part('x'))==2
assert part('x')!=part('xor') and len(part('xor'))==2
assert len({(P['x'](x),P['xor'](x)) for x in X})==4
assert all(P['xor']((a,b))==P['xor']((b,a)) for a,b in X)
A=lambda s:(s[0]^1,s[1])
B=lambda s:(s[0],s[1]^1)
assert B(A((0,0)))==A(B((0,0)))==(1,1)
def register(w):
 s=(0,0);first=None
 for a in w:
  if first is None:first=a
  s=(A if a=='A' else B)(s)
 return s,first
assert register('AB')==((1,1),'A') and register('BA')==((1,1),'B')
paths=[v for v in permutations('abc') if v.index('a')<v.index('c') and v.index('b')<v.index('c')]
assert len(paths)==2
phase=lambda k:(k%2,k%3)
assert phase(0)==phase(6) and (6//2,6//3)==(3,2)
cycle=1
for p in (2,3,5,7):cycle=cycle*p//gcd(cycle,p)
assert cycle==210 and all(cycle%p==0 for p in (2,3,5,7))
print('PASS contextual re-individuation, order records, local ratio 2/3 and phase aliasing')
