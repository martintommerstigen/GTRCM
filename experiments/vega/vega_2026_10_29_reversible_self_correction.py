#!/usr/bin/env python3
"""Vega: exhaustive finite reversible embodied correction, not fundamental physics.

Two reversible source laws are indistinguishable at first contact but separable
at second contact with prepared registers. A reversible physical controller
records an error syndrome, revises its hypothesis and acts on world in joint dynamics.
The gates, law menu, phase and preparation are assumed (REP), not physics GEN.
"""
from itertools import product

B=(0,1)
SOURCES=('F','G')
PHASES=5

def source(law,x,r,b):
    if law=='F':xn,rn=x^r,x
    elif law=='G':xn,rn=x,x^r
    else:raise ValueError(law)
    bn=b^x
    assert xn^rn^bn==x^r^b
    return xn,rn,bn

# Physical represented state: (phase,x,r,bath,diagnosis,hypothesis,error,validity)
# Each step itself changes *both* physically represented source and apparatus.
def step(law,s):
    p,x,r,b,d,h,e,v=s
    if p==0:
        old_x=x
        x,r,b=source(law,x,r,b)
        v ^= old_x  # actual initial-state sensitivity written simultaneously
    elif p==1:
        x,r,b=source(law,x,r,b)
    elif p==2:
        d ^= v & (1^r)
    elif p==3:
        if v:
            e ^= h ^ d  # syndrome becomes OLD-h XOR observed diagnosis if blank
            h ^= e      # then h becomes diagnosis for blank syndrome
    elif p==4:
        if v & h:
            x ^= 1
            b ^= 1    # feedback changes world without changing parity
    else:raise ValueError(p)
    return ((p+1)%PHASES,x,r,b,d,h,e,v)

ALL=tuple((p,*bits) for p in range(PHASES) for bits in product(B,repeat=7))
assert len(ALL)==640

def advance(law,s,n):
    for _ in range(n):s=step(law,s)
    return s

def prep(x,h,d=0,e=0,v=0):return (0,x,0,0,d,h,e,v)

for law in SOURCES:
    nxt={step(law,s) for s in ALL}
    assert len(nxt)==len(ALL) and nxt==set(ALL)
    for s in ALL:
        ns=step(law,s)
        assert s[1]^s[2]^s[3]==ns[1]^ns[2]^ns[3]

for x,h in product(B,repeat=2):
    assert advance('F',prep(x,h),1)==advance('G',prep(x,h),1)

checks=0
for law in SOURCES:
    for x,h in product(B,repeat=2):
        s=advance(law,prep(x,h),5)
        p,xn,rn,bn,dn,hn,en,vn=s
        assert p==0 and xn^rn^bn==x
        if x==1:
            assert vn==1
            assert dn==int(law=='G')
            assert hn==int(law=='G')
            assert en==(h^int(law=='G'))
            assert xn==0
            assert (rn,bn)==((1,0) if law=='F' else (0,1))
        else:
            assert (vn,dn,hn,en)==(0,0,h,0)
            assert (xn,rn,bn)==(0,0,0)
        checks+=1

for law in SOURCES:
    for h in B:
        assert advance(law,prep(1,h),5)[6] == (h ^ int(law=='G'))

fail=[]
for law in SOURCES:
    for h,d,e,v in product(B,repeat=4):
        s=advance(law,prep(1,h,d,e,v),5)
        if s[5]!=int(law=='G'):fail.append((law,h,d,e,v,s[5]))
assert fail

# Global irreversible attractor theorem: finite permutation maps have cycles;
# no nonempty proper forward-invariant subset can attract its complement.
for law in SOURCES:
    truth=int(law=='G')
    correct={s for s in ALL if s[5]==truth}
    assert len(correct)==320
    assert {step(law,s) for s in correct}!=correct

print('PASS: two full physical joint laws permute all 640 current states')
print('PASS: selected parity(x XOR r XOR bath) survives all five event classes')
print('PASS: first identical contact, second source contact reveals difference')
print('PASS: 8 prepared cases, both initial hypotheses and no-evidence x=0')
print('PASS: reversible diagnosis, physically recorded error syndrome and responsive feedback')
print('PASS: corrected source x=0 is SAME but current bath/record DIFFER')
print('PASS: unprepared scratch/validity states falsify universal correction')
print('NEG: a finite reversible fullworld map has no global correction attractor')
print('CAUTION: preparation, phase, comparison rule and law candidates assumed REP')
print('failed nonblank preparations:',len(fail))
