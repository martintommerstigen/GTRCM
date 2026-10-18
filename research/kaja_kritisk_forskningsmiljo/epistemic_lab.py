#!/usr/bin/env python3
"""Kaja Rolf: constructive research vs echo chamber, selected REP/DER/DEM.

Three identification contrasts: copied versus independent confirmation;
proper updating versus source-label suppression; diagnostic prediction
versus merely contrarian statements. Python standard library only.
These toy likelihoods are chosen, not estimates of the Rolf family.
"""
from fractions import Fraction as F
from math import log2, isclose


def posterior(prior, observations):
    a, b = prior, 1-prior
    for likelihood_if_true, likelihood_if_false in observations:
        a *= likelihood_if_true
        b *= likelihood_if_false
    return a/(a+b)


def entropy(p):
    p = float(p)
    if p == 0 or p == 1:
        return 0.
    return -p*log2(p)-(1-p)*log2(1-p)


def information(test_true, test_false):
    y = (test_true+test_false)/2
    return entropy(y) - (entropy(test_true)+entropy(test_false))/2


def information_independent_check(p, q):
    joint = {(h,y): F(1,2)*(r if y else 1-r)
             for h,r in [(0,p),(1,q)] for y in [0,1]}
    marginal = {y:sum(joint[h,y] for h in (0,1)) for y in (0,1)}
    return sum(float(v)*log2(float(v/(F(1,2)*marginal[y])))
               for (h,y),v in joint.items() if v)


def main():
    acc=F(4,5)
    for n in range(1,13):
        independent=posterior(F(1,2),[(acc,1-acc)]*n)
        copied=posterior(F(1,2),[(acc,1-acc)])
        assert independent==F(4**n,4**n+1)
        assert copied==acc
    naive=posterior(F(1,2),[(acc,1-acc)]*10)
    copied=posterior(F(1,2),[(acc,1-acc)])
    # An independent negative with 90% specificity and sensitivity
    corrected=posterior(copied,[(F(1,10),F(9,10))])
    assert naive==F(1048576,1048577)
    assert corrected==F(4,13)
    # Suppress the negative report based solely on an outsider label:
    echo=copied
    assert echo==F(4,5)
    # No arbitrary evidential discount when identical calibrated input
    for label in ("insider","outsider","anonymous"):
        assert posterior(copied,[(F(1,10),F(9,10))])==corrected
    friendly=information(F(4,5),F(4,5))
    contrarian=information(F(1,10),F(1,10))
    diagnostic=information(F(9,10),F(1,10))
    assert abs(friendly)<1e-14 and abs(contrarian)<1e-14
    assert isclose(diagnostic,1-entropy(F(1,10)),abs_tol=1e-14)
    assert isclose(diagnostic,information_independent_check(F(9,10),F(1,10)),abs_tol=1e-14)
    positive=posterior(F(1,2),[(F(9,10),F(1,10))])
    negative=posterior(F(1,2),[(F(1,10),F(9,10))])
    assert positive==F(9,10) and negative==F(1,10)
    assert (positive+negative)/2==F(1,2)
    print("copied ten naive",float(naive),"correct",float(copied))
    print("independent negative",float(corrected),"ignored",float(echo))
    print("expected information (bits): friendly",friendly,
          "diagnostic",diagnostic,"contrarian",contrarian)
    print("PASS: exhaustive closed-form provenance checks n=1..12, "
          "likelihood symmetry and independent information computation")
if __name__=="__main__": main()
