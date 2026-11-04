#!/usr/bin/env python3
"""Egil R5: conditional operational geometry, conformal freedom, phase witness.
Executable standard-library script. Models are chosen representations, not GTRCM GEN.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb
import json

def fisher(p,v):
    assert sum(p)==1 and sum(v)==0 and min(p)>0
    return sum((x*x/t for t,x in zip(p,v)),Q(0))

def push(T,p):
    return tuple(sum((a*b for a,b in zip(row,p)),Q(0)) for row in T)

def compositions(t):
    return ((a,b,t-a-b) for a in range(1,t-1) for b in range(1,t-a))

def audit_fisher():
    choices=(Q(0),Q(1,2),Q(1)); tests=strict=equal=skipped=0
    for t in range(3,10):
        for m in compositions(t):
            p=tuple(Q(v,t) for v in m)
            for a,b in product(range(-2,3),repeat=2):
                v=(Q(a),Q(b),Q(-a-b))
                if abs(v[2])>2:continue
                before=fisher(p,v)
                for A,B,C in product(choices,repeat=3):
                    T=((A,B,C),(1-A,1-B,1-C))
                    q=push(T,p)
                    if min(q)==0:
                        skipped+=1;continue
                    after=sum((z*z/y for y,z in zip(q,push(T,v))),Q(0))
                    assert after<=before
                    tests+=1
                    if after<before:strict+=1
                    else:equal+=1
    assert (tests,strict,equal,skipped)==(39900,37608,2292,3192)
    p=(Q(1,4),Q(1,4),Q(1,2));v=(Q(1),Q(-1),Q(0))
    T=((Q(1),Q(1),Q(0)),(Q(0),Q(0),Q(1)))
    assert (fisher(p,v),fisher(push(T,p),push(T,v)))==(8,0)
    # Conditioning on being retained is not passive loss per original trial.
    assert fisher((Q(1,2),Q(1,4),Q(1,4)),(Q(0),Q(1),Q(-1)))==8
    assert fisher((Q(1,2),Q(1,2)),(Q(2),Q(-2)))==16
    return {'tests':tests,'strict':strict,'equal':equal,'excluded_zero_output':skipped,
            'passive_merger':'8 -> 0','postselection_per_retained':'8 -> 16, survival rate 1/2'}

def audit_causal():
    tests=timelike=null=spacelike=0
    for t,x,y in product(range(-4,5),repeat=3):
        if not(t or x or y):continue
        s=-t*t+x*x+y*y
        for z in (Q(1,2),Q(1),Q(3,2),Q(2),Q(3)):
            ss=z*z*s
            assert (s<0)==(ss<0) and (s==0)==(ss==0) and (s>0)==(ss>0)
            tests+=1
        if s<0:timelike+=1
        elif s==0:null+=1
        else:spacelike+=1
    assert (tests,timelike,null,spacelike)==(3640,160,32,536)
    return {'checks':tests,'timelike':timelike,'null':null,'spacelike':spacelike,
            'conformal_factor_2':'proper intervals multiply by 2, 2+1 volume by 8'}

def audit_phase():
    results=[]
    for sign in (1,-1):
        a,b=Q(1),Q(sign)
        before=(a*a/2,b*b/2)
        after=(((a+b)/2)**2,((a-b)/2)**2)
        assert before==(Q(1,2),Q(1,2))
        results.append({'relative_sign':sign,'before':list(map(str,before)),'after':list(map(str,after))})
    assert results[0]['after']==['1','0'] and results[1]['after']==['0','1']
    return results

def main():
    result={'status':'PASS','fisher':audit_fisher(),'causal_2_plus_1':audit_causal(),
            'quantum_phase_under_assumed_Hadamard':audit_phase(),
            'no_claim':'No micro-law, Hilbert space, observed time metric, Born or Einstein equation derived'}
    print(json.dumps(result,indent=2,ensure_ascii=False))

if __name__=='__main__':main()
