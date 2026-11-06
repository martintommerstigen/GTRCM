#!/usr/bin/env python3
"""Independent stdlib-only remote cross-check, no SymPy/NumPy/SciPy."""
from fractions import Fraction as F
from math import cos,exp,pi,log
N=14
specs=[{0:-1,1:1,2:1,5:1}, {6:-1,2:1,5:1,8:1},
       {7:-1,3:1,4:1,9:1}, {10:-1,7:1,8:1},
       {11:-1,6:1,9:1}, {2:-1,3:-1,13:2},
       {6:-1,7:-1,13:2}, {10:-1,11:-1,13:2},
       {12:-1,13:2}, {0:-1,1:1,2:1,5:1,13:1},
       {4:-1,8:1}]
def rank(n):
    a=[[F(row.get(j,0)) for j in range(N)] for row in specs[:n]]
    k=0
    for col in range(N):
        pivot=next((i for i in range(k,len(a)) if a[i][col]),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k]
        val=a[k][col]
        a[k]=[x/val for x in a[k]]
        for row in range(len(a)):
            if row==k:continue
            m=a[row][col]
            if m:a[row]=[x-m*y for x,y in zip(a[row],a[k])]
        k+=1
        if k==len(a):break
    return k
assert [rank(n) for n in (9,10,11)]==[9,10,11]
def integral(q,b,g,n=16000):
    t=0;s=0
    for j in range(n):
        z=-pi+(j+.5)*2*pi/n
        w=exp(b*cos(z)+g*cos(2*z))
        t+=w;s+=w*cos(q*z)
    return s/t
base=[integral(q,2,0) for q in (1,2)]
other=[integral(q,1.6252046627780306,.4) for q in (1,2)]
assert abs(base[0]-other[0])<1e-9
assert abs(base[1]-other[1])>0.09
assert abs(base[0]-0.697774657964008)<1e-9
assert abs(base[1]-0.302225342035992)<1e-9
print('Independent stdlib verification PASS ranks 9/10/11, c1',base[0],other[0],'c2',base[1],other[1])
