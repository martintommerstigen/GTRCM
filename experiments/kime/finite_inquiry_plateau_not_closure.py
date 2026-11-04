#!/usr/bin/env python3
"""Kime R84: NO finite observational horizon certifies complete
Myhill-Nerode predictive individuation without extra model class bounds.

For any max observed full-word length L, define regular languages:
 L0={binary strings avoiding 11 with even number of 1s};
 L1=L0 symmetric_difference {0^(L+1)}.
Both are REGULAR because a finite singleton language is regular and
regular languages are closed under symmetric difference.
They agree on ALL test words of length <=L, yet disagree on a
specific, admissible w of length L+1.

Project-specific R83 stress:
 all observed histories |h|<=7 and tested suffixes |s|<=8
 have |h+s|<=15, so L0 and L1 with w=0^16 produce EXACTLY the
 same 255*511 tested observable response table and hence the SAME
 5 apparent predictive states at max horizon 8.
At suffix length9, 0^7 with suffix0^9 accesses w and breaks
a previously merged operational class: in L1 >=6 states.
Thus a plateau under current probes does NOT prove complete
underlying predictive closure. This corrects potential misuse of R83.

No epistemic oracle can defeat this without further assumptions,
access restrictions or real new experiments; models are scripted
regular languages not actual physics.
"""
from itertools import product
from collections import defaultdict

def words(n):
    return ["".join(t) for k in range(n+1) for t in product("01",repeat=k)]

def base(w):return "11" not in w and (w.count("1")%2)==0

def challenger(w,L):return base(w)!=(w=="0"*(L+1))

def groups(histories,futures,accept):
    g=defaultdict(list)
    for h in histories:
        sig=tuple(int(accept(h+s)) for s in futures)
        g[sig].append(h)
    return g

def main():
    tested=0
    for L in range(0,16):
        for w in words(L):
            assert base(w)==challenger(w,L)
            tested+=1
        witness="0"*(L+1)
        assert base(witness)!=challenger(witness,L)
        print('L=',L,'same all full words |w|<=L (',2**(L+1)-1,
              'tested words), first delayed witness length',L+1)
    H=7;K=8;L=H+K
    histories=words(H)
    futures=words(K)
    assert len(histories)==255 and len(futures)==511
    a=groups(histories,futures,base)
    b=groups(histories,futures,lambda w:challenger(w,L))
    assert set(a)==set(b)
    assert len(a)==len(b)==5
    assert all(a[s]==b[s] for s in a)
    witness_history="0"*7
    witness_suffix="0"*9
    assert base(witness_history+witness_suffix)
    assert not challenger(witness_history+witness_suffix,L)
    extended_futures=words(K+1)
    extended=groups(histories,extended_futures,lambda w:challenger(w,L))
    assert len(extended)>len(b)
    print('R83 protocol: ',len(histories),'histories x',len(futures),
          'future suffixes =',len(histories)*len(futures),
          'responses IDENTICAL in L0/L1, FIVE classes in both')
    print('one further future depth k=9 yields',len(extended),
          'predictive classes in delayed-challenger process')
    print('total exact complete-word checks',tested)
    print('PASS: a finite apparent individuation plateau is not an absolute closure theorem.')
    print('LIMIT: one-word adversarial regular language is a math countermodel,'
          ' not evidence nature actually contains a delayed special event.')
if __name__=='__main__':main()
