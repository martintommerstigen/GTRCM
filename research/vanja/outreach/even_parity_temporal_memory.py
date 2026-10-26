#!/usr/bin/env python3
"""Public-contact reproducibility: pairwise-indistinguishable binary processes.
Vanja Rolf, 2026-10-26. Only standard library.
A classical observation-process check, NOT evidence of new quantum physics.
"""
import itertools, math
from collections import defaultdict

OUTCOMES=list(itertools.product((0,1),repeat=3))
even={x:1/4 if sum(x)%2==0 else 0 for x in OUTCOMES}
iid={x:1/8 for x in OUTCOMES}

def marginal(dist, positions):
    m=defaultdict(float)
    for x,p in dist.items():
        m[tuple(x[i] for i in positions)]+=p
    return dict(m)

def kl(p,q):
    return sum(a*math.log(a/q[k]) for k,a in p.items() if a>0)

def main():
    for rank in (1,2):
        for positions in itertools.combinations(range(3),rank):
            a,b=marginal(even,positions),marginal(iid,positions)
            assert all(abs(a[k]-b[k])<1e-15 for k in b)
            assert abs(kl(a,b))<1e-14
            print("indistinguishable",positions,a)
    d=kl(even,iid)
    assert abs(d-math.log(2))<1e-14
    assert abs(sum(even.values())-1)<1e-14
    print(f"3-time KL(even||iid) = {d:.12f} nats = {d/math.log(2):.12f} bits")
    print("Conditioned on any observed two bits, third bit is fully fixed in even-parity process; iid baseline does not predict it.")
    print("Caution: observed-time distributions are NOT automatically valid normalized quantum process tensors; causal comb constraints and interventions must be tested separately.")
    print("PASS")
if __name__=="__main__":main()
