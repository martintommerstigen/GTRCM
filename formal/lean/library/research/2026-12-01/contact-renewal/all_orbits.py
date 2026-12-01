import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from control import full,gfull,step,EDGES,TOKENS,TOKEN_RULES,itertools
orbits=states=changed=non_gauge=0;witness=None;maxlen=0
for sigma in TOKEN_RULES:
 visited=set()
 for m,t,f in itertools.product(range(64),TOKENS,range(4)):
  start=(m,t,f)
  if start in visited:continue
  orbit=[start];s=step(start,sigma)
  while s!=start:
   assert s not in visited
   orbit.append(s);s=step(s,sigma)
  visited.update(orbit);L=len(orbit);maxlen=max(maxlen,L);orbits+=1;states+=L
  ch=ng=False
  for j in range(6):
   a=tuple(int(i==j) for i in range(6));s=(*start,a);v=s
   for k in range(L):v=full(v,sigma)
   assert v[:3]==start
   if v!=s:
    ch=True
    if not any(gfull(s,g)==v for g in itertools.product(range(4),repeat=4)):
     ng=True
     if witness is None:witness=(sigma,L,s,v)
  changed+=ch;non_gauge+=ng
print('coarse orbits',orbits,'states covered including reachable f>3',states,'max length',maxlen,'phase changed',changed,'non-gauge changed',non_gauge)
print('witness',witness)
if witness:
 sigma,L,s,v=witness
 print('initial active/latent',[(e,s[3][i],bool(s[0]&(1<<i))) for i,e in enumerate(EDGES)])
 print('final active/latent',[(e,v[3][i],bool(v[0]&(1<<i))) for i,e in enumerate(EDGES)])
 # Exact phase scan for witness orbit
 from collections import Counter
 c=Counter()
 for a in itertools.product(range(4),repeat=6):
  x=(*s[:3],a);y=x
  for _ in range(L):y=full(y,sigma)
  c['identical' if y==x else 'gauge-only' if any(gfull(x,g)==y for g in itertools.product(range(4),repeat=4)) else 'physically distinct in phase representation']+=1
 print('witness orbit full phase check',dict(c))
print('PASS')
