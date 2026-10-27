#!/usr/bin/env python3
"""
Relative-event clock race with a physically embedded observer:
Two disjoint living fronts D of Truls/Vilde critical q-tree are contacted
by one preexisting bounded instrument with two prepared records and two
resource tokens. Each tip can physically bond with the instrument only
BEFORE its next birth event saturates the fixed tip, so no outside
moving-target oracle is assumed.

Independent local competing event hazards lambda_birth and mu_meter.
Within this explicit REP, for EACH front
P(contact before local birth) = mu/(lambda+mu);
hence P(two successful contacts)=p^2.
Only ratios measurable. Under uniform clique hazards lambda=kappa;
under distinguishable-port microchannel model lambda=kappa*q!.
Neither rate rule is generated from GTRCM P0. Conditional two-contact
viability death and readout memory m_L=m_R=1 are physical outcomes.

A finite stationary meter tip-access topology is assumed initially;
realizing exponential hazards locally and storing/recycling apparatus
requires further physics.
"""
from fractions import Fraction
from math import factorial,sqrt
import random,json
from pathlib import Path
rng=random.Random(271027)
rows=[]
for q in range(2,9):
    for kind,rate in [('uniform',1),('port_factorial',factorial(q))]:
        # Physical meter uses one selected coupling channel to each original tip.
        mu=1
        p=Fraction(mu,mu+rate)
        both=p*p
        one=2*p*(1-p)
        zero=(1-p)*(1-p)
        assert both+one+zero==1
        actual=None
        N=50000 if q<6 else 10000
        yes=0
        for _ in range(N):
            # local event comparisons, not a global simulation tick;
            # Exp times are only a stochastic representation for rates.
            successL=rng.expovariate(mu)<rng.expovariate(rate)
            successR=rng.expovariate(mu)<rng.expovariate(rate)
            yes+=int(successL and successR)
        observed=yes/N
        # statistical 5-sigma bound, conservatively if almost zero
        sigma=sqrt(float(both)*(1-float(both))/N)
        assert abs(observed-float(both))<=6*sigma+3/N
        rows.append({'q':q,'mechanism':kind,'front_birth_rate_over_meter':rate,
                     'prob_single_meter_contact':str(p),
                     'prob_two_meter_contacts_before_original_tips_expire':str(both),
                     'prob_exactly_one':str(one),
                     'prob_none':str(zero),'sim_trials':N,
                     'sim_both_count':yes,'sim_frequency':observed})
        print("q",q,kind,"relative_birth_rate",rate,"single",p,"both",both,
              "MC",yes,"/",N)
out=Path(__file__).with_name('gtrcm_observer_relative_clocks_results.json')
out.write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print("PASS local competing event-rates versus physical endpoint sensor, two-front signal readout, unbiased 6sigma MC")
print("CAVEAT: meter physically prepositioned to current tips; no adaptive global front tracking; no fundamental poisson/master time claim.")
