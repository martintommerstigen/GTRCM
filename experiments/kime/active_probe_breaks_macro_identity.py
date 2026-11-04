#!/usr/bin/env python3
"""Kime R27: a previously exact macro object can lose exact closure under
a new physically operative contact.

Chosen CTMC REP. Model is the six-state macro/phase process from R26.
New gate changes macro-crossing rate only when hidden phase == 0.
Rate-based local probes distinguish same visible macro condition;
a waiting-time survival reveals non-exponential closure failure even when
hidden phase is initially stationary (uniform).
"""
from fractions import Fraction as F
from itertools import product

N=3
def idx(m,p):return 3*m+p

def gen(a,b,e,d):
    Q=[[F(0) for j in range(6)] for i in range(6)]
    for m,p in product(range(2),range(3)):
        i=idx(m,p)
        exits=((idx(m,(p+1)%3),a),(idx(m,(p-1)%3),b),
               (idx(1-m,p),e+(d if p==0 else 0)))
        for j,v in exits:Q[i][j]+=v
        Q[i][i]=-sum(v for j,v in exits)
    return Q

def matvec(Q,v):
    return [sum(Q[i][j]*v[j] for j in range(len(v))) for i in range(len(v))]

def main():
    a,b,e,d=F(4),F(1),F(1,2),F(1)
    base=gen(a,b,e,F(0))
    opened=gen(a,b,e,d)
    for Q,target in ((base,True),(opened,False)):
        block_exits=[sum(Q[idx(0,p)][idx(1,q)] for q in range(3))
                     for p in range(3)]
        print('probe on?',not target,'macro-A crossing hazards',list(map(str,block_exits)))
        assert (len(set(block_exits))==1) is target
    assert all(opened[idx(0,0)][idx(1,q)]==e+d if q==0
               else opened[idx(0,0)][idx(1,q)]==0 for q in range(3))
    # Restricted Q_A includes diagonal exit loss; exact survival derivatives.
    T=[row[:3] for row in opened[:3]]
    ones=[F(1)]*3
    first=matvec(T,ones)
    second=matvec(T,first)
    S0=F(1)
    S1=sum(first)/3
    S2=sum(second)/3
    h0=-S1
    # h'(0)= -S''(0)+[S'(0)]²
    hprime=-S2+S1*S1
    assert h0==e+d/3, (h0,e+d/3)
    assert hprime==-F(2,9)*d*d,(hprime,d)
    # A pure memoryless macro CTMC must have S'' = (S')².
    assert S2!=S1*S1
    print('Uniform hidden phase: survival derivatives S(0), S prime, S double prime:')
    print(str(S0),str(S1),str(S2))
    print('initial macro crossing hazard',str(h0),'and hazard slope',str(hprime))
    print('PASS: active gate makes identical macro preparations physically distinguishable')
    print('PASS: macro survival is non-exponential even for initially uniform hidden phase')
    print('NEG: baseline strong lumpability does not survive arbitrary new sensor/actuator')
    print('LIMIT: hidden phase/actuator and known rates are externally inserted REP')
if __name__=='__main__': main()
