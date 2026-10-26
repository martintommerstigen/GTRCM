#!/usr/bin/env python3
"""Iben H0/H1 + Kaja viability independent sharp co-modification bound.
A,B are symmetric 2-state Markov chains, both stationary (1/2,1/2).
Conditional on currently EQUAL bits, A stay=.9, B stay=.2.
Each kernel row may change by <=eps in total variation.
REP/DER/DEM only. No underlying GTRCM field action, clock or energy cost generated.
"""
import json

def row_test(eps):
    assert 0<=eps<=.35
    a=.9-eps;b=.2+eps
    # Maximal coupling of stay/flip outcomes at a currently equal pair.
    joint=[[min(a,b),max(a-b,0)], [max(b-a,0),min(1-a,1-b)]]
    assert abs(sum(joint[0])-a)<1e-12
    assert abs(sum(joint[1])-(1-a))<1e-12
    assert abs(joint[0][0]+joint[1][0]-b)<1e-12
    assert abs(joint[0][1]+joint[1][1]-(1-b))<1e-12
    keep=joint[0][0]+joint[1][1]
    assert abs(keep-(.3+2*eps))<1e-12
    return {'epsilon_per_regime':eps,'A_stay':a,'B_stay':b,
            'TV_remaining':a-b,'max_one_step_equal':keep,
            'max_10_steps_equal':keep**10,'max_100_steps_equal':keep**100,
            'attaining_joint_stay_flip':joint}

def main():
    xs=[row_test(e) for e in [0,.1,.2,.3,.349,.35]]
    epscrit=(.9-.2)/2
    assert abs(epscrit-.35)<1e-12
    assert all(xs[i]['max_one_step_equal']<xs[i+1]['max_one_step_equal'] for i in range(len(xs)-1))
    assert xs[-1]['max_one_step_equal']==1
    print(json.dumps({'status':'PASS','exact_threshold_epsilon_for_perfect_indefinite_coupling':epscrit,
     'derivation':'TV(Aprime,Bprime)>=0.7-TV(A,Aprime)-TV(B,Bprime)>=0.7-2epsilon. Maximum equality probability =1-TV. Equal symmetrical adjustments attain bound.',
     'original_stationary_marginals':[.5,.5],
     'original_temporal_eigenvalues':[.8,-.6],
     'at_threshold_shared_transition_matrix':[[.55,.45],[.45,.55]],
     'at_threshold_shared_temporal_eigenvalue':.1,
     'assumptions':['Fixed row-wise total-variation budgets for both chains',
                    'Same physically chosen equality relation R; synchronous common step',
                    'Co-adapted Markov coupling; on disagreement process is considered failed',
                    'If real interaction changes laws, measured transition kernels must be re-estimated'],
     'not_derived':['Energy cost of changing transition kernel',
                    'Which physical interactions are actually generable',
                    'Fundamental clock, metric, Born probability or nature law'], 'examples':xs},indent=2))
if __name__=='__main__':main()
