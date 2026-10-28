#!/usr/bin/env python3
from itertools import product
from collections import defaultdict
import json
from pathlib import Path
X=list(product((0,1),repeat=3))
def T(x):return (x[1],x[2],x[0])
def C(x):return (x[0]^x[1],x[1],x[2])
def fsmall(x):return x[0]
def fmacro(x):return x[0]^x[1]^x[2]
def signatures(f,actions,depth):
    words=[()]
    for k in range(depth):
        words += [w+(a,) for w in list(words) if len(w)==k for a in actions]
    def evaluate(x,w):
        for a in w:x=(T if a=='T' else C)(x)
        return f(x)
    return {x:tuple(evaluate(x,w) for w in words) for x in X}
def classes(f,actions,k):
    sig=signatures(f,actions,k)
    return len(set(sig.values()))
report={}
for name,f in [('local',fsmall),('macro',fmacro)]:
    for actions in [('T',),('T','C')]:
        report[name+'_'+''.join(actions)]=[classes(f,actions,k) for k in range(5)]
print(report,flush=True)
assert report['local_T'][:4]==[2,4,8,8]
assert report['macro_T']==[2,2,2,2,2]
assert report['macro_TC'][0]==2 and report['macro_TC'][2]>=4
# Exact physical source+meter reversible gates: mutually perturb active sources.
def A(z):
    x,y,a,b=z
    return a,y,x^a,b
def Ai(z):
    x,y,a,b=z
    return x^a,y,x,b
def B(z):
    x,y,a,b=z
    return x,b,a,y^b^x
def Bi(z):
    x,y,a,b=z
    return x,b^x^y,a,y
for z in product((0,1),repeat=4):
    assert Ai(A(z))==z
    assert Bi(B(z))==z
report['gate_inverses']=32
records=[]
for x,y in product((0,1),repeat=2):
    z=(x,y,0,0)
    AB=B(A(z));BA=A(B(z))
    records.append({'source':(x,y),'A_then_B':AB,'B_then_A':BA})
    assert AB[:2]==BA[:2]==(0,0)
    assert AB[2]==BA[2]==x
    assert AB[3]==y and BA[3]==(x^y)
report['physically_distinct_protocols']=records
assert sum(p['A_then_B']!=p['B_then_A'] for p in records)==2
report['status']='REP/DER/DEM/NEG: not emergence of real physics'
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2))
print('PASS context-closure refinement and 32 full reversible micro-event inverses; 2 real order-sensitive protocols',flush=True)
