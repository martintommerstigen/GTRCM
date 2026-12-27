"""A new failure to seek: pairwise sensitivity cannot represent contextual XOR.
All distinct source pairs can form a bounded composite via a fixed exploratory
bilinear representation (not a GTRCM law). No target/semantic labels, no reward.
Composite updates must use two new source receipts; no repeats of held context.
"""
import numpy as np,json
from ordered_relations import OrderedBank
class CompositeBank(OrderedBank):
    def __init__(self):
        super().__init__(max_sources=12,max_dim=320);self.orig={};self.cursors={};self.composite_ids={}
    def receive(self,k,i,v):
        if k in self.orig and i<=self.orig[k][0]:return False
        self.contact(k,i,v);self.orig[k]=(i,self.sources[k].last.copy())
        for j,(other_id,w) in self.orig.items():
            if j==k:continue
            a,b=sorted((j,k));ia,x=self.orig[a];ib,y=self.orig[b]
            pair=(a,b);last=self.cursors.get(pair)
            if last is None:
                self.cursors[pair]=(ia,ib);continue
            if ia<=last[0] or ib<=last[1]:continue
            self.cursors[pair]=(ia,ib)
            if x.size*y.size>self.max_dim:continue
            ident=self.composite_ids.get(pair,0)+1;self.composite_ids[pair]=ident
            self.contact(a+'*'+b,ident,np.outer(x,y).ravel())
def run(s):
    rng=np.random.default_rng(s);n=1000
    A=rng.choice([-1.,1.],n);C=rng.choice([-1.,1.],n);B=A*C+rng.normal(0,.15,n)
    P=OrderedBank();M=CompositeBank();Y=CompositeBank();perm=rng.permutation(750)
    for i in range(750):
        for k,v in [('a',A[i]),('c',C[i]),('b',B[i])]:
            P.contact(k,i,[v]);M.receive(k,i,[v]);Y.receive(k,i,[C[perm[i]] if k=='c' else v])
    # External probe only: B not pre-designated in the learner; all original
    # pairs and compositions were produced symmetrically from actual contacts.
    def corr(x,y):return float(np.corrcoef(x,y)[0,1])
    def signal(bank,k,x):
        return np.array([bank.map(k,'b',[v])[0] for v in x])
    b=B[750:];a=A[750:];c=C[750:]
    # Single pair projections in XOR have near-zero heldout relationship.
    pair=max(abs(corr(signal(P,'a',a),b)),abs(corr(signal(P,'c',c),b)))
    real=signal(M,'a*c',a*c);yoke=signal(Y,'a*c',a*c)
    e=M.edges['a*c','b'];f=Y.edges['a*c','b']
    return dict(pair_abs_corr=pair,composite_corr=corr(real,b),composite_strength=float(abs(e.C[0,0])),
                yoked_corr=corr(yoke,b),yoked_strength=float(abs(f.C[0,0])))
if __name__=='__main__':
    # Prespecified new seeds: pair corr<.2, actual composite corr>.8 and
    # actual strength>4*yoked in >=4/6. A direction may correlate by accident
    # when its amplitude is tiny, so require the strength control.
    q=CompositeBank();q.receive('a',0,[1.]);old=q.orig['a'][1].copy();assert q.receive('a',0,[2.]) is False and np.array_equal(old,q.orig['a'][1])
    r=[run(s) for s in range(710,716)]
    n=sum(x['pair_abs_corr']<.2 and x['composite_corr']>.8 and x['composite_strength']>4*x['yoked_strength'] for x in r)
    print(json.dumps(dict(aggregate={k:float(np.mean([x[k] for x in r])) for k in r[0]},criteria_pass=n>=4,count=n),indent=2))
