#!/usr/bin/env python3
"""Full graph-independent validation: TWO active q-tree birth fronts, physical
sender vertex, active-only signal bond, local reference tick, receiver record.
Original grammar Vilde; q-critical Truls; q-path and observer Inger Lise.
This is a chosen REP, not GTRCM physical GEN.
"""
import random,math,time,json
from concurrent.futures import ProcessPoolExecutor

def trial(q,L,nu,rho,r):
    n=2*q+2;K=2*q
    G=[set() for _ in range(n)]
    path=list(range(n))
    for j in range(n):
        for i in range(max(0,j-q),j):
            G[j].add(i);G[i].add(j)
    sender=q-1
    bits={}
    while True:
        # Physically available current edges from ONE prepared sender.
        channels=[v for v in path[-q:] if v in G[sender] and
                  len(G[v])<K and len(G[sender])<K]
        m=len(channels)
        if m==0:return 0
        z=r.random()*(2*L+nu*m+rho)
        if z<L: # source right renewal
            nxt=len(G);G.append(set())
            for v in path[-q:]:G[nxt].add(v);G[v].add(nxt)
            path.append(nxt)
        elif z<2*L: # left front renewal; prepared sender tip saturates
            nxt=len(G);G.append(set())
            for v in path[:q]:G[nxt].add(v);G[v].add(nxt)
            path.insert(0,nxt)
            assert len(G[sender])==K
            return 0
        elif z<2*L+nu*m:
            chosen=channels[int((z-2*L)/nu)]
            assert chosen in G[sender]
            bits[chosen]=bits.get(chosen,0)^1
            assert bits[chosen]==1
            return 1
        else:return 0

def worker(arg):
    q,law,start,end=arg
    L=1 if law=="uniform" else math.factorial(q)
    r=random.Random(q*150013+start*17+ (0 if law=="uniform" else 1000000))
    return sum(trial(q,L,1,1,r) for _ in range(start,end))

def main():
    out=[];begin=time.time()
    with ProcessPoolExecutor(max_workers=12) as pool:
        for q in range(2,10):
            for law in ("uniform","free_ports"):
                n=100000 if q<=7 else 50000
                jobs=[pool.submit(worker,(q,law,j*n//12,(j+1)*n//12)) for j in range(12)]
                hits=sum(f.result() for f in jobs)
                row={'q':q,'law':law,'runs':n,'hits':hits,'p':hits/n,
                     'lambda_both':1 if law=='uniform' else math.factorial(q),
                     'nu':1,'rho':1}
                out.append(row)
                print('PASS',row,'elapsed',round(time.time()-begin,2),flush=True)
    file='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/two_front_observer_greg.json'
    with open(file,'w') as f:json.dump(out,f,indent=2)
    print('SAVED',file,flush=True)
if __name__=='__main__':main()
