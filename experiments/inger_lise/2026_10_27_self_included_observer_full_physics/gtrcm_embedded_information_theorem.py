#!/usr/bin/env python3
"""
An exact information-law audit for embedded, FINITE, reversible instruments:
source X, apparatus A; no analyst oracle inside the physical simulation.

THEOREM (conditional):
If X is unchanged by a nondemolition experiment and F(X,A)=(X,pi_X(A))
is a finite bijection with initial independent P_X P_A, then
H(A'|X)=H(A), whence
  I(X;A') = H(A')-H(A) <= min(H(X), log2|A|-H(A)).
Uniform uncorrelated apparatus => zero I. A prepared apparatus can
produce information even with unchanged X, but physical apparatus
state and correlations change. NOT a heat/work proof.

CONTRAST:
A physical SWAP with a uniform A0 retrieves X into the apparatus
even without a prepared reference, but changes X to the uniform
apparatus bit; no no-go for destructive measurements.
"""
import math,itertools,csv
from collections import Counter
from pathlib import Path
def entropy(distribution):
    return -sum(p*math.log2(p) for p in distribution if p>0)
def information(P):
    # P[x][a] = joint probability after the instrument contact.
    px=[sum(row) for row in P]
    pa=[sum(P[x][a] for x in range(len(P))) for a in range(len(P[0]))]
    Hxa=entropy(p for row in P for p in row)
    return entropy(px)+entropy(pa)-Hxa
qcases={
"uniform":[.25,.25,.25,.25],
"prepared":[1,0,0,0],
"biased":[.7,.1,.1,.1],
}
p0=.34
prior=[1-p0,p0]
perms=list(itertools.permutations(range(4)))
all_rows=[]
for name,q in qcases.items():
    values=[]
    for perm0 in perms:
        for perm1 in perms:
            joint=[[0.]*4 for _ in range(2)]
            for x,perm in ((0,perm0),(1,perm1)):
                for a in range(4):
                    joint[x][perm[a]]+=prior[x]*q[a]
            ia=information(joint)
            marginal_a=[sum(joint[x][a] for x in range(2)) for a in range(4)]
            delta=entropy(marginal_a)-entropy(q)
            assert abs(ia-delta)<1e-12,(name,ia,delta)
            assert ia >= -1e-12
            assert ia <= min(entropy(prior),2-entropy(q))+1e-12
            values.append(ia)
            all_rows.append((name,','.join(map(str,perm0)),','.join(map(str,perm1)),ia,delta))
    assert len(values)==576
    print("PREP",name,"entropy_initial",entropy(q),"info_min",min(values),
          "median",sorted(values)[len(values)//2],"info_max",max(values),
          "nonzero_protocols",sum(v>1e-12 for v in values))
    if name=="uniform":assert max(abs(v) for v in values)<1e-12
    if name=="prepared":assert abs(max(values)-entropy(prior))<1e-12

# CNOT physical nondemolition readout with clean/unknown bit m:
for q1 in (0,.05,.5):
    joint=[[0.,0.] for _ in range(2)]
    for x in (0,1):
        for m in (0,1):
            pm=(1-q1) if m==0 else q1
            joint[x][m^x]+=prior[x]*pm
    print("CNOT",q1,"I_src_mprime",information(joint),
          "H_initial_meter",entropy([1-q1,q1]))
# Clean m=0, repeat same nondemolition CNOT twice with identical source:
assert all((((0^x)^x)==0) for x in (0,1))
print("REPEATED_CNOT_TO_SAME_RECORD_BIT: first x, second zero; no cumulative free memory")

# destructive physical SWAP: A=(a0,a1) initially uniform, x input biased.
# x'=a0; a0'=x, a1'=a1. Entire 2*4 state permutation.
initial_joint=[[[prior[x]/4 for a1 in range(2)] for a0 in range(2)] for x in range(2)]
out=[[[0. for a1 in range(2)] for a0 in range(2)] for x in range(2)]
seen=set()
for x,a0,a1 in itertools.product(range(2),repeat=3):
    xx,aa0,aa1=a0,x,a1
    seen.add((xx,aa0,aa1))
    out[xx][aa0][aa1]+=initial_joint[x][a0][a1]
assert len(seen)==8
# Source x' is uniform; apparatus a0' copies old source exactly.
after_X=[sum(out[x][a0][a1] for a0 in range(2) for a1 in range(2)) for x in range(2)]
assert all(abs(v-.5)<1e-12 for v in after_X)
# I(old source; new apparatus) by construction H(prior)
print("SWAP_WITH_UNIFORM_INSTRUMENT: old_source_info_in_apparatus",entropy(prior),
      "new_source_distribution",after_X,"source_entropy_gain",entropy(after_X)-entropy(prior),
      "full_state_bijection",len(seen))
print("PASS 1728 exact finite nondemolition physical protocols, + controlled-CNOT, + destructive SWAP countermodel")
path=Path(__file__).with_name("gtrcm_embedded_information_protocols.csv")
with path.open("w",newline="") as f:
 w=csv.writer(f);w.writerow(["prep","pi0","pi1","I_source_apparatus_bits","delta_H_apparatus_bits"]);w.writerows(all_rows)
