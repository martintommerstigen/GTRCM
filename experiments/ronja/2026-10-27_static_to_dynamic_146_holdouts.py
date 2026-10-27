#!/usr/bin/env python3
"""Ronja 2026-10-27: synthetic held-out dynamic spectra from static input.

Predictor sees a=sum(t)/sum(m), total mass and chi(h),chi(h/2)
for a signed sector contrast f=t-a*m. It NEVER sees the hidden
coupling-Laplacian C or the dynamical eigenvalues. For 146 chosen
nondegenerate synthetic connected models, static estimates correct
the low-frequency dispersive prediction. This is a model audit, not
an empirical confirmation or a GTRCM GEN theorem.
"""
import numpy as np
rng=np.random.default_rng(20261027)

def example(n):
    m=rng.integers(1,5,size=n).astype(float)
    t=rng.integers(1,7,size=n).astype(float)
    C=np.zeros((n,n))
    for j in range(n-1):
        w=float(rng.integers(2,7))
        C[j,j]+=w;C[j+1,j+1]+=w;C[j,j+1]-=w;C[j+1,j]-=w
    for j in range(n):
        for k in range(j+2,n):
            if rng.random()<.34:
                w=float(rng.integers(1,4))
                C[j,j]+=w;C[k,k]+=w;C[j,k]-=w;C[k,j]-=w
    return m,t,C

def main():
    count=0;ratios=[]
    for n in range(2,8):
        for _ in range(25):
            m,t,C=example(n)
            a=sum(t)/sum(m)
            f=t-a*m;assert abs(sum(f))<1e-12
            def chi(h):
                return float(f@np.linalg.solve(C+h*np.diag(t),f))
            # Cancel O(h) susceptibility bias without knowledge of C.
            h=1e-4; beta=(2*chi(h/2)-chi(h))/sum(m)
            if beta<1e-8:continue
            ell=.0025
            MI=np.diag(1/np.sqrt(m))
            measured=float(np.linalg.eigvalsh(MI@(C+ell*np.diag(t))@MI)[0])
            no_static=a*ell; predicted=no_static-beta*ell**2
            olderr=abs(measured-no_static)
            newerr=abs(measured-predicted)
            assert newerr<olderr
            ratios.append(olderr/max(newerr,1e-16));count+=1
    assert count==146
    print('PASS',count,'/',count,'distinct static-input-to-dynamic holdouts')
    print('Median absolute error improvement ratio:',np.median(ratios))
    print('Worst ratio:',min(ratios))
    print('OPEN actual apparatus, common calibration, noninvasive preparation')
if __name__=='__main__':main()
