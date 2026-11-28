#!/usr/bin/env python3
"""Selje: exact cross-branch cycle-space flow / observer theorem.
Selected contact graph and model source imbalance are REP, not GTRCM GEN.
"""
from fractions import Fraction as F
from itertools import combinations
import random,json
from pathlib import Path

def rank(mat,mod2=False):
    if not mat:return 0
    a=[[F(x) if not mod2 else int(x)%2 for x in row]for row in mat]
    n=len(a);m=len(a[0]);r=0
    for j in range(m):
        k=next((i for i in range(r,n)if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k]
        f=a[r][j]
        if not mod2:a[r]=[v/f for v in a[r]]
        for i in range(n):
            if i!=r and a[i][j]:
                f=a[i][j]
                a[i]=[(v-f*w)%2 if mod2 else v-f*w
                      for v,w in zip(a[i],a[r])]
        r+=1
        if r==n:break
    return r
def incidence(n,edges,mod2=False):
    b=[[0]*len(edges) for _ in range(n)]
    for k,(u,v) in enumerate(edges):
        b[u][k]=1;b[v][k]=1 if mod2 else -1
    return b
def beta(vs,edges):
    vs=set(vs);parent={v:v for v in vs}
    def rt(x):
        while parent[x]!=x:x=parent[x]
        return x
    ne=0
    for u,v in edges:
        if u in vs and v in vs:
            ne+=1;parent[rt(u)]=rt(v)
    return ne-len(vs)+len({rt(v)for v in vs})
def solve(a,y):
    n=len(y);m=[[F(v)for v in row]+[F(y[i])]for i,row in enumerate(a)]
    for j in range(n):
        k=next(i for i in range(j,n)if m[i][j])
        m[j],m[k]=m[k],m[j]
        v=m[j][j];m[j]=[w/v for w in m[j]]
        for i in range(n):
            if i!=j:
                f=m[i][j]
                m[i]=[w-f*t for w,t in zip(m[i],m[j])]
    return [row[-1]for row in m]
def currents(n,edges,d,r):
    B=incidence(n,edges)
    L=[[sum(F(B[i][k]*B[j][k],1)/r[k] for k in range(len(edges)))
       for j in range(n-1)] for i in range(n-1)]
    phi=solve(L,d[:n-1])+[F(0)]
    j=[(phi[u]-phi[v])/r[k] for k,(u,v) in enumerate(edges)]
    assert [sum(B[i][k]*j[k]for k in range(len(edges)))for i in range(n)]==d
    return j
def main():
    rng=random.Random(20261028)
    tests=0
    examples=[]
    for n in range(3,9):
        all_edges=list(combinations(range(n),2))
        for trial in range(250):
            edges=sorted(set((i,i+1)for i in range(n-1))|
                         {e for e in all_edges if rng.random()<.37})
            W={i for i in range(n)if rng.random()<.4}
            U=set(range(n))-W
            B=incidence(n,edges)
            F2=incidence(n,edges,True)
            assert len(edges)-rank(B)==len(edges)-rank(F2,True)==beta(range(n),edges)
            hidden=[e for e in edges if set(e)<=U]
            assert len(hidden)-rank(incidence(n,hidden))==beta(U,edges)
            assert len(hidden)-rank(incidence(n,hidden,True),True)==beta(U,edges)
            tests+=1
            if trial==0:
                examples.append({"n":n,"m":len(edges),"W":sorted(W),
                   "cycle_dim":beta(range(n),edges),
                   "hidden_cycle_dim":beta(U,edges)})
        print("PASS n",n,"250 exact Q & GF2 graph/observer checks",flush=True)
    cycle=[(0,1),(1,2),(2,3),(3,0)]
    demand=[F(1),F(0),F(0),F(-1)]
    A=currents(4,cycle,demand,[F(1)]*4)
    C=currents(4,cycle,demand,[F(1),F(1),F(1),F(9)])
    assert A==[F(1,4)]*3+[F(-3,4)]
    assert C==[F(3,4)]*3+[F(-1,4)]
    assert A!=C
    complete=list(combinations(range(4),2))
    assert beta({1,2,3},complete)==1
    B=incidence(4,complete)
    delta=[F(0),F(0),F(0),F(1),F(-1),F(1)]
    assert [sum(row[k]*delta[k]for k in range(6))for row in B]==[0]*4
    assert delta[:3]==[0]*3
    result={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
      "theorem":"For full local source conservation Bj=d, all permitted fluxes form an affine cycle space of dimension E-V+components. Fixing all incident flow measurements to observer vertices W leaves hidden dimension beta(G[V minus W]) over Q and GF2.",
      "proof":"Difference of two conserving flows lies in kernel of oriented incidence. Restricting difference to unobserved edges identifies kernel with cycle space of induced complement. Rank of connected incidence is V-1 over Q and GF2.",
      "exact_random_cases":tests,"examples":examples,
      "ring4":{"need":[str(x)for x in demand],
         "same_contacts":[list(x)for x in cycle],
         "resistances_A":["1"]*4,"resistances_B":["1","1","1","9"],
         "flow_A":[str(x)for x in A],"flow_B":[str(x)for x in C]},
      "k4_root_observer":{"W":[0],
        "invisible_inner_cycle_flow":[str(x)for x in delta],
        "unchanged_every_vertex_need":True,
        "unchanged_root_incident_measurements":True},
      "negative":"An asymmetric physical need/current imbalance and even a full vertex conservation equation do not select circulation on contact cycles; additional constitutive dynamics (e.g. physical edge conductances) is required.",
      "important":"Chosen costs and minimization are NOT a physical derivation. This is a bridge between Svale's need individuation and Truls/Vilde's hidden cycles; familiar graph homology, not novel mathematical theorem.",
      "limitations":["Graph, vector currents, need d and measuring vertex W are already chosen REP.",
        "Asymmetric needs are not ontic particles; observer can be any physical subsystem.",
        "Thermal/quantum Born, gravity, time, and numerical conductances remain ungenerated.",
        "Access to all directly incident currents and all vertex imbalance data is assumed."]}
    dest=Path(__file__).with_name("2026_10_28_selje_flux_duality_results.json")
    dest.write_text(json.dumps(result,indent=2,ensure_ascii=False))
    print("PASS",tests,"exact cases; two different edge constitutive laws, same physical need")
    print("SAVED",dest)
if __name__=="__main__":main()
