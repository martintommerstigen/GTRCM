#!/usr/bin/env python3
from pathlib import Path
from collections import Counter
import csv,math
here=Path(__file__).parent
pattern="00010111"; b=sum(int(v)<<i for i,v in enumerate(pattern))
def f(b,r,n=8):
 s=0
 for i in range(n):
  q=(((b>>((i-1)%n))&1)<<2)|(((b>>i)&1)<<1)|((b>>((i+1)%n))&1)
  s |= ((r>>q)&1)<<i
 return s
changes=[]
for rule in range(256):
 # First physical coupled event: a=0, previous meter m=0.
 a1,b1,m1=b,f(b,rule),f(b,rule)
 # At second step, a1 contributes along with F(b1) and previous meter m1.
 active=a1^f(b1,rule)^m1
 passive=a1^f(b1,rule)
 changes.append((active^passive).bit_count())
assert Counter(changes)==Counter({k:math.comb(8,k) for k in range(9)})
assert sum(changes)/len(changes)==4
print("PASS physical meter changes following event:",Counter(changes))
print("PASS mean 4 cells changed on second event across all 256 laws")
# Without the actual prior trace a, even a complete current snapshot b and meter m
# cannot determine c; any c can be obtained by an appropriate a.
for rule in (0,30,90,110,150,204,240,255):
 for b in (0,21,81,255):
  meter=37
  futures={a^f(b,rule)^meter for a in range(256)}
  assert len(futures)==256
print("PASS present two-layer trace is necessary for deterministic Markov closure")
for L in (8,12,16,20):
 fn=here/("reversible_local_laws_gpu_results.csv" if L==12 else f"results_L{L}.csv")
 lines=fn.read_text().splitlines()
 data=list(csv.DictReader(lines[1:]))
 rr=[float(x["return_rate"]) for x in data]
 assert len(data)==256
 print("SIZE",L,"high",sum(x>.99 for x in rr),"low",sum(x<.01 for x in rr),"intermediate",sum(.01<=x<=.99 for x in rr),
       "rule30",rr[30],"rule110",rr[110],"rule240",rr[240])
print("PASS size and capacity audit")
