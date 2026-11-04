#!/usr/bin/env python3
"""Kime R3. Detailed balance, equilibrium, anonymous symmetry and Γ
do not determine CTMC rates. Elementary chosen REP, not nature's clock law.
"""
from fractions import Fraction
from itertools import product, permutations

X=tuple(product((0,1),repeat=4))
def flip(x,i):
    y=list(x);y[i]^=1;return tuple(y)
def q(mode,x,i):
    if mode=="uniform":return Fraction(1)
    if mode=="context":return Fraction(1+sum(x)-x[i])
    raise ValueError(mode)
def main():
    pi={x:Fraction(1,16) for x in X}
    checks=0
    for mode in ("uniform","context"):
        for x in X:
            for i in range(4):
                y=flip(x,i)
                # Every edge has symmetric rate in both directions.
                assert pi[x]*q(mode,x,i)==pi[y]*q(mode,y,i)
                checks+=1
        # Explicit global stationarity (not just pairwise DB).
        for x in X:
            inflow=sum(pi[flip(x,i)]*q(mode,flip(x,i),i) for i in range(4))
            outflow=pi[x]*sum(q(mode,x,i) for i in range(4))
            assert inflow==outflow
        # Permutation covariance (labels are not physically privileged).
        for x in X:
            for perm in permutations(range(4)):
                xp=tuple(x[perm[j]] for j in range(4))
                for i in range(4):
                    assert q(mode,x,i)==q(mode,xp,perm.index(i))
                    checks+=1
    x=(0,0,0,1)
    def p_up(mode):
        eligible=[i for i in range(4) if x[i]==0]
        return sum((q(mode,x,i) for i in eligible),Fraction(0))/sum(q(mode,x,i) for i in range(4))
    assert p_up("uniform")==Fraction(3,4)
    assert p_up("context")==Fraction(6,7)
    assert sum(q("uniform",(1,1,1,1),i) for i in range(4))==4
    assert sum(q("context",(1,1,1,1),i) for i in range(4))==16
    assert sum(q("context",(0,0,0,0),i) for i in range(4))==4
    print("reversible detailed-balance plus permutation checks:",checks,"PASS")
    print("same 16 states; same 4 allowed one-bit events each; same unique uniform equilibrium")
    print("at 0001 one-event P(up):",p_up("uniform"),p_up("context"))
    print("total outgoing rate at 1111: uniform 4, context 16")
    print("distinct rates even under shared symmetry/equilibrium/detailed balance: PASS")
if __name__=="__main__": main()
