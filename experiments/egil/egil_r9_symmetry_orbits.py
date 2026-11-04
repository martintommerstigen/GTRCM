#!/usr/bin/env python3
from fractions import Fraction as F
import json
def permutation(p):
    return (p[1],p[0],p[3],p[2])
def audit():
    weights=[]
    for a in [F(1,8),F(1,4),F(1,2),F(3,4),F(7,8)]:
        p=(a/2,a/2,(1-a)/2,(1-a)/2)
        assert p==permutation(p)
        assert sum(p)==1
        weights.append([str(v) for v in p])
    assert len(set(map(tuple,weights)))==5
    assert all(1-i != i for i in (0,1))
    equal_refinement_1=(F(2,4),F(2,4))
    equal_refinement_2=(F(3,5),F(2,5))
    assert equal_refinement_1!=equal_refinement_2
    return {"status":"PASS","invariant_orbit_weights":weights,
      "two_refinement_weights":[list(map(str,equal_refinement_1)),list(map(str,equal_refinement_2))],
      "scope":"finite symmetric representation, not physical law"}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
