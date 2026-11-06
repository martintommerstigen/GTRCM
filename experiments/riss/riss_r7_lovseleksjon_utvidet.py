#!/usr/bin/env python3
"""Riss R7: operational restrictions versus selection of quantitative continuation.

GTRCM source: Martin's P0/P1/P1a/P6/P8/P9/P11, Riss R6, Egil R53/R78.
These are representations chosen by the investigator (REP), not a physical law
created from pre-individuated reality. Standard library only, Python 3.10+.

Checks: 4-state symmetric continuous-time Markov generators, symmetry groups,
stationarity, reversibility, event-time invariants, conditional probes,
entropic reference-measure dependence, and a mathematical infinite extension.
"""
from fractions import Fraction as F
from itertools import permutations
from math import comb, exp, log

V = tuple(range(4))
D4 = {tuple((i+k)%4 for i in V) for k in V} | {tuple((k-i)%4 for i in V) for k in V}
S4 = set(permutations(V))


def generator(a, b):
    a,b=F(a),F(b)
    assert a>0 and b>0
    return tuple(tuple(
        -(2*a+b) if i==j else (b if (j-i)%4==2 else a)
        for j in V) for i in V)


def invariant(q, perms):
    return all(q[p[i]][p[j]] == q[i][j] for p in perms for i in V for j in V)


def q_times_vec(q, vec):
    return tuple(sum(q[i][j]*vec[j] for j in V) for i in V)


def matrix_eigs_proof(q,a,b):
    modes=(
        ((1,1,1,1), F(0)),
        ((1,0,-1,0), -2*(a+b)),
        ((0,1,0,-1), -2*(a+b)),
        ((1,-1,1,-1), -4*a),
    )
    return all(q_times_vec(q,v)==tuple(ev*x for x in v) for v,ev in modes)


def pi(q):
    return all(sum(q[i][j] for i in V)==0 for j in V)


def detailed_balance(q):
    return all(q[i][j] == q[j][i] for i in V for j in V)


def activity(q):
    return tuple(-q[i][i] for i in V)


def parity_change_prob(a,t):
    # Derived from two-block Markov generator [-2a,2a;2a,-2a]
    return (1-exp(-4*float(a)*t))/2


def next_opposite_prob(q):
    return q[0][2]/(-q[0][0])


def infer_from_two_probes(total_rate, opposite_fraction):
    return (F(total_rate)*(1-F(opposite_fraction))/2,
            F(total_rate)*F(opposite_fraction))


def kl_bern(p,q):
    p,q=float(p),float(q)
    return p*log(p/q)+(1-p)*log((1-p)/(1-q))


def finite_window_rate_sum(radius):
    return sum((F(1,2**(abs(i)+2)) for i in range(-radius,radius+1)),F(0))


def main():
    checks=[]
    def ck(tag,claim):
        assert bool(claim),tag
        checks.append(tag)

    ck("D4 has 8 symmetries",len(D4)==8)
    ck("S4 has 24 permutations",len(S4)==24)
    ck("D4 subgroup S4",D4<=S4)
    families=[(F(1,2),F(2)),(F(3,4),F(3,2)),(F(1),F(1)),(F(5,4),F(1,2)),(F(7,5),F(1,5))]
    for a,b in families:
        q=generator(a,b)
        pref=f"family_{a}_{b}"
        ck(pref+" positive all off-diagonal",all(q[i][j]>0 for i in V for j in V if i!=j))
        ck(pref+" rows sum zero",all(sum(row)==0 for row in q))
        ck(pref+" uniform stationary",pi(q))
        ck(pref+" detailed balance",detailed_balance(q))
        ck(pref+" D4 equivariant",invariant(q,D4))
        ck(pref+" uniform exit 3",activity(q)==(F(3),)*4)
        ck(pref+" spectral eigenmodes",matrix_eigs_proof(q,a,b))
        ck(pref+" S4 iff a=b",invariant(q,S4)==(a==b))
        ck(pref+" recover rates from two probes",infer_from_two_probes(F(3),next_opposite_prob(q))==(a,b))

    q_a=generator(F(1),F(1))
    q_b=generator(F(3,4),F(3,2))
    ck("two generators differ",q_a!=q_b)
    ck("same total activity",activity(q_a)==activity(q_b))
    ck("same stationary probability",pi(q_a) and pi(q_b))
    ck("same zero pairwise currents",detailed_balance(q_a) and detailed_balance(q_b))
    ck("same D4 symmetry",invariant(q_a,D4) and invariant(q_b,D4))
    ck("different event-conditional opposite fraction",next_opposite_prob(q_a)==F(1,3) and next_opposite_prob(q_b)==F(1,2))
    ck("same poisson-count law given equal exit",all(activity(q_a)[i]==activity(q_b)[i] for i in V))
    ck("different parity response",parity_change_prob(F(1),F(1,2))>parity_change_prob(F(3,4),F(1,2)))
    ck("spectral distinction",-4*F(1) != -4*F(3,4))
    ck("nonzero information between hypotheses",kl_bern(F(1,2),F(1,3))>0)
    for n in (1,2,3,8,10):
        ck(f"finite_n_{n}_all_likelihoods_positive",all(
            comb(n,k)*F(1,3)**k*F(2,3)**(n-k)>0 and
            comb(n,k)*F(1,2)**k*F(1,2)**(n-k)>0 for k in range(n+1)))

    # Symbolic arbitrary physical clock rescaling preserves event-category odds.
    for s in (F(1,10),F(2),F(7,3),F(100)):
        ck(f"clock_rescale_{s}_model_A",next_opposite_prob(generator(s,s))==F(1,3))
        ck(f"clock_rescale_{s}_model_B",next_opposite_prob(generator(s*F(3,4),s*F(3,2)))==F(1,2))

    # Uniform MaxEnt over representations is not invariant under copying labels.
    for copies in (1,2,3,5,10):
        induced=(F(copies,copies+2),F(1,copies+2),F(1,copies+2))
        ck(f"representational_refinement_{copies}",sum(induced)==1 and (induced==(F(1,3),)*3)==(copies==1))

    # No final or initial index: Z-indexed mathematically infinite product of
    # independent local 4-state CTMCs, with summable positive site rates.
    # Sum_{i in Z} 2^{-|i|-2} = 3/4, so finite total event intensity=9/4.
    ck("biinfinite_rate_sum_formula",all(
        finite_window_rate_sum(n)==F(3,4)-F(1,2**(n+1)) for n in range(8)))
    for n in range(8):
        ck(f"window_{n}_nonterminal_positive_rates",0<finite_window_rate_sum(n)<F(3,4))
    ck("global_intensity_bound",3*F(3,4)==F(9,4))
    ck("contrasting local even at an interior site",next_opposite_prob(q_a)!=next_opposite_prob(q_b))
    ck("strictly increasing windows",all(finite_window_rate_sum(i)<finite_window_rate_sum(i+1) for i in range(7)))

    print("RISS R7: PASS",len(checks),"explicit finite assertions")
    print("Family count=",len(families),"D4 size=",len(D4),"S4 size=",len(S4))
    print("A: a=1 b=1 activity=3 opposite=1/3 parity(t=.5)=",f"{parity_change_prob(F(1),F(1,2)):.12f}")
    print("B: a=3/4 b=3/2 activity=3 opposite=1/2 parity(t=.5)=",f"{parity_change_prob(F(3,4),F(1,2)):.12f}")
    print("KL(B||A), opposite event =",f"{kl_bern(F(1,2),F(1,3)):.12f}")
    print("10 jumps, 7 opposite: likelihood ratio B/A =",f"{float((F(3,2)**7)*(F(3,4)**3)):.12f}")
    print("MaxEnt 3 unsplit physical outcomes =",[str(F(1,3))]*3)
    print("MaxEnt after 2 labels for first outcome =",[str(x) for x in (F(1,2),F(1,4),F(1,4))])
    print("Z-index intensity upper bound = 9/4 (not a physical measurement)")
    print("NEG: equilibrium, uniform stationary measure, D4 symmetry, fixed count rate do NOT select K")
    print("NEG: naive maximum entropy over labels changes when a label is duplicated")
    print("POS: event category + activity identifies this two-parameter REP conditional on a verified probe")
    print("OPEN: generating physical event rates / symmetries / measure from P0/P1a")
    return checks


if __name__=="__main__":
    main()
