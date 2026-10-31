#!/usr/bin/env python3
"""Sølve: simultaneous reciprocal microevent -> orthogonal phase -> quadratic weight.
ALL results conditional on chosen real response channels, a preserved
positive quadratic form, and positive orthogonal additivity. Neither the
physical origin of that form nor a realized quantum outcome is presumed.
Run: python3 soelve_cayley_born.py --out cayley_born_results.json
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, json, math

I=((F(1),F(0)),(F(0),F(1)))

def trans(a):return ((a[0][0],a[1][0]),(a[0][1],a[1][1]))
def mul(a,b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(2)),F(0))
                     for j in range(2)) for i in range(2))
def add(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))
def sub(a,b):
    return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
def scale(a,r):
    return tuple(tuple(r*a[i][j] for j in range(2)) for i in range(2))
def inverse(a):
    det=a[0][0]*a[1][1]-a[0][1]*a[1][0]
    if not det:return None
    return ((a[1][1]/det,-a[0][1]/det),(-a[1][0]/det,a[0][0]/det))

def cayley(J):
    # Simultaneous event: w' - w = (J/2)(w' + w).
    left=sub(I,scale(J,F(1,2)))
    right=add(I,scale(J,F(1,2)))
    inv=inverse(left)
    if inv is None:return None
    return mul(inv,right)

def is_antisymmetric(J):return add(J,trans(J))==((F(0),F(0)),(F(0),F(0)))
def orthogonal(C):return mul(trans(C),C)==I
def norm2(x):return x[0]*x[0]+x[1]*x[1]
def apply(C,x):
    return tuple(sum((C[i][j]*x[j] for j in range(2)),F(0)) for i in range(2))

def enumerate_laws(bound=2):
    total=singular=exact=skew=0
    other_example=None
    for abc in product(range(-bound,bound+1),repeat=4):
        J=((F(abc[0]),F(abc[1])),(F(abc[2]),F(abc[3])))
        C=cayley(J)
        total+=1
        if C is None:
            singular+=1
            continue
        selected=orthogonal(C)
        necessary=is_antisymmetric(J)
        assert selected==necessary, (J,C)
        exact+=int(selected)
        skew+=int(necessary)
        if other_example is None and C!=I and not selected:
            other_example={'generator':list(abc),'transformation':
                           [[str(v) for v in row] for row in C]}
    assert exact==skew==2*bound+1
    assert total==(2*bound+1)**4
    return {'tested_matrices':total,'singular_implicit_update':singular,
            'invertible':total-singular,'orthogonal_exactly':exact,
            'all_norm_preserving_generators_antisymmetric':True,
            'some_nonconserving_law':other_example}

def norm_preserving_example():
    J=((F(0),F(-1,2)),(F(1,2),F(0)))
    C=cayley(J)
    assert C==((F(15,17),F(-8,17)),(F(8,17),F(15,17)))
    state=(F(3,5),F(4,5))
    assert norm2(state)==norm2(apply(C,state))==1
    return {'simultaneous_reciprocal_generator':
            [[str(v) for v in row] for row in J],
            'event_response_matrix':[[str(v) for v in row] for row in C],
            'norm_preserved_for_probe':True,
            'phase_angle_rad':2*math.atan(.25),
            'real_complex_identification':'(u,v) <=> z=u+i v, C acts z -> ((15+8i)/17)*z'}

def unique_born_power():
    # p(v) radial, nonnegative, continuous and orthogonally additive:
    # f(sqrt(a^2+b^2))=f(a)+f(b). For g(t)=f(sqrt(t)),
    # g(s+t)=g(s)+g(t) => positivity/continuity => g(t)=k*t.
    # Under radial power ansatz, x=y=1 forces p=2 immediately.
    evidence=[]
    for exponent in (1.,1.5,2.,2.5,3.,4.):
        left=(math.sqrt(2))**exponent
        right=2.
        evidence.append({'exponent':exponent,'orthogonal_additivity_residual':left-right})
    assert abs(evidence[2]['orthogonal_additivity_residual'])<1e-14
    assert all(abs(x['orthogonal_additivity_residual'])>.1
               for x in evidence if x['exponent']!=2.)
    return {'theorem':'SO(2)-invariant continuous positive orthogonally additive response weight f(r) obeys f(r)=k*r^2. For normalized exclusive event channels this has Born-form.',
            'derivation':'g(t)=f(sqrt(t)); orthogonal decomposition yields g(t+s)=g(t)+g(s); positive additive g is linear.',
            'tests':evidence,'independent_real_response_channels_needed':2,
            'physical_status':'mathematical uniqueness given rotation-invariance and orthogonal additivity; does not derive observed apparatus frequencies'}

def audit():
    return {'model':'GTRCM reciprocal event Cayley transform, exact rational matrices',
            'status':'conditional DER/DEM, not ontological GEN',
            'law_selection':enumerate_laws(),
            'microscopic_event':norm_preserving_example(),
            'probability_bridge':unique_born_power(),
            'missing':['why 2D real response & positive quadratic form physically arises',
                       'why physical exclusive alternatives satisfy exact orthogonal additivity',
                       'why measured frequencies realize the response measure',
                       'causal construction of 3+1 + dynamic gravity + actual constants']}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',default='cayley_born_results.json')
    args=parser.parse_args()
    data=audit()
    Path(args.out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    r=data['law_selection']
    print('PASS:',r['tested_matrices'],'candidate simultaneous response maps;',
          r['invertible'],'invertible;',r['orthogonal_exactly'],'exact norm-preserving.')
    print('PASS: orthogonal Cayley <=> antisymmetric generator, exact for all checked.')
    print('PASS: q=1/2 yields (15,-8;8,15)/17 exactly preserving all norms.')
    print('PASS: positive continuous orthogonal-additive invariant weight is quadratic.')

if __name__=='__main__': main()
