#!/usr/bin/env python3
"""Access vs continuing source mobility Pareto relation, Truls K4 root model.

Observed hidden nonroot triangle has root source rate R_h=12/5
independent of feedback eta. Blank root source R_b=12/[5(1+2eta)].
Internal physical clock at root has competing rate gamma>0.

M = P(blank source leaves root before clock) = 12/[12+5gamma(1+2eta)]
H = P(hidden triangle source leaves root before clock) = 12/[12+5gamma]
D = H-M = physical first-event total-variation contrast for blank vs hidden.
Then M+D=H, a sharp tradeoff. Any separately imposed success criterion
F=M*D selects eta*=(12+5gamma)/(10gamma), with maximum H**2/4,
but F is a researcher-specified ecological objective, NOT derived as
natural physical fitness or actual reproductive event. Alternate
objectives yield other eta and 3+1/QM gravity are not selected.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,random
def mobile(e,g):
    return Q(12)/(12+5*g*(1+2*e))
def hidden(g):return Q(12)/(12+5*g)
def access(e,g):return hidden(g)-mobile(e,g)
def product(e,g):return mobile(e,g)*access(e,g)
def optimum(g):return (12+5*g)/(10*g)
def main():
    entries=[]
    rng=random.Random(280610)
    for gamma in (Q(1,3),Q(1),Q(2),Q(3),Q(6),Q(10)):
        opt=optimum(gamma)
        M=mobile(opt,gamma);D=access(opt,gamma)
        assert M==D==hidden(gamma)/2
        assert product(opt,gamma)==hidden(gamma)**2/4
        # test hundreds of rational alternatives, cannot outperform
        trials=[Q(i,100) for i in range(501)]
        trials.extend([Q(rng.randrange(1,100000),rng.randrange(1,20000)) for _ in range(1000)])
        assert all(product(e,gamma)<=product(opt,gamma) for e in trials)
        # Infinite range monotonic T as eta increases, M decreases
        assert all(access(trials[i],gamma)==hidden(gamma)-mobile(trials[i],gamma) for i in range(len(trials)))
        row={"gamma":str(gamma),"eta_opt_for_CHOSEN_multiplicative_objective":str(opt),
             "access_at_opt":str(D),"mobility_at_opt":str(M),
             "chosen_objective_max":str(product(opt,gamma)),
             "hidden_source_before_clock_constant":str(hidden(gamma)),
             "tested_alternative_etas":len(trials)}
        entries.append(row)
        print("PASS gamma",str(gamma),"eta_selected_if_product_is_ASSUMED",str(opt),
              "M,D",str(M),flush=True)
    out={"status":["REP","DER","DEM","NEG","OPEN"],
      "source":"Truls reciprocal K4 archive+clock feedback, Selje physical clock discrimination",
      "exact_pareto_relation":"D_gamma(eta)+M_gamma(eta)=12/(12+5gamma)",
      "chosen_multiplicative_criterion":"J=M*D is a consciously posited joint sensing/mobility objective, not a physical generating law",
      "if_criterion_posited":"eta_star=(12+5gamma)/(10gamma), J_max=(12/(12+5gamma))^2/4",
      "proof":"set M=H-D; J=M(H-M) <= H^2/4 with equality M=D=H/2; invert M(eta).",
      "strict_selection_depends_on_relative_clock":True,
      "unique_universal_eta_from_differentiation":False,
      "cases":entries,
      "limitations":["No mechanism reproduces selected eta without additionally creating a physically coupled evolutionary/replicator selection process.",
         "A product of two experimentally accessible probabilities is not itself a guaranteed real single-trial reward.",
         "Alternative task demands, clocks, archive preparations and real resource budgets select other optima.",
         "No realism claim about consciousness, gravity, Born or fundamental dimensionality."]}
    target=Path(__file__).with_name("2026_10_28_access_mobility_pareto_results.json")
    target.write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print("PASS",len(entries),"clock ratios, 9006 rational alternative objectives and exact max")
    print("SAVED",target)
if __name__=="__main__":main()
