import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from control import full,gfull,step,EDGES,TOKENS,TOKEN_RULES,path_mask,itertools
from collections import Counter
# Phase update for a fixed graph/token/fuel trajectory is linear over Z4.
# Test six unit basis vectors, then explicitly verify any witness.
n=0;changes=0;non_gauge=0;witness=None;rulehits=set()
for sigma in TOKEN_RULES:
 for t,f in itertools.product(TOKENS,range(4)):
  start=(path_mask(),t,f)
  s=step(start,sigma);L=1
  while s!=start:
   s=step(s,sigma);L+=1
   assert L<=64*24*10
  n+=1
  changes_here=False;non_gauge_here=False
  for j in range(6):
   a=tuple(int(i==j) for i in range(6));s=(*start,a);v=s
   for k in range(L):v=full(v,sigma)
   assert v[:3]==start
   if v!=s:
    changes_here=True
    if not any(gfull(s,g)==v for g in itertools.product(range(4),repeat=4)):
     non_gauge_here=True;rulehits.add(sigma)
     if witness is None:witness=(sigma,L,s,v)
  changes+=changes_here;non_gauge+=non_gauge_here
print('P4 starts',n,'phase-changed return',changes,'non-gauge-equivalent return',non_gauge,'rules',len(rulehits))
print('witness',witness)
if witness:
 sigma,L,s,v=witness
 print('start active/latent',[(e,s[3][i],bool(s[0]&(1<<i))) for i,e in enumerate(EDGES)])
 print('end active/latent',[(e,v[3][i],bool(v[0]&(1<<i))) for i,e in enumerate(EDGES)])
 print('events')
 for k in range(L):
  u=full(s,sigma)
  if s[0]!=u[0]: print(k+1,s,u)
  s=u
print('PASS')
