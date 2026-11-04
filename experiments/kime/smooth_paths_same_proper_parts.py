#!/usr/bin/env python3
"""Kime R39: mathematical path continuity does NOT imply global law uniqueness.

For n>=3, construct two ensembles of C-infinity smooth nonstationary
trajectories X_i(t)=s_i (1-exp(-t)) with X_i(0)=0 and derivative s_i.
One law samples sign vector s with parity +1; the other with parity -1.
Every proper projection has the SAME entire smooth path distribution,
but a joint measurement of all initial slopes distinguishes them.
These are DIFFERENT trajectory/preparation probability laws, not two
different deterministic vector fields with the same complete initial state.
No external Gaussian noise or jump discontinuities are needed for the NEG.
"""
from itertools import product
from collections import Counter
from fractions import Fraction
from math import exp

def ensemble(n,parity):
    return [signs for signs in product((-1,1),repeat=n)
            if __import__("math").prod(signs)==parity]

def counts(n,subset,parity):
    data=ensemble(n,parity)
    return Counter(tuple(s[i] for i in subset) for s in data)

def main():
    total_checks=0
    for n in range(3,9):
        even=ensemble(n,+1)
        odd=ensemble(n,-1)
        assert len(even)==len(odd)==2**(n-1)
        for mask in range(1,2**n-1):
            subset=tuple(i for i in range(n) if mask&(1<<i))
            a=counts(n,subset,+1)
            b=counts(n,subset,-1)
            assert a==b
            assert len(a)==2**len(subset)
            assert set(a.values())=={2**(n-len(subset)-1)}
            total_checks+=1
        # A smooth, strictly changing trajectory from the same visible
        # initial x_i(0)=0 for both laws; all proper trajectory projections
        # are distributionally identical for all times, not only at t=1.
        times=(0,.1,.5,1,5)
        f=[1-exp(-t) for t in times]
        assert f[0]==0 and all(f[j+1]>f[j] for j in range(4))
        assert set(__import__('math').prod(s) for s in even)=={1}
        assert set(__import__('math').prod(s) for s in odd)=={-1}
        print('n=%d, proper projection masks=%d, each law trajectories=%d'%(
            n,2**n-2,len(even)))
    assert total_checks==sum(2**n-2 for n in range(3,9))
    print('PASS',total_checks,'all proper trajectory-projection equivalence checks')
    print('E(product of all n initial slopes)=+1 versus -1')
    print('Every path C-infinity, no static path, same X(0)=0, different n-way preparation law.')
    print('NEG: smooth temporal continuity ALONE cannot identify n-way global trajectory law.')
    print('LIMIT: sample probability and n real-valued coordinates assumed; not physical GEN.')
if __name__=='__main__':main()
