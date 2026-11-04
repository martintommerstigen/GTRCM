#!/usr/bin/env python3
"""Egil R46 — an effective physical 'law' is not necessarily a fundamental rule.

A reversible update of two binary comparison coordinates is represented
by an invertible 2x2 matrix over GF(2). The accessible contact output is
only the first coordinate. Initially all fine inputs have equal weight.

EXHAUSTIVELY:
- exactly six invertible linear laws;
- two yield a closed one-step visible law;
- four yield the SAME fair-coin one-step Markov kernel, yet have
  a deterministically predicted next output from the previous TWO.
- all have zero true entropy rate and reversible fine dynamics.
- the 2-step law for any such matrix A is
  x_(t+2) = trace(A) * x_(t+1) XOR x_t, by Cayley-Hamilton mod 2.

An independent cyclic-register family of dimension n=2..10 has visible
entropy H(X_next|past k)=1 for k<n but zero for k=n. This is a
specific realizable model, not a universal microphysical truth.

The point: the apparent stochastic law can be a CONSEQUENCE of which
physical contact history is accessible. Neither initial bits nor their
matrix dynamics are derived by GTRCM; no persistence criterion is imposed.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import math,json

def mat_action(m,state):
    a,b,c,d=m
    x,y=state
    return ((a*x)^(b*y),(c*x)^(d*y))

def det(m):
    a,b,c,d=m
    return (a*d)^(b*c)

def binary_cond_entropy(triples,order=1):
    count=Counter(triples)
    denom=sum(count.values())
    totals=Counter()
    for (hist,nxt),n in count.items():totals[hist]+=n
    return -sum((n/denom)*math.log2(n/totals[hist])
                for (hist,nxt),n in count.items())

def test_GL2():
    matrices=[m for m in product((0,1),repeat=4) if det(m)==1]
    assert len(matrices)==6
    summaries=[]
    for m in matrices:
        # Every full state has unique predecessor under invertible A.
        image=[mat_action(m,z) for z in product((0,1),repeat=2)]
        assert len(set(image))==4

        pairs=Counter()
        triples_1=Counter()
        triples_2=Counter()
        for x0,y0 in product((0,1),repeat=2):
            s1=mat_action(m,(x0,y0))
            s2=mat_action(m,s1)
            x1,x2=s1[0],s2[0]
            pairs[(x0,x1)]+=1
            triples_1[((x1,),x2)]+=1
            triples_2[((x0,x1),x2)]+=1
            trace=(m[0]^m[3])
            assert x2==((trace*x1)^x0)
        # Uniform initial fine state implies uniform state at each step.
        # H(X_2|X_1)=b, H(X_2|X_0,X_1)=0.
        H1=binary_cond_entropy(triples_1)
        H2=binary_cond_entropy(triples_2)
        assert H1==float(m[1]) and H2==0
        joint=tuple((pair,n) for pair,n in sorted(pairs.items()))
        if m[1]==1:
            assert all(n==1 for pair,n in pairs.items())
        else:
            assert sorted(set(n for pair,n in pairs.items()))==[2]
        summaries.append({"matrix":list(m),"trace_mod2":trace,
                          "visible_H_next_given_current_bits":H1,
                          "visible_H_next_given_two_bits":H2,
                          "visible_1step_joint":[[list(pair),n] for pair,n in joint],
                          "next_2step_law":f"x_next = x_two_back XOR {trace}*x_previous"})
    assert sum(x["visible_H_next_given_current_bits"]==1 for x in summaries)==4
    assert sum(x["visible_H_next_given_current_bits"]==0 for x in summaries)==2
    assert len(set(x["next_2step_law"] for x in summaries))==2
    return summaries

def cycle_state(state):
    return state[1:]+state[:1]

def test_depth(n):
    # Fine state reversible; visible output first bit.
    counts=[Counter() for _ in range(n+1)]
    for start in product((0,1),repeat=n):
        st=start
        outputs=[st[0]]
        for _ in range(n):
            st=cycle_state(st)
            outputs.append(st[0])
        assert st==start
        assert outputs[-1]==outputs[0]
        # Predict time n given the LAST k observations x_(n-k)..x_(n-1)
        for k in range(n+1):
            hist=tuple(outputs[n-k:n])
            counts[k][(hist,outputs[n])]+=1
    H=[binary_cond_entropy(c) for c in counts]
    assert H==[1.]*n+[0.]
    return {"cycle_width_n":n,"fine_states":2**n,
            "conditional_entropies_H_target_given_last_k_for_k_0_to_n":H,
            "full_fine_entropy_bits":n,"one_step_visible_law":"fair coin",
            "smallest_history_depth_for_exact_prediction":n}

def run():
    matrices=test_GL2()
    depth=[test_depth(n) for n in range(2,11)]
    return {"status":"PASS",
      "GL2_invertible_matrices_exhausted":6,
      "GL2_results":matrices,
      "cyclic_reversible_family":depth,
      "total_cyclic_fine_states_tested":sum(2**n for n in range(2,11)),
      "interpretation":"The same observed one-step stochastic rule is the consequence of different fine reversible laws and limited comparison access, not an actual law uniquely selected by observed frequencies.",
      "negative":"There is no universal finite observation-history depth at which every reversible hidden process must become Markovian. Even access to a closed effective law does not identify a unique hidden dynamics.",
      "not_derived":"why any particular linear map applies to the physical world, initial fine-state measure, actual quantum Born or gravitational coupling."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,ensure_ascii=False))
