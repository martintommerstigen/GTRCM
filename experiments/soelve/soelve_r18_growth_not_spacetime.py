#!/usr/bin/env python3
"""R18: the same algebraic growth dimension can conceal different physics.

Z^4 with four commuting reversible changes and integer Heisenberg H3 with
two noncommuting reversible changes have SAME asymptotic growth order R^4.
No physical 3+1 Lorentz metric, chronological orientation, signature, or
elementary event law is inferable from word-growth degree alone.
"""
from math import comb,log2
from collections import deque
from pathlib import Path
import json

def z4_ball(R):
    # Exact integer lattice L1 ball, no primitive physical space assumed.
    return sum((2**k)*comb(4,k)*comb(R,k) for k in range(5) if k<=R)

def product_h(x,y):
    a,b,c=x;d,e,f=y
    return (a+d,b+e,c+f+b*d)

GEN=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0))
def hballs(maxR):
    seen={(0,0,0)}
    edge={(0,0,0)}
    counts=[1]
    for _ in range(maxR):
        edge={product_h(x,g) for x in edge for g in GEN}-seen
        seen|=edge
        counts.append(len(seen))
    return counts

def main():
    counts=hballs(20)
    assert counts[10]==4309 and counts[20]==68079
    assert (z4_ball(10),z4_ball(20))==(8361,118721)
    # In Z4 every generator commutes, in H3 two generator orders differ.
    a,b=GEN[0],GEN[2]
    assert product_h(a,b)!=product_h(b,a)
    assert product_h(product_h(a,b),(-1,0,0)) != (0,0,0)
    # Exponent 4 is an intrinsic known asymptotic theorem for BOTH groups.
    # The finite-R values below are only independent diagnostics.
    data={"status":"REP/NEG; no inference of 3+1 Lorentz geometry from growth exponent 4",
          "groups":[
              {"process_algebra":"Z^4 commuting",
               "growth_exponent_known":4,
               "volume_R10":z4_ball(10),"volume_R20":z4_ball(20),
               "local_growth_slope":log2(z4_ball(20)/z4_ball(10)),
               "commutative":True},
              {"process_algebra":"integer Heisenberg H3 noncommuting",
               "growth_exponent_known":4,
               "volume_R10":counts[10],"volume_R20":counts[20],
               "local_growth_slope":log2(counts[20]/counts[10]),
               "commutative":False}],
          "deduction":"Same degree 4 but nonisomorphic operative composition algebras. Degree 4 neither singles out physical 4D manifold nor 3+1 signature, local causal ordering, or selected physics.",
          "warning":"Word balls are algebraic equivalence classes of process descriptions, not physical spacetime volume or observed quantum events."}
    out=Path(__file__).with_name("r18_growth_dimension_no_go.json")
    out.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    print("PASS R18: Z4 balls 8361,118721; H3 balls 4309,68079.")
    print("PASS R18: both growth degree 4 but opposite commutation behavior.")
    return data
if __name__=="__main__":main()
