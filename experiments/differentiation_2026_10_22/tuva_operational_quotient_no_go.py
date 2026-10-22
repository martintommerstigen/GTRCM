#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: quotient identities and finite observational horizon.
REP/DER/DEM/NEG, not proof of physical GEN. Python standard library.
"""
from itertools import product
from fractions import Fraction as Q
from math import ceil,log
A=('a','b')

def model(n):
    assert n>=2
    states=tuple(range(n+1))
    output=lambda s:int(s==n)
    def step(s,letter):
        if s==n:return n
        return min(n,s+1) if letter=='a' else 0
    return states,output,step

def partitions(n):
    states,out,step=model(n)
    colors={s:out(s) for s in states}
    counts=[len(set(colors.values()))]
    for _ in range(n+2):
        signatures={s:(colors[s],colors[step(s,'a')],colors[step(s,'b')])
                    for s in states}
        values=sorted(set(signatures.values()))
        rank={t:i for i,t in enumerate(values)}
        updated={s:rank[signatures[s]] for s in states}
        counts.append(len(set(updated.values())))
        if all((colors[s]==colors[t])==(updated[s]==updated[t])
               for s in states for t in states):
            break
        colors=updated
    return counts,colors

def evaluate(s,w,out,step):
    for x in w:s=step(s,x)
    return out(s)

def witness_depth(n):
    states,out,step=model(n)
    for length in range(n):
        for word in product(A,repeat=length):
            if evaluate(0,word,out,step)!=evaluate(1,word,out,step):
                return length,word
    raise AssertionError(n)

def metric_test(n):
    states,out,step=model(n)
    def length(x,y):
        if x==y:return None
        for d in range(n):
            for word in product(A,repeat=d):
                if evaluate(x,word,out,step)!=evaluate(y,word,out,step):
                    return d
        raise AssertionError((x,y))
    ell={(x,y):length(x,y) for x,y in product(states,repeat=2)}
    def dist(x,y):
        return Q(0) if x==y else Q(1,2**ell[(x,y)])
    assert all(ell[x,y]==(None if x==y else n-max(x,y))
               for x,y in product(states,repeat=2))
    for x,y,z in product(states,repeat=3):
        assert dist(x,z)<=max(dist(x,y),dist(y,z))
    for x,y,a in product(states,states,A):
        assert dist(step(x,a),step(y,a))<=2*dist(x,y)
    return dist(0,1),dist(step(0,'a'),step(1,'a'))

def explore(escape):
    if escape==0:return None
    p=escape*Q(1,16)
    expected=1/p
    n95=ceil(log(.05)/log(1-float(p)))
    return p,expected,n95

def run():
    for n in range(2,10):
        c,p=partitions(n)
        d,w=witness_depth(n)
        assert d==n-1 and w==('a',)*(n-1)
        assert c[0]==2 and max(c)==n+1
        assert len(set(p.values()))==n+1
        print('n',n,'classes by depth',c,'witness length',d)
    for n in range(2,8):
        x,y=metric_test(n)
        assert y==2*x
        print('ultrametric n',n,'before',x,'after a',y)
    for p in (2,3,5):
        trace=tuple(int(t%p==0) for t in range(16))
        assert all(trace[j]==trace[j+p] for j in range(16-p))
        print('cycle',p,trace)
    for eps in (Q(0),Q(1,100),Q(1,20),Q(1)):
        print('high-order probe escape',eps,'result',explore(eps))
    assert explore(Q(1,20))[1]==320
    posterior=(Q(15,16)**47)/(1+Q(15,16)**47)
    assert posterior<Q(1,20)
    print('posterior after 47 negative high-order tests',float(posterior))
    print('PASS')

if __name__=='__main__':run()
