#!/usr/bin/env python3
"""Kime R35. Even the full exact laws of TWO local 'delheter' do not
determine the joint physics. A continuum of physically different
joint CTMC generators has the same marginal generator for each bit.

Chosen REP: two binary response variables, a joint CTMC and rates.
For c in [0,1], A-alone flip=1-c, B-alone flip=1-c, both flip=c.
Then each marginal bit flips at EXACT rate 1, independently of hidden
other bit and all joint preparation. Joint parity flips at 2(1-c).
An actual pair-comparison contact (not just two isolated narratives)
can differentiate the couplings.
"""
from fractions import Fraction as F
from itertools import product
from math import exp,isclose

STATES=tuple(product((0,1),repeat=2))
def which(a,b):return STATES.index((a,b))

def qgen(c):
    Q=[[F(0) for j in range(4)] for i in range(4)]
    for a,b in STATES:
        i=which(a,b)
        for j,v in ((which(1-a,b),1-c),
                    (which(a,1-b),1-c),
                    (which(1-a,1-b),c)):
            Q[i][j]+=v
        Q[i][i]=-sum(Q[i])
    return Q

def embedded(Q,L):
    return [[F(int(i==j))+Q[i][j]/L for j in range(4)] for i in range(4)]

def probability(P,start,word,index):
    if STATES[start][index]!=word[0]:return F(0)
    v=[F(int(j==start)) for j in range(4)]
    for bit in word[1:]:
        v=[sum(v[i]*P[i][j] for i in range(4))
            if STATES[j][index]==bit else F(0) for j in range(4)]
    return sum(v)

def expected(word,st,L):
    if word[0]!=st:return F(0)
    prob=F(1)
    for x,y in zip(word,word[1:]):
        prob*= (F(1)/L if x!=y else 1-F(1)/L)
    return prob

def main():
    couplings=(F(0),F(1,4),F(3,4),F(1))
    L=F(3)
    checks=0
    for c in couplings:
        Q=qgen(c)
        assert all(sum(r)==0 for r in Q)
        P=embedded(Q,L)
        assert all(sum(r)==1 and all(v>=0 for v in r) for r in P)
        for start in range(4):
            for index in (0,1):
                local=STATES[start][index]
                for n in range(1,8):
                    for word in product((0,1),repeat=n):
                        actual=probability(P,start,word,index)
                        assert actual==expected(word,local,L),(c,start,index,word,actual)
                        checks+=1
        # parity flip rate includes solo flips but not joint/coincident flips.
        for start,(a,b) in enumerate(STATES):
            parity=a^b
            hazard=sum(Q[start][j] for j,(x,y) in enumerate(STATES) if (x^y)!=parity)
            assert hazard==2*(1-c)
        pflip=0.5*(1-exp(-4*(1-float(c))))
        print('c=',str(c),'individual bit rates=1,1; joint_event_rate=',str(2-c),
              'parity_flip_rate=',str(2*(1-c)),
              'parity_flip_prob_at_unit_comparison_time=',f'{pflip:.12f}')
    assert checks==4*4*2*(2**8-2),checks
    print('PASS exactly',checks,'different local observable words and preparations')
    print('No amount of observing one bit independently identifies joint event coupling c.')
    print('POS: physically accessible joint parity response distinguishes parameter c.')
    print('NEG: full exact laws for each delhet do NOT determine their composed physical law.')
    print('LIMIT: the joint state space, contact types and simultaneous flip are assumed, not generated.')
if __name__=='__main__':main()
