#!/usr/bin/env python3
"""Egil R66: network connectivity transition is NOT physical observability.

Martin GTRCM Gaia phase-transition hypothesis -> Kime R37 ->
Egil R59-R65 -> independent Erdos-Renyi connectivity theorem
(p=(log n+c)/n -> exp(-exp(-c))). This script calculates only
a chosen G(n,p) and Kime's chosen CTMC contact laws, NOT Gaia physics.

A local comparator can be connected while its actually distinguishable
signal decays to zero, if sensor times or record quality do not scale.
Runs with Python standard library.
"""
from math import comb, exp, log, log1p, expm1, sinh, sqrt, ceil
from decimal import Decimal, localcontext

TAU_FIRST=.8
TAU_LAST=1.6
DELTA=.5

def connected_probability(n,p):
    """Known finite ER recurrence, with 100-digit arithmetic.

    Plain float subtraction fails for sparse p: intermediate connectedness
    probabilities can be far below 64-bit precision, even when final
    n-level probability is observable. Source-provenance matters in
    mathematics too: do not silently clamp unstable intermediate results.
    """
    assert 0<=p<=1 and n>=1
    with localcontext() as ctx:
        ctx.prec=100
        probability=Decimal(str(p))
        q=Decimal(1)-probability
        maxexponent=n*n//4+1
        powers=[Decimal(1)]
        for j in range(maxexponent):
            powers.append(powers[-1]*q)
        out=[Decimal(0)]*(n+1)
        out[1]=Decimal(1)
        for m in range(2,n+1):
            disconnected=sum(
                (Decimal(comb(m-1,k-1))*out[k]*powers[k*(m-k)]
                 for k in range(1,m)),Decimal(0))
            out[m]=Decimal(1)-disconnected
            assert -Decimal('1e-70')<=out[m]<=Decimal(1)+Decimal('1e-70'),(m,p,out[m])
        return float(out[n])

def conn_threshold(n,c):
    p=(log(n)+c)/n
    assert 0<=p<=1
    return connected_probability(n,p)

def log10_fixed_time_signal(n):
    # Exact log of (1/2)[e^-2^n(T-DELTA*a)-e^-2^n(T+DELTA*a)].
    # Normal fixed human-clock source t_first=.1, t_last=.2.
    a=.1; T=.2; m=float(2**n)
    return (-m*(T-DELTA*a)-log(2)+log(-expm1(-2*m*DELTA*a)))/log(10)

def scaled_signal():
    # Capture times shrink as tau/2^n (chosen scaling regime).
    return exp(-TAU_LAST)*sinh(DELTA*TAU_FIRST)

def scaled_means():
    return (exp(-TAU_LAST+DELTA*TAU_FIRST),
            exp(-TAU_LAST-DELTA*TAU_FIRST))

def kld_bernoulli(p,q):
    return p*log(p/q)+(1-p)*log((1-p)/(1-q))

def conditional_bernoulli(n,epsilon):
    f=(1-2*epsilon)**n
    cp,cm=scaled_means()
    return ((1+cp*f)/2,(1+cm*f)/2)

def pinsker_necessary_samples(pconn,n,eps,advantage=.10):
    """Lower bound, not a sufficient sample size.

    TV(P_+^N,P_-^N) <= sqrt(N KL(P_+||P_-)/2).
    For equal-prior success >= 0.5+advantage,
    require TV >= 2*advantage, so N>=8 adv^2/KL.
    Each run includes OBSERVED connectedness flag, yielding
    KL = Pconn * KL(Bern(q+) || Bern(q-)).
    """
    qplus,qminus=conditional_bernoulli(n,eps)
    K=pconn*kld_bernoulli(qplus,qminus)
    if K<=0: return float("inf")
    return 8*advantage**2/K

def main():
    for n,expect in ((3,.5),(4,38/64),(5,728/1024)):
        got=connected_probability(n,.5)
        assert abs(got-expect)<1e-13
    print("ER finite connection recurrence: n=3,4,5 exact counts PASS")
    print("Critical connectivity p=(log n+c)/n.")
    for c in (-2.,0.,2.):
        limit=exp(-exp(-c))
        vals=[conn_threshold(n,c) for n in (20,50,100,200)]
        assert all(0 <= v <= 1 for v in vals)
        print(f"  c={c:+.0f} finite Pconn n=20,50,100,200: "
              +", ".join(f"{v:.7f}" for v in vals)+
              f" | known n->infinity limit={limit:.7f}")
    baseline=scaled_signal()
    assert abs(baseline-.0829294643377947)<1e-13
    print("R59 SAME n=3 full contrast under scaled tau:",baseline)
    print("Fixed physical capture times n=3,6,10,20,50 log10(TV):")
    for n in (3,6,10,20,50):
        print(f"  n={n:>2}: log10(D)={log10_fixed_time_signal(n):.4f}")
    print("For fixed .1/.2 times, D -> 0 superexponentially in n.")
    print("But source capture times tau/2^n preserve D =",f"{baseline:.12f}")
    print("With 2% independently noisy sensors, source fidelity "
          "(0.96)^n destroys this preserved n-way signal:")
    for n in (20,50,100,200):
        connected=conn_threshold(n,0.)
        eps=.02
        fidelity=(1-2*eps)**n
        epsilon_scaled=1/n
        d_access=connected*baseline*fidelity
        d_n_scaling=connected*baseline*(1-2*epsilon_scaled)**n
        necessary=pinsker_necessary_samples(connected,n,eps)
        assert necessary>0
        print(f"  n={n:>3} pconn={connected:.7f}, "
              f"TV(2%-noise)={d_access:.10f}, "
              f"TV(eps=1/n)={d_n_scaling:.10f}, "
              f"N_min_60pct_success >= {necessary:.1f}")
    # A fixed nonzero sensor error makes the signal disappear even with
    # perfect/critical graph connectivity and exponentially accelerated
    # source capture. If eps_n=1/n, fidelity -> e^-2 (not zero).
    assert abs((1-2/100000)**100000-exp(-2))<1e-5
    # Data processing: mixing a source-blind disconnected outcome cannot
    # increase TV beyond pconn*full signal; Bernoulli record errors reduce
    # the distinguishing high-order Walsh coefficient by product fidelity.
    print("KNOWN threshold reference: Erdos-Renyi G(n,p) connectivity")
    print("CRITICAL NEG: structural transition != accessible law distinction")
    print("OPEN: actual edge birth, sensor reliability, physical capture rates,"
          " self-modification and true JA rates all assumed.")
    print("ALL R66 CHECKS PASS")

if __name__=="__main__":
    main()
