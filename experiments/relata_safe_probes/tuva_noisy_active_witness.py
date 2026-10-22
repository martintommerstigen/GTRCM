#!/usr/bin/env python3
"""GTRCM: noise-sensitive conserving active witnesses in Tuva's 4-ring.
REP/DER/NEG only; no physical GEN. Python standard library.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

S = {k: [sum(1 << i for i in ids) for ids in combinations(range(4), k)]
     for k in (1, 2)}
N, B = {}, {}
for s in range(16):
    for e in range(4):
        j = (e + 1) % 4
        hit = int(bool(s & (1 << e)) and not bool(s & (1 << j)))
        N[s,e] = s ^ ((1 << e) | (1 << j)) if hit else s
        B[s,e] = hit
        assert N[s,e].bit_count() == s.bit_count()

def run(s,word):
    out = []
    for e in word:
        out.append(B[s,e]); s = N[s,e]
    return tuple(out),s

def kernel(n,p,d):
    return [[sum(comb(h,j)*comb(n-h,y-j)*p**(h+y-2*j)
                 *(d-p)**(n-h-y+2*j)
                 for j in range(max(0,y-(n-h)), min(h,y)+1))
             for y in range(n+1)] for h in range(n+1)]

def score_count(counts,ker):
    return sum(min(3*sum(ker[counts[i]][y] for i in range(4)),
                   2*sum(ker[counts[i]][y] for i in range(4,10)))
               for y in range(len(ker)))

def exhaustive_count():
    original=tuple(S[1]+S[2]); counts0=(0,)*10
    found=[]; winners={}; exact8=0
    ker={p:kernel(8,p,20) for p in (1,2,4)}
    for n in range(1,9):
        passed=0
        def visit(t,states,counts,word):
            nonlocal passed, exact8
            if t==n:
                if n==8:
                    for p,k in ker.items():
                        value=score_count(counts,k)
                        if p not in winners or value < winners[p][0]:
                            winners[p]=(value,word,1)
                        elif value == winners[p][0]:
                            winners[p]=(value,winners[p][1],winners[p][2]+1)
                if set(counts[:4]).isdisjoint(counts[4:]):
                    passed+=1
                    if n==8: exact8+=1
                return
            for e in range(4):
                visit(t+1, tuple(N[s,e] for s in states),
                      tuple(counts[i]+B[s,e] for i,s in enumerate(states)),
                      word+(e,))
        visit(0,original,counts0,())
        found.append(passed)
    assert found == [0,0,0,0,0,0,0,36]
    w8=(0,2,1,3,0,2,1,3)
    for p,(value,word,ties) in winners.items():
        assert value==score_count(tuple(sum(run(s,w8)[0]) for s in original), ker[p])
        assert ties==32
    assert exact8==36
    print('Noiseless count-only exact separating words length 1..8:',found)
    print('8-count globally Bayes-optimal at error 5,10,20%:',
          [(p, F(v,24*20**8),times) for p,(v,word,times) in winners.items()])
    return w8

def record_error(word,p,d):
    n=len(word); dist=[Counter(),Counter()]
    for j,k in enumerate((1,2)):
        for s in S[k]:
            actual,_=run(s,word)
            for out in product((0,1),repeat=n):
                flips=sum(x!=y for x,y in zip(actual,out))
                dist[j][out] += F(p**flips*(d-p)**(n-flips),d**n*len(S[k]))
    return sum((min(dist[0][y],dist[1][y])
                for y in product((0,1),repeat=n)),F(0))/2

def best5(p,d=10):
    n=5; patterns=tuple(product((0,1),repeat=n)); km={}
    for t in patterns:
        km[t]=[p**sum(x!=y for x,y in zip(t,out))
               *(d-p)**sum(x==y for x,y in zip(t,out)) for out in patterns]
    best=None; winners=[]
    for w in product(range(4),repeat=n):
        a=[run(s,w)[0] for s in S[1]]
        b=[run(s,w)[0] for s in S[2]]
        value=sum(min(3*sum(km[t][i] for t in a),
                      2*sum(km[t][i] for t in b)) for i in range(32))
        if best is None or value < best: best=value;winners=[w]
        elif value == best: winners.append(w)
    return F(best,24*d**5), winners

def binom_dist(n,p):
    return [F(comb(n,j))*p**j*(1-p)**(n-j) for j in range(n+1)]

def convolve(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j] += x*y
    return c

def prepared_error(blocks,epsilon):
    # After one w8 preparation block: every later w8 gives 4 hits for K1
    # and 8 hits for K2, regardless of which initial configuration was used.
    M=blocks
    d1=convolve(binom_dist(4*M,1-epsilon),binom_dist(4*M,epsilon))
    d2=binom_dist(8*M,1-epsilon)
    return sum((min(x,y) for x,y in zip(d1,d2)),F(0))/2

def audit():
    w5=(0,3,2,1,0); alt=(0,2,1,3,0)
    assert {run(s,w5)[0] for s in S[1]}.isdisjoint(
           {run(s,w5)[0] for s in S[2]})
    assert record_error(w5,0,10)==0
    assert record_error(alt,0,10)==F(1,12)
    w8=exhaustive_count()
    assert [sum(run(s,w8)[0]) for s in S[1]] == [4,3,4,3]
    assert [sum(run(s,w8)[0]) for s in S[2]] == [5,8,7,7,6,5]
    for k in (1,2):
        for s in S[k]:
            _,end=run(s,w8)
            _,end2=run(end,w8)
            assert end2==end  # W^2=W: active state preparation
            signal,_=run(end,w8)
            assert sum(signal) == (4 if k==1 else 8)
    assert len({run(s,w8)[1] for s in range(16)}) == 7
    for p in (0,1,2):
        err,words=best5(p)
        assert len(words)==(4 if p<=1 else 16)
        assert (w5 if p<=1 else alt) in words
        print('optimal 5-step error',p,'/10',err,'winner_count',len(words))
    for p,d in ((1,20),(1,10),(1,5)):
        e=F(p,d)
        # First block prepares; later blocks have deterministically different
        # underlying count, but independently flipped readout bits.
        print('noise',str(e),'risk 5-ordered',record_error(w5,p,d),
              'risk 8-count',F(score_count(tuple(sum(run(s,w8)[0])
                  for k in (1,2) for s in S[k]),kernel(8,p,d)),24*d**8),
              'risk after prep + one block',prepared_error(1,e),
              'risk after prep + two blocks',prepared_error(2,e))
    assert prepared_error(1,F(1,10)) < F(37,1000)
    assert prepared_error(2,F(1,10)) < F(1,100)
    print('PASS: complete exact finite audit; no physical GEN')

if __name__=='__main__':audit()
