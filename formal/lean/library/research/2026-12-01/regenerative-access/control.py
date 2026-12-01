from itertools import product
from fractions import Fraction as F
def tv(p,q):
 return sum(abs(x-y) for x,y in zip(p,q))/2
laws=[tuple(F(x,4) for x in v) for v in product(range(5),repeat=3) if sum(v)==4]
maps=list(product(range(3),repeat=3)) # 0,1 retained; 2 noncontinued
def push(p,m):
 return tuple(sum(p[i] for i in range(3) if m[i]==j) for j in range(3))
n=amp=eq=upper=0;masked=0
for p,q,m in product(laws,laws,maps):
 x=push(p,m);y=push(q,m)
 s=sum(x[:2]);t=sum(y[:2]);D=tv(p,q);Dfull=tv(x,y)
 assert Dfull<=D
 if min(s,t)==0:continue
 P=tuple(v/s for v in x[:2]);Q=tuple(v/t for v in y[:2])
 C=tv(P,Q);n+=1
 assert min(s,t)*C<=Dfull<=min(s,t)*C+abs(s-t)
 assert min(s,t)*C<=D
 if s==t:
  eq+=1;assert Dfull==s*C
 if C>D:amp+=1
 if C==0 and Dfull>0:masked+=1
 if Dfull==min(s,t)*C+abs(s-t):upper+=1
print('total common deterministic channels',len(laws)**2*len(maps))
print('positive survival comparisons',n,'conditional TV larger than initial',amp,'equal survival',eq,'identical conditional but differing full law',masked,'upper equality',upper)
for s in [F(1,2),F(1,10),F(1,100),F(1,1000)]:
 p=(s,F(0),1-s);q=(F(0),s,1-s)
 assert tv(p,q)==s
 assert tv((F(1),F(0)),(F(0),F(1)))==1
 print('sharp amplification',s,1/s)
# Exact finite conditional hazards, no independence assumed in mass recurrence.
for h in product([F(0),F(1,4),F(1,2),F(1)],repeat=6):
 S=F(1);lost=F(0)
 for x in h:
  lost+=x*S;S*=1-x
 assert lost==1-S and lost<=sum(h)
 assert S<=(1-min(h))**len(h)
print('4096 conditional hazard sequences pass')
