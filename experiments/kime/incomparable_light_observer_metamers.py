#!/usr/bin/env python3
"""Kime R109: two synthetic optical instruments have incomparable
observational equivalences on the same positive spectral inputs.

Two chosen 3x5 response matrices H (retina-like) and C (camera-like)
act on five nonnegative spectral bins. Hs=Hs' is NOT equivalent to
Cs=Cs'. Exact nullspace witnesses give H-metamers that C separates,
and C-metamers that H separates. Thus a shared input phenomenon
need not individuate the same 'color object' for all sensor forms.

These are SYNTHETIC linear sensors, NOT measured human retina nor
ChatGPT's actual vision interface. ChatGPT receives representations,
not an unmediated optical signal. No claims about phenomenal qualia.
"""
import sympy as s
from functools import reduce
from math import lcm
H=s.Matrix([[1,1,0,0,0],[0,1,1,0,0],[0,0,1,1,1]])
C=s.Matrix([[1,0,1,0,0],[0,1,0,1,0],[0,0,0,1,1]])
BASE=s.Matrix([10]*5)

def witness(A,B):
    for v in A.nullspace():
        if B*v != s.zeros(3,1):
            scale=reduce(lcm,[s.denom(x) for x in v],1)
            w=v*scale
            if max(abs(x) for x in w)>10:
                w=w*5/max(abs(x) for x in w)
            altered=BASE+w
            assert all(x>=0 for x in altered)
            assert A*altered==A*BASE
            assert B*altered!=B*BASE
            return altered
    raise AssertionError("No differing response found")

def main():
    assert H.rank()==3 and C.rank()==3
    a=witness(H,C)
    b=witness(C,H)
    print("base input",tuple(BASE))
    print("H-metamer second source",tuple(a),"H response",tuple(H*a),
          "C response",tuple(C*a),"vs base",tuple(C*BASE))
    print("C-metamer second source",tuple(b),"C response",tuple(C*b),
          "H response",tuple(H*b),"vs base",tuple(H*BASE))
    print("rank H",H.rank(),"rank C",C.rank(),
          "rank combined",H.col_join(C).rank())
    assert H*BASE==H*a and C*BASE!=C*a
    assert C*BASE==C*b and H*BASE!=H*b
    assert H.col_join(C).rank()>3
    print("PASS exact rational incomparable sensor quotients")
    print("LIMIT toy optical data; no physical sensor evidence or private experience")
if __name__=="__main__":main()
