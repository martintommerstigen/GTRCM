#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json
tests=[]
def ck(name,condition,data):
 assert condition,(name,data)
 tests.append({"test":len(tests)+1,"name":name,"data":data})
 print("PASS",len(tests),name,flush=True)
p=5
def ev(a,b,x,y,z):
 d=pow((1-a*b)%p,-1,p)
 X=d*(x+a*y)%p;Y=(y+b*X)%p;Z=(z+x+y-X-Y)%p
 return X,Y,Z
good=[(a,b) for a,b in product(range(1,5),repeat=2) if (1-a*b)%5]
bad=[(a,b) for a,b in product(range(1,5),repeat=2) if (1-a*b)%5==0]
ck("P6 asymmetric reversible coupling possible",len(good)==12 and sum(a!=b for a,b in good)==10,{"rules":len(good),"asymmetric":10})
for a,b in good:
 images={ev(a,b,x,y,z) for x,y,z in product(range(5),repeat=3)}
 assert len(images)==125
ck("Whole source-receiver-contact joint update bijective",True,{"rules":12,"states_each":125})
for a,b in good:
 for x,y,z in product(range(5),repeat=3):
  X,Y,Z=ev(a,b,x,y,z)
  assert (x+y+z-X-Y-Z)%5==0
ck("One model H conserves under simultaneous event",True,{"H":"mod5 x+y+z, not natural energy"})
e1=ev(1,2,1,2,3);e2=ev(1,3,1,2,3)
ck("Asymmetry and conservation do not select one event rule",e1!=e2,{"rule12":e1,"rule13":e2})
for a,b in bad:
 n=Counter()
 for x,y,z in product(range(5),repeat=3):
  k=sum((X-x-a*Y)%5==0 and (Y-y-b*X)%5==0 for X,Y in product(range(5),repeat=2))
  n[k]+=1
 assert n=={0:100,5:25}
ck("P9: compatibility may be impossible OR fivefold",len(bad)==4,{"singular_rules":4,"per_rule":{"zero":100,"five":25}})
def gate(bits,setting,meter):
 bits=list(bits);old=bits[setting];bits[setting]^=1
 return tuple(bits),meter^old
def inverse(bits,setting,meter):
 bits=list(bits);bits[setting]^=1
 return tuple(bits),meter^bits[setting]
for bs in product((0,1),repeat=2):
 for setting,meter in product((0,1),repeat=2):
  assert inverse(*gate(bs,setting,meter)[:1],setting,gate(bs,setting,meter)[1])==(bs,meter)
ck("P6 two-body read-and-reaction gate is physically reversible",True,{"tested_local_gates":16})
Ss=[]
for lam in product((0,1),repeat=4):
 A=[(-1)**v for v in lam[:2]]
 B=[(-1)**v for v in lam[2:]]
 S=A[0]*B[0]+A[0]*B[1]+A[1]*B[0]-A[1]*B[1]
 Ss.append(S)
 assert abs(S)==2
ck("Bell local CHSH exhaustive 16 physical response tables",len(Ss)==16,dict(Counter(Ss)))
for k in range(1,17):
 denom=sum((i+1)**k for i in range(16))
 S=sum(F((i+1)**k,denom)*Ss[i] for i in range(16))
 assert abs(S)<=2
ck("Sixteen setting-independent physical preparations obey Bell",True,{"mixtures":16,"bound":2})
for lam in product((0,1),repeat=4):
 A=[(-1)**gate(lam[:2],x,0)[1] for x in (0,1)]
 B=[(-1)**gate(lam[2:],y,0)[1] for y in (0,1)]
 assert abs(A[0]*B[0]+A[0]*B[1]+A[1]*B[0]-A[1]*B[1])==2
ck("Making the observer part of same physical gate does NOT evade Bell",True,{"physical_cnot_source_flips":True,"CHSH":2})
import sympy as s
Q=2*s.sqrt(2)
ck("Actual quantum benchmark violates bound; Hilbert/Born still inputs",Q>2,{"quantum_CHSH":str(Q),"not_derived":"Hilbert/Born"})
assert len(tests)==10
file=Path(__file__).with_name("gtrcm_p6_bell_ten_gates.json")
file.write_text(json.dumps(tests,indent=2,default=str))
print("PASS ten tests, no GTRCM-GEN. SAVED",file)
