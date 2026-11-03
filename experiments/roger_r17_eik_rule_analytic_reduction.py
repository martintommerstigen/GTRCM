#!/usr/bin/env python3
"""Roger R17 — analytic reduction and independent exact audit of Eik R14.

Starts from all 8! bijections and the seven EXPLICIT conditions of Eik R14.
An independent analytic 4-state-sector classification reduces the full
40320 search to 24 -> 8 -> 2. No claim of physical law generation.

GTRCM statuses REP / DER / DEM / NEG. Source priority: Eik R13–R16.
"""
from itertools import permutations,product
import json

X=tuple(product((0,1),repeat=3))
ID={x:i for i,x in enumerate(X)}
def swap(s):
    a,b,m=s
    return (b,a,m)
def complement(s):
    a,b,m=s
    return (1-a,1-b,m)
def mflip(s):
    a,b,m=s
    return (a,b,1-m)
def invert(f):
    inv=[None]*8
    for i,output in enumerate(f):
        inv[ID[output]]=X[i]
    return tuple(inv)
def equivariant(f,act):
    return all(f[ID[act(x)]]==act(f[ID[x]]) for x in X)
def depends(f,output,inputbit):
    for a,b,m in X:
        x=(a,b,m)
        y=list(x)
        y[inputbit]^=1
        if f[ID[x]][output] != f[ID[tuple(y)]][output]:
            return True
    return False
def c4(f):
    return all(depends(f,j,i) for i in range(3) for j in range(3))
def c5(f):
    return f!=invert(f)
def c6(f):
    inv=invert(f)
    return all(mflip(f[ID[mflip(x)]])==inv[ID[x]] for x in X)
def c7(f):
    return all(f[ID[x]]==x for x in X if x[0]==x[1])

def candidate_on_unequal(alpha0,alpha1):
    """All equal-sector states fixed. On d=a XOR b=1:
    m'=m XOR 1 and a'=a XOR alpha[m]. Entire bijection reversible."""
    def f(x):
        a,b,m=x;d=a^b
        if not d:return x
        y=(alpha0,alpha1)[m]
        return (a^y,b^y,m^1)
    return tuple(f(x) for x in X)

def run():
    current=[]
    counters=[0]*7
    failing_c7=[]
    for perm in permutations(X):
        counters[0]+=1
        if not equivariant(perm,swap):continue
        counters[1]+=1
        if not equivariant(perm,complement):continue
        counters[2]+=1
        if not c4(perm):continue
        counters[3]+=1
        if not c5(perm):continue
        counters[4]+=1
        if not c6(perm):continue
        counters[5]+=1
        if not c7(perm):
            failing_c7.append(perm)
            continue
        counters[6]+=1
        current.append(perm)

    assert counters==[40320,192,64,16,8,8,2],counters
    assert len(failing_c7)==6
    assert all(equivariant(f,swap) for f in current)

    # Analytic shortcut. Because equal-sector states are fixed (C7),
    # bijectivity forces the 4 unequal-sector states to map among themselves.
    # Commutation with participant swap a->a XOR 1 then forces
    # F(a,m)=(a XOR alpha_m, f(m)), where alpha_0,alpha_1 in {0,1}
    # and f is a permutation of the two m-values.
    unequal=[x for x in X if x[0]!=x[1]]
    equal=[x for x in X if x[0]==x[1]]
    reduction=[]
    for p in permutations(unequal):
        amap={**{x:x for x in equal},**dict(zip(unequal,p))}
        f=tuple(amap[x] for x in X)
        if equivariant(f,swap):
            reduction.append(f)
    assert len(reduction)==8
    # Among those 8, genuine orientation F != F^-1 excludes all
    # 2-cycles and identities; precisely 2 four-cycles survive.
    oriented=[f for f in reduction if c5(f)]
    assert len(oriented)==2
    assert set(oriented)==set(current)
    assert all(equivariant(f,complement) and c4(f) and c6(f) for f in oriented)
    candidate={candidate_on_unequal(0,1),candidate_on_unequal(1,0)}
    assert set(current)==candidate

    # Strong negative control: even if C1..C6 are all retained, the
    # mediator indifference condition C7 excludes SIX other allowed laws.
    # The seven constraints are not seven independent physical consequences;
    # C7 fixes four states and C5 requires 4-cycle in the other sector.
    witness=failing_c7[0]
    equal_changed=[(x,witness[ID[x]]) for x in equal if witness[ID[x]]!=x]
    assert len(equal_changed)>0
    for f in current:
        # on unequal sector F^4 = I, and F^2 != I
        for x in X:
            z=x
            for _ in range(4):z=f[ID[z]]
            assert z==x
        assert any(f[ID[f[ID[x]]]]!=x for x in unequal)

    result={
      "status":"REP/DER/DEM/NEG; conditional uniqueness, no microphysical GEN",
      "independent_full_8_factorial_filter_counts_C1_to_C7":counters,
      "analytical_C1_C7_maps_restricted_unequal_sector":24,
      "analytical_C1_C2_C7_maps":len(reduction),
      "analytical_C1_C2_C5_C7_oriented_maps":len(oriented),
      "candidate_forward_alpha_m":[0,1],
      "candidate_inverse_alpha_m":[1,0],
      "C1_to_C6_candidates_excluded_only_by_C7":len(failing_c7),
      "specific_C7_neg_witness_equal_state_changes":{
          "old":str(equal_changed[0][0]),
          "new":str(equal_changed[0][1])},
      "orientation_requires_noninvolution_C5":True,
      "key_physical_debt":"C7 equal-sector identity and C5 non-involution, plus role symmetry, are extra physical assumptions. The other criteria are not independent selectors within this reduced family.",
      "pointers":"Eik R13-R16 owns original 40320 enumeration; Roger independent reduced proof and falsification controls"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R17 ALL EIK CONDITIONAL-UNIQUENESS CHECKS PASS")

if __name__=="__main__":run()
