"""Follow-on after noise test: not only the relation, also the source's
normalization may have local history-dependent mobility. This applies only
to an additional proposed channel, never the old live field projection.
"""
import numpy as np,json
from local_relations import Source,Edge
from ordered_relations import OrderedBank
class AdaptiveSource(Source):
    def __init__(self,n):
        super().__init__(n);self.fm=np.zeros(n);self.fv=np.ones(n);self.eta=np.full(n,.005)
    def receive(self,ident,x):
        if self.ident is not None and ident<=self.ident:return False
        x=np.array(x,float)
        if x.shape!=(self.n,) or not np.isfinite(x).all():raise ValueError("source")
        self.ident=ident;self.count+=1
        dd=x-self.mu; self.last=np.clip(dd/np.sqrt(self.var+1e-6),-4,4)
        b=max(.04,1/min(self.count,200));fd=x-self.fm
        self.fm+=b*fd; self.fv=(1-b)*self.fv+b*fd*(x-self.fm)
        ratio=np.log((self.fv+1e-6)/(self.var+1e-6))**2+(self.fm-self.mu)**2/(self.var+1e-6)
        self.eta=.005+.035*ratio/(1+ratio)
        if self.count<=32:self.eta[:]=1/self.count
        self.mu+=self.eta*dd;self.var=(1-self.eta)*self.var+self.eta*dd*(x-self.mu)
        return True
class NormBank(OrderedBank):
    def contact(self,k,i,x):
        if k not in self.sources:
            if len(self.sources)>=self.max_sources or not 0<len(x)<=self.max_dim:raise ValueError("capacity")
            self.sources[k]=AdaptiveSource(len(x))
        return super().contact(k,i,x)
def run(s,kind,cls):
    rng=np.random.default_rng(s);n=1000
    a=rng.normal(size=n);z=rng.normal(size=n);sgn=np.ones(n);sigma=np.full(n,.15)
    if kind=='reverse':sgn[400:700]=-1
    if kind=='noise':sigma[400:700]=2.
    model=cls();v=[];mob=[]
    for i in range(n):
        model.contact('a',i,[a[i]]);model.contact('b',i,[sgn[i]*a[i]+sigma[i]*z[i]])
        e=model.edges.get(('a','b'));v.append(0 if e is None else float(e.C[0,0]));mob.append(0 if e is None else e.mobility)
    x=np.array(v)
    return dict(initial=float(np.mean(x[150:400])),during=float(np.mean(x[600:700])),late=float(np.mean(x[850:1000])),stable_error=float(np.mean((x[150:400]-1)**2)),recovery_error=float(np.mean((x[850:1000]-1)**2)))
if __name__=='__main__':
    # New seeds. Predefined broad checks: noise recovery error lower than
    # original in >=4/6, stable error no more than 1.5x original averaged;
    # reverse learned negative relation by end of shift in >=5/6.
    r={k:{name:[run(s,k,cls) for s in range(900,906)] for name,cls in [('old',OrderedBank),('local',NormBank)]} for k in ['steady','noise','reverse']}
    x=sum(a['recovery_error']<b['recovery_error'] for a,b in zip(r['noise']['local'],r['noise']['old']))
    y=sum(a['during']<-.6 for a in r['reverse']['local'])
    avg={k:{name:{f:float(np.mean([v[f] for v in vs])) for f in vs[0]} for name,vs in rs.items()} for k,rs in r.items()}
    print(json.dumps(dict(aggregate=avg,better_recovery=x,reverse_preserved=y,criteria_pass=x>=4 and y>=5 and avg['steady']['local']['stable_error']<=1.5*avg['steady']['old']['stable_error']),indent=2))
