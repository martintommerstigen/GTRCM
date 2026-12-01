import sys,itertools
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path('../formation-renewal-priority/originals').resolve()))
from anonymous_recursive_contact_grammar import EDGES,EDGE_INDEX,TOKENS,TOKEN_RULES,has,edge,move_token,inverse_sigma,components,relabel_mask,path_mask
def local(e,f,a,p):
 if e:return 0,f+1,(a-p)%4
 if f:return 1,f-1,(a+p)%4
 return e,f,a
def gauge(e,f,a,g):return e,f,(a+e*g)%4
count=0
for e,f,a,p,g in itertools.product(range(2),range(7),range(4),range(4),range(4)):
 s=(e,f,a);v=local(*s,p)
 assert local(*v,p)==s
 assert v[0]+v[1]==e+f
 assert local(*gauge(*s,g),(p+g)%4)==gauge(*v,g)
 count+=1
print('local phase, resource, inverse, gauge checks',count)
def step(s,sigma,refund=True):
 m,t,f=s;i,j,k,_=t
 target=1<<EDGE_INDEX[edge(i,k)]
 if has(m,edge(i,j)) and has(m,edge(j,k)):
  if m&target:m^=target;f+=int(refund)
  elif f:m^=target;f-=1
 return m,move_token(t,sigma),f
def inv(s,sigma):
 m,t,f=s;t=move_token(t,inverse_sigma(sigma));return step((m,t,f),tuple(range(4)))
n=0;rules=set();recycled_rules=set();witness=None;max_births=0;comparison=None
for sigma in TOKEN_RULES:
 for m,t,f in itertools.product(range(64),TOKENS,range(4)):
  s=(m,t,f);v=step(s,sigma)
  assert inv(v,sigma)==s
  assert v[0].bit_count()+v[2]==m.bit_count()+f
  assert components(v[0])==components(m)
  n+=1
 for t in TOKENS:
  for f0 in (0,1,2,3):
   s=(path_mask(),t,f0);start=s
   seen=set();born=0;refunds=0;births=0;events=[];used=False
   while s not in seen:
    seen.add(s);m,t,f=s;i,j,k,_=t;v=step(s,sigma)
    diff=m^v[0]
    if diff:
     birth=bool(v[0]&diff)
     support=(1<<EDGE_INDEX[edge(i,j)])|(1<<EDGE_INDEX[edge(j,k)])
     events.append((len(seen),s,v,'birth' if birth else 'release',bool(support&born)))
     if birth:
      births+=1
      if support&born:rules.add(sigma);used=True
      born|=diff
     else:refunds+=1;born&=~diff
    s=v
   assert s==start
   max_births=max(max_births,births)
   # count excess births over initial fuel + recursive support on same orbit
   if used and births>f0:
    recycled_rules.add(sigma)
    if witness is None:
     witness=(sigma,start,len(seen),births,refunds,events)
     tstate=start;nb=0
     for _ in range(len(seen)):
      v=step(tstate,sigma,False);nb+=int(v[0].bit_count()>tstate[0].bit_count());tstate=v
     comparison=nb
print('graph/token/fuel inverse and component checks',n)
print('rules recursive from P4 with fuel 0..3',len(rules),'with recycled births',len(recycled_rules),'max births per orbit',max_births)
print('witness',witness,'no-refund births over same horizon',comparison)
assert witness is not None
# Gauge and label equivariance for a full phase decorated gate, on a
# sample of actual witness states; choose non-flat initial phases.
def full(s,sigma):
 m,t,f,a=s;i,j,k,_=t
 def oriented(x,y):return a[EDGE_INDEX[edge(x,y)]]*(1 if x<y else -1)
 target=EDGE_INDEX[edge(i,k)]
 if has(m,edge(i,j)) and has(m,edge(j,k)):
  sign=1 if i<k else -1
  e=int(bool(m&(1<<target)))
  z,f,b=local(e,f,a[target]*sign,(oriented(i,j)+oriented(j,k))%4)
  if z!=e:m^=1<<target
  a=list(a);a[target]=b*sign%4;a=tuple(a)
 return m,move_token(t,sigma),f,a
def gfull(s,g):
 m,t,f,a=s
 return m,t,f,tuple((x+int(has(m,e))*(g[e[0]]-g[e[1]]))%4 for x,e in zip(a,EDGES))
def relabel(s,p):
 m,t,f,a=s;b=[0]*6
 for x,(i,j) in zip(a,EDGES):
  b[EDGE_INDEX[edge(p[i],p[j])]]=x*(1 if p[i]<p[j] else -1)%4
 return relabel_mask(m,p),tuple(p[i] for i in t),f,tuple(b)
sigma,start,L,*_=witness
n=0
for a in itertools.product(range(4),repeat=6):
 s=(*start,a)
 v=full(s,sigma)
 u=full((v[0],move_token(v[1],inverse_sigma(sigma)),v[2],v[3]),tuple(range(4)))
 assert u==s
 for p in TOKENS:assert full(relabel(s,p),sigma)==relabel(v,p)
 # all gauge shifts for a smaller subset, remaining full 4096 phase states all label tested
 if a[:3]==(0,0,0):
  for g in itertools.product(range(4),repeat=4):assert full(gfull(s,g),sigma)==gfull(v,g);n+=1
print('full inverse',4096,'label checks',4096*24,'gauge checks',n)
print('PASS')
