#!/usr/bin/env python3
"""Independent explicit evolving q-path graph stochastic test, with bounded
messenger activity and physical reference-clock tick. No distance-only matrix.
This is a conditional GTRCM REP, not primitive time or observed physics.
"""
import random,json,math,os,time
from concurrent.futures import ProcessPoolExecutor

def trial(q,d,lam,mu,rho,R,r):
    n=2*q+2+(d-3)
    assert d>=3
    adj=[set() for _ in range(n)]
    for v in range(n):
        for u in range(max(0,v-q),v):
            adj[v].add(u);adj[u].add(v)
    x=q-1;tip=n-q;fuel=R
    assert tip-x==d
    while True:
        z=r.random()*(lam+mu+rho)
        if z<lam:
            new=len(adj);adj.append(set())
            for u in range(new-q,new):
                adj[new].add(u);adj[u].add(new)
            tip+=1
            assert tip==len(adj)-q
        elif z<lam+mu:
            avail=[v for v in adj[x] if x<v<=tip]
            assert avail
            y=max(avail)
            assert y-x<=q
            x=y
            if x==tip:return True
            if fuel is not None:
                fuel-=1
                if fuel==0:return False
        else:return False

def run(args):
    name,q,lam,mu,rho,d,R,N,start,end=args
    r=random.Random(2828 + start*11 + q*100000 + int(lam*7+mu*11+rho*13) + (0 if R is None else 1000*R))
    return sum(trial(q,d,lam,mu,rho,R,r) for _ in range(start,end))

def main():
    scenarios=[
      ('uniform_fuel',2,1,1,1,8,4,100000),
      ('port_fuel',2,2,1,1,8,4,100000),
      ('uniform_fuel',3,1,1,1,12,4,100000),
      ('port_fuel',3,6,1,1,12,4,100000),
      ('port_fuel',4,24,1,1,16,4,120000),
      ('port_no_fuel',3,6,1,1,12,None,100000),
      ('port_no_fuel',4,24,1,1,16,None,150000),
      ('port_shared_rate',3,6,6,1,12,None,100000),
      ('port_shared_rate',4,24,24,1,16,None,100000),
    ]
    out=[];T=time.time()
    with ProcessPoolExecutor(max_workers=12) as pool:
        for name,q,lam,mu,rho,d,R,N in scenarios:
            jobs=[(name,q,lam,mu,rho,d,R,N,i*N//12,(i+1)*N//12) for i in range(12)]
            result=sum(pool.map(run,jobs))
            entry={'name':name,'q':q,'lambda':lam,'mu':mu,'rho':rho,
                   'd':d,'fuel':R,'trials':N,'hits':result,'p':result/N}
            out.append(entry)
            print(entry,'elapsed',round(time.time()-T,1),flush=True)
    dest='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/observer_front_fuel_greg.json'
    with open(dest,'w') as f:json.dump(out,f,indent=2)
    print('SAVED',dest,'total_s',round(time.time()-T,1),flush=True)
if __name__=='__main__':main()
