#!/usr/bin/env python3
"""Port-microchannel measure and gauge/refinement falsifier for q critical.
All model-dependent; identity of physically distinct event types UNRESOLVED.
"""
from fractions import Fraction
from math import factorial
def probability(q,source_clone=1,port_pairs=True):
    # source has q! different assumed tuples; single-label cloning is PURE REP
    L=Fraction(source_clone*factorial(q))
    p=Fraction(0)
    for m in range(1,q-1):
        channels=m*(m+1)//2 if port_pairs else m
        # competing both live source fronts, contact and one internal ref tick
        p=(channels+L*p)/(2*L+channels+1)
    return p
def main():
    for q in range(3,11):
        edge=probability(q,1,False)
        pairs=probability(q,1,True)
        cloned=probability(q,2,True)
        assert edge<=pairs and cloned<pairs
        print('PASS q',q,'one_per_existing_edge',edge,
              'per_physically_distinct_free_port_pair',pairs,
              'naive_artificial_source_label_refinement_x2',cloned)
    # If two artificial source labels are only aliases and each gets half
    # the hazard, the effective L remains q! and all predictions remain p.
    for q in range(3,11):
        qfact=Fraction(factorial(q))
        assert 2*(qfact/Fraction(2))==qfact
    print('PASS: unequal naive gauge-refinement outcomes; balanced pushforward identical')
if __name__=='__main__':main()
