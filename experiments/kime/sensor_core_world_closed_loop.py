#!/usr/bin/env python3
"""Kime R110: closed-world sensor–Core–source coupling.

The user observed that an electron microscope and a space telescope
extend an observer's senses AND change what their Core can learn.
A passive quotient O(x) misses instrument backaction, Core memory,
and later Core-selected interventions.

This explicit finite model is a comparison REGIME, not particles,
an elementary nature ontology, evidence of phenomenal qualia, or a
model of actual human retina/telescopes/microscopes.

World register x in Z4, initially uniform. Sensor H reports floor(x/2).
Extension E reports both floor(x/2) and x%2, distinguishing all four
pre-contact positions. Core records y. Physical instrument maps:
  H:     read coarse, leave x1=x0.
  Epass: read detailed, leave x1=x0.
  Eback: read detailed, reset represented world x1=0.
Core policy then changes the world: under H shift +1 iff y=1,
under E shift +1 iff recorded parity is 1.
Consequently source x2=(x1+shift) mod4.

No common external 'objective tree' appears in the math: the three
sensing regimes define different operational equivalence and different
actual joint source/Core dynamics.
Entropy is epistemic about these selected coordinates, not subjective
experience and not physical thermodynamic entropy.
"""
from fractions import Fraction as F
from collections import defaultdict
from math import log2, isclose

MODES=("H","Epass","Eback")

def instrument(mode,x):
    if mode=="H":
        return x//2,x
    elif mode=="Epass":
        return (x//2,x%2),x
    elif mode=="Eback":
        return (x//2,x%2),0
    raise ValueError(mode)

def core_policy(mode,record):
    if mode=="H":
        return int(record==1)
    return int(record[1]==1)

def law(mode):
    joint=defaultdict(F)
    for x0 in range(4):
        p=F(1,4)
        y,x1=instrument(mode,x0)
        shift=core_policy(mode,y)
        x2=(x1+shift)%4
        joint[(x0,y,x1,x2)]+=p
    return dict(joint)

def marginal(joint,indices):
    d=defaultdict(F)
    for key,p in joint.items():
        d[tuple(key[i] for i in indices)]+=p
    assert sum(d.values(),F(0))==1
    return d

def entropy(dist):
    return -sum(float(p)*log2(float(p)) for p in dist.values() if p)

def mi(joint,ix,jy):
    jointxy=marginal(joint,(ix,jy))
    px=marginal(joint,(ix,))
    py=marginal(joint,(jy,))
    return entropy(px)+entropy(py)-entropy(jointxy)

def main():
    results={}
    for mode in MODES:
        j=law(mode)
        core_info=mi(j,0,1)
        world_post=mi(j,0,2)
        world_after_feedback=mi(j,0,3)
        Hx2=entropy(marginal(j,(3,)))
        results[mode]=(core_info,world_post,world_after_feedback,Hx2)
        print(mode,
              "I(source0;Core record) bits=",round(core_info,10),
              "I(source0;world_post) bits=",round(world_post,10),
              "I(source0;world_after_Core_feedback) bits=",
              round(world_after_feedback,10),
              "entropy(world_after) bits=",round(Hx2,10))
        for (x0,y,x1,x2),p in sorted(j.items(),key=lambda v:v[0][0]):
            print("  world0=",x0,"sensor=",y,"world_after_probe=",x1,
                  "Core action=",core_policy(mode,y),
                  "world_after_Core_action=",x2,
                  "p=",str(p))
    H,Epass,Eback=(results[m] for m in MODES)
    assert H[0]==1.0 and Epass[0]==2.0 and Eback[0]==2.0
    assert H[1]==2.0 and Epass[1]==2.0 and Eback[1]==0.0
    assert isclose(Eback[2],1.0)
    assert H[2]<2.0 and Epass[2]<2.0
    assert marginal(law("H"),(3,)) != marginal(law("Epass"),(3,))
    # More detailed sensing while physically leaving source alone
    # changes actual source AFTER the Core responds:
    # x2 distributions differ, even though x1 was the same.
    assert marginal(law("H"),(2,))==marginal(law("Epass"),(2,))
    assert marginal(law("H"),(3,))!=marginal(law("Epass"),(3,))
    # Same detailed immediate sensor output can lead to different
    # world aftermath through instrument backaction.
    assert marginal(law("Epass"),(1,))==marginal(law("Eback"),(1,))
    assert marginal(law("Epass"),(2,))!=marginal(law("Eback"),(2,))
    print("PASS exact probabilities and feedback-induced source distribution difference")
    print("NEG: finer sensor != passive quotient of the same closed-loop physics.")
    print("LIMIT: all four labels, apparatus actions, feedback policies and")
    print("probabilities are supplied toy representations, not generated GTRCM physics.")
if __name__=="__main__":main()
