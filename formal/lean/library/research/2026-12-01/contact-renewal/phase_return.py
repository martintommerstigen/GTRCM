import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from control import full,gfull,witness,EDGES,EDGE_INDEX,itertools
from collections import Counter
sigma,start,L,*_=witness
counts=Counter();example=None
# The six-step graph/fuel return preserves or changes latent and active
# phases? Check the full prepared phase family, not just one witness.
for a in itertools.product(range(4),repeat=6):
 s=(*start,a);v=s
 for _ in range(L):v=full(v,sigma)
 assert v[:3]==start
 active=tuple(i for i in range(6) if start[0]&(1<<i))
 latent=tuple(i for i in range(6) if not start[0]&(1<<i))
 x=any(a[i]!=v[3][i] for i in active)
 y=any(a[i]!=v[3][i] for i in latent)
 counts[x,y]+=1
 if y and example is None:example=(s,v)
print('phase differences active, latent after graph return:',dict(counts))
print('example',example)
# Tree initial active phases are gauge equivalent; inactive offsets
# are gauge invariant. Check actual repeated full map cycle lengths.
cycles=Counter()
for a in itertools.product(range(4),repeat=6):
 s=(*start,a);v=s
 for k in range(1,65):
  for _ in range(L):v=full(v,sigma)
  if v==s:cycles[k]+=1;break
 else:raise AssertionError('not returned within 64 coarse periods')
print('full return periods in coarse cycles',dict(cycles))
