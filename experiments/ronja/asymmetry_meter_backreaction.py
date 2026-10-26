#!/usr/bin/env python3
"""One law, relational asymmetry, and observer backreaction.

Ronja 2026-10-26. Exact rational audit; REP/DER/DEM only.
Extends contextual_asymmetry_recurrent_correction.py, but self-contained.

Preparation: j=0; initial v=±1 and edge e in Z8 uniform;
context m=1 with independent probability r, else m=0.

Observer/meter first RECORDS original v0, then FLIPS physical v
with probability eps before the existing one-law interaction.
This is an explicitly assumed invasive instrument, not a derived
quantum measurement or proof that a physical detector behaves so.

F: controlled position update, context feedback, moving edge:
 if m=1: j' = j+v; otherwise swap j on incident edge (e,e+1).
 m' = m xor indicator(j' incident to e).
 e' = e+v.
All arithmetic modulo 8.

The physically recorded preflip v0 may disagree with the
post-intervention v that couples to the position update.
With displacement delta in {-1,0,+1}:
  C_meas = E[v0 * delta] = (1-2 eps) r,
  P(stay) = (3/4)(1-r).
Hence
  C_meas + (4/3) P(stay) = 1 - 2 eps r.
The noninvasive cross-probe equality equals 1 only when
eps*r=0. For eps=1/2, C_meas=0 even when r=1.
But stay distinguishes actual responsive-mode fraction.

Under INDEPENDENT prior calibration of eps < 1/2,
  C_meas/(1-2eps) + (4/3)P(stay)=1.
This can be falsified on hold-out preparations; do not calibrate
eps from the same equation and call it a prediction.

This is a representation of an apparatus *inside* the process:
its alteration is a physical transition. It is not evidence for a
fundamental gauge principle, Born probabilities or unique law F.
"""
from fractions import Fraction as Q
from itertools import product


def law(x):
    j,v,m,e=x
    if m:
        j=(j+v)%8
    elif j==e:
        j=(e+1)%8
    elif j==(e+1)%8:
        j=e
    m ^= int(j in (e,(e+1)%8))
    e=(e+v)%8
    return (j,v,m,e)


def measured(r,eps):
    C=Q(0)
    stay=Q(0)
    for m,v_before,e,is_flip in product((0,1),(-1,+1),range(8),(0,1)):
        p=(r if m else 1-r)*Q(1,16)*(eps if is_flip else 1-eps)
        v_after=-v_before if is_flip else v_before
        new=law((0,v_after,m,e))
        j2=new[0]
        disp=0 if j2==0 else (1 if j2==1 else -1)
        C+=p*v_before*disp
        stay+=p*(j2==0)
    return C,stay


def test():
    for r in (Q(0),Q(1,7),Q(1,3),Q(1,2),Q(5,7),Q(1)):
        for eps in (Q(0),Q(1,8),Q(1,3),Q(1,2),Q(1)):
            C,stay=measured(r,eps)
            assert C==(1-2*eps)*r
            assert stay==Q(3,4)*(1-r)
            assert C+Q(4,3)*stay==1-2*eps*r
            if eps!=Q(1,2):
                assert C/(1-2*eps)+Q(4,3)*stay==1

    # Two fully different operational regimes can produce same zero
    # measured v-before/displacement correlation. The second witness
    # P(stay) tells them apart, provided it is physically accessible.
    zero_context=measured(Q(0),Q(0))
    total_dephasing=measured(Q(1),Q(1,2))
    assert zero_context==(Q(0),Q(3,4))
    assert total_dephasing==(Q(0),Q(0))

    print("PASS 30 exact (r, eps) settings, invasive meter included")
    print("C_meas = r (1-2 eps), P(stay)=3/4 (1-r)")
    print("C_meas + 4/3 P(stay) = 1-2 eps r")
    print("Missing correlation need not mean missing physical coupling:")
    print("  (r=0,eps=0)   gives C=0, P(stay)=3/4")
    print("  (r=1,eps=1/2) gives C=0, P(stay)=0")
    print("OPEN whether any real physical meter realizes this toy F")
    print("NEG no derivation of GTRCM-GEN or real irreversible learning")


if __name__=="__main__":
    test()
