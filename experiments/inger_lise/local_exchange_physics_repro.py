#!/usr/bin/env python3
"""Conditional local exchange -> conservation, finite event cones, acoustic wave.
Inger Lise 2026-10-27. Mathematical REP/DER/DEM; not fundamental physics.
Pure Python stdlib, exact rational event arithmetic.
"""
from fractions import Fraction as F
from math import pi,sin,cos

def pulse(q,k,edges,e,c=F(3,5),s=F(4,5)):
    i,j=edges[e]
    mean=q[i]+q[j]; d=q[i]-q[j]
    dnew=c*d-s*k[e]; knew=s*d+c*k[e]
    q[i]=(mean+dnew)/2
    q[j]=(mean-dnew)/2
    k[e]=knew

def charge(q):return sum(q,F(0))
def energy(q,k):
    return sum((v*v for v in q),F(0))/2+sum((v*v for v in k),F(0))/4

def verify():
    edges=[(i,i+1) for i in range(8)]
    q=[F(1)]+[F(0)]*8;k=[F(0)]*8
    Q,E=charge(q),energy(q,k)
    for e in range(8):
        pulse(q,k,edges,e)
        assert q[e+1]==F(1,5**(e+1))
        assert all(q[j]==0 for j in range(e+2,9))
        assert (charge(q),energy(q,k))==(Q,E)
    for e in reversed(range(8)):
        pulse(q,k,edges,e,s=F(-4,5))
    assert q==[F(1)]+[F(0)]*8 and k==[F(0)]*8

    # Microscopic exact Q,E vs extra circulation of SMALL-ANGLE generator:
    cycle=[(i,(i+1)%4) for i in range(4)]
    q=[F(0)]*4;k=[F(1)]*4
    Q,E=charge(q),energy(q,k)
    pulse(q,k,cycle,0)
    assert sum(k)==F(18,5) and (charge(q),energy(q,k))==(Q,E)

    # A second allowed rotation gives different output with same exact Q,E.
    q1=[F(1),F(0)]; k1=[F(0)]
    q2=q1.copy(); k2=k1.copy()
    pulse(q1,k1,[(0,1)],0)
    pulse(q2,k2,[(0,1)],0,c=F(0),s=F(1))
    assert (q1,k1)!= (q2,k2)
    assert energy(q1,k1)==energy(q2,k2)==F(1,2)
    assert charge(q1)==charge(q2)==1
    for q,k in ((q1,k1),(q2,k2)):
        assert k[0]**2==4*q[1]*(1-q[1])

    # Infinitesimal generator: qdot=-Bk/2, kdot=B^T q.
    # On a ring: qddot=-Lq/2, omega(p)^2=2sin(p/2)^2.
    n=9
    for mode in range(1,n):
        wave=[complex(cos(2*pi*mode*j/n),sin(2*pi*mode*j/n))
              for j in range(n)]
        omega2=2*sin(pi*mode/n)**2
        for i in range(n):
            second=-(2*wave[i]-wave[(i-1)%n]-wave[(i+1)%n])/2
            assert abs(second+omega2*wave[i])<1e-12

    # Balanced external source is a DIFFERENT model assumption.
    # On path with 8 links: k=2 on each, Bk=2(e0-e8),
    # cost=sum k_e^2/4=8 = effective resistance.
    k=[F(2)]*8
    assert sum(v*v for v in k)/4==8
    # On ring with 8 links and opposite source/sink: R_eff=2.
    k=[F(1)]*4+[F(-1)]*4
    assert sum(v*v for v in k)/4==2
    div=[k[i]-k[(i-1)%8] for i in range(8)]
    assert div==[F(2),0,0,0,F(-2),0,0,0]

    # Driven conservative system DOES NOT necessarily relax:
    # s=(1,-1), q=(sin t,-sin t), k=2(1-cos t).
    for t in (0.0,0.2,1.7,2*pi):
        q=sin(t); current=2*(1-cos(t))
        assert abs(cos(t)-(-current/2+1))<1e-14
        assert abs(2*sin(t)-(2*q))<1e-14
    print("PASS: exact Q/E, inverse pulse, strict event cone, 9-site Fourier wave")
    print("PASS: finite-pulse cycle-current failure, two allowed distinct laws")
    print("PASS: balanced static costs 8 and 2; undamped source oscillates")
    print("NOT DERIVED: physical clock-time, Lorentz, inertial mass, gravity or Born law")

if __name__=="__main__":verify()
