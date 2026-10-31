#!/usr/bin/env python3
"""Recover an operational metric from present consequences of TWO joint events.
Reconstruction does not receive the quadratic form as input.
Exact rational 2-channel experiment, blind holdout, nonlinear twin control.
"""
from fractions import Fraction as Q
from math import gcd,lcm
from pathlib import Path
from itertools import product
import json

def matvec(C,x):
    return (C[0][0]*x[0]+C[0][1]*x[1],C[1][0]*x[0]+C[1][1]*x[1])

def row(x,y):
    return (y[0]**2-x[0]**2,
            2*(y[0]*y[1]-x[0]*x[1]),
            y[1]**2-x[1]**2)

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])

def primitive(vec):
    denominator=lcm(*(v.denominator for v in vec))
    ints=[int(v*denominator) for v in vec]
    g=gcd(*ints)
    ints=[z//g for z in ints]
    if next(z for z in ints if z)!=abs(next(z for z in ints if z)):
        ints=[-z for z in ints]
    return tuple(ints)

def infer_from_two_observed_events(trajectory_pairs):
    assert len(trajectory_pairs)==2
    (x1,y1),(x2,y2)=trajectory_pairs
    # Choice of probes x1=(1,0), x2=(1,1) fixed before unseen outcomes.
    assert x1==(Q(1),Q(0)) and x2==(Q(1),Q(1))
    c0=y1;c1=(y2[0]-y1[0],y2[1]-y1[1])
    inferred=((c0[0],c1[0]),(c0[1],c1[1]))
    b=cross(row(x1,y1),row(x2,y2))
    assert b!=(0,0,0) # unique up to overall scalar within symmetric quadratic forms
    return inferred,primitive(b)

def val(B,x):
    a,b,c=B
    return a*x[0]**2+2*b*x[0]*x[1]+c*x[1]**2

def run(out='blind_metric_reconstruction.json'):
    Cpositive=((Q(15,17),Q(-8,17)),(Q(8,17),Q(15,17)))
    Cindefinite=((Q(17,15),Q(8,15)),(Q(8,15),Q(17,15)))
    inputs=((Q(1),Q(0)),(Q(1),Q(1)))
    cases={}
    for kind,C in [('phase',Cpositive),('boost',Cindefinite)]:
        observed=[(x,matvec(C,x)) for x in inputs]
        inferred, B=infer_from_two_observed_events(observed)
        assert inferred==C
        expected=(1,0,1) if kind=='phase' else (1,0,-1)
        assert B==expected
        test=[(Q(a),Q(b)) for a,b in product(range(-3,4),repeat=2)
              if (Q(a),Q(b)) not in inputs]
        assert len(test)==47
        assert all(val(B,matvec(inferred,x))==val(B,x) for x in test)
        # A nonlinear twin law exactly matches 2 training pairs but gives
        # a different action on the holdout (2,0).
        def twin(x):
            t=matvec(inferred,x)
            vanish=(x[0]-1)*((x[0]-1)**2+(x[1]-1)**2)
            return (t[0]+vanish,t[1])
        assert all(twin(x)==y for x,y in observed)
        witness=(Q(2),Q(0))
        assert twin(witness)!=matvec(inferred,witness)
        cases[kind]={'two_training_pairs':[
                        {'old':[str(t) for t in x],'new':[str(t) for t in y]}
                        for x,y in observed],
                     'inferred_event_matrix':[[str(v) for v in rr] for rr in inferred],
                     'inferred_quadratic_form_coefficients':[str(v) for v in B],
                     'signature':'++' if kind=='phase' else '+-',
                     'independent_holdouts_passed':len(test),
                     'nonlinear_twin_matches_training_but_fails_holdout':True}
    result={'source':'exact model DER/DEM, two observed joint consequences, unfit 47 outcomes',
            'cases':cases,
            'disclaimer':'Observed response vectors, linearity, repeatable common law and quadratic form class chosen; no GR/Born/full law selected by ontology.'}
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS: phase metric ++ recovered from two event consequences')
    print('PASS: Lorentz metric +- recovered from two event consequences')
    print('PASS: 47 completely held-out vectors per law; nonlinear twin falsified')
    return result
if __name__=='__main__':run()
