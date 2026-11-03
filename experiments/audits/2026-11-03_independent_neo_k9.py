#!/usr/bin/env python3
"""Independent exact-rational holdout for Neo's k=9 specification; 2026-11-03."""
from fractions import Fraction as Q
from math import comb
N=10
x=[Q(i,N) for i in range(N+1)]
e=Q(1,2*(N+1)*max(comb(N,i) for i in range(N+1)))
a=[Q(1,N+1)+e*(-1)**i*comb(N,i) for i in range(N+1)]
b=[Q(1,N+1)-e*(-1)**i*comb(N,i) for i in range(N+1)]
assert min(a+b)>0 and sum(a)==sum(b)==1

def event(w,m,h):
    return sum((w[i]*x[i]**h*(1-x[i])**(m-h) for i in range(N+1)),Q(0))
def distance(m):
    return sum((comb(m,h)*abs(event(a,m,h)-event(b,m,h)) for h in range(m+1)),Q(0))/2
for m in range(10): assert distance(m)==0
assert distance(10)==Q(288,4296875)
assert sum((a[i]-b[i])*x[i]**N for i in range(N+1))==Q(9,68750000)
assert distance(10)==2**(N-1)*Q(9,68750000)
assert sum(a[i]*x[i] for i in range(N+1))==sum(b[i]*x[i] for i in range(N+1))
print('PASS k=9 m<=9 TV=0; m=10 TV=',distance(10),'=',float(distance(10)))
print('PASS signed 10th moment gap=',Q(9,68750000))
print('PASS redraw per trial TV=0 at every length (same mean)')
