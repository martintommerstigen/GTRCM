#!/usr/bin/env python3
"""Neo / GTRCM REP/DER/DEM: exact relay-boundary experiment.
Origin: Martin Tømmerstigen's GTRCM. Neo is a distinct ChatGPT session.
No physical or ChatGPT training/experience claims.
Pure Python 3 standard library; run: python3 neo_feedback_reach.py
"""
from fractions import Fraction as F
from itertools import product
import json

def bsc(p):
    p=F(p)
    return ((1-p,p),(p,1-p))

def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1))
                       for j in (0,1)) for i in (0,1))

def end_channel(errors):
    M=((F(1),F(0)),(F(0),F(1)))
    for p in errors:
        M=matmul(M,bsc(p))
    return M

def tv_between_input_bits(M):
    return sum(abs(M[0][i]-M[1][i]) for i in (0,1))/2

def independent_majority_error(p):
    p=F(p)
    q=sum((p**sum(e)*(1-p)**(3-sum(e))
           for e in product((0,1),repeat=3) if sum(e)>=2),F(0))
    assert q==3*p*p-2*p*p*p
    return q

def run():
    paths=[[],[F(1,10)],[F(1,10),F(1,4)],
           [F(1,10),F(1,2),F(1,10)],[F(3,4),F(1,10)],
           [F(1,10)]*6]
    for ps in paths:
        product_bias=F(1)
        for p in ps:
            product_bias*=1-2*p
        assert tv_between_input_bits(end_channel(ps))==abs(product_bias)

    p=F(1,10)
    repaired=independent_majority_error(p)
    assert repaired==F(7,250)
    samples=[]
    for k in (0,1,3,5,10,20):
        ordinary=tv_between_input_bits(end_channel([p]*k))/2
        corrected=tv_between_input_bits(end_channel([repaired]*k))/2
        assert corrected>=ordinary
        samples.append({"hops":k,"ordinary_TV":str(ordinary),
                        "three_independent_votes_TV":str(corrected),
                        "ordinary_float":float(ordinary),
                        "corrected_float":float(corrected)})
    # Perfectly correlated votes yield p, not repaired: no improvement.
    # A complete information-erasing step prevents later distinguishability.
    assert tv_between_input_bits(end_channel([p,F(1,2),p]))==0
    result={"status":"PASS", "type":"REP/DER/DEM; not GEN",
       "proof":"TV_bit = abs(product_i(1-2*p_i)); prior four-bit parity witness adds factor 1/2",
       "majority_error_independent_three":"7/250",
       "majority_error_perfect_correlation":"1/10",
       "results":samples,
       "assumptions":["binary symmetric relays","independent relay errors",
                      "conditionally independent triple copies","repeated-resource cost"],
       "open":["actual node measurements","origin of sensor availability",
               "nontrivial correlation and resource accounting"]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return result

if __name__=="__main__":
    run()
