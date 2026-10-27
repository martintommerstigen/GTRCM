#!/usr/bin/env python3
"""Conditional GTRCM capacity-to-Fourier bandlimit and hidden-participant NEG.
Known cycle algebra + Fourier series; no claim of fundamental GEN.
Requires sympy,numpy.
"""
from itertools import product
from math import pi
import sympy as S
import numpy as np

B=S.zeros(4,4)
for j,(a,b) in enumerate(((0,1),(1,2),(3,2),(0,3))):
    B[a,j]-=1;B[b,j]+=1
cycle=S.Matrix([1,1,-1,-1])
assert B*cycle==S.zeros(4,1) and B.rank()==3
for K in (0,4,8,12,16):
    N=K//4
    feasible=[]
    for m in product(range(-N,N+1),repeat=4):
        if sum(abs(k) for k in m)<=K and B*S.Matrix(m)==S.zeros(4,1):
            feasible.append(m)
    predicted=[tuple(int(z*n) for z in cycle) for n in range(-N,N+1)]
    assert sorted(feasible)==sorted(predicted)
    print("PASS event budget K",K,"max Fourier harmonic",N)
# Primitive H(F,h)=-g*h*cos(F), with physical hidden h=+/-1.
# Minimization over h produces H_eff=-g*abs(cos(F)).
# Its Fourier series has infinitely many even harmonics:
# abs(cos F) = 2/pi + 4/pi sum_{n>=1}(-1)^(n-1)*cos(2nF)/(4n²-1).
L=131072
theta=2*pi*np.arange(L)/L
v=abs(np.cos(theta))
for n in range(1,11):
    numeric=2*np.mean(v*np.cos(2*n*theta))
    exact=4/pi*(-1)**(n-1)/(4*n*n-1)
    assert abs(numeric-exact)<3e-10
    print("PASS hidden participant generated harmonic",2*n,":",exact)
for th in (0,pi/4,pi/2,3*pi/4,pi):
    assert abs(min(-np.cos(th),np.cos(th))+abs(np.cos(th)))<1e-14
print("NEG finite primitive harmonic budget does not imply finite EFFECTIVE bandwidth")
print("OPEN justify event budget, admissible plaquette-only locality,")
print("OPEN physical preparation, readout and hidden-participant equilibrium")
