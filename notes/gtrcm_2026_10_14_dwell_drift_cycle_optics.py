#!/usr/bin/env python3
"""Vera 2026-10-14: conditional present-process transport/cycle/optics checks.
Standard library only. REP / DER / NEG, not physical GTRCM GEN.
"""
from math import exp, log, pi as PI
k=[1.,2.,4.,2.,1.]
for a in (0.,.5,1.):
    # Equal chance to try each edge is not imposed: symmetric conductance plus local load.
    i=1
    left=(k[i]*k[i-1])**(a/2)/k[i]
    right=(k[i]*k[i+1])**(a/2)/k[i]
    p=right/(left+right)
    assert abs(p-2**a/(1+2**a))<1e-13
    print("a",a,"toward higher k",p,"homogeneous k=4 versus k=1",4**(a-1))
# Stationary weight is k, independent of a, for any connected reversible graph.
k3=(1.,2.,4.);total=sum(k3)
for a in (0.,.5,1.):
    for i in range(3):
        j=(i+1)%3
        gamma=(k3[i]*k3[j])**(a/2)
        assert abs((k3[i]/total)*gamma/k3[i]-(k3[j]/total)*gamma/k3[j])<1e-14
print("reversible currents: zero on every edge")
# Current-carrying three-phase ring: stationary pi=k/sum(k), nonzero edge current.
C,J=1.,.8
pist=[x/total for x in k3]
Q=[[0.]*3 for _ in range(3)]
for i in range(3):
    j=(i+1)%3
    Q[i][j]+=(C+J/2)/k3[i]
    Q[j][i]+=(C-J/2)/k3[j]
for i in range(3):Q[i][i]=-sum(Q[i])
for j in range(3):
    assert abs(sum(pist[i]*Q[i][j] for i in range(3)))<1e-14
flux=[]
for i in range(3):
    j=(i+1)%3
    x=pist[i]*(C+J/2)/k3[i]-pist[j]*(C-J/2)/k3[j]
    flux.append(x)
    assert abs(x-J/total)<1e-14
sigma=3*J/total*log((C+J/2)/(C-J/2))
assert sigma>0
print("cycle flux",flux,"reference units per net cycle",total/J,"entropy production",sigma)
print("fourfold load: reference units per net cycle",4*total/J)
# Constant k: independent forward/backward Poisson counts, exact clock shot noise.
kclock=2.;T=1000.
mean=J*T/(3*kclock)
variance=2*C*T/(9*kclock)
assert abs(mean-133.33333333333334)<1e-11
assert abs(variance-111.11111111111111)<1e-11
print("homogeneous noisy clock T=1000: mean turns",mean,"stdev",variance**.5)
# Continuum expansion for gamma_ij=(k_i k_j)^(a/2), time rate gamma/k_i.
x=.4
q=lambda z:.7*z+.2*z*z
qp=.7+.4*x
for a in (0.,.5,1.):
    kk=exp(q(x));deff=kk**(a-1);target_b=a*deff*qp
    h=.0125
    rplus=(kk*exp(q(x+h)))**(a/2)/kk/h**2
    rminus=(kk*exp(q(x-h)))**(a/2)/kk/h**2
    b=h*(rplus-rminus)
    diffusion=.5*h*h*(rplus+rminus)
    assert abs(b-target_b)<2e-4 and abs(diffusion-deff)<2e-4
    print("continuum",a,"drift",b,"target",target_b,"diffusion",diffusion,"target",deff)
# Identical static alpha with three different effective spatial factors beta=alpha^-eta.
G=6.67430e-11;c=299792458.;MS=1.98847e30;RS=6.957e8
for eta in (-1.,0.,1.):
    bend=2*(1+eta)*G*MS/(RS*c*c)*180*3600/PI
    print("spatial eta",eta,"solar-limb bending arcseconds",bend)
print("PASS: conditional results; no physical law generated")
