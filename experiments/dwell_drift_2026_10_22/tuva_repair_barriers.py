#!/usr/bin/env python3
"""Tuva Rolf / GTRCM -- finite repair barrier falsification.

REP/DER/DEM/NEG, not GEN. Exact rational linear algebra and dihedral
symmetry reduction. Python >= 3.10, standard library only.
"""
from fractions import Fraction as F
from itertools import product

def orbit_key(s):
    n=len(s)
    return min(tuple(s[(start+direction*j)%n] for j in range(n))
               for start in range(n) for direction in (1,-1))

def reduced_system(n,eps,policy,r=F(1)):
    assert n in (3,5,7) and eps>0
    reps=sorted({orbit_key(s) for s in product((0,1),repeat=n)
                 if sum(s)<(n+1)//2})
    idx={s:i for i,s in enumerate(reps)}
    m=len(reps)
    M=[[F(0) for _ in range(m)] for _ in range(m)]
    reward=[F(0)]*m
    for a,s in enumerate(reps):
        for i in range(n):
            t=list(s);t[i]^=1;t=tuple(t)
            if policy=='local':
                repair=s[(i-1)%n]==s[(i+1)%n]==t[i]
            elif policy=='global':
                repair=s[i] != int(sum(s)>n/2)
            elif policy=='noise':
                repair=False
            else:
                raise ValueError(policy)
            rate=eps+(r if repair else 0)
            reward[a]+=r if repair else 0
            M[a][a]+=rate
            if sum(t)<(n+1)//2:
                M[a][idx[orbit_key(t)]]-=rate
    return reps,M,reward

def solve_exact(M,b):
    A=[list(row)+[val] for row,val in zip(M,b)]
    n=len(b)
    for i in range(n):
        p=next(j for j in range(i,n) if A[j][i])
        A[i],A[p]=A[p],A[i]
        d=A[i][i]
        A[i]=[v/d for v in A[i]]
        for j in range(n):
            if j!=i:
                k=A[j][i]
                if k:
                    A[j]=[x-k*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def stats(n,e,policy,r=F(1)):
    reps,M,repair=reduced_system(n,e,policy,r)
    root=reps.index((0,)*n)
    return (solve_exact(M,[F(1)]*len(reps))[root],
            solve_exact(M,repair)[root],len(reps))

def global_birth_death(n,e,r=F(1)):
    m=(n-1)//2
    last=F(0);total=F(0)
    for k in range(m+1):
        lam=(n-k)*e
        mu=k*(e+r)
        last=(1+mu*last)/lam
        total+=last
    return total

def local5(e):
    return (310*e**2+173*e+15)/(20*e**2*(15*e+7))

def local7(e):
    return (1658944*e**6+2833278*e**5+1855670*e**4
            +591141*e**3+96034*e**2+7494*e+220)/(
            14*e**2*(111090*e**5+180504*e**4+108186*e**3
                     +29570*e**2+3668*e+165))

def global5(e):
    return (2+17*e+62*e**2)/(60*e**3)

def validate():
    # Exact rational checks against freshly generated orbit matrices.
    for e in (F(1,10),F(1,50),F(1,100),F(1,200)):
        t,rep,nclasses=stats(3,e,'local')
        assert nclasses==2
        assert t==(1+6*e)/(6*e*e)
        assert rep==1/(2*e)
        assert stats(3,e,'noise')[0]==1/e
        assert stats(5,e,'local')[0]==local5(e)
        assert stats(7,e,'local')[0]==local7(e)
        assert stats(5,e,'global')[0]==global5(e)
        assert stats(5,e,'local')[2]==4
        assert stats(7,e,'local')[2]==9
        for n in (3,5,7):
            assert stats(n,e,'global')[0]==global_birth_death(n,e)

    # With zero noise, 11000 is a persistent two-site local domain.
    s=(1,1,0,0,0)
    assert not any(s[(i-1)%5]==s[(i+1)%5]==1-s[i] for i in range(5))
    # Exactly stationary macro-distribution for the 3-bit repair chain.
    for e in (F(1,10),F(1,100)):
        pi=((1+e)/(2*(1+4*e)),3*e/(2*(1+4*e)),
            3*e/(2*(1+4*e)),(1+e)/(2*(1+4*e)))
        lam=(3*e,2*e,1+e)
        mu=(1+e,2*e,3*e)
        assert sum(pi)==1 and pi[2]+pi[3]==F(1,2)
        assert all(pi[i]*lam[i]==pi[i+1]*mu[i] for i in range(3))
    print('PASS: exact rational symmetry, passage and stationarity tests')

def main():
    validate()
    e=F(1,100)
    for n in (3,5,7):
        for policy in ('noise','local','global'):
            T,R,classes=stats(n,e,policy)
            print('n=',n,'policy=',policy,'classes=',classes,
                  'T=',round(float(T),6),
                  'repairs=',round(float(R),6),
                  'noise_events=',round(float(n*e*T),6))
    # If reading itself flips bits with the SAME generator as background
    # noise, only epsilon+delta is identifiable from the observed CTMC.
    e=F(1,100); delta=F(1,200)
    disturbed=stats(3,e+delta,'local')[0]
    intact=stats(3,e,'local')[0]
    assert disturbed==(
        1+6*(e+delta))/(6*(e+delta)**2)
    assert float(disturbed)<float(intact)
    print('3-bit active probe effect: T_undisturbed=',round(float(intact),6),
          'T_with_probe=',round(float(disturbed),6))
    assert local5(e)>local7(e)
    assert stats(7,e,'global')[0]>stats(5,e,'global')[0]
    print('local5: e^2*T -> 3/28; local7: e^2*T -> 2/21')
    print('global5: e^3*T -> 1/30; global7: e^4*T -> 1/140')
    print('PASS')

if __name__=='__main__':
    main()
