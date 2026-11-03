#!/usr/bin/env python3
"""R16 minimal physically recorded order, exact finite permutation audit."""
import itertools, math, json

def perm_comp(p,q): return tuple(q[p[i]] for i in range(len(p)))

def inspect(n):
    pp=tuple(itertools.permutations(range(n)))
    different=[]
    for a in pp:
        for b in pp:
            if perm_comp(a,b)!=perm_comp(b,a):
                different.append((a,b))
    return n,len(pp),len(different),len(pp)**2

def main():
    rows=[inspect(n) for n in range(1,5)]
    assert rows==[(1,1,0,1),(2,2,0,4),(3,6,18,36),(4,24,456,576)]
    for n in range(1,5):
        for p in itertools.permutations(range(n)):
            for state in range(n):
                x=state
                for _ in range(math.factorial(n)): x=p[x]
                assert x==state
    # An overwriting 1-bit recorder distinguishes order, but is not reversible.
    resetA=lambda x:0
    resetC=lambda x:1
    assert resetC(resetA(0)) != resetA(resetC(0))
    assert resetA(0)==resetA(1)
    print(json.dumps({"permutation_audit":rows,"first_noncommuting_reversible_recorder_dimension":3,
      "two_state_nonreversible_order_witness_exists":True,
      "status":"conditional classical permutation algebra, not physical GEN"},indent=2))
    print("R16 PASS")
if __name__=="__main__":main()
