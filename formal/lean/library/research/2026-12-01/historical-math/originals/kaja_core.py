"""Compact verified core; full 11-control suite is endogen_prover.py."""
from collections import deque
from itertools import product

def successors(t):
    x,gate,shadow,fuel=t
    for i in range(3):
        j=i+1
        if ((x>>i)&1)!=((x>>j)&1):
            yield 'swap',(x^(1<<i)^(1<<j),gate,shadow,fuel)
    if (x&5)==5 and gate==shadow==0:
        yield 'train',(x,1,1,fuel)
    if gate==fuel==1 and not (x&8):
        yield 'probe',(x|8,gate,shadow,0)

def reachable(start):
    out={start};q=deque([start])
    while q:
        for _,v in successors(q.popleft()):
            if v not in out:out.add(v);q.append(v)
    return out

pre=(5,0,0,1);post=(5,1,1,1);spent=(13,1,1,0)
for x,g,a,f in product(range(16),range(2),range(2),range(2)):
    state=(x,g,a,f)
    for _,v in successors(state):
        assert x.bit_count()+f==v[0].bit_count()+v[3]
        assert (x.bit_count()+g+a+f)%2==(v[0].bit_count()+v[1]+v[2]+v[3])%2
r=[reachable(z) for z in (pre,post,spent)]
assert list(map(len,r))==[16,10,4] and r[2]<r[1]<r[0]
assert post==dict(successors(pre))['train']
assert spent==dict(successors(post))['probe']
assert 'probe' not in dict(successors(pre))
assert 'probe' in dict(successors(post))
for state in r[0]:assert reachable(state)<=r[0]
assert sum(1 for x,g,a,f in product(range(16),range(2),range(2),range(2))
           if x.bit_count()+f==3 and g==a)==20
print('PASS: 128-state conservation, immediate new probe, 16->10->4 reachability, 20 invariant-compatible states')
