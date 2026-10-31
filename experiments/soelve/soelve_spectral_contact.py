#!/usr/bin/env python3
"""Sølve: exact graph contact-vs-spectrum audit. Standard library only.
REP/DER/NEG; not a generated physical spacetime.
"""
import argparse, json
from fractions import Fraction
from itertools import product, combinations
from pathlib import Path

V=tuple(product(range(4), repeat=2)); N=len(V)
D=frozenset({(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)})

def adjacency(name):
    assert name in ('rook','shrikhande')
    a=[]
    for x in V:
        row=[]
        for y in V:
            if x==y: z=False
            elif name=='rook': z=x[0]==y[0] or x[1]==y[1]
            else: z=((y[0]-x[0])%4,(y[1]-x[1])%4) in D
            row.append(int(z))
        a.append(tuple(row))
    return tuple(a)

def mul(a,b):
    n=len(a)
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))

def unit(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def check(a):
    assert all(sum(a[i])==6 for i in range(N))
    assert all(a[i][j]==a[j][i] and a[i][i]==0
               for i in range(N) for j in range(N))
    aa=mul(a,a)
    assert all(aa[i][j]==4*int(i==j)+2
               for i in range(N) for j in range(N))
    return True

def returns(a,n=12):
    acc=unit(N); out=[]
    for s in range(n+1):
        d={acc[i][i] for i in range(N)}
        assert len(d)==1
        c=d.pop()
        out.append({'steps':s,'closed_walks':c,'return_probability':str(Fraction(c,6**s))})
        acc=mul(acc,a)
    return out

def clique_count(a,k=4):
    return sum(all(a[i][j] for i,j in combinations(q,2))
               for q in combinations(range(N),k))

def neighborhood(a,root=0):
    nbr=[i for i in range(N) if a[root][i]]
    todo=set(nbr); comps=[]
    while todo:
        stack=[min(todo)]; todo.remove(stack[0]); comp=0
        while stack:
            u=stack.pop(); comp+=1
            discovered={v for v in todo if a[u][v]}
            todo-=discovered; stack.extend(discovered)
        comps.append(comp)
    triangles=sum(all(a[i][j] for i,j in combinations(q,2))
                  for q in combinations(nbr,3))
    return (sorted(comps),triangles)

def study(steps=12):
    R=adjacency('rook'); S=adjacency('shrikhande')
    assert check(R) and check(S)
    same=returns(R,steps)==returns(S,steps)
    nr,ns=neighborhood(R),neighborhood(S)
    kr,ks=clique_count(R),clique_count(S)
    assert same and nr==([3,3],2) and ns==([6],0) and (kr,ks)==(8,0)
    return {'kind':'REP/DER/NEG, not GEN',
        'common':{'n':16,'degree':6,'strongly_regular':[16,6,2,2],
                  'adjacency_spectrum':{'6':1,'2':6,'-2':9},
                  'laplacian_spectrum':{'0':1,'4':6,'8':9},
                  'heat_return_at_each_vertex':'(1 + 6*exp(-4*t) + 9*exp(-8*t))/16',
                  'finite_walk_return_counts':returns(R,steps)},
        'rook':{'neighborhood_components':nr[0],'neighborhood_triangles':nr[1],'four_cliques':kr},
        'shrikhande':{'neighborhood_components':ns[0],'neighborhood_triangles':ns[1],'four_cliques':ks},
        'access_warning':'Identical heat/return experiments do not imply identical contact structure. Four-way contact must be physically accessible to distinguish; no ontic law selected.'}

def main():
    p=argparse.ArgumentParser(); p.add_argument('--out',default='isospectral_results.json')
    p.add_argument('--steps',type=int,default=12); args=p.parse_args()
    assert 0<=args.steps<=24
    r=study(args.steps)
    Path(args.out).write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS all exact algebra checks, equal return distributions through',args.steps)
    print('PASS: four-cliques rook 8, Shrikhande 0; neighborhoods [3,3] vs [6]')
    print('Output:',args.out)
if __name__=='__main__':main()
