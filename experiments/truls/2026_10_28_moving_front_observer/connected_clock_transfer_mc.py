#!/usr/bin/env python3
"""Independent direct-event sampler for finite physical source/clock energy
exchange. Retains local energy after EVERY microevent, including successful
sensor contact and clock mark. Correctness of rational CTMC is checked by
independent random race, not by reusing its linear solver.
Conditional REP, not a generated law.
"""
import json,random,math,time
from concurrent.futures import ProcessPoolExecutor
def one(F,alpha,beta,R):
    q=4;m=2;fs=F;fc=0
    links=0;contact=0;marks=0
    for _ in range(100000):
        a=24 if fs>=4 and m>0 else 0
        signal=m*(m+1)//2 if fs>0 and m>0 else 0
        clock=1 if fc>0 else 0
        up=alpha if fs>0 else 0
        down=beta if fc>0 else 0
        weights=[a,a,signal,clock,up,down]
        Z=sum(weights)
        if Z==0:return False
        k=R.random()*Z;which=5
        for i,w in enumerate(weights):
            if k<w:which=i;break
            k-=w
        if which==0:fs-=4;links+=4;m-=1
        elif which==1:fs-=4;links+=4
        elif which==2:fs-=1;contact+=1
        elif which==3:fc-=1;marks+=1
        elif which==4:fs-=1;fc+=1
        elif which==5:fc-=1;fs+=1
        assert fs>=0 and fc>=0 and links+contact+marks+fs+fc==F
        if which==2:return True
        if which in (1,3) or m==0:return False
    raise RuntimeError('too many physical exchanges before register')
def work(arg):
    F,alpha,beta,start,end=arg
    R=random.Random(282828+F*10003+alpha*197+start)
    return sum(one(F,alpha,beta,R) for _ in range(start,end))
def main():
    import sys
    S=[(F,alpha,alpha) for F in (4,5,7,8,9) for alpha in (0,1,2,8)]
    N=200000
    out=[];T=time.time()
    with ProcessPoolExecutor(max_workers=12) as pool:
        for F,alpha,beta in S:
            jobs=[pool.submit(work,(F,alpha,beta,N*i//12,N*(i+1)//12)) for i in range(12)]
            hit=sum(f.result() for f in jobs)
            row={'initial_fuel':F,'transfer_up':alpha,'transfer_down':beta,
                 'trials':N,'signal':hit,'freq':hit/N}
            out.append(row);print('PASS MC',row,'sec',round(time.time()-T,1),flush=True)
    path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/connected_clock_transfer_mc.json'
    with open(path,'w') as f:json.dump(out,f,indent=2)
    print('SAVED',path,'runs',sum(x['trials'] for x in out))
if __name__=='__main__':main()
