#!/usr/bin/env python3
"""Vanja, 2026-10-26: exact simple-walk returns on Z^2 vs Z^3.
Same nearest-neighbor prescription; network dimension is assumed, not generated.
"""
import json
from math import exp,lgamma,fsum,log

def prob(d,n):
    """P(X_2n=0|X_0=0) on the d-dimensional cubic lattice."""
    lgf=lambda k:lgamma(k+1)
    terms=[]
    if d==2:
        for a in range(n+1):
            terms.append(-2*lgf(a)-2*lgf(n-a))
    elif d==3:
        for a in range(n+1):
            for b in range(n-a+1):
                terms.append(-2*lgf(a)-2*lgf(b)-2*lgf(n-a-b))
    else:raise ValueError('Use d=2 or d=3')
    shift=max(terms)
    return exp(lgf(2*n)-2*n*log(2*d)+shift+
               log(fsum(exp(t-shift) for t in terms)))

def effdim(d,n):
    return -2*log(prob(d,2*n)/prob(d,n))/log(2)

def main():
    rows={}
    for d in [2,3]:
        cases=[]
        for n in [10,30,80,160]:
            cases.append({'steps':2*n,'return_probability':prob(d,n),
                          'spectral_dim_estimate':effdim(d,n)})
        assert abs(cases[-1]['spectral_dim_estimate']-d)<.025
        rows[d]=cases
    assert abs(prob(2,1)-.25)<1e-12
    assert abs(prob(3,1)-1/6)<1e-12
    print(json.dumps({'status':'PASS','results':rows,
     'physics':'With an ADDITIONAL local Laplace field law, d=2 gives log r and d=3 gives 1/r Green responses.',
     'limits':['Graphs and d are chosen; no emergent dimension, universe, physical gravity, particle or clock established.',
               'Separated lattices cannot communicate by construction; this is not a physical isolation test.']
      },indent=2))
if __name__=='__main__':main()
