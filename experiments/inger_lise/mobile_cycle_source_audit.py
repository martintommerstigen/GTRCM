#!/usr/bin/env python3
"""Inger Lise: source-first check of moving Sigrid-style cycle sources.
Conditional model REP/DER/DEM/NEG, NOT a theory of actual inertial gravity.
Uses exact rational direct matrix solves, Python standard library only.
"""
from fractions import Fraction as F
from math import sin,pi

def gauss(M,b):
    n=len(b)
    a=[[F(M[i][j]) for j in range(n)]+[F(b[i])] for i in range(n)]
    for k in range(n):
        p=next(i for i in range(k,n) if a[i][k])
        a[k],a[p]=a[p],a[k]
        v=a[k][k];a[k]=[q/v for q in a[k]]
        for i in range(n):
            if i==k:continue
            c=a[i][k]
            a[i]=[u-c*v for u,v in zip(a[i],a[k])]
    return [a[i][-1] for i in range(n)]

def B(z):return [z[i]-z[i-1] for i in range(len(z))]
def Bt(p):return [p[i]-p[(i+1)%len(p)] for i in range(len(p))]
def L(p):return B(Bt(p))
def dot(x,y):return sum((a*b for a,b in zip(x,y)),F(0))

def coupled_solve(b,g,A,K=F(1),kappa=F(1)):
    """Independently solve FULL static node+edge equations, fixing phi_N=0."""
    n=len(b);dim=2*n-1
    def apply(u):
        phi=u[:n-1]+[F(0)];z=u[n-1:]
        lap=L(phi);div=B(z);grad=Bt(phi)
        return [kappa*lap[i]-g*div[i] for i in range(n-1)]+[K*z[j]-g*grad[j] for j in range(n)]
    cols=[]
    for j in range(dim):
        u=[F(0)]*dim;u[j]=F(1);cols.append(apply(u))
    matrix=[[cols[j][i] for j in range(dim)] for i in range(dim)]
    sol=gauss(matrix,[F(0)]*(n-1)+[A*x for x in b])
    phi=sol[:n-1]+[F(0)]; avg=sum(phi,F(0))/n
    return [x-avg for x in phi],sol[n-1:]

def minimized_energy(phi,z,b,g,A,K=F(1),kappa=F(1)):
    return kappa*dot(Bt(phi),Bt(phi))/2+K*dot(z,z)/2-g*dot(phi,B(z))-A*dot(b,z)

def tests():
    checked=0
    for n in (4,5,8,12):
      for g in (F(1,5),F(3,5),F(4,5)):
       for A in (F(1,10),F(1,5)):
        alpha=1-g*g
        e0=[F(int(i==0)) for i in range(n)]
        e1=[F(int(i==1)) for i in range(n)]
        baseline=None;endpoints=[]
        for X in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
            b=[(1-X)*e0[i]+X*e1[i] for i in range(n)]
            phi,z=coupled_solve(b,g,A)
            avg=sum(b,F(0))/n
            zz=[A*((v-avg)/alpha+avg) for v in b]
            assert z==zz
            assert [g*v for v in B(z)]==[g*A/alpha*v for v in B(b)]
            energy=minimized_energy(phi,z,b,g,A)
            assert energy==-A*dot(b,z)/2
            if baseline is None:baseline=energy
            assert energy-baseline==A*A/alpha*X*(1-X)
            if X in (0,1):endpoints.append((phi,z))
            checked+=1
        (pa,za),(pb,zb)=endpoints
        dphi=[x-y for x,y in zip(pb,pa)]
        dz=[x-y for x,y in zip(zb,za)]
        assert dphi==[g*A/alpha*(F(int(i==1))-F(1,n)) for i in range(n)]
        assert dot(dphi,dphi)+dot(dz,dz)==A*A/(alpha*alpha)*(2+g*g*(1-F(1,n)))
    assert checked==120
    print("PASS: 120 exact FULL coupled solves and independent analytic profiles")
    n=8;g=F(3,5);A=F(1,5);alpha=F(16,25)
    dip=g*A/alpha;barrier=A*A/(4*alpha)
    mass1=A*A/(alpha*alpha)*(2+g*g*(1-F(1,n)))
    mass2=A*A/(alpha*alpha)*(4+g*g*(1-F(1,n)))
    assert (dip,barrier,mass1,mass2)==(F(3,16),F(1,64),F(463,2048),F(863,2048))
    print("PASS dipole, barrier and unequal inertia for identical static source",
          dip,barrier,mass1,mass2)
    # Every nonnegative, unit-sum continuous path from e0 to e1
    # crosses b0=1/2 and has norm^2 <=1/2 at that crossing.
    for k in range(1,n):
        b=[F(1,2)]+[F(1,2) if j==k else F(0) for j in range(1,n)]
        assert sum(b)==1 and dot(b,b)<=F(1,2)
        assert barrier<=A*A/(2*alpha)*(1-dot(b,b))
    # Signed three-edge path with sum=1 and norm=1 has ZERO barrier.
    for j in range(101):
        X=j/100;theta=2*pi/3
        x=sin((1-X)*theta)/sin(theta)
        y=sin(X*theta)/sin(theta)
        b=[(1+2*x-y)/3,(1-x+2*y)/3,(1-x-y)/3]
        assert abs(sum(b)-1)<1e-12
        assert abs(sum(q*q for q in b)-1)<1e-12
    print("PASS signed zero-barrier counterexample vs nonnegative path bound")
    # Let internal radius vary at FIXED conserved internal J.
    chi0=F(1,alpha)*(1-F(1,n))+F(1,n)
    chimid=chi0-F(1,2*alpha)
    le=lambda chi:1-2*F(1,25)*chi
    J2=1+le(chi0)
    def radius_sq(chi):
        lo=0.;hi=2.;coef=float(le(chi));J=float(J2)
        for _ in range(95):
            mid=(lo+hi)/2
            if mid**2*(1+coef*mid)<J:lo=mid
            else:hi=mid
        return (lo+hi)/2
    def energy(chi,r2):
        return float(J2)/(2*r2)+r2/2+float(le(chi))*r2*r2/4
    re=radius_sq(chi0);rm=radius_sq(chimid)
    delta=energy(chimid,rm)-energy(chi0,re)
    assert abs(re-1)<1e-12 and 0<delta<float(barrier)
    print("PASS fixed-J relaxed-radius positive pinning:",rm,delta)
    print("OPEN: actual X mobility and a physically justified kinetic law")
if __name__=="__main__":tests()
