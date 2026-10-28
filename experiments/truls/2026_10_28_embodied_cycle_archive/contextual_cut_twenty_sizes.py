#!/usr/bin/env python3
from pathlib import Path
import json
def basis(vs):
 b={}
 for v in vs:
  while v:
   p=v.bit_length()-1
   if p in b:v^=b[p]
   else:b[p]=v;break
 return list(b.values())
def ranks(n,mask,actions):
 full=(1<<n)-1
 def t(x):return ((x<<1)&full)|(x>>(n-1))
 def c(x):return x^(2 if x&1 else 0)
 b=basis([mask]);out=[len(b)]
 for _ in range(n+1):
  new=b+[(t if a=='T' else c)(v) for v in b for a in actions]
  b=basis(new)
  out.append(len(b))
 return out
data=[]
for n in range(2,22):
 local=ranks(n,1,'T')
 macro=ranks(n,(1<<n)-1,'T')
 act=ranks(n,(1<<n)-1,'TC')
 assert local[:n]==list(range(1,n+1))
 assert local[n:]==[n,n]
 assert macro==[1]*(n+2)
 assert act[:n]==list(range(1,n+1)),(n,act)
 row={'n':n,'local_rank':local,'macro_rank':macro,'new_contact_rank':act}
 data.append(row)
 print('PASS',n,'local',local[:min(n+1,5)],'macro',macro[:3],'new contact',act[:min(n+1,5)],flush=True)
out={'regimes':data,'count':len(data),
 'meaning':'20 independent finite representing contexts, rank of physically accessible distinction algebra; P0 ontology NOT generated',
 'source_priority':'Tuva operational response quotients, Kaja endogenous probes, Martin active individuation'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
print('PASS 20 independent finite scale regimes n2..21; fixed macro cut hides differences until a new contact exists')
