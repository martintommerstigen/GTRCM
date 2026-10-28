#!/usr/bin/env python3
from itertools import product
from pathlib import Path
import json
def step(x,t):
 y=list(x)
 for i in range(t%2,8,2):
  j=(i+1)%8
  y[i],y[j]=y[j],y[i]
 return tuple(y)
seen=[0]*5
for x in product((0,1),repeat=8):
 z=list(x);z[4]^=1;z=tuple(z)
 for t in range(5):
  seen[t]+=int(x[0]!=z[0])
  x=step(x,t);z=step(z,t)
assert seen==[0,0,0,0,256]
for t in range(2):
 for x in product((0,1),repeat=8):
  assert step(step(x,t),t)==x
p=Path(__file__).with_suffix('.json')
p.write_text(json.dumps(dict(probe_node=0,source_node=4,local_layer_detection=seen,fully_reversible_states=512)))
print('PASS 256 source pairs and 512 local reversible interaction controls; visible only at causal depth 4')
