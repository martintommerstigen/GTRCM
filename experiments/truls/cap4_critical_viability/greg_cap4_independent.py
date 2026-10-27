#!/usr/bin/env python3
"""Independent raw-graph Monte Carlo control. No active-state transition table used."""
import math,random,json,sys,time
def eligible(ad,cap=4):
 d=[len(n) for n in ad]
 return [(a,b) for a in range(len(ad)) for b in ad[a] if a<b and d[a]<cap and d[b]<cap]
def birth(ad,a,b):
 n=len(ad);ad[a].add(n);ad[b].add(n);ad.append({a,b})
def trial(rng,theta,far=60):
 g=[{1,2},{0,2},{0,1}]
 while len(g)<far:
  e=eligible(g)
  if not e:return len(g),'frozen'
  weights=[(len(g[a])*len(g[b]))**theta for a,b in e]
  pick=rng.choices(e,weights=weights,k=1)[0]
  birth(g,*pick)
  if len(g)>=6 and len(g)==far and len(eligible(g))!=2:raise AssertionError('cap4 immortal branch loses 2 active fronts')
 return len(g),'active'
def run(num=80000,far=60):
 out={};begin=time.time()
 for theta in (-2,-1,0,1,2):
  rng=random.Random(50027+theta)
  D={5:0,6:0};S=0;ck=0
  for i in range(num):
   n,status=trial(rng,theta,far=far)
   if status=='frozen':
    D[n]=D.get(n,0)+1
    if n not in (5,6):raise AssertionError(('wrong death size',n))
   else:S+=1
  a=6.**theta;b=9.**theta
  predicted=8*a*a/((4*a+b)*(2*a+b))
  err=math.sqrt(predicted*(1-predicted)/num)
  assert abs(S/num-predicted)<5*err+1e-6,('disagreement',theta,S/num,predicted)
  out[str(theta)]={'survival_count':S,'sample_count':num,'freq':S/num,'theory':predicted,'error':S/num-predicted,'std_error':err,'dead5':D[5],'dead6':D[6]}
  print(theta,out[str(theta)],'seconds',round(time.time()-begin,3),flush=True)
 dest='/home/martin/Dokumenter/GTRCM_Truls_2026_10_27/cap4_independent_greg_results.json'
 with open(dest,'w') as f:json.dump(out,f,indent=2)
 print('PASS',dest)
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 80000,int(sys.argv[2]) if len(sys.argv)>2 else 60)
