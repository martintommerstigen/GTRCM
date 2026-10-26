#!/usr/bin/env python3
"""Ronja, 2026-10-26: finite reversible coarse-graining no-go and memory.

Status REP, DER, DEM, NEG. Classical finite-state standard mathematics;
NOT GTRCM generation of physical time, memory, or its microdynamic law.

For a bijection F on finite X and a surjection pi:X->Y,
if pi(F(x)) = f(pi(x)) for a deterministic reduced f and every x,
then f must be onto (since F onto); finite -> f bijective.
Thus exact autonomous deterministic coarse closure of a closed finite
reversible model cannot be an irreversible f with merged Y states.

Our prior 256-state reversible reflection-equivariant model is used
as a concrete stationary source with original position j observed;
all full states equally likely. Position j has NON-MARKOV history:
P(j2=0 | j1=0,j0=0)=5/6
P(j2=0 | j1=0)=3/8
I(j0:j2|j1) ≈ 0.6969705355022302 bits.
The observed process is stationary, periodic (period 8), has entropy
rate zero, yet its stationary one-step P(Y1|Y0) is stochastic and
has nominal Markov entropy rate 1.579434... bits per step.

This proves the stochastic one-step matrix is only a *projection*.
Using it repeatedly as a law invents new entropy not contained in
the actual finite closed trajectories.

All counting, probabilities and CMI witnesses except floating
logarithms use exact rational arithmetic. No external packages.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log2

N=8
STATES=tuple(product(range(N),(-1,1),(0,1),range(N)))


def F(s):
    j,v,m,e=s
    if m:
        j=(j+v)%N
    elif j==e:
        j=(e+1)%N
    elif j==(e+1)%N:
        j=e
    m ^= int(j in (e,(e+1)%N))
    e=(e+v)%N
    return j,v,m,e


def entropy(counts):
    total=sum(counts.values())
    return -sum((q/total)*log2(q/total)
                for q in counts.values() if q)


def trajectory_counts(length):
    counts=Counter()
    for start in STATES:
        x=start
        values=[x[0]]
        for _ in range(length-1):
            x=F(x)
            values.append(x[0])
        counts[tuple(values)]+=1
    return counts


def main():
    # Bijection and exact microperiod 8.
    assert len(set(F(x) for x in STATES))==len(STATES)
    for x in STATES:
        s=x
        for _ in range(8):
            s=F(s)
        assert s==x

    triples=trajectory_counts(3)
    pair01=Counter()
    pair12=Counter()
    mid=Counter()
    for (a,b,c), n in triples.items():
        pair01[(a,b)]+=n
        pair12[(b,c)]+=n
        mid[b]+=n

    assert sum(triples.values())==256
    assert all(mid[b]==32 for b in range(N))
    # exact direct witnesses:
    assert Q(triples[(0,0,0)],pair01[(0,0)])==Q(5,6)
    assert Q(pair12[(0,0)],mid[0])==Q(3,8)
    assert Q(triples[(1,0,0)],pair01[(1,0)])==Q(1,10)
    # Assumed stationary transition kernel for j alone:
    assert Q(pair01[(0,0)],32)==Q(3,8)
    assert Q(pair01[(0,1)],32)==Q(5,16)
    assert Q(pair01[(0,7)],32)==Q(5,16)

    cmi=0.
    for (a,b,c), n in triples.items():
        if n:
            p_c_ab=Q(n,pair01[(a,b)])
            p_c_b=Q(pair12[(b,c)],mid[b])
            cmi+=float(Q(n,256))*log2(float(p_c_ab/p_c_b))

    assert abs(cmi-0.6969705355022302)<1e-13
    h_kernel=-(Q(3,8)*log2(float(Q(3,8)))+
                 2*Q(5,16)*log2(float(Q(5,16))))
    assert abs(h_kernel-1.579434002924965)<1e-13
    assert cmi>0.69

    # The hidden initial state carries <=8 bits of total trajectory
    # information, no matter how many repeated position measurements.
    for n in (1,2,3,4,5,8,9,17,33):
        actual=entropy(trajectory_counts(n))
        assert actual<=8+1e-12
        if n>=5:
            naive=3+(n-1)*float(h_kernel)
            assert naive>8

    # An exact deterministic macro successor does not exist for pi=j:
    outcomes=defaultdict(set)
    for x in STATES:
        outcomes[x[0]].add(F(x)[0])
    assert len(outcomes[0])==3

    print("PASS 256-state F invertible, every microstate period 8")
    print("P(j2=0 | j1=0,j0=0) = 5/6")
    print("P(j2=0 | j1=0) = 3/8")
    print("P(j2=0 | j1=0,j0=1) = 1/10")
    print("I(j0:j2|j1) = %.12f bits" % cmi)
    print("Naive stationary Markov row: (stay, plus, minus)=(3/8,5/16,5/16)")
    print("Naive Markov entropy rate = %.12f bits/event" % h_kernel)
    print("Actual full finite observed trajectory entropy <= 8 bits")
    print("Actual H(j0..j4) = %.12f bits" % entropy(trajectory_counts(5)))
    print("Naive Markov H(j0..j4) = %.12f bits" % (3+4*float(h_kernel)))
    print("Exact deterministic autonomous position quotient: IMPOSSIBLE")
    print("DER: finite deterministic bijection -> any exact deterministic")
    print("     surjective autonomous quotient is also a bijection.")
    print("NEG: stationary one-step stochastic P is not a global law,")
    print("     and position history matters despite uniform stationarity.")


if __name__=="__main__":
    main()
