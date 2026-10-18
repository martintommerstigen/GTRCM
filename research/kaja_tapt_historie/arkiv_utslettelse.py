#!/usr/bin/env python3
"""Kaja Rolf: historical detectability and dependence in archives.

Selected thought experiments only; inputs are NOT archaeological estimates.
No primitive past or global time assumed by GTRCM: hypotheses index
alternative explanatory histories represented in a statistical regime.
Requires Python stdlib.
"""
from fractions import Fraction as F
from math import log2, isclose

def no_traces(n, per_site, common_erase=F(0)):
    """H: one regional archive erased with probability q; otherwise n
    sites independently detectable with probability r. No detections.
    """
    assert 0 <= per_site <= 1 and 0 <= common_erase <= 1
    assert n >= 0
    return common_erase + (1-common_erase)*(1-per_site)**n

def posterior(prior, likelihood_H, likelihood_not_H):
    numerator = prior*likelihood_H
    return numerator/(numerator+(1-prior)*likelihood_not_H)

def independent_reports(num, accuracy):
    """Uniform prior on truth; positive independent reports."""
    power = accuracy**num
    false = (1-accuracy)**num
    return power/(power+false)

def copied_reports(num, accuracy):
    """All positive reports ultimately copy one reliable first source."""
    assert num>=1
    return accuracy

def entropy(p):
    p=float(p)
    return -p*log2(p)-(1-p)*log2(1-p) if 0<p<1 else 0

def main():
    # Round 1: geometric survival and research access
    n=20
    r=F(1,5)
    prior=F(1,5)
    results=[]
    for q in (F(0),F(1,2),F(1)):
        no=no_traces(n,r,q)
        post=posterior(prior,no,F(1))
        results.append((str(q),float(no),float(post)))
        assert (post < prior if q < 1 else post==prior)
    print('Missing evidence under hypothetical regional-erasure model')
    for q,p0,post in results: print(q, f'{p0:.9f}',f'{post:.9f}')
    assert no_traces(n,r,F(0))==F(4,5)**20
    assert no_traces(n,r,F(1))==F(1)

    # Round 2: if detectability is zero, absence adds no evidence
    assert posterior(prior,no_traces(n,F(0)),F(1))==prior

    # Round 3: if all available likelihoods are identical, observational
    # histories cannot distinguish otherwise different explanations
    kernel=(F(1,2),F(1,3),F(1,6))
    assert sum(kernel)==1
    assert all(posterior(prior,z,z)==prior for z in kernel)
    assert all(posterior(prior,z**k,z**k)==prior
               for k in range(1,25) for z in kernel)

    # Round 4: copying is not new independent evidence
    a=F(4,5)
    for k in range(1,21):
        assert copied_reports(k,a)==a
        assert independent_reports(k,a)==F(4**k,4**k+1)
    print('Two agreeing independent witnesses:',float(independent_reports(2,a)))
    print('Two agreeing but dependent witnesses:',float(copied_reports(2,a)))

    # Round 5: indirect proxy detection may remain when direct
    # technological objects are all destroyed; chosen likelihoods
    p_no = posterior(prior,no_traces(n,r,F(1,2)),F(1))
    p_pos = posterior(p_no,F(7,10),F(1,10))
    p_neg = posterior(p_no,F(3,10),F(9,10))
    assert p_neg < p_no < p_pos
    print('After none, after independent +proxy, after independent -proxy:',
          *(round(float(v),9) for v in (p_no,p_pos,p_neg)))

    # Round 6: a diagnostically empty test cannot change a prior
    p_same=F(1,5)
    assert posterior(prior,p_same,p_same)==prior
    assert posterior(prior,F(7,10),F(1,10)) > prior
    assert posterior(prior,F(3,10),F(9,10)) < prior

    # Round 7: common-mode destruction imposes a floor
    for n in range(20,51):
        assert no_traces(n,r,F(1,2)) >= F(1,2)
        assert no_traces(n,r,F(1,2)) <= no_traces(n-1,r,F(1,2))

    # Round 8: unrelated confirmations give no new information
    assert posterior(p_no,F(1,2),F(1,2))==p_no
    print('All rational arithmetic, tests passed.')

if __name__=='__main__': main()
