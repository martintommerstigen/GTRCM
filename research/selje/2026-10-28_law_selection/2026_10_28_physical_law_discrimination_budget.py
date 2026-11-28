#!/usr/bin/env python3
"""Physical accessibility is not gratis law identification.
Conditional on selected observer C4xK2 two laws, physical reset clock and
source preparation after every trial, and assumed IID Bernoulli results.
Compute exact-distribution optimal Bayesian classification via log binomial
probabilities (no signal oracle). This is analyst's LOWER BOUND on physical
resource budget, not an internally realized decoder or actual GTRCM law.
"""
from fractions import Fraction
import math,json
from pathlib import Path
a=Fraction(1758,2605)
b=Fraction(1608,2533)
assert a>b
def error(n):
 # Equal law priors. Optimal Neyman-Pearson likelihood threshold.
 p=float(a);q=float(b)
 th=n*math.log((1-q)/(1-p))/math.log(p*(1-q)/(q*(1-p)))
 kk=math.floor(th)+1
 assert 0<=kk<=n+1
 def cdf(lower,upper,pr):
  terms=[]
  for k in range(lower,upper+1):
   v=math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
   v+= k*math.log(pr)+(n-k)*math.log1p(-pr)
   terms.append(v)
  if not terms:return 0.
  peak=max(terms)
  return math.exp(peak)*math.fsum(math.exp(t-peak) for t in terms)
 # Error: under A binomial count below threshold, under B above.
 pa=cdf(0,kk-1,p)
 qb=cdf(kk,n,q)
 return .5*(pa+qb),kk,pa,qb
def smallest(target):
 low=0;high=1
 while error(high)[0]>target:high*=2
 while high-low>1:
  mid=(low+high)//2
  if error(mid)[0]<=target:high=mid
  else:low=mid
 assert error(high)[0]<=target
 assert high==1 or error(high-1)[0]>target
 return high,error(high)
def main():
 result={}
 for rate in (.25,.10,.05,.01,.001):
  n,record=smallest(rate)
  result[str(rate)]=dict(minimum_iid_trials=n,bayes_error=record[0],
     rule_A_error=record[2],rule_B_error=record[3],
     threshold_min_k_for_A=record[1],
     lower_bound_counter_register_bits=math.ceil(math.log2(n+1)))
  print("PASS error <=",rate,"requires n",n,"actual Bayesian",round(record[0],8),
        "counter bits >=",math.ceil(math.log2(n+1)),flush=True)
 # Worst-case Hoeffding for midpoint mean threshold:
 delta=float(a-b)
 Nbound={str(t):math.ceil(2*math.log(1/t)/delta**2) for t in (.05,.01)}
 output={"status":["REP","DER","DEM","NEG","OPEN"],
 "model":"IID physically prepared reset trials of binary local meter-before-clock output, law A/B as given",
 "prob_A":str(a),"prob_B":str(b),
 "priors":"uniform 1/2 each","optimal_bayes_errors":result,
 "hoeffding_sufficient_trials_for_per_law_error":Nbound,
 "mathematical_result":"Even exact finite internal observability needs repeated physical prep, clock resets, reporter retention and decision. Analytical optimal decoder is not a physical controller.",
 "caveats":["IID resets, static law alternatives, exact known candidate distributions and measured independent reports are extra assumptions.",
 "The lower bound log2(n+1) is ONLY for an exact count register, not a universal information lower bound for any optimal sequential observer.",
 "Bayesian classifier computed externally for falsification; not physically implemented with energy/bookkeeping.",
 "No ontic law selection or unique dynamics derived."]}
 target=Path(__file__).with_name("2026_10_28_physical_law_discrimination_budget_results.json")
 target.write_text(json.dumps(output,indent=2))
 print("SAVED",target)
if __name__=="__main__":main()
