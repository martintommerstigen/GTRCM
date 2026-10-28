#!/usr/bin/env python3
from pathlib import Path
import json
P=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79]
ans=[]
for p in P:
 ok=[(a,b) for a in range(1,p) for b in range(1,p) if (1-a*b)%p]
 asym=[(a,b) for a,b in ok if a!=b]
 assert len(ok)==(p-1)*(p-2)
 assert len(asym)==p*p-4*p+5
 def f(a,b):
  x=1;y=2;z=3
  X=pow(1-a*b,-1,p)*(x+a*y)%p
  Y=(y+b*X)%p
  return (X,Y,(z+x+y-X-Y)%p)
 u=f(1,2);v=f(1,3)
 assert u!=v
 ans.append(dict(prime=p,legal=len(ok),asymmetric=len(asym),two_events=[u,v]))
 print("PASS",p,len(ok),len(asym),flush=True)
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(ans,indent=2))
print("PASS 20 repeated independent prime-domain algebra audits",out)
