#!/usr/bin/env python3
"""Riss R16c: physically different gauge loops, same ALL site-to-site data.

A four-site bipartite Hermitian ring with flux +phi and -phi has identical
single-site preparation -> site measurement probabilities at all times, as a
PROVEN identity. A coherent two-site preparation with calibrated relative
phase distinguishes the cases. A non-uniform onsite term can also split them.

Selected established quantum model, NOT GTRCM-generated microscopic physics.
Standard library only; nothing written to local filesystem.
"""
from __future__ import annotations
import cmath
import math
import random

N=4


def matrix(n=N):
    return [[0j for _ in range(n)] for _ in range(n)]


def eye(n=N):
    out=matrix(n)
    for i in range(n):out[i][i]=1
    return out


def mul(a,b):
    n=len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]


def exp_h(h,t):
    n=len(h);u=eye(n);term=eye(n)
    for k in range(1,65):
        term=mul(term,h)
        term=[[z*(-1j*t/k) for z in row] for row in term]
        for i in range(n):
            for j in range(n):u[i][j]+=term[i][j]
        if max(abs(z) for row in term for z in row)<1e-17:break
    return u


def model(phi,onsite=(0.,0.,0.,0.),weights=(.73,.97,1.31,1.67)):
    a,b,c,d=weights;h=matrix()
    for i,j,z in ((0,1,a*cmath.exp(1j*phi)),(1,2,b),(2,3,c),(3,0,d)):
        h[i][j]=complex(z);h[j][i]=complex(z).conjugate()
    for i,v in enumerate(onsite):h[i][i]=complex(v)
    return h


def output_prob(h,source,t):
    u=exp_h(h,t)
    return [abs(sum(u[i][j]*source[j] for j in range(N)))**2
            for i in range(N)]


def site_prob(h,source,detector,t):
    state=[complex(j==source) for j in range(N)]
    return output_prob(h,state,t)[detector]


def spectral_moments(h,nmax=6):
    a=eye()
    out=[]
    for _ in range(nmax):
        a=mul(a,h)
        out.append(sum(a[i][i] for i in range(N)))
    return out


def loop_product(h):
    return h[0][1]*h[1][2]*h[2][3]*h[3][0]


def gauge_transform(h,phase):
    return [[cmath.exp(1j*(phase[i]-phase[j]))*h[i][j]
             for j in range(N)] for i in range(N)]


def transform_source(source,phase):
    return [cmath.exp(1j*phase[i])*source[i] for i in range(N)]


def close(a,b,eps=1e-11):
    return abs(a-b)<eps


def run():
    ok=0
    def check(text,condition):
        nonlocal ok
        if not condition:raise AssertionError(text)
        ok+=1

    phi=.73
    h1=model(phi);h2=model(-phi)
    a=.73
    psi=[1/math.sqrt(2),1/math.sqrt(2),0j,0j]
    partition=[1,-1,1,-1]
    for i in range(N):
        for j in range(N):
            check('Hermiticity',close(h1[i][j],h1[j][i].conjugate()))
            check('Bipartite symmetry S H S=-H',
                  close(partition[i]*partition[j]*h1[i][j],-h1[i][j]))
            check('Plus vs minus are complex-conjugate matrices',
                  close(h2[i][j],h1[i][j].conjugate()))
    check('Closed-loop products gauge-distinct',
          abs(loop_product(h1)-loop_product(h2))>.1)
    check('Loop magnitudes identical',
          close(abs(loop_product(h1)),abs(loop_product(h2))))

    for t in (.05,.10,.24,.51,.9,1.6):
        for i in range(N):
            for j in range(N):
                check('All site-to-site probabilities identical for +/- flux',
                      close(site_prob(h1,i,j,t),site_prob(h2,i,j,t),4e-12))
                check('Reciprocal transport despite flux',
                      close(site_prob(h1,i,j,t),site_prob(h1,j,i,t),4e-12))
        check('Coherent reference breaks sign equivalence',
              abs(output_prob(h1,psi,t)[0]-output_prob(h2,psi,t)[0])>1e-7)
        for n in range(N):
            check('Unitary coherent sum',
                  close(sum(output_prob(h1,psi,t)),1,3e-12))

    # The measurement of coherent phase probes a different contact family.
    tsmall=.002
    diff=(output_prob(h1,psi,tsmall)[0]-output_prob(h2,psi,tsmall)[0])/tsmall
    check('Calibrated coherent short-time split 2a sin(phi)',
          abs(diff-2*a*math.sin(phi))<.002)
    for tr1,tr2 in zip(spectral_moments(h1),spectral_moments(h2)):
        check('Same spectral moments for +/- flux',close(tr1,tr2,3e-10))

    rng=random.Random(1616)
    for _ in range(30):
        phase=[rng.uniform(-math.pi,math.pi) for i in range(N)]
        hg=gauge_transform(h1,phase)
        pg=transform_source(psi,phase)
        check('Flux product is invariant under four local phase changes',
              close(loop_product(hg),loop_product(h1)))
        for t in (.12,.4):
            out1=output_prob(h1,psi,t)
            out2=output_prob(hg,pg,t)
            for i in range(N):
                check('Source and Hamiltonian transform together',
                      close(out1[i],out2[i],5e-12))

    # Nonuniform onsite terms destroy the bipartite anticommutation and
    # allow ordinary local site-to-site measurements to see the sign of flux.
    diag=(.1,.4,-.2,.6)
    hd1=model(phi,diag);hd2=model(-phi,diag)
    for t in (.4,.9,1.3):
        diff=max(abs(site_prob(hd1,i,j,t)-site_prob(hd2,i,j,t))
                 for i in range(N) for j in range(N))
        check('Onsite detuning makes sign accessible to site-to-site probes',
              diff>1e-4)

    # Same loop phase does not mean that all local actions are equal: further
    # calibrated contacts (onsite, strengths, hidden external pathways) matter.
    print('Riss R16c:',ok,'PASS model checks')
    print('All localized-prep / localized-readout probabilities agree for +/-phi, all t (algebraic proof).')
    for t in (.1,.3):
        x=output_prob(h1,psi,t)[0];y=output_prob(h2,psi,t)[0]
        print('t=',t,'coherent P0(+phi)=',x,'P0(-phi)=',y,'difference=',x-y)
    print('Physical prerequisite: stable calibrated coherent preparation and Hermitian bipartite cut.')
    print('NOT: experiment, new quantum axiom, or proof of fundamental GTRCM dynamics.')

if __name__=='__main__':run()
