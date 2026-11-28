#!/usr/bin/env python3
"""Conditional self-selection from physically represented coupled outcomes.

Source: Truls K4 physical archive/clock, Selje exact root odds.
A clone with trait eta has two physically prepared K4 worlds: blank and
hidden triangle; ONE shared reference noise register U enters their local
race comparators, so the physically realized contrasting outcome is
C=(blank clock first) AND (hidden source first). A second independently
prepared blank world uses another physical seed V; event M=(source first).
A physically implemented AND gate (not an outside performance oracle)
allows reproduction exactly when C AND M is true. Thus with continuous
ideal uniform bath registers, physical-event success J=P(C)*P(M) is
D(eta)*M(eta). The selectable eta* is 9/10 when gamma=3.

This explicitly ASSUMES a uniform physical bath, shared coupling of the
two replicas to U, independent V, actual reproduction gate and inherited
eta; it is NOT a natural derivation of those structures or of quantum/GR.
This is an executable CONSTRUCTIVE REP rather than a theorem of actual
universal law-selection. No conscious subjective inference claimed.
"""
from fractions import Fraction as F
from pathlib import Path
import math,json
import numpy as np
N=256
GAMMA=F(3)
def blank(eta,g=GAMMA):return F(12)/(12+5*g*(1+2*eta))
def hidden(g=GAMMA):return F(12)/(12+5*g)
def empirical(eta,n=N,g=GAMMA):
    p0,p1=blank(eta,g),hidden(g)
    # exact finite uniformly prepared physical bath positions U_i,V_j
    U=[F(2*i+1,2*n) for i in range(n)]
    contrast=sum(u>=p0 and u<p1 for u in U)
    mobile=sum(v<p0 for v in U)
    # number of physical microstates U,V leading to cloned reproduction
    return contrast*mobile,n*n,contrast,mobile
def posterior(fitness,t):
    base=np.asarray([float(v) for v in fitness])
    if t==0:return [1/len(base)]*len(base)
    mask=base>0
    v=np.zeros_like(base)
    logs=t*np.log(base[mask])
    logs-=logs.max()
    v[mask]=np.exp(logs)
    v/=v.sum()
    return list(v)
def main():
    etas=[F(i,20) for i in range(61)]
    rows=[]
    for e in etas:
        count,total,c,m=empirical(e)
        exact=(hidden()-blank(e))*blank(e)
        assert abs(float(F(count,total)-exact))<=.008
        rows.append(dict(eta=str(e),physical_microconfigurations=total,
           contrast_outcomes=c,second_blank_mobility_outcomes=m,
           birth_outcomes=count,birth_fraction=str(F(count,total)),
           continuous_limit_fraction=str(exact)))
    fitness=[F(r["birth_outcomes"],r["physical_microconfigurations"]) for r in rows]
    # For a very fine physical bath the maximizer approaches analytic 0.9.
    maxval=max(fitness)
    top=[e for e,v in zip(etas,fitness) if v==maxval]
    assert all(abs(float(e)-.9)<=.2 for e in top),top
    continuum=[blank(e)*(hidden()-blank(e)) for e in etas]
    assert etas[continuum.index(max(continuum))]==F(9,10)
    histories={}
    for t in (0,1,10,100,500):
        probs=posterior(fitness,t)
        histories[str(t)]={"mean_eta":sum(float(e)*v for e,v in zip(etas,probs)),
            "highest_weight_eta":str(etas[int(np.argmax(probs))]),
            "weight_on_eta_0_9":probs[etas.index(F(9,10))]}
    # Different physically implemented selection circuits choose different
    # traits on the SAME source/clock grammar.
    only_mobile=[blank(e) for e in etas]
    only_contrast=[hidden()-blank(e) for e in etas]
    assert etas[only_mobile.index(max(only_mobile))]==0
    assert etas[only_contrast.index(max(only_contrast))]==F(3)
    # No unobserved "correct label" oracle enters reproduction condition:
    # compare physically correlated outcomes of two K4 copies and a third
    # separately prepared local-moving source, all gate outputs prepped.
    output={"status":["REP","DER","DEM","NEG","OPEN"],
      "physical_model":"Two correlated root-source first-event comparators share a bath U, a third blank root source uses independent V. Offspring gate fires only if hidden moves, blank clock wins, and independent blank source moves.",
      "assumed_regime":"Truls K4 eta-dependent archive feedback, physically prepared blank/hidden cycles, local clock gamma=3; physical event comparison, uniform bath and inherited feedback trait assumed.",
      "eta_star_ideal":"9/10",
      "conditional_selection_mechanism":"Exact microstate counting among N*N equally weighted physical bath pairs; expected reproduction per trait is physical count/total; then a chosen population copying rule selects survivors proportional to these outcome rates.",
      "finite_bath_N":N,"eta_grid":[str(e) for e in etas],
      "finite_bath_maximizers":[str(e) for e in top],
      "numeric_reproduction":rows,"conditional_population_concentration":histories,
      "other_chosen_physical_birth_gates":{"only_mobility_opt":"0","only_contrast_opt":"3 (truncated trait range)"},
      "limit_proof":"In the continuum bath, P(hidden move & blank clock)=p_hidden-p_blank (common U, p_hidden>p_blank); independent V move P=p_blank, so J=p_blank*(p_hidden-p_blank), maximizing J gives p_blank=p_hidden/2 and eta=9/10.",
      "caveats":["All physical gates, preps, noise bath distributions, resource/transport and inheritance mechanics are selected; they are not derived from relational ontology.",
         "Shared U is itself an assumed physically connected source, not magically universal randomness.",
         "A complete reversible global circuit and thermodynamic reset costs are not given.",
         "The population update is an analytical expected-frequency rule; only trait-level event counts are explicit physical contingencies.",
         "Alternative microgates select different eta; hence not a unique actual universe law.",
         "No GR, quantum/Born, standard model or phenomenal subject derived."]}
    path=Path(__file__).with_name("2026_10_28_physical_self_selection_toy_results.json")
    path.write_text(json.dumps(output,indent=2,ensure_ascii=False))
    print("PASS finite physical two-bath event combinations per trait",N*N,"traits",len(etas))
    print("PASS finite-physical eta near", [str(e) for e in top],
          "ideal 9/10, 500 generation mean",histories["500"]["mean_eta"],flush=True)
    print("PASS alternate real gate condition yields distinct selection; SAVED",path)
if __name__=="__main__":main()
