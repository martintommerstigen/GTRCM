#!/usr/bin/env python3
"""Kime R113 — sensor informativeness is a partial order ON DATA,
not necessarily a partial order on COMPLETE PHYSICAL CONTACTS.

A coarse H and fine E observe a selected 4-valued source:
  H(y|x)=1[y=floor(x/2)]
  E(z|x)=1[z=x]
Data order: H=G o E, G(y|z)=1[y=floor(z/2)].
Therefore E Blackwell-dominates H as a SAME-SOURCE PASSIVE
experiment (known statistical fact), and the epistemic quotient
of E has four classes vs H's two.

But consider full physical instruments:
  I_H(xpost,y|xpre)=1[xpost=xpre]1[y=floor(xpre/2)].
  I_E_reset(xpost,z|xpre)=1[xpost=0]1[z=xpre].
No output-only garbling G can transform I_E_reset into I_H
for all xpre because xpost is 0 for E_reset but xpre for H.
Thus 'more detailed sense' cannot be equated with a passive
refinement of a physical system's entire causal operation.

The DATA-level comparison presupposes same source preparation and
compatible physical interface. The CORE-level comparison also
requires core update and feedback policy; extra data can change
the entire physical continuation rather than just add knowledge.

The abstract labels x are MODEL parts, not ontologically primitive
matter, trees, or small electrons. No claim of a phenomenal subject.
"""
from itertools import permutations
from fractions import Fraction as F

X=range(4)
def h(x):return x//2
def e(x):return x

def classes(f):
    out={}
    for x in X:out.setdefault(f(x),[]).append(x)
    return tuple(tuple(c) for c in out.values())

def IH(xpost,y,xpre):
    return int(xpost==xpre and y==h(xpre))

def IEreset(xpost,z,xpre):
    return int(xpost==0 and z==xpre)

def G(y,z):
    return int(y==h(z))

def main():
    assert len(classes(h))==2 and len(classes(e))==4
    data_checks=0
    for x in X:
        for y in (0,1):
            lhs=int(h(x)==y)
            rhs=sum(G(y,z)*int(z==e(x)) for z in X)
            assert lhs==rhs
            data_checks+=1
    # Even though every detailed observation z can be mapped to H,
    # E-reset's physical postcondition cannot be garbled to H's.
    post_bad=[]
    for xpre in X:
        for xpost in X:
            for y in (0,1):
                coarse=IH(xpost,y,xpre)
                garbled=sum(G(y,z)*IEreset(xpost,z,xpre) for z in X)
                if coarse!=garbled:
                    post_bad.append((xpre,xpost,y,coarse,garbled))
    assert post_bad
    assert any(a[0]==2 and a[1]==2 for a in post_bad)
    assert any(a[0]==2 and a[1]==0 for a in post_bad)
    # Relabeling the PREPARATIONS consistently with both
    # instruments does not change the number of operational classes.
    for perm in permutations(X):
        inverse={perm[i]:i for i in X}
        hprime=lambda j: h(inverse[j])
        eprime=lambda j: e(inverse[j])
        assert len(classes(hprime))==2
        assert len(classes(eprime))==4
    print("PASS",data_checks,"Blackwell data-garbling identities")
    print("PASS all 24 relabelings preserve two vs four sensed classes")
    print("FAIL full physical instrument garbling on",
          len(post_bad),"explicit (xpre,xpost,coarseoutput) cells")
    print("first complete-contact counterexamples",post_bad[:6])
    print("Exact mathematical distinction: informative records need"
          " not order causal interventions under the same source.")
    print("LIMIT: source space, measurements, reset operation are"
          " prespecified toy representations; not empirical microscopy.")
if __name__=="__main__":main()
