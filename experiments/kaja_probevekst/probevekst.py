#!/usr/bin/env python3
"""Compositional probes on black-box finite Moore machines (REP/DER/DEM/NEG).
No claim of physical GTRCM generation, self-modifying CORE, or consciousness.
Run with Python 3.9+; standard library only.
"""
from __future__ import annotations
from collections import defaultdict, deque
from dataclasses import dataclass
from itertools import product
from random import Random
AB = ('a','b')

@dataclass(frozen=True)
class Machine:
    output: tuple[int,...]
    a: tuple[int,...]
    b: tuple[int,...]

    @property
    def n(self): return len(self.output)

    def run(self, state, word):
        for letter in word:
            state = (self.a if letter=='a' else self.b)[state]
        return self.output[state]


class Oracle:
    def __init__(self, machine, allowed):
        self.__machine = machine
        self.allowed = tuple(allowed)
        self.cache = {}
        self.calls = 0
        self.effort = 0

    def query(self, state, word):
        assert state in self.allowed
        assert all(x in AB for x in word)
        key=(state,word)
        if key not in self.cache:
            self.cache[key]=self.__machine.run(state,word)
            self.calls+=1
            self.effort+=len(word)
        return self.cache[key]


def groups(oracle, tests):
    partition=defaultdict(list)
    for s in oracle.allowed:
        partition[tuple(oracle.query(s,w) for w in tests)].append(s)
    return tuple(sorted(tuple(group) for group in partition.values()))


def discover(oracle, seed=('',)):
    """Only knows preparation IDs and outputs, never hidden transitions.
    Repeatedly prefixes a primitive to ALREADY retained distinguishing tests.
    """
    probes=list(dict.fromkeys(seed))
    history=[]
    for _ in range(200):
        partition=groups(oracle,probes)
        candidates=sorted({a+w for w in probes for a in AB}-set(probes),
                          key=lambda w:(len(w),w))
        scores=[]
        for word in candidates:
            gain=sum(oracle.query(block[i],word)!=oracle.query(block[j],word)
                     for block in partition
                     for i in range(len(block)) for j in range(i+1,len(block)))
            scores.append(gain)
        best=max(scores,default=0)
        history.append((len(probes),len(partition),best))
        if best==0:
            return {'probes':tuple(probes),'partition':partition,'rounds':len(history)-1}
        probes.append(candidates[scores.index(best)])
    raise AssertionError('no convergence')


def gate(k):
    """a advances a hidden phase, b reveals bit only at phase k."""
    n=2*(k+1)+2
    s0,s1=n-2,n-1
    out=[0]*n
    out[s1]=1
    a=list(range(n));b=list(range(n))
    for z in (0,1):
        for i in range(k+1):
            idx=z*(k+1)+i
            a[idx]=z*(k+1)+min(k,i+1)
            b[idx]=s1 if z and i==k else s0
    a[s0]=b[s0]=s0
    a[s1]=b[s1]=s1
    return Machine(tuple(out),tuple(a),tuple(b))


def witness(m,s,t,limit):
    """Independent product-pair BFS verifier."""
    todo=deque([(s,t,'')]);seen={(s,t)}
    while todo:
        a,b,word=todo.popleft()
        if m.output[a]!=m.output[b]: return word
        if len(word)==limit: continue
        for letter,trans in [('a',m.a),('b',m.b)]:
            nxt=(trans[a],trans[b])
            if nxt not in seen:
                seen.add(nxt);todo.append((nxt[0],nxt[1],word+letter))
    return None


def independent_check(m,r):
    for i in range(m.n):
        for j in range(i+1,m.n):
            predicted=any(m.run(i,w)!=m.run(j,w) for w in r['probes'])
            actual=witness(m,i,j,m.n-1) is not None
            assert predicted==actual,(i,j,r)


def main():
    print('GATE: k, states, discovered probe, refinements, queries')
    for k in range(1,9):
        m=gate(k);oracle=Oracle(m,range(m.n));r=discover(oracle)
        w='a'*k+'b'
        assert witness(m,0,k+1,k+1)==w and w in r['probes']
        independent_check(m,r)
        print(k,m.n,w,r['rounds'],oracle.calls)

    m=gate(5);blind=discover(Oracle(m,(0,6)))
    assert blind['probes']==('',) and witness(m,0,6,10)=='aaaaab'
    print('Negative control: endpoint-only learner stops prematurely:',blind['probes'])

    for horizon in range(1,9):
        m=gate(horizon)
        for n in range(horizon+1):
            for letters in product(AB,repeat=n):
                w=''.join(letters)
                assert m.run(0,w)==m.run(horizon+1,w)
        assert m.run(0,'a'*horizon+'b')!=m.run(horizon+1,'a'*horizon+'b')
    print('PASS: all tested horizons h=1..8 indistinguishable through h, distinct at h+1')

    for k in (3,5,7):
        m=gate(k);calls=0;effort=0;found=None
        for n in range(k+2):
            for letters in product(AB,repeat=n):
                w=''.join(letters);calls+=2;effort+=2*n
                if m.run(0,w)!=m.run(k+1,w):
                    found=w;break
            if found: break
        assert found=='a'*k+'b'
        print('Blind BFS:',k,found,calls,effort)

    m=gate(5);s0=m.n-2;s1=m.n-1
    muted=Machine(m.output,m.a,tuple(s0 if x==s1 else x for x in m.b))
    assert witness(muted,0,6,muted.n-1) is None
    print('PASS: no exposed difference when b is disabled')

    train=gate(6);stored=discover(Oracle(train,range(train.n)))['probes']
    for flip in (False,True):
        m=gate(7)
        if flip: m=Machine(m.output,m.b,m.a)
        cold_oracle=Oracle(m,range(m.n));cold=discover(cold_oracle)
        warm_oracle=Oracle(m,range(m.n));warm=discover(warm_oracle,stored)
        independent_check(m,cold);independent_check(m,warm)
        assert cold['partition']==warm['partition']
        print('TRANSFER flip=',flip,'cold',cold['rounds'],cold_oracle.calls,
              cold_oracle.effort,'warm',warm['rounds'],warm_oracle.calls,warm_oracle.effort)

    rng=Random(20261018)
    for n in (4,6,8):
        earlier=newly=all_pairs=0
        for _ in range(30):
            m=Machine(tuple(rng.randrange(2) for _ in range(n)),
                      tuple(rng.randrange(n) for _ in range(n)),
                      tuple(rng.randrange(n) for _ in range(n)))
            o=Oracle(m,range(n));r=discover(o);independent_check(m,r)
            for i in range(n):
                for j in range(i+1,n):
                    all_pairs+=1
                    if all(m.run(i,w)==m.run(j,w) for w in ('','a','b')):
                        earlier+=1
                        newly+=any(m.run(i,w)!=m.run(j,w) for w in r['probes'])
        print('RANDOM n=',n,'pairs=',all_pairs,'unsplit=',earlier,'new=',newly)
    print('ALL CHECKS PASS')


if __name__=='__main__': main()
