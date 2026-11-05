#!/usr/bin/env python3
"""Kime R114: a complete sensor–Core–source causal loop is covariant under
arbitrary symbolic RELABELING of its four represented world outcomes,
provided the physical sensing, natural dynamics, action interface, and
Core decision rule are transformed TOGETHER.

Source labels themselves are not physically meaningful 'matter things'.
For any bijection sigma: X->X, transform:
  b'(sigma x)=b(x),
  P'(sigma x'|sigma x)=P(x'|x),
  O'(sigma x)=O(x),
  physical action A'_a(sigma x)=sigma((x+a) mod4),
  Core policy pi'(b')=1 iff b'(sigma(1))>3/5.
Then predictive priors q and Bayes posteriors commute exactly with
the relabeling for all possible observations.

Crucial NEG control: only renaming world but NOT renaming the Core's
physical target or its measurement interface changes the physical
experiment, not merely notation.

Known stochastic-kernel conjugacy/coordinate covariance; not a
derivation that all real subjects experience the same.
"""
from itertools import permutations
from fractions import Fraction as F

X=tuple(range(4))
U=F(1,4)
TH=F(3,5)
SAMPLES=[(U,U,U,U)]+[
    tuple(F(1) if x==i else F(0) for x in X) for i in X]+[
    (F(1,2),F(1,2),F(0),F(0)),
    (F(1,4),F(3,4),F(0),F(0)),
    (F(0),F(0),F(1,2),F(1,2)),
]

def baseP(x,n):
    if n==x:return F(1,2)
    if n==(x+1)%4:return F(3,8)
    if n==(x-1)%4:return F(1,8)
    return F(0)

def O(mode,x):
    return x//2 if mode=="H" else (x//2,x%2)

def action(b):
    return int(b[1]>TH)

def q_old(b):
    a=action(b)
    return tuple(sum((b[x]*baseP((x+a)%4,n) for x in X),F(0))
                 for n in X)

def bayes(q,mode,y):
    w=tuple(q[x] if O(mode,x)==y else F(0) for x in X)
    z=sum(w)
    if z==0:return None
    return tuple(p/z for p in w)

def permute(v,p):
    w=[None]*4
    for x in X:w[p[x]]=v[x]
    return tuple(w)

def main():
    checks=0
    naive_bad=0
    for pp in permutations(X):
        inv={pp[x]:x for x in X}
        assert len(inv)==4
        for b in SAMPLES:
            bp=permute(b,pp)
            ap=int(bp[pp[1]]>TH)
            a=action(b)
            assert ap==a
            oldq=q_old(b)
            # physical intervention translated through new coordinate map
            # x_new'=sigma((sigma^-1(x_new)+a) mod4).
            def Pnew(j,n):
                i=inv[j]
                k=inv[n]
                src=pp[(i+a)%4]
                return baseP(inv[src],k)
            newq=tuple(sum((bp[j]*Pnew(j,n) for j in X),F(0))
                       for n in X)
            assert newq==permute(oldq,pp)
            for mode in ("H","E"):
                ys=(0,1) if mode=="H" else (
                    (0,0),(0,1),(1,0),(1,1))
                for y in ys:
                    oldposterior=bayes(oldq,mode,y)
                    weight=tuple(newq[j] if O(mode,inv[j])==y else F(0)
                                 for j in X)
                    z=sum(weight)
                    if oldposterior is None:
                        assert z==0
                    else:
                        newposterior=tuple(q/z for q in weight)
                        assert newposterior==permute(oldposterior,pp)
                    checks+=1
            if int(bp[1]>TH)!=a:
                naive_bad+=1
    assert checks==24*len(SAMPLES)*6
    assert naive_bad>0
    print("PASS",checks,"exact causally covariant Bayes-filter / policy checks")
    print("incorrect unchanged-index Core policy differs from physical policy in",
          naive_bad,"permutation/initial-belief contexts")
    print("No named state coordinate becomes an absolute physical electron/tree.")
    print("LIMIT: abstract finite state coordinate model, actual instruments"
          " and law are selected; full covariance is representation only.")
if __name__=="__main__":main()
