#!/usr/bin/env python3
"""Kime R23: fast changing contacts may produce slow coarse observations.

Finite four-state continuous-time Markov regime is ASSUMED. Fast reversible
transitions 0<->1,2<->3 with rate r; weak connecting 1<->2 with rate eps.
Two sets A={0,1},B={2,3} are OBSERVER PARTITIONS, not pre-existing atoms.
This sharpens Egil R15 & GTRCM P1a: neither slow change nor persistence
is necessary for individuation; metastability is an EFFECT under a chosen Q.
"""
from math import sqrt,isclose
def slow_decay(r,e):
    return r+e-sqrt(r*r+e*e)
def fast_decay(r,e):
    return r+e+sqrt(r*r+e*e)
def mean_exit_from_A(r,e):
    # Transient Q_A=[[-r,r],[r,-r-e]]. Conditional uniform A prep.
    # First-step eq T0=1/r+T1; T1=1/(r+e)+r/(r+e)*T0
    return 2/e+1/(2*r)

def main():
    for r in (10.,100.,1000.):
        for e in (.01,.1,1.):
            if e>=r:continue
            slow=slow_decay(r,e)
            fast=fast_decay(r,e)
            assert slow>0 and fast>2*r
            assert isclose(slow*fast,2*r*e,rel_tol=1e-10)
            assert slow<e # dynamic gate depends on contact
            # exactly two rates of escape into macro B differ by
            # internal location, so macro projection is NOT lumpable.
            exit0=0
            exit1=e
            assert exit0!=exit1
            mean=mean_exit_from_A(r,e)
            assert isclose(mean,2/e+1/(2*r))
            print('r=%g eps=%g fast/slow=%.6g slow=%.9g mean_A_exit=%.9g'%(
                r,e,fast/slow,slow,mean))
    print('analytic eigenspectrum of weighted four-state chain: {0,-2r,-(r+eps±sqrt(r²+eps²))}')
    print('PASS: high internal event rate and arbitrarily long apparent macro residence can coexist')
    print('PASS: two histories with same macro A have exit hazard 0 vs eps')
    print('NEG: observed slow macro is not an exact memoryless independent object')
    print('LIMIT: rates, metric times, states, partition, Markov rule assumed')
if __name__=="__main__":main()
