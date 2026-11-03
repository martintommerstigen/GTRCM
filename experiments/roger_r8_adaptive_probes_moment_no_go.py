#!/usr/bin/env python3
"""Roger R8: adaptive-probe no-go for finite moment-matched latent sources.
Exact integers and fractions. No probability simulation or external libraries.
All 32,768 depth-4 binary decision trees are checked; NOT a fundamental law.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb
import json

K = 4                         # Available physical one-bit observations
N = K + 1                     # 6 latent rates p_i=i/5
P = tuple(Q(i, N) for i in range(N + 1))
W = tuple((-1)**i * comb(N,i) for i in range(N + 1))
EPS = Q(1, 2 * (N + 1) * max(abs(w) for w in W))
MU_PLUS = tuple(Q(1, N+1) + EPS * w for w in W)
MU_MINUS = tuple(Q(1, N+1) - EPS * w for w in W)

def mixture_diff(poly_values):
    return sum((a-b)*v for a,b,v in zip(MU_PLUS, MU_MINUS, poly_values))

def delta_moment(degree):
    return mixture_diff(tuple(p ** degree for p in P))

def signed_path_numerator(observations, actions):
    """Difference up to factor 2*EPS/N**m, using finite-difference weights."""
    assert len(observations) == len(actions)
    total = 0
    for i, w in enumerate(W):
        num = 1
        for obs, act in zip(observations, actions):
            numerator_success = i if act == 0 else N-i
            num *= numerator_success if obs == 1 else N-numerator_success
        total += w * num
    return total

def action_from_tree(tree_index, history):
    """Heap-addressed full deterministic adaptive action tree; node 1=root."""
    node = 1
    for bit in history:
        node = node*2 + bit
    return (tree_index >> (node-1)) & 1

def evaluate():
    assert all(v > 0 for v in MU_PLUS+MU_MINUS)
    assert sum(MU_PLUS) == sum(MU_MINUS) == 1
    moments = tuple(delta_moment(j) for j in range(N+2))
    assert moments[:K+1] == (Q(0),)*(K+1)
    assert moments[K+1] != 0

    paths_checked = 0
    for m in range(K+1):
        for obs in product((0,1), repeat=m):
            for acts in product((0,1), repeat=m):
                assert signed_path_numerator(obs, acts) == 0
                paths_checked += 1
    assert paths_checked == sum(4**j for j in range(K+1)) == 341

    total_trees = 2 ** ((2**K)-1)
    total_leaf_checks = 0
    leaf_words = tuple(product((0,1),repeat=K))
    # Exhaustively check every adaptive deterministic decision tree of depth 4:
    for tree in range(total_trees):
        for word in leaf_words:
            actions = tuple(action_from_tree(tree, word[:step]) for step in range(K))
            assert signed_path_numerator(word, actions) == 0
            total_leaf_checks += 1
    assert total_leaf_checks == 524288

    fixed_fifth = tuple(product((0,1),repeat=N))
    delta_fifth = tuple(Q(2)*EPS* signed_path_numerator(word,(0,)*N) / N**N
                        for word in fixed_fifth)
    tv_fifth = sum((abs(v) for v in delta_fifth), Q(0))/2
    assert tv_fifth == Q(32,3125)
    assert delta_fifth[-1] == Q(-2,3125)

    # An apparently new 'single probe' with response q=p^2 actually
    # requires two Bernoulli contacts; 3 such probes = 6 contacts.
    two_double = delta_moment(4)
    three_double = delta_moment(6)
    assert two_double == 0 and three_double != 0

    # Without preserved latent p (rate re-sampled between observations)
    # both world models have equal marginal for every single contact.
    assert sum(p*m for p,m in zip(P,MU_PLUS)) == Q(1,2)
    assert sum(p*m for p,m in zip(P,MU_MINUS)) == Q(1,2)

    result={
        "status": "REP/DER/DEM/NEG, not physical GEN",
        "latent_rates": [str(p) for p in P],
        "positive_mixtures": True,
        "equal_moments_degrees": list(range(K+1)),
        "first_unequal_moment": K+1,
        "fifth_moment_difference": str(moments[K+1]),
        "path_action_word_pairs_checked": paths_checked,
        "all_depth4_adaptive_trees_checked": total_trees,
        "adaptive_leaf_distribution_equalities": total_leaf_checks,
        "max_total_variation_first4": "0",
        "fifth_fixed_probe_TV": str(tv_fifth),
        "fifth_all_successes_difference": str(delta_fifth[-1]),
        "two_double_contact_probes_delta": str(two_double),
        "three_double_contact_probes_delta": str(three_double),
        "cost_of_three_double_contact_probes": 6,
        "without_latent_persistence": "indistinguishable at every horizon, for A/B affine queries",
        "claim": "Adaptive choices among one-contact affine probes cannot bypass a finite moment-identification barrier."
    }
    print(json.dumps(result,indent=2,ensure_ascii=False,sort_keys=True))
    print("R8 ALL EXACT CHECKS PASS")
if __name__=="__main__":
    evaluate()
