#!/usr/bin/env python3
"""Tuva/GTRCM: irreversible two-bit fixed points. REP/DER/DEM/NEG; not GEN.
Python 3.10+, standard library; no physical theory inferred from Boolean bits.
"""
from collections import Counter
from itertools import product
from math import log2
S = tuple(product((0, 1), repeat=2))
le = lambda a, b: all(x <= y for x, y in zip(a, b))

def M_A(z): return (1, z[1])
def M_B(z): return (z[0], z[1] | z[0])
def X_A(z): return (z[0] | (1-z[1]), z[1])
def X_B(z): return (z[0], z[1] | (1-z[0]))

def run(word, A, B, s=(0,0)):
    for letter in word: s = (A if letter == 'A' else B)(s)
    return s

def props(f):
    return (all(f(f(x)) == f(x) for x in S),
            all(le(f(x), f(y)) for x in S for y in S if le(x, y)))

def entropy(counts):
    n = sum(counts.values())
    return -sum((v/n)*log2(v/n) for v in counts.values() if v)

def main():
    for label, A, B in (('saturating',M_A,M_B),('inhibitory',X_A,X_B)):
        for f in (A, B):
            assert props(f)[0] and all(le(x, f(x)) for x in S)
            assert len(set(map(f, S))) < 4
            assert props(f)[1] == (label == 'saturating')
        ab, ba = run('AB',A,B), run('BA',A,B)
        assert ab != ba and (ab[0] | ab[1]) == (ba[0] | ba[1]) == 1
        assert ab[1] != ba[1]  # active write-once y-probe reveals difference
        print(label, 'AB', ab, 'BA', ba)
    assert run('ABB',M_A,M_B) == run('BAB',M_A,M_B) == (1,1)
    for n in range(1,14):
        m = Counter(run(w,M_A,M_B) for w in product('AB', repeat=n))
        x = Counter(run(w,X_A,X_B) for w in product('AB', repeat=n))
        assert m == Counter({(0,0):1,(1,0):n,(1,1):2**n-n-1})
        assert x == Counter({(1,0):2**(n-1),(0,1):2**(n-1)})
    for n in (2,5,10,20):
        total = 2**n
        h = entropy(Counter({(0,0):1,(1,0):n,(1,1):total-n-1}))
        print('n',n,'P_not_saturated',(n+1)/total,'H_bits',h)
    choices = [[y for y in S if le(x,y)] for x in S]
    fs = []
    for targets in product(*choices):
        lookup = dict(zip(S,targets))
        fs.append(lambda x, lookup=lookup: lookup[x])
    assert len(fs) == 16
    assert sum(len(set(map(f,S)))==4 for f in fs) == 1
    assert Counter(map(props,fs)) == {(True,True):7,(True,False):5,
                                      (False,True):2,(False,False):2}
    idem = [f for f in fs if props(f)[0]]
    distinct = [(f,g) for f in idem for g in idem
                if g(f((0,0))) != f(g((0,0)))]
    locked = [(f,g) for f,g in distinct
              if all(h(z)==z for h in (f,g)
                     for z in (g(f((0,0))), f(g((0,0)))))]
    assert len(idem) == 12 and len(distinct) == 38 and len(locked) == 22
    assert all(not (props(f)[1] and props(g)[1]) for f,g in locked)
    print('inflationary 16, idempotent 12, ordered pairs 144, '
          'order-sensitive 38, locked 22, locked monotone pairs 0')
    mono = [f for f in fs if props(f)[1]]
    assert len(mono) == 9
    for f in mono:
        for g in mono:
            a, b = (0,0), (0,0)
            for _ in range(4): a, b = g(f(a)), f(g(b))
            assert a == b and f(a) == g(a) == a
    print('81 monotone fair-schedule comparisons: PASS')
    print('PASS')

if __name__ == '__main__': main()
