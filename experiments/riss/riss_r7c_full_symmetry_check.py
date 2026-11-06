#!/usr/bin/env python3
"""Riss R7c: correct accidental extra symmetry in R7 A-vs-B comparison.

Purely represented four-response CTMCs; no primitive things/metric/clock derived.
Demonstrates that support automorphisms need not preserve quantitative rates.
"""
from fractions import Fraction as F
from itertools import permutations
from math import exp

I = tuple(range(4))
S4 = tuple(permutations(I))
D4 = {tuple((i+k)%4 for i in I) for k in I} | {tuple((k-i)%4 for i in I) for k in I}


def gen(a,b):
    a,b=F(a),F(b)
    return tuple(tuple(-(2*a+b) if i==j else (b if (j-i)%4==2 else a) for j in I) for i in I)


def automorphisms(matrix):
    return {p for p in S4 if all(matrix[p[i]][p[j]]==matrix[i][j] for i in I for j in I)}


def orbit_of_edge(edge,group):
    return frozenset(tuple(sorted((p[edge[0]],p[edge[1]]))) for p in group)


def edge_orbits(group):
    edges={tuple(sorted((i,j))) for i in I for j in I if i<j}
    orbits=[]
    while edges:
        o=orbit_of_edge(min(edges),group)
        assert o<=edges or o.isdisjoint(edges) is False
        orbits.append(o)
        edges-=o
    return sorted(map(len,orbits))


def main():
    checks=[]
    def check(label,result):
        assert result,label
        checks.append(label)

    # Nonzero entries form a complete graph: ALL qualitative automorphisms S4.
    support=tuple(tuple(0 if i==j else 1 for j in I) for i in I)
    check("support full S4", automorphisms(support)==set(S4))
    check("support one undirected edge orbit",edge_orbits(automorphisms(support))==[6])

    models={"A_revised":(F(1,2),F(2)),"B":(F(3,4),F(3,2)),"A_original":(F(1),F(1))}
    for name,(a,b) in models.items():
        q=gen(a,b)
        group=automorphisms(q)
        check(f"{name} total escape 3",all(-q[i][i]==3 for i in I))
        check(f"{name} irreducible positive support",all(q[i][j]>0 for i in I for j in I if i!=j))
        check(f"{name} symmetric reversible",all(q[i][j]==q[j][i] for i in I for j in I))
        check(f"{name} uniform stationary",all(sum(q[i][j] for i in I)==0 for j in I))
        check(f"{name} contains D4",D4<=group)
        if a!=b:
            check(f"{name} EXACT full D4",group==D4)
            check(f"{name} edge orbits 4 neighbors 2 opposite",edge_orbits(group)==[2,4])
        else:
            check(f"{name} accidental S4 extension",group==set(S4))
            check(f"{name} no edge type distinction",edge_orbits(group)==[6])

    a,b=models["A_revised"]
    c,d=models["B"]
    check("two models different",gen(a,b)!=gen(c,d))
    check("full groups equal exactly",automorphisms(gen(a,b))==automorphisms(gen(c,d))==D4)
    check("same supports, no inferred pair rates",automorphisms(support)!=automorphisms(gen(a,b)))
    check("opposite probability differs",b/(2*a+b)==F(2,3) and d/(2*c+d)==F(1,2))
    check("clock scale invariance",all((s*b)/(s*(2*a+b))==F(2,3) for s in (F(1,10),F(1),F(8))))
    check("parity response differs",abs((1-exp(-4*float(a)*.5))/2-(1-exp(-4*float(c)*.5))/2)>0.07)
    check("distinct source with sensor-coupling compensation", (a*2,b*F(1,2))==(c*F(4,3),d*F(2,3))==(F(1),F(1)))

    print("RISS R7c PASS",len(checks),"exact and floating bounded assertions")
    print("Full support Aut=S4 (24); A_revised Aut=D4 (8); B Aut=D4 (8); A_original Aut=S4 (24)")
    print("A_revised a=1/2,b=2, p_opposite=2/3, parity(t=1/2)=",f"{(1-exp(-1))/2:.12f}")
    print("B a=3/4,b=3/2, p_opposite=1/2, parity(t=1/2)=",f"{(1-exp(-1.5))/2:.12f}")
    print("NEG: the symmetry of the unweighted access graph does not imply symmetry of actual rates")
    print("CORRECTION: previous A/B example shared D4 SUBGROUP but not exact full symmetry group")

if __name__=='__main__':
    main()
