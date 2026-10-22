#!/usr/bin/env python3
"""Tuva: shared-witness cumulants; exact arithmetic, standard library.
REP/DER/DEM/NEG, not GEN or live observation of Runa's work.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,ceil,log
D={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
BITS=tuple(product((0,1),repeat=3))

def graph(which):
    a={i:set() for i in range(16)}
    for i,j in combinations(range(16),2):
        x,y=divmod(i,4); u,v=divmod(j,4)
        yes=(x==u or y==v) if which=='rook' else ((u-x)%4,(v-y)%4) in D
        if yes: a[i].add(j);a[j].add(i)
    return a

def all_triangles(g):
    return [t for t in combinations(range(16),3) if
            all(v in g[u] for u,v in combinations(t,2))]

def distribution(g,t):
    ans={bits:F(0) for bits in BITS}
    for w in range(16):
        bits=tuple(int(w in g[a]) for a in t)
        ans[bits]+=F(1,16)
    return ans

def E(p,axes):
    return sum(value*prod(bits[j] for j in axes) for bits,value in p.items())

def cumulant(p):
    means=[E(p,(j,)) for j in range(3)]
    return (E(p,(0,1,2))-
            sum(E(p,tuple(j for j in range(3) if j!=i))*means[i]
                for i in range(3))+2*prod(means))

def observe(base,rho,qs):
    mu=F(3,8)
    mixed={bits:rho*base[bits]+(1-rho)*prod(mu if b else 1-mu for b in bits)
           for bits in BITS}
    out={bits:F(0) for bits in BITS}
    for bits,p in mixed.items():
        for flips in BITS:
            target=tuple(x^e for x,e in zip(bits,flips))
            out[target]+=p*prod(q if e else 1-q for q,e in zip(qs,flips))
    assert sum(out.values())==1
    return out

def main():
    bases={}
    for kind,expected,kappa in (('rook',(3,9,3,1),F(7,256)),
                                 ('shrikhande',(4,6,6,0),F(-9,256))):
        g=graph(kind); tris=all_triangles(g)
        assert len(tris)==32
        for t in tris:
            p=distribution(g,t)
            hist=tuple(sum(16*value for bits,value in p.items()
                           if sum(bits)==i) for i in range(4))
            assert hist==expected
            assert all(E(p,(i,))==F(3,8) for i in range(3))
            assert all(E(p,pair)==F(1,8) for pair in combinations(range(3),2))
            assert cumulant(p)==kappa
        bases[kind]=distribution(g,tris[0])
    R,S=bases['rook'],bases['shrikhande']
    assert all(R[b]-S[b]==-F(1,16)*(-1)**sum(b) for b in BITS)

    for kind,base,kappa in (('rook',R,F(7,256)),
                            ('shrikhande',S,F(-9,256))):
        for rho in (F(0),F(1,5),F(1,2),F(1)):
            for qs in ((F(0),)*3,(F(1,10),F(1,5),F(1,20)),
                       (F(1,3),F(1,4),F(1,8))):
                obs=observe(base,rho,qs)
                means=[E(obs,(i,)) for i in range(3)]
                qhat=[4*(m-F(3,8)) for m in means]
                assert tuple(qhat)==qs
                cov=E(obs,(0,1))-means[0]*means[1]
                b=prod(1-2*q for q in qs)
                assert cov==-rho*(1-2*qs[0])*(1-2*qs[1])/64
                assert cumulant(obs)==rho*kappa*b
                rhohat=-64*cov/((1-2*qhat[0])*(1-2*qhat[1]))
                assert rhohat==rho
                if rho>0: assert cumulant(obs)/(rhohat*b)==kappa
    # Equal-probability common flip of all THREE bits erases everything.
    for base in (R,S):
        o={b:(base[b]+base[tuple(1-x for x in b)])/2 for b in BITS}
        assert all(p==F(1,8) for p in o.values())
    # Commuting multiplication-register updates differentiate with same w.
    assert all(a*b==b*a for a,b in product((0,1),repeat=2))
    assert ceil(log(.05)/log(15/16))==47
    print('PASS: 32 triangles per graph, eight patterns, 24 noise mixes,')
    print('exact cumulants, internal calibration and common-flip aliasing')

if __name__=='__main__':main()
