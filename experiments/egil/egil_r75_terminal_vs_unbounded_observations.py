#!/usr/bin/env python3
"""Egil R75: finite experiments cannot establish a terminal physical level.

Origin: Martin GTRCM (2026-11-05) -> Eik R103/R104 -> Kime R63 -> R74.
REP/DER/DEM/NEG only, NOT evidence our universe is simulated, nested or
has infinitely many actual levels.

Compare two SELECTED processes with the same initial observable response:
A) binary local dynamics on all integer labels j in Z (no end),
B) dynamics restricted to finite -B<=j<=B (terminal boundary).
Both have x'_j = x_(j-1) XOR x_j XOR x_(j+1) where defined.
All x_j are represented outcomes, NOT matter or absolute nothing.
At j=0 the observable response is a single bit; this is a CHOSEN probe.
No physical clock or ontological global state is claimed.
"""
def step(x,bound=None):
    indices=x|{j+1 for j in x}|{j-1 for j in x}
    out=set()
    for j in indices:
        if bound is not None and not -bound<=j<=bound:
            continue
        if ((j-1 in x)^(j in x)^(j+1 in x)):
            out.add(j)
    return out

def first_difference(B,deadline):
    infinite=finite={1}
    record=[]
    for t in range(deadline+1):
        a=int(0 in infinite)
        b=int(0 in finite)
        record.append((a,b))
        if a!=b:
            return t,record
        infinite=step(infinite)
        finite=step(finite,bound=B)
    return None,record

def main():
    for B in range(1,26):
        first,record=first_difference(B,6*B+10)
        assert first==2*B+1,(B,first)
        assert all(x==y for x,y in record[:2*B+1])
        print(f"B={B}: finite and unbounded worlds give identical "
              f"local records t<= {2*B}; diverge at t={first}")
    # For ANY chosen finite observation horizon T at the central probe,
    # a large enough B produces an exactly equivalent (so far) terminal
    # hypothesis and nonterminal hypothesis. This is finite causality,
    # not observational proof of infinity.
    for T in range(0,60):
        B=T+1
        first,record=first_difference(B,2*B+1)
        assert first>T
        assert all(record[t][0]==record[t][1] for t in range(T+1))
    print("No finite central transcript alone certifies the existence "
          "or absence of a terminal layer in this local response class.")
    print("NEG: absence of observed boundaries is not actual evidence "
          "that a specific nested-universe scenario is realized.")
    print("NEG: this finite model and the unbounded model ARE distinguishable "
          "by sufficiently late local consequences; do not claim they "
          "are eternally observationally equivalent.")
    print("Kime R63: equal ALL finite marginals under Kolmogorov assumptions "
          "is a different, stronger claim from equal ANY FINITE transcript.")
    print("ALL R75 CHECKS PASS")

if __name__=="__main__":
    main()
