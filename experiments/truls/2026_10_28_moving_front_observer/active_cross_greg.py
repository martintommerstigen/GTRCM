#!/usr/bin/env python3
"""Greg independent explicit q-path graph audit of active-only cross contact.
No privileged coordinate during the event choice: enumerate ACTUAL graph
edges and select endpoints with degree below physical capacity K=2q.
One prepared sender register at left front's tip. A successful exchange
sets a physical received bit at one eligible right-front vertex.
Conditional REP, not a generated physical communication law.
"""
from concurrent.futures import ProcessPoolExecutor
from math import factorial
import random,json,time
def one(q,lam,nu,seed):
    r=random.Random(seed)
    N=2*q+2;K=2*q
    G=[set() for _ in range(N)]
    for v in range(N):
        for u in range(max(0,v-q),v):G[v].add(u);G[u].add(v)
    sender=q-1
    while True:
        active=[v for v in range(len(G)) if len(G[v])<K]
        right=[v for v in range(len(G)-q,len(G)) if v in active]
        channels=[v for v in right if v in G[sender] and len(G[sender])<K]
        if not channels:return 0
        x=r.random()*(lam+nu*len(channels))
        if x>=lam:
            receiver=channels[int((x-lam)/nu)]
            assert receiver in G[sender] and len(G[receiver])<K
            recv_register={receiver:1}
            assert recv_register[receiver]==1
            return 1
        n=len(G);G.append(set())
        for u in range(n-q,n):G[u].add(n);G[n].add(u)
def chunk(args):
    q,law,start,end=args
    lam=1 if law=='uniform' else factorial(q)
    nu=1
    return sum(one(q,lam,nu,2828+37*i+q*1000000) for i in range(start,end))
def main():
    jobs=[(q,law,100000 if q<7 else 50000) for q in range(2,9) for law in ['uniform','free_ports']]
    out=[];T=time.time()
    with ProcessPoolExecutor(max_workers=12) as pool:
        for q,law,n in jobs:
            f=[pool.submit(chunk,(q,law,i*n//12,(i+1)*n//12)) for i in range(12)]
            hits=sum(x.result() for x in f)
            row=dict(q=q,law=law,trials=n,hits=hits,frequency=hits/n)
            out.append(row)
            print(row,'seconds',round(time.time()-T,2),flush=True)
    file='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/active_cross_greg.json'
    with open(file,'w') as fp:json.dump(out,fp,indent=2)
    print('SAVED',file,'elapsed',time.time()-T,flush=True)
if __name__=='__main__':main()
