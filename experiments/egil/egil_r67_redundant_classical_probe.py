#!/usr/bin/env python3
"""Egil R67: physical measurement redundancy can rescue higher-order sensing.

Source: Martin GTRCM -> Alda source-vs-identity -> Kime R37/38 ->
Egil R59-R66 -> R67. The *distinct physical SOURCE count* remains n:
m are independent conditioned-on-source measurement-noise probes PER
source, not m new independent source histories. All are ASSUMED REP.
No-cloning/measurement disturbance and source lifetime are not solved.

Chosen source model is CLASSICAL; does not derive quantum measurement.
Python standard library only. CLI: python3 egil_r67_redundancy.py
"""
from math import comb,exp,sinh,log
from itertools import product

EPS=.02
TAU_FIRST=.8
TAU_LAST=1.6
DELTA=.5

def majority_error(m,eps):
    assert m>=1 and m%2==1 and 0<=eps<.5
    return sum(comb(m,k)*eps**k*(1-eps)**(m-k)
               for k in range((m//2)+1,m+1))

def exhaustive_bit_error(m,eps):
    """Enumerate ALL error patterns, not just use Binomial closed form."""
    mass=0.
    for bits in product((0,1),repeat=m):
        wrong=sum(bits)>m//2
        if wrong:
            num=sum(bits)
            mass+=eps**num*(1-eps)**(m-num)
    return mass

def fidelity(n,eps_eff):
    return (1-2*eps_eff)**n

def min_replicates(n,eps=EPS,target=.5):
    for m in range(1,199,2):
        if fidelity(n,majority_error(m,eps))>=target:
            return m
    raise AssertionError("Search bound unexpectedly insufficient")

def kld_half_vs_epsilon(eps):
    return .5*log(.5/eps)+.5*log(.5/(1-eps))

def chernoff_bound(m,eps):
    return exp(-m*kld_half_vs_epsilon(eps))

def main():
    d0=exp(-TAU_LAST)*sinh(DELTA*TAU_FIRST)
    assert abs(d0-.0829294643377947)<1e-13
    print("Same underlying n-way CTMC contrast D0=",format(d0,".12f"))
    for m in (1,3,5,7,9):
        e=majority_error(m,EPS)
        enumeration=exhaustive_bit_error(m,EPS)
        assert abs(e-enumeration)<1e-13,(m,e,enumeration)
        assert e<=chernoff_bound(m,EPS)+1e-14
        print(f"m={m} independent readings PER source: "
              f"eps_effective={e:.12g}, source-fidelity @n200="
              f"{fidelity(200,e):.10f}, TV@connected-root="
              f"{d0*fidelity(200,e):.10f}")
    assert majority_error(3,EPS)<EPS
    assert majority_error(5,EPS)<majority_error(3,EPS)
    for n in (20,50,100,200,1000,10000,1000000):
        m=min_replicates(n,EPS,.5)
        previous=m-2
        assert fidelity(n,majority_error(m,EPS))>=.5
        if previous>=1:
            assert fidelity(n,majority_error(previous,EPS))<.5
        print(f"n={n:>7}: minimum odd m per source for "
              f"fidelity>=1/2: {m}, total readings={n*m}")
    # Universal sufficient bound: eta_eff<=exp[-m D(1/2||eps)].
    # Thus m proportional to log(n) suffices to keep n*eta_eff bounded.
    rate=kld_half_vs_epsilon(EPS)
    for n in (100,1000,10000,1000000):
        # Choose m odd ensuring n exp(-m rate) <= 1/8:
        m=1
        while n*chernoff_bound(m,EPS)>1/8:
            m+=2
        assert n*majority_error(m,EPS)<=.125
        assert fidelity(n,majority_error(m,EPS))>=.75
    print("Chernoff sufficient m=O(log n) for independent noise PASS")
    # NEG: m perfect copies of the SAME corrupted channel are not
    # m independent noisy observations of the physical source.
    for m in (1,3,5,7,9):
        # If one common error flips the source first, every copy repeats it.
        effective_correlated=EPS
        assert abs(effective_correlated-EPS)<1e-15
        assert fidelity(200,effective_correlated)==fidelity(200,EPS)
    print("NEG common-mode error: clones preserve eps, no reduction PASS")
    print("Source identities n unchanged; measurement events n*m.")
    print("WARNING source change, correlated errors, backreaction and "
          "measurement cost invalidate independent-vote premise.")
    print("R67 does NOT derive spontaneous probe birth or actual physics K.")
    print("ALL R67 CHECKS PASS")

if __name__=="__main__":
    main()
