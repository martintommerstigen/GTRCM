"""Stress local mobility with changing noise vs reversed relation.
Same exposure/no label to bank. Explicit negative control for a causal
interpretation of mobility: observation reliability itself can change.
"""
import json,numpy as np
from ordered_relations import OrderedBank
def run(s,kind):
    rng=np.random.default_rng(s);n=1000
    a=rng.normal(size=n);z=rng.normal(size=n); sign=np.ones(n);sigma=np.full(n,.15)
    if kind=='reverse':sign[400:700]=-1
    if kind=='noise':sigma[400:700]=2.
    b=sign*a+sigma*z
    model=OrderedBank();m=[];c=[]
    for i in range(n):
        model.contact('a',i,[a[i]]);model.contact('b',i,[b[i]])
        e=model.edges.get(('a','b'))
        c.append(0 if e is None else float(e.C[0,0]))
        m.append(0 if e is None else e.mobility)
    windows=[slice(150,400),slice(400,500),slice(600,700),slice(850,1000)]
    return {f'phase{j}':dict(mobility=float(np.mean(m[w])),relation=float(np.mean(c[w]))) for j,w in enumerate(windows)}
if __name__=='__main__':
    modes=['steady','reverse','noise'];r={k:[run(s,k) for s in range(800,806)] for k in modes}
    print(json.dumps({k:{p:{f:float(np.mean([v[p][f] for v in rs])) for f in rs[0][p]} for p in rs[0]} for k,rs in r.items()},indent=2))
