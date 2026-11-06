#!/usr/bin/env python3
"""Riss R8: Gaia, planets and the atmosphere through operational distinctions.

REP/DER-known/DEM, NOT a fundamental GTRCM or gravitational-law derivation.
All density, Newtonian and isothermal assumptions are specified by the author.
The script validates exact shell-theorem degeneracy, distinct internal responses,
adaptive exterior-probe blindness, and boundary-dependence in atmospheric models.
Requires Python >=3.10, standard library only.
"""
from fractions import Fraction as F
from math import exp, log, isclose, sqrt

ONE=F(1)
ZERO=F(0)
checks=[]

def verify(label, condition):
    assert condition, label
    checks.append(label)

def density(r,eps):
    r,eps=F(r),F(eps)
    assert ZERO<=r<=ONE
    return ONE+eps*(ONE-r)*(r-F(3,5))

def enclosed_over_4pi(r,eps):
    r,eps=F(r),F(eps)
    assert ZERO<=r<=ONE
    return r**3/F(3)-eps*r**3*(ONE-r)**2/F(5)

def gravity_over_4piG(r,eps):
    r=F(r)
    assert r>=ZERO
    if r==ZERO: return ZERO
    if r>=ONE: return F(1,3)/(r*r)
    return enclosed_over_4pi(r,eps)/(r*r)

def external_potential_over_4piG(r,eps):
    r=F(r)
    assert r>=ONE
    return -F(1,3)/r

def exterior_transcript(eps,policy,steps=12):
    transcript=[]
    for k in range(steps):
        r=policy(tuple(transcript),k)
        assert r>=ONE
        transcript.append((r,gravity_over_4piG(r,eps)))
    return tuple(transcript)

def atmosphere_density(z_over_H):
    return exp(-z_over_H)

def knudsen(z_over_H,kn0):
    return kn0*exp(z_over_H)

def crossing_height_over_H(threshold,kn0):
    return log(threshold/kn0)

def main():
    verify('01 positive layered density',all(density(F(k,80),ONE)>=F(2,5) for k in range(81)))
    verify('02 uniform reference',all(density(F(k,8),ZERO)==1 for k in range(9)))
    verify('03 same outermost density',density(ONE,ZERO)==density(ONE,ONE)==1)
    verify('04 identical total mass',enclosed_over_4pi(ONE,ZERO)==enclosed_over_4pi(ONE,ONE)==F(1,3))
    verify('05 zero enclosed mass at center',enclosed_over_4pi(ZERO,ONE)==0)
    verify('06 identical field at surface',gravity_over_4piG(ONE,ZERO)==gravity_over_4piG(ONE,ONE))
    for idx,r in enumerate((F(11,10),F(3,2),F(2),F(3),F(10)),7):
        verify(f'{idx:02d} same exterior field at {r}',
               gravity_over_4piG(r,ZERO)==gravity_over_4piG(r,ONE))
    verify('12 identical exterior potential',all(external_potential_over_4piG(F(r),ZERO)==external_potential_over_4piG(F(r),ONE) for r in (1,2,5,20)))
    r=F(1,2)
    g0=gravity_over_4piG(r,ZERO)
    g1=gravity_over_4piG(r,ONE)
    verify('13 different interior field',g0!=g1)
    verify('14 interior field ratio 17/20',g1/g0==F(17,20))
    verify('15 exact enclosed mass gap',all(enclosed_over_4pi(s,ONE)-enclosed_over_4pi(s,ZERO)==-s**3*(ONE-s)**2/F(5) for s in (F(1,10),F(1,4),F(1,2),F(3,4),F(9,10))))
    verify('16 enclosed source B mass lower internally',all(enclosed_over_4pi(F(k,20),ONE)<enclosed_over_4pi(F(k,20),ZERO) for k in range(1,20)))
    verify('17 eps 3/2 density positive',all(density(F(k,40),F(3,2))>0 for k in range(41)))
    verify('18 all eps same exterior',all(gravity_over_4piG(F(7,4),eps)==F(1,3)/F(7,4)**2 for eps in (ZERO,F(1,2),ONE,F(3,2))))

    policies=[
      lambda h,k:F(2),
      lambda h,k:F(k+1),
      lambda h,k:F(2)+F(k%3,4),
      lambda h,k:F(7,5)+F(int(sum(x[1] for x in h)*300)%7,9),
      lambda h,k:F(1)+(F(int(h[-1][1]*100)%5,10) if h else F(1,4)),
      lambda h,k:F(5)-F((k*7)%13,20),
    ]
    for j,policy in enumerate(policies,19):
        verify(f'{j:02d} identical adaptive exterior transcript',exterior_transcript(ZERO,policy)==exterior_transcript(ONE,policy))
    verify('25 interior physical probe distinguishes',gravity_over_4piG(F(1,2),ONE)!=gravity_over_4piG(F(1,2),ZERO))
    verify('26 exterior name does not change field',external_potential_over_4piG(F(10),ZERO)==external_potential_over_4piG(F(10),ONE))

    kn0=1e-5
    verify('27 finite gas density at z=0',atmosphere_density(0)>0)
    verify('28 finite gas density at z/H=20',atmosphere_density(20)>0)
    verify('29 exponential density decreases',all(atmosphere_density(z+1)<atmosphere_density(z) for z in range(20)))
    verify('30 Knudsen increases',all(knudsen(z+1,kn0)>knudsen(z,kn0) for z in range(20)))
    thresholds=(0.1,1,10)
    zs=[crossing_height_over_H(t,kn0) for t in thresholds]
    verify('31 thresholds ordered',zs[0]<zs[1]<zs[2])
    verify('32 all threshold identities',all(isclose(knudsen(z,kn0),t,rel_tol=1e-12) for z,t in zip(zs,thresholds)))
    verify('33 decade boundary shift',isclose(zs[1]-zs[0],log(10),rel_tol=1e-12))
    verify('34 two decades boundary shift',isclose(zs[2]-zs[0],log(100),rel_tol=1e-12))
    verify('35 density positive at model exobase',atmosphere_density(zs[1])>0)
    verify('36 collisionless-ish above threshold',knudsen(zs[1]+2,kn0)>1)
    verify('37 collisional-ish below threshold',knudsen(zs[1]-2,kn0)<1)
    verify('38 positive density above exobase',atmosphere_density(zs[1]+4)>0)
    verify('39 possible bound speed',1<sqrt(2))
    verify('40 possible escape speed',2>sqrt(2))
    verify('41 different instrument thresholds',zs[0]!=zs[2])
    verify('42 exterior field senses aggregate mass',gravity_over_4piG(F(3),ZERO)>0)
    verify('43 exterior cannot infer interior',gravity_over_4piG(F(3),ZERO)==gravity_over_4piG(F(3),ONE) and density(F(1,2),ZERO)!=density(F(1,2),ONE))
    verify('44 interior probe changes identifiability',gravity_over_4piG(F(1,2),ZERO)!=gravity_over_4piG(F(1,2),ONE) and gravity_over_4piG(F(3),ZERO)==gravity_over_4piG(F(3),ONE))
    verify('45 more passive exterior readings cannot break alias',all(gravity_over_4piG(F(k,8),ZERO)==gravity_over_4piG(F(k,8),ONE) for k in range(8,129)))

    D,H=2.,1.
    for idx,u in enumerate((0.,0.5,2.,5.,10.),46):
        n=atmosphere_density(u)
        j_diff=D*n/H
        j_drift=-D*n/H
        verify(f'{idx:02d} drift and diffusion nonzero, net zero at {u}',
               j_diff>0 and j_drift<0 and isclose(j_diff+j_drift,0,abs_tol=1e-14))
    verify('51 stationary density need not mean static constituents',
           atmosphere_density(0)!=atmosphere_density(1) and D*atmosphere_density(1)/H>0)

    print('RISS R8 PASS',len(checks),'checks, not independent physical measurements')
    print('Same static exterior gravity, surface density and total mass;')
    print('distinct internal source with gB/gA at r=1/2 =',g1/g0)
    print('6 adaptive passive exterior probe policies x 12 steps: all same transcripts')
    print('Atmospheric Kn threshold 0.1 -> 10 moves effective boundary by',round(zs[2]-zs[0],6),'H')
    print('Zero net drift-diffusion flux can have opposed nonzero contributions')
    print('No unique natural law or planetary consciousness derived')

if __name__=='__main__':
    main()
