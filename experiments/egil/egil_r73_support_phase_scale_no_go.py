#!/usr/bin/env python3
"""Egil R73 — support-only exclusion is not a sufficient physical law.

Origin/provenance:
Martin 2026-11-05: "Alt handler om aa utelukke ... elektron interferens,
meteoritt/vakuum/planet ... makrokonsekvensene blir synlige".
GTRCM P1a/P6/P7/P9/P10 -> Andreas AB6 (Gamma != K), Eik R103
(cross-scale lifts), Kime R37/R73 (whole laws/post-event instrument),
Egil R58/R56/R68/R70/R72 -> R73.

All experiments REPRESENT EXISTING chosen laws (Mach-Zehnder unitary
interference, positive stochastic kernels). Never claim that GTRCM
has DERIVED those quantum amplitudes or the natural event selector.
No external dependencies. Deterministic exact/rational checks.
"""
from fractions import Fraction as F
from math import cos, pi, isclose
from cmath import exp as cexp

def coherent_probability(phi,marker_overlap=1.0):
    assert 0<=marker_overlap<=1
    # Normalized interferometer with two coherent assumed path amplitudes.
    return (1+marker_overlap*cos(phi))/2

def positive_recombination(contributions):
    # A positive mixture/coarse pushforward cannot cancel two positive
    # contributions to the same output. Each path contributes 1/4
    # to the plus-port in the no-coherence comparison.
    assert all(x>=0 for x in contributions)
    return sum(contributions,F(0))

def phase_no_go():
    paths_with_nonzero_amplitudes = frozenset(("A","B"))
    aa=F(1,2)
    ab_plus=F(1,2)
    ab_minus=-F(1,2)
    assert abs(aa+ab_plus)**2 == 1
    assert abs(aa+ab_minus)**2 == 0
    assert aa!=0 and ab_plus!=0 and ab_minus!=0
    assert paths_with_nonzero_amplitudes==frozenset(("A","B"))
    assert abs(aa)**2==abs(ab_plus)**2==abs(ab_minus)**2
    assert positive_recombination((F(1,4),F(1,4)))==F(1,2)
    # Same nonzero support and same individual magnitudes; a change in
    # only the RELATIVE phase yields opposite detector outcomes.
    assert abs(coherent_probability(0,1)-1)<1e-15
    assert abs(coherent_probability(pi,1))<1e-15
    assert abs(coherent_probability(pi,0)-.5)<1e-15
    assert abs(coherent_probability(pi,.5)-.25)<1e-15
    for gamma in (0,.2,.5,.9,1):
        for phi in (0,pi/3,pi/2,pi):
            p=coherent_probability(phi,gamma)
            assert -.0000001<=p<=1.0000001
    return paths_with_nonzero_amplitudes

def refine_invariance_no_go():
    # One physical parity response criterion is rewritten with n labels.
    # Half the fine assignments fail it regardless of n.
    # After erasing the n-th bit, EVERY macro assignment is compatible
    # with at least one allowed and one forbidden fine assignment.
    # Adding a redundant coordinate doubles the NUMBER of descriptions
    # excluded but does NOT double actual physical exclusion events.
    out=[]
    for n in range(1,13):
        total=1<<n
        excluded={x for x in range(total) if x.bit_count()&1}
        allowed={x for x in range(total) if x not in excluded}
        assert len(excluded)==len(allowed)==total//2
        mask=(1<<(n-1))-1
        macro_support_allowed={x&mask for x in allowed}
        macro_support_excluded={x&mask for x in excluded}
        assert macro_support_allowed==macro_support_excluded==set(range(1<<(n-1)))
        out.append((n,total//2))
    assert out[2]==(3,4) and out[-1]==(12,2048)
    return out

def gamma_not_k():
    # Both laws forbid exactly the same outcomes, but make different
    # physically measurable probabilities for allowed outcomes.
    law_a=(F(1,3),F(2,3))
    law_b=(F(2,3),F(1,3))
    assert law_a!=law_b
    assert all(v>0 for v in law_a+law_b)
    assert sum(law_a)==sum(law_b)==1
    return law_a,law_b

def main():
    support=phase_no_go()
    print("QUANTUM PASS: same local path support",tuple(sorted(support)),
          "and same magnitudes, but P_plus = 1 or 0 from relative phase.")
    print("CLASSICAL PASS: positive contributions 1/4 + 1/4 "
          "cannot annihilate by positive coarse summation.")
    resolution=refine_invariance_no_go()
    print("REPRESENTATIONAL NO-GO: parity excluded descriptions "
          "n=3:",resolution[2][1],
          "n=12:",resolution[-1][1],
          "but coarse support still includes EVERY macro description.")
    print("GAMMA != K PASS: equally admissible outcomes can have "
          "different physical relative rates", gamma_not_k())
    print("CAVEAT: amplitude interference is NOT literal pruning of "
          "two already actualized electron trajectories.")
    print("CAVEAT: number/frequency of exclusions is not scale "
          "invariant without physical event, probe and clock definitions.")
    print("CAVEAT: no unique actualized JA follows from non-NEI alone.")
    print("ALL R73 CHECKS PASS")

if __name__=="__main__":
    main()
