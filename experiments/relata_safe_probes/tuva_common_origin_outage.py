#!/usr/bin/env python3
"""Conditional bridge of Tuva's common-w source witness and shared instrument outage.
Mathematical, not physical. Exact finite graph and Fraction tests, stdlib only.
"""
from itertools import product, combinations
from fractions import Fraction as Q

V=list(product(range(4),repeat=2))
STEPS={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}

def graph(kind):
    def edge(i,j):
        a,b=V[i],V[j]
        return (a[0]==b[0] or a[1]==b[1]) if kind=='rook' else ((a[0]-b[0])%4,(a[1]-b[1])%4) in STEPS
    return {frozenset((i,j)) for i,j in combinations(range(16),2) if edge(i,j)}

def triangle_statistics(E):
    deg=[{j for j in range(16) if i!=j and frozenset((i,j)) in E} for i in range(16)]
    tris=[(a,b,c) for a,b,c in combinations(range(16),3)
          if all(frozenset((i,j)) in E for i,j in combinations((a,b,c),2))]
    complete=[len(deg[a]&deg[b]&deg[c]) for a,b,c in tris]
    assert len(tris)==32
    assert set(map(len,deg))=={6}
    return tris,complete

def audit():
    r_count,s_count=None,None
    for graph_kind in ('rook','shrikhande'):
        triangles, completions=triangle_statistics(graph(graph_kind))
        if graph_kind=='rook':
            assert set(completions)=={1}
            r_count=1
        else:
            assert set(completions)=={0}
            s_count=0
        print(graph_kind,'triangles',len(triangles),
              'each common 4th node',completions[0])
    rho=Q(1,2)
    unrelated_111=(Q(6,16))**3 # Three independently chosen witness nodes
    PR_111=rho*Q(r_count,16)+(1-rho)*unrelated_111
    PS_111=rho*Q(s_count,16)+(1-rho)*unrelated_111
    assert PR_111-PS_111==rho/16
    assert PS_111>0, 'Untagged independent sources DO allow S to emit 111.'
    assert (PR_111,PS_111)==(Q(59,1024),Q(27,1024))
    print('unlabeled-111 mixture p_R, p_S:',str(PR_111),str(PS_111))
    # EXTRA observation: exact verified same-w provenance tag with probability rho.
    # Only tagged trials count for 111-classification.
    p=rho/16
    h=Q(1,50) # One latent failure mode suppresses an ENTIRE n-trial series
    Perror=lambda n:(h+(1-h)*(1-p)**n)/2
    assert Perror(78)>Q(1,20) and Perror(79)<Q(1,20)
    assert (1-p)**72/2>Q(1,20)>=(1-p)**73/2
    assert h/2==Q(1,100)
    print('verified common-w trial p',p,'outage floor',h/2)
    print('Bayes error <.05 requires n=79 with h=.02, n=73 with h=0')
    print('Perror(79)',float(Perror(79)))
    print('PASS: exact Tuva source-completion and conditional trial tests')

if __name__=='__main__':
    audit()
