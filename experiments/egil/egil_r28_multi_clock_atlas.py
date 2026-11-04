#!/usr/bin/env python3
"""Egil R28: overlapping relational-clock charts, with empirical cold-atom test.

Inputs are Barontini (2026) Zenodo 10.5281/zenodo.19651064 data as audited
by egil_r27_real_cold_atom_clock.py. The internal entropy clock tau is
**constructed** from a particular coupling; phi and sigma are independently
reported observables. This program checks single-clock insufficiency
at file precision, not an ontological impossibility of global physical time.

Mathematical claim: a scalar internal clock C(q(lambda)) can parametrize a
smooth physical curve locally only where dC/dlambda != 0; on overlap where
two clocks vary, ratios dA/dB of physical changes are invariant under
monotone reparametrization lambda -> f(lambda).

Scientific limitation: measurement errors / roundoff / correlations may make
seemingly repeated tau values effectively different below reported precision.
"""
import argparse, json, math, pathlib
from itertools import pairwise
from egil_r27_real_cold_atom_clock import FILES, load

def standardized_change(a,b):
    a,b=float(a),float(b)
    if not a or not b: return None
    return abs(a-b)/(0.05*math.hypot(a,b))

def audit_plateaus(rows,label):
    repeated=[]
    ordered=sorted(rows,key=lambda r:r['t'])
    for a,b in pairwise(ordered):
        if a['tau']!=b['tau']:continue
        phi_z=standardized_change(a['phi'],b['phi'])
        width_z=standardized_change(a['sigma'],b['sigma'])
        repeated.append({
           "t_pair":[float(a['t']),float(b['t'])],
           "reported_tau":str(a['tau']),
           "delta_phi":float(b['phi']-a['phi']),
           "delta_sigma":float(b['sigma']-a['sigma']),
           "phi_heuristic_5pct_units":None if phi_z is None else round(phi_z,3),
           "sigma_heuristic_5pct_units":None if width_z is None else round(width_z,3),
           "other_5pct_differentiates":bool((phi_z or 0)>2 or (width_z or 0)>2),
        })
    return {
       "condition":label,
       "adjacent_reported_tau_plateaus":len(repeated),
       "with_other_observable_above_2_heuristic_error_units":sum(r['other_5pct_differentiates'] for r in repeated),
       "individual_plateau_pairs":repeated,
    }

def audit_reparametrization():
    import sympy as sp
    l,z=sp.symbols('l z',positive=True)
    A=sp.sin(l)
    B=l**2+l
    f=l+l**3  # monotone reparam map
    t_rate=sp.diff(A,l)/sp.diff(B,l)
    # B(f^-1(z)) is an implicit function, but the chain rule suffices:
    A_per_z=sp.diff(A,l)/sp.diff(f,l)
    B_per_z=sp.diff(B,l)/sp.diff(f,l)
    rat=sp.simplify(A_per_z/B_per_z)
    assert sp.simplify(t_rate-rat)==0
    for q in (sp.Rational(1,4),sp.Rational(1,2),sp.Rational(1)):
        assert sp.simplify(t_rate.subs(l,q)-rat.subs(l,q))==0
    return {"identity":"(dA/dlambda)/(dB/dlambda) invariant under common regular positive reparameterization",
            "proof":"chain rule; both numerator and denominator multiply by same inverse Jacobian",
            "numerical_examples":"three rational contact parameters crosschecked exactly",
            "failure":"dB/dlambda=0 -> B is not a valid local clock, unless A is also unchanging and higher-order analysis is made"}

def run(directory):
    results=[]
    for label in FILES:
        rows,_=load(directory,label,False)
        results.append(audit_plateaus(rows,label))
    v06=next(r for r in results if r['condition']=='V06')
    witness=next(x for x in v06['individual_plateau_pairs']
                 if x['t_pair']==[42.0,44.0])
    assert witness['other_5pct_differentiates']
    assert witness['sigma_heuristic_5pct_units']>7
    return {
      "status":"PASS","published_data_doi":"10.5281/zenodo.19651064",
      "local_clock_chart_theorem":audit_reparametrization(),
      "witness_V06_42_44":witness,
      "conditions":results,
      "scientific_scope":"internal entropy clock tau may not individually distinguish changes in phi/sigma at reported precision. A second evolving observable can distinguish some such contacts; neither grants a global clock automatically.",
      "not_claimed":"GTRCM fundamental law, hidden observer consciousness, full empirical significance without covariance, or violation of Barontini's published caveat."
    }

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--data-dir',default='/tmp/gtrcm_egil_R27_empiri')
    args=parser.parse_args()
    print(json.dumps(run(pathlib.Path(args.data_dir)),indent=2,ensure_ascii=False))
