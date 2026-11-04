#!/usr/bin/env python3
"""Kime R26. Exact macro closure can coexist with invisible dissipation.

Chosen CTMC REP: (macro m in Z2, phase p in Z3), independent reversible
macro flips with rate eps and biased ring currents with rates a,b>0.
Macrolabels/states, clock, rates, Markov model and entropy-production
conventions are all ASSUMED; nothing here derives GTRCM K.
"""
from fractions import Fraction as F
from itertools import product
from math import log, isclose

PHASES=3
S=6

def idx(m,p): return 3*m+p

def generator(a,b,e):
    Q=[[F(0) for j in range(S)] for i in range(S)]
    for m,p in product(range(2),range(3)):
        i=idx(m,p)
        for j,rate in ((idx(m,(p+1)%3),a),(idx(m,(p-1)%3),b),(idx(1-m,p),e)):
            Q[i][j]+=rate
        Q[i][i]=-(a+b+e)
    return Q

def stochastic(Q,L):
    P=[[F(int(i==j))+Q[i][j]/L for j in range(S)] for i in range(S)]
    for row in P:
        assert sum(row)==1 and all(p>=0 for p in row)
    return P

def word_probability(P,m,p,word):
    v=[F(0)]*S
    v[idx(m,p)]=F(1)
    if word[0]!=m:return F(0)
    for y in word[1:]:
        w=[F(0)]*S
        for i in range(S):
            if v[i]==0:continue
            for j in range(S):
                if j//3 == y:
                    w[j] += v[i]*P[i][j]
        v=w
    return sum(v)

def macro_formula(m,word,e,L):
    if word[0]!=m:return F(0)
    p=e/L
    prob=F(1)
    for k in range(1,len(word)):
        prob *= p if word[k]!=word[k-1] else 1-p
    return prob

def main():
    e=F(1,2)
    L=F(6)
    rates=[(F(4),F(1)),(F(5,2),F(5,2)),(F(49,10),F(1,10)),(F(499,100),F(1,100))]
    checks=0
    for a,b in rates:
        Q=generator(a,b,e)
        assert all(sum(Q[i])==0 for i in range(S))
        assert all(sum(Q[i][j] for i in range(S))==0 for j in range(S)) # uniform stationarity
        assert all(sum(Q[idx(m,p)][idx(1-m,q)] for q in range(3))==e
                   for m,p in product(range(2),range(3)))
        P=stochastic(Q,L)
        for m,p in product(range(2),range(3)):
            for n in range(1,8):
                for word in product(range(2),repeat=n):
                    actual=word_probability(P,m,p,word)
                    expected=macro_formula(m,word,e,L)
                    assert actual==expected,(a,b,m,p,word,actual,expected)
                    checks+=1
        sigma=float(a-b)*log(float(a/b)) if a!=b else 0.
        print('rates',str(a),str(b),'total activity',str(a+b),
              'macro flip rate',str(e),'hidden entropy production k_B/t',f'{sigma:.12f}')
    assert checks==4*2*3*(2**8-2) # lengths 1..7, 2+4+...+128 = 254
    print('PASS exact macro path probabilities',checks,'/ ',checks)
    print('Every possible macro word is identical for every hidden phase preparation;')
    print('hidden current and physical dissipation differ despite fixed macro law.')
    print('For b->0+ at fixed a+b, hidden entropy production unbounded mathematically.')
    print('L not a natural clock: uniformization is a calculation embedding.')
if __name__=='__main__':main()
