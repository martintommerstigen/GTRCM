#!/usr/bin/env python3
"""Short independent reproducer for Kaja's GTRCM memory-return counterexample.
Uses exact fractions. Full seven-test script is attached in the conversation.
This is a REPRESENTATION/conditional DER, not GEN from GTRCM.
"""
from fractions import Fraction as F

a=F(1,4)
two=((F(1,3),F(1,10)),(F(2,3),F(1,10)))
three=((F(1,4),F(3,80)),(F(1,2),F(1,8)),(F(3,4),F(3,80)))

def K(m,j):
    return sum((w*p**j for p,w in m),F(0))

def gain(m):
    return sum((w/(1-p) for p,w in m),F(0))

def pulse(m,n):
    x=[F(0)]
    for t in range(n):
        memory=sum((K(m,j)*x[t-1-j] for j in range(t)),F(0))
        x.append(a*x[t]+memory+(F(1) if t==0 else F(0)))
    return x

def hankel(m,n):
    return [[K(m,i+j) for j in range(n)] for i in range(n)]

def det2(M):
    return M[0][0]*M[1][1]-M[0][1]*M[1][0]

def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
           -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
           +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))

assert K(two,0)==K(three,0)==F(1,5)
assert K(two,1)==K(three,1)==F(1,10)
assert gain(two)==gain(three)==F(9,20)
assert K(two,2)==F(1,18)
assert K(three,2)==F(7,128)
assert K(two,2)-K(three,2)==F(1,1152)
x,y=pulse(two,15),pulse(three,15)
assert x[:5]==y[:5] and x[5]-y[5]==F(1,1152)
assert det2(hankel(two,2))==F(1,900)
assert det3(hankel(two,3))==0
assert det3(hankel(three,3))==F(9,52428800)
print("PASS: same immediate/one-lag/steady response, different delayed response")
print("K0:",K(two,0),"K1:",K(two,1),"steady:",gain(two))
print("K2 gap:",K(two,2)-K(three,2),"x5 gap:",x[5]-y[5])
print("Hankel ranks: two modes 2; three modes 3")
