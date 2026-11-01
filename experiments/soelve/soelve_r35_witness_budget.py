#!/usr/bin/env python3
"""R35: How many ACTUAL R33 quantum witnesses can statistically reveal sign?

Known published quantum cycle-test building blocks; R33 p(Y+|orientation)
=1/2±sqrt(3)/144. Equal priors, independently REPREPARED quantum rounds,
identical fixed phase reference, independent Bernoulli source-response,
ideal Born readout, and a physically stored count are all ASSUMPTIONS.

Compute exact-distribution optimal Bayes error with stable log binomial sums:
for odd n choose the sign of count k-n/2 (threshold at n/2).
For even n, tie at k=n/2 must be randomly broken, yielding same error
as previous odd n. Search minimal n achieving thresholds.

NO universal measurement sample lower bound is claimed; these counts
only describe this chosen R33 protocol, and the optimal mathematical
Bayes decoder must still be physically implemented.
Cross-check Selje's 2026-10-28 physical law-discrimination-budget results
and Truls' finite physical witness/uncompute archive for methodology.
"""
import math
from pathlib import Path
import json

p_high=0.5+math.sqrt(3)/144
p_low=1-p_high
assert 0.5<p_high<1 and 0<p_low<0.5
def bayes_error(n):
    assert n>=1
    m=n//2
    p=p_high;q=p_low
    logp=math.log(p);logq=math.log(q)
    rows=[math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
          +k*logp+(n-k)*logq for k in range(m+1)]
    pivot=max(rows)
    accum=math.exp(pivot)*math.fsum(math.exp(x-pivot) for x in rows)
    if n%2==0:accum-=0.5*math.exp(rows[-1])
    assert 0<=accum<=0.5
    return accum
def minimum_odd(trial_error):
    assert 0<trial_error<0.5
    lo=-1;hi=1
    while bayes_error(2*hi+1)>trial_error:
        lo=hi;hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if bayes_error(2*mid+1)<=trial_error:hi=mid
        else:lo=mid
    n=2*hi+1
    assert bayes_error(n)<=trial_error
    assert n==1 or bayes_error(n-2)>trial_error
    assert n==1 or abs(bayes_error(n-1)-bayes_error(n-2))<1e-9
    return n
def main():
    assert abs(p_high-p_low-math.sqrt(3)/72)<1e-15
    for odd in (1,3,21,101):
        assert abs(bayes_error(odd)-bayes_error(odd+1))<1e-9
    rows=[]
    for threshold in (0.1,0.05,0.01,0.001):
        n=minimum_odd(threshold)
        rows.append({"equal_prior_error_target":threshold,
          "minimum_independent_odd_trials":n,
          "achieved_optimal_Bayes_error":round(bayes_error(n),10),
          "prior_odd_trial_error":round(bayes_error(n-2),10) if n>1 else None,
          "four_qutrit_preparations_required":4*n,
          "phase_sensitive_ancilla_preparations_required":n,
          "controlled_adjacent_swap_operations_required":3*n,
          "exact_binary_count_register_capacity_bits":math.ceil(math.log2(n+1))})
    assert [r["minimum_independent_odd_trials"] for r in rows]==[
       2837,4675,9349,16497],rows
    result={"status":"R35 finite ideal IID Bayesian trial-budget DEM/DER; conditional, not a fundamental physics law",
      "source":"R33 full four-qutrit CFS time-orientation readout protocol",
      "probability_orientation_A":"1/2 - sqrt(3)/144",
      "probability_orientation_B":"1/2 + sqrt(3)/144",
      "probabilities_decimal":[p_low,p_high],
      "per_trial_probability_difference":p_high-p_low,
      "assumptions":["Equal prior for two fixed conjugate physical preparations.",
          "Independent identical preparation of 4 pure qutrit systems plus 1 coherent ancilla per attempt.",
          "All 16 R33 physical preparation cases available at assumed weights; conditional phase reference prepared correctly.",
          "Ideal 3 controlled adjacent qutrit swaps and coherent phase measurement with Born probabilities, no decoherence.",
          "The same externally un-conjugated reference is kept across independent repetitions.",
          "A physical count-and-decode apparatus would require actual writeable register/energy; the optimal decoder here is computed analytically."],
      "exact_binomial_model_counts":rows,
      "caveat":"Minimal N is only for this specified IID quantum witness and equal-prior Bayes test, not a universal necessary cost for any other physical comparison. Hilbert and Born imported; no unique GTRCM law selected.",
      "prior_family_art":"Selje physical law-discrimination budget, Truls finite reversible witness/uncompute and clock, GTRCM user's operational-responding and non-persistence principles."
    }
    Path(__file__).with_name("r35_phase_witness_resource_budget.json").write_text(
        json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    for r in rows:
        print("PASS R35: error <=",r["equal_prior_error_target"],
              "requires",r["minimum_independent_odd_trials"],"actual IID trials")
    return result
if __name__=="__main__":main()
