#!/usr/bin/env python3
"""GTRCM: provenance-aware cultural risk transmission (conditional toy REP).
No wild mushroom advice, no empirical toxicity classification and no P0/D0 GEN.
All assumed reliabilities and consequences are illustrative, not measured.
Only Python standard library. Read research/2026-10-22-cultural-toxicity-provenance-and-viability.md.
"""
from fractions import Fraction as Q
from itertools import product
from math import floor, log, log2

PRIOR=Q(1,20)
SENS=Q(9,10)
SPEC=Q(19,20)
GAIN=Q(1)
LOSS=Q(499)
ALPHA=Q(1,10)
BETA=Q(1,50)

def posterior(miss,clearance,n=1):
    wt=PRIOR*miss**n
    ws=(1-PRIOR)*clearance**n
    return wt/(wt+ws)

def expected_unanimity(n,miss=1-SENS,clearance=SPEC):
    return ((1-PRIOR)*GAIN*clearance**n-PRIOR*LOSS*miss**n)

def posterior_mixed_roots(h):
    # h: probability of one exact common source vs two conditional independent ones
    lt=h*(1-SENS)+(1-h)*(1-SENS)**2
    ls=h*SPEC+(1-h)*SPEC**2
    return PRIOR*lt/(PRIOR*lt+(1-PRIOR)*ls)

def warning_rates(g):
    zinf=ALPHA/(ALPHA+BETA)
    factor=(1-ALPHA-BETA)**g
    return (
        zinf+(SENS-zinf)*factor,
        zinf+((1-SPEC)-zinf)*factor
    )

def entropy(q):
    p=float(q)
    return 0.0 if p<=0.0 or p>=1.0 else -p*log2(p)-(1-p)*log2(1-p)

def truth_information(g):
    t,s=warning_rates(g)
    mixture=PRIOR*t+(1-PRIOR)*s
    return entropy(mixture)-float(PRIOR)*entropy(t)-float(1-PRIOR)*entropy(s)

def required_independent_roots(g):
    t,s=warning_rates(g)
    miss,clear=1-t,1-s
    assert clear>miss
    odds=PRIOR/(1-PRIOR)
    limit=GAIN/LOSS # odds threshold for posterior 1/(1+D/G)
    root_count=floor(log(float(odds/limit))/log(float(clear/miss)))+1
    assert odds*(miss/clear)**root_count<limit
    if root_count>1:
        assert odds*(miss/clear)**(root_count-1)>=limit
    return root_count

def exhaustive_check():
    # Enumerate all 511 0/1 warnings strings with lengths 0..8;
    # a fixed unanimity policy consumes only if all warnings are zero.
    total=0
    for n in range(9):
        enumerated=Q(0)
        for word in product((0,1),repeat=n):
            total+=1
            if any(word):
                continue
            ps=Q(1)
            pt=Q(1)
            for warning in word:
                ps*=((1-SPEC) if warning else SPEC)
                pt*=(SENS if warning else (1-SENS))
            enumerated+=(1-PRIOR)*GAIN*ps-PRIOR*LOSS*pt
        assert enumerated==expected_unanimity(n)
    assert total==511
    return total

def audit():
    p1=posterior(1-SENS,SPEC)
    p2=posterior(1-SENS,SPEC,2)
    criterion=GAIN/(GAIN+LOSS)
    assert p1>criterion>p2
    assert posterior_mixed_roots(Q(1))==p1
    assert posterior_mixed_roots(Q(0))==p2

    v1,v2=expected_unanimity(1),expected_unanimity(2)
    hcritical=v2/(v2-v1)
    assert hcritical==Q(4863,17603)
    assert posterior_mixed_roots(hcritical)==criterion

    v3=expected_unanimity(3)
    assert v3==Q(126329,160000)
    assert all(v3>=expected_unanimity(n) for n in range(50))
    n_boundary=log(float(PRIOR*LOSS*SENS/((1-PRIOR)*GAIN*(1-SPEC))))/log(float(SPEC/(1-SENS)))
    assert 2<n_boundary<3
    cases=exhaustive_check()

    previous=1.0
    for g in range(49):
        value=truth_information(g)
        assert value<=previous+1e-12
        previous=value
    assert required_independent_roots(0)==2
    assert required_independent_roots(8)==3
    assert required_independent_roots(16)==7
    assert required_independent_roots(32)==40
    assert (warning_rates(8)[0]-warning_rates(8)[1])==(SENS-(1-SPEC))*(1-ALPHA-BETA)**8

    print('number_of_exact_enumerated_signal_sequences',cases)
    print('toxic_prior',str(PRIOR),'action_threshold',str(criterion))
    print('one_no_warning_risk',float(p1))
    print('two_independent_no_warning_risk',float(p2))
    print('two_exact_copies_no_warning_risk',float(p1))
    half=Q(1,2)
    with_tag=(1-half)*v2
    without_tag=max(Q(0),(1-half)*v2+half*v1)
    assert with_tag==Q(4863,16000) and without_tag==0
    one_tenth=Q(1,10)
    tagged=(1-one_tenth)*v2
    untagged=max(Q(0),(1-one_tenth)*v2+one_tenth*v1)
    assert tagged-untagged==Q(637,4000)
    print('source_bit_value_h_1_over_2',str(with_tag-without_tag),
          'source_bit_value_h_1_over_10',str(tagged-untagged))
    print('max_common_origin_probability',str(hcritical),float(hcritical))
    print('optimal_n_for_rigid_unanimity',3,'difference_sign_boundary',n_boundary)
    print('unanimity_expected_payoffs',[(n,float(expected_unanimity(n))) for n in range(8)])
    for g in (0,1,2,4,8,16,32):
        wt,ws=warning_rates(g)
        print('generation',g,'P_warning_given_toxic',round(float(wt),9),
              'P_warning_given_safe',round(float(ws),9),
              'I_bits',round(truth_information(g),9),
              'independent_roots_needed',required_independent_roots(g))
    print('transmission_warning_limit',str(ALPHA/(ALPHA+BETA)))
    print('all finite and exact checks passed; no real-world validation')


def environmental_drift_audit():
    """Check that perfect memory can become stale when its object changes."""
    u=Q(1,20000)   # S -> T, invented context-transition rate
    v=Q(19,20000)  # T -> S, giving stationary toxic prior 1/20
    assert u/(u+v)==PRIOR
    lam_x=1-u-v
    p0=posterior(1-SENS,SPEC,2)
    risk=lambda g: PRIOR+(p0-PRIOR)*lam_x**g
    assert risk(29)<GAIN/(GAIN+LOSS)<risk(30)
    print('unchanged_two_root_message_risk_at_29_30',float(risk(29)),float(risk(30)))

    # Simultaneous current-state (X_g) and cultural-label (M_g) Markov channels.
    # The channels update independently *given their earlier current state*.
    joint={
        (1,1):PRIOR*SENS, (1,0):PRIOR*(1-SENS),
        (0,1):(1-PRIOR)*(1-SPEC),(0,0):(1-PRIOR)*SPEC
    }
    for g in range(13):
        ptox=sum(p for (x,m),p in joint.items() if x==1)
        psafe=1-ptox
        assert ptox==PRIOR
        warn_t=joint[1,1]/ptox
        warn_s=joint[0,1]/psafe
        predicted=(SENS-(1-SPEC))*(lam_x*(1-ALPHA-BETA))**g
        assert warn_t-warn_s==predicted, (g,warn_t,warn_s,predicted)

        newer={(x,m):Q(0) for x in (0,1) for m in (0,1)}
        for (x,m),mass in joint.items():
            for next_x in (0,1):
                px=((1-v) if next_x else v) if x else (
                    u if next_x else (1-u))
                for next_m in (0,1):
                    pm=((1-BETA) if next_m else BETA) if m else (
                        ALPHA if next_m else (1-ALPHA))
                    newer[next_x,next_m]+=mass*px*pm
        assert sum(newer.values())==1
        joint=newer
    print('joint_environment_and_cultural_channel_verified_exactly_for_g0_to_12')

if __name__=='__main__':
    audit()
    environmental_drift_audit()
