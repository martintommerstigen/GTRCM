#!/usr/bin/env python3
"""H6/H7: an explicit (chosen) two-regime collision/repair Markov model.
Iben H2 is prior work; Kaja already proved recurrent-viability fixpoint claims.
All calculations use exact fractions. REP/DER/DEM/NEG; NOT GTRCM-GEN.
Run: python experiments/hedda/2026-10-26_h6_h7_explicit_interaction_audit.py
"""
from fractions import Fraction as F
from itertools import product
from math import comb, log
import json

u,v=F(1,10),F(4,5)  # Original regime flip rates: 0.1 and 0.8.
states=list(product((0,1),repeat=2))

def proposal(c):
    return {(0,0):1-u-v+c,(0,1):v-c,(1,0):u-c,(1,1):c}

def joint_kernel(gamma,w,c):
    proposal_probs=proposal(c)
    assert sum(proposal_probs.values())==1
    assert all(z>=0 for z in proposal_probs.values())
    P=[]
    for a,b in states:
        row=[F(0)]*4
        for (fa,fb),p in proposal_probs.items():
            a0,b0=a^fa,b^fb
            row[states.index((a0,b0))]+=(1-gamma)*p
            row[states.index((a0,a0))]+=gamma*w*p
            row[states.index((b0,b0))]+=gamma*(1-w)*p
        assert sum(row)==1
        P.append(row)
    return P

def stationary(gamma,c):
    h=u+v-2*c
    d=(1-gamma)*h/(1-(1-gamma)*(1-2*h))
    return d,[(1-d)/2,d/2,d/2,(1-d)/2]

def check(gamma,w,c):
    P=joint_kernel(gamma,w,c)
    d,pi=stationary(gamma,c)
    for j in range(4):
        assert sum((pi[i]*P[i][j] for i in range(4)),F(0))==pi[j]
    stayA=sum((pi[i]*P[i][j] for i,a in enumerate(states)
               for j,b in enumerate(states) if a[0]==b[0]),F(0))
    stayB=sum((pi[i]*P[i][j] for i,a in enumerate(states)
               for j,b in enumerate(states) if a[1]==b[1]),F(0))
    return {'gamma':str(gamma),'choose_A_w':str(w),'joint_both_flip_c':str(c),
            'mismatch_stationary':str(d),
            'stay_A':str(stayA),'stay_B':str(stayB)}

def visible_paths(c,w,n=5):
    # Exact enumeration of every visible synchronized word of n *flips*.
    P=joint_kernel(F(1),w,c)
    out={}
    for flips in product((0,1),repeat=n):
        x=0;prob=F(1)
        for flip in flips:
            y=x^flip
            prob*=P[states.index((x,x))][states.index((y,y))]
            x=y
        out[''.join(str(z) for z in flips)]=prob
    assert sum(out.values())==1
    return out

def survival(n,B,r):
    return sum((F(comb(n,k))*r**k*(1-r)**(n-k)
                for k in range(min(n,B)+1)),F(0))

def survival_dp(n,B,r):
    """Independent finite-resource dynamic-program recurrence; no binomial coefficients."""
    v=[F(0)]*(B+1)
    v[0]=F(1)
    for _ in range(n):
        nxt=[F(0)]*(B+1)
        for b in range(B+1):
            nxt[b]+=v[b]*(1-r)
            if b<B:
                nxt[b+1]+=v[b]*r
        v=nxt
    return sum(v,F(0))

def bern_kl(p,q):
    a,b=float(p),float(q)
    return a*log(a/b)+(1-a)*log((1-a)/(1-b))

def main():
    cases=[]
    for c in (F(0),F(2,25),F(1,10)):
        h=u+v-2*c
        for w in (F(1,2),F(4,7)):
            result=check(F(1),w,c)
            assert result['mismatch_stationary']=='0'
            result['repair_probability']=str(h)
            result['survival_B3_N10']=float(survival(10,3,h))
            cases.append(result)
    # An independent finite-state recursion confirms the closed binomial survival law.
    for c in (F(0),F(2,25),F(1,10)):
        repair=u+v-2*c
        assert survival_dp(10,3,repair)==survival(10,3,repair)
    for w,stay in ((F(1,2),F(11,20)),(F(4,7),F(3,5))):
        expected=None
        for c in (F(0),F(2,25),F(1,10)):
            paths=visible_paths(c,w)
            assert paths['00000']==stay**5
            assert paths['11111']==(1-stay)**5
            if expected is None: expected=paths
            else: assert paths==expected
    assert check(F(1,2),F(1,2),u*v)['mismatch_stationary']=='37/124'
    assert check(F(4,5),F(1,2),u*v)['mismatch_stationary']=='37/274'
    assert F(1)-F(1,10)/(F(37,50)+F(1,10)*(1-2*F(37,50)))==F(148,173)
    assert abs(bern_kl(F(3,5),F(9,10))+bern_kl(F(3,5),F(1,5))-log(2))<1e-12
    assert abs(bern_kl(F(9,10),F(11,20))+bern_kl(F(1,5),F(11,20))-.550792230497541)<1e-12
    data={'status':'conditional synthetic REP/DER/DEM; not physics or observation',
          'initial_flip_marginals':[str(u),str(v)],
          'mismatch_coupling_range':[str(abs(u-v)),str(min(u+v,2-u-v))],
          'cases':cases,'all_32_visible_n5_path_probabilities_identical_for_fixed_w':True,
          'no_shared_primitive_clock_derived':True,
          'viability_warning':'Finite bank of costly repairs with positive rate is exhausted almost surely; extra source dynamics not included.'}
    print(json.dumps(data,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
