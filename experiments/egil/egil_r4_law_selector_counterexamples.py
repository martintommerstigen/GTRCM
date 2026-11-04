#!/usr/bin/env python3
"""Egil R4: exact law nonuniqueness after operational individuation.

These are chosen mathematical models. They do not describe a proven physical
micro-law, or prove empirical existence of PR-box physics.
"""
from fractions import Fraction
from itertools import product
import json


def symmetric_markov(p):
    return ((1-p, p), (p, 1-p))


def audit_markov():
    rows=[]
    for p in (Fraction(1,8),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(7,8)):
        k=symmetric_markov(p)
        assert all(sum(row)==1 for row in k)
        assert all(entry>0 for row in k for entry in row)
        assert all(Fraction(1,2)*k[i][j] == Fraction(1,2)*k[j][i] for i in range(2) for j in range(2))
        assert k[0][1]==p and k[1][0]==p
        rows.append({'p':str(p), 'P_flip_after_one_step':str(k[0][1]),
                     'symmetric_stationary_distribution':['1/2','1/2'],
                     'detailed_balance':True})
    assert len({r['P_flip_after_one_step'] for r in rows})==len(rows)
    return rows


def pr_box(a,b,x,y):
    return Fraction(1,2) if (a^b)==(x&y) else Fraction(0)


def audit_pr():
    for x,y in product((0,1),repeat=2):
        assert sum(pr_box(a,b,x,y) for a,b in product((0,1),repeat=2))==1
    for x,a in product((0,1),repeat=2):
        assert len({sum(pr_box(a,b,x,y) for b in (0,1)) for y in (0,1)})==1
    for y,b in product((0,1),repeat=2):
        assert len({sum(pr_box(a,b,x,y) for a in (0,1)) for x in (0,1)})==1
    e={}
    for x,y in product((0,1),repeat=2):
        e[x,y]=sum((1 if a==b else -1)*pr_box(a,b,x,y) for a,b in product((0,1),repeat=2))
    chsh=e[0,0]+e[0,1]+e[1,0]-e[1,1]
    assert chsh==4
    local_e={(x,y):1 for x,y in product((0,1),repeat=2)}
    local_chsh=local_e[0,0]+local_e[0,1]+local_e[1,0]-local_e[1,1]
    assert local_chsh==2
    return {'PR_CHSH':str(chsh),'local_example_CHSH':str(local_chsh),
            'PR_normalization':True,'PR_no_signalling':True,
            'quantum_Tsirelson_bound':'2*sqrt(2) [known independent QM theorem, not simulated]'}


if __name__=='__main__':
    print(json.dumps({'status':'PASS','markov_laws':audit_markov(), 'correlations':audit_pr(),
        'interpretation':'Difference and relational operational description do not pick a transition probability or quantum correlation limit',
        'not_claimed':'Quantum Born derived, fundamental JA selected, empirical PR-box physics'},indent=2))
