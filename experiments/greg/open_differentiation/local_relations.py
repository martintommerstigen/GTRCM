"""Dynamic local source relations. No designated output, action, reward or class.
Engineering model only; bounded number/dimension of sources. Each pair uses
unique receipts from BOTH sources; local history alters the coupling strength.
"""
import numpy as np,json
from itertools import combinations
class Source:
    def __init__(self,n):
        self.n=n; self.count=0; self.mu=np.zeros(n);self.var=np.ones(n);self.last=None;self.ident=None
    def receive(self,ident,x):
        if self.ident is not None and ident<=self.ident:return False
        x=np.array(x,float)
        if x.shape!=(self.n,) or not np.isfinite(x).all():raise ValueError("source")
        self.ident=ident;self.count+=1
        d=x-self.mu
        a=1/min(self.count,200)
        self.last=np.clip(d/np.sqrt(self.var+1e-6),-4,4)
        self.mu+=a*d;self.var=(1-a)*self.var+a*d*(x-self.mu)
        return True
    def project(self,x):
        return np.clip((np.array(x)-self.mu)/np.sqrt(self.var+1e-6),-4,4)
class Edge:
    def __init__(self,l,r,mode='adaptive'):
        self.C=np.zeros((l,r));self.fast=np.zeros_like(self.C);self.noise=1.
        self.count=0;self.mode=mode;self.last=(-1,-1);self.mobility=.003
    def observe(self,a,b,ids):
        if ids[0]<=self.last[0] or ids[1]<=self.last[1]:return False
        self.last=ids; self.count+=1
        z=np.outer(a,b);delta=z-self.fast
        beta=.04
        self.noise+=(.02)*(np.mean(delta**2)-self.noise)
        self.fast+=beta*delta
        disagreement=np.mean((self.fast-self.C)**2)
        scale=max(1e-9,self.noise*beta/(2-beta))
        ratio=disagreement/scale
        eta=.003+.037*ratio/(9+ratio)
        if self.mode=='slow':eta=.003
        if self.mode=='fast':eta=.04
        if self.count<=32:eta=1/self.count
        self.mobility=float(eta);self.C+=eta*(z-self.C)
        return True
class Bank:
    def __init__(self,mode='adaptive',max_sources=12,max_dim=320):
        self.sources={};self.edges={};self.mode=mode;self.max_sources=max_sources;self.max_dim=max_dim
    def contact(self,key,ident,x):
        if key not in self.sources:
            if len(self.sources)>=self.max_sources or not 0<len(x)<=self.max_dim:raise ValueError("capacity")
            self.sources[key]=Source(len(x))
        a=self.sources[key]
        if not a.receive(ident,x):return 0
        updates=0
        for other,b in self.sources.items():
            if other==key or b.last is None:continue
            k=tuple(sorted((key,other)));l,r=[self.sources[i] for i in k]
            e=self.edges.get(k)
            if e is None:
                self.edges[k]=Edge(l.n,r.n,self.mode)
                # Merely opening access cannot turn an old receipt into a new pair.
                self.edges[k].last=(l.ident,r.ident)
                continue
            if l.count<=32 or r.count<=32:continue
            updates+=e.observe(l.last,r.last,(l.ident,r.ident))
        return updates
    def direction(self,a,b):
        k=tuple(sorted((a,b)));e=self.edges[k]
        u,s,v=np.linalg.svd(e.C,full_matrices=False)
        return (u[:,0] if a==k[0] else v[0]),float(s[0])
    def map(self,a,b,values):
        k=tuple(sorted((a,b)));e=self.edges[k]
        return (e.C.T if a==k[0] else e.C)@self.sources[a].project(values)

def make(seed,n=600):
    rng=np.random.default_rng(seed); z=rng.choice([-1.,1.],n)
    base=rng.normal(size=64); base+=np.linspace(-1,1,64)
    A=np.array([base if s>0 else base[::-1] for s in z])+rng.normal(0,.25,(n,64))
    b=rng.normal(size=7);c=rng.normal(size=9)
    B=z[:,None]*b+rng.normal(0,.55,(n,7));C=z[:,None]*c+rng.normal(0,.55,(n,9))
    N=rng.normal(0,20,(n,11))
    return rng,z,A,B,C,N,base
def corr2(x,y):
    return float(np.corrcoef(x,y)[0,1]**2)
def run(seed):
    rng,z,A,B,C,N,base=make(seed,800); perm=rng.permutation(600);perm2=rng.permutation(300)+300
    banks={'true':Bank(),'yoked':Bank()}
    old_before=None
    for i in range(600):
        for name,bank in banks.items():
            bank.contact('a',i,A[i]);bank.contact('n',i,N[i])
            bank.contact('b',i,B[i if name=='true' else perm[i]])
            if i>=300:
                bank.contact('c',i,C[i if name=='true' else perm2[i-300]])
    ans={}
    for name,bank in banks.items():
        rs={}
        X=np.array([bank.sources['a'].project(x) for x in A[600:]])
        for k in ('b','c','n'):
            u,s=bank.direction('a',k)
            rs[k]=dict(corr2=corr2(X@u,z[600:]),norm=s,count=bank.edges[('a',k)].count)
        ans[name]=rs
    # Verify reversal invariance of squared FFT magnitude, no labels used to learn.
    assert np.max(abs(abs(np.fft.rfft(base))-abs(np.fft.rfft(base[::-1]))))<1e-12
    return ans
def mobility(seed):
    rng=np.random.default_rng(seed);n=1000;sign=np.ones(n);sign[400:700]=-1
    a=rng.normal(size=n);b=sign*a+rng.normal(0,.2,n)
    edges={k:Edge(1,1,k) for k in ('adaptive','slow','fast')}
    es={k:[] for k in edges};m=[]
    for i,(x,y) in enumerate(zip(a,b)):
        # x/y are simulated already locally normalized contacts, not labels.
        for k,e in edges.items():
            e.observe(np.array([x]),np.array([y]),(i,i));es[k].append((e.C[0,0]-sign[i])**2)
        m.append(edges['adaptive'].mobility)
    return dict(mse={k:dict(stable=float(np.mean(v[150:400])),shift=float(np.mean(v[400:500]+v[700:800]))) for k,v in es.items()},
                stable=float(np.mean(m[150:400])),shift=float(np.mean(m[400:500]+m[700:800])))
def test():
    b=Bank()
    for i in range(60):
        b.contact('fast',i,[i%3]);b.contact('slow',i//4,[i%5])
    # New source must not mutate old edge until an actual subsequent pair arrives.
    old=b.edges[('fast','slow')].C.copy()
    b.contact('new',1,[0,1]);assert np.array_equal(b.edges[('fast','slow')].C,old)
    count=b.edges[('fast','slow')].count
    assert b.contact('slow',14,[1])==0 and count==b.edges[('fast','slow')].count
    return True
if __name__=='__main__':
    assert test()
    r=[run(s) for s in range(6)]
    agg={k:{q:{z:float(np.mean([x[k][q][z] for x in r])) for z in ('corr2','norm','count')} for q in ('b','c','n')} for k in ('true','yoked')}
    success=sum(all(x['true'][q]['corr2']>.75 and x['true'][q]['norm']>2*x['yoked'][q]['norm'] for q in ('b','c')) for x in r)
    m=[mobility(s) for s in range(100,106)]
    avg={k:{x:float(np.mean([v['mse'][k][x] for v in m])) for x in ('stable','shift')} for k in ('adaptive','slow','fast')}
    direction=sum(x['shift']>x['stable'] for x in m)
    print(json.dumps(dict(results=agg,success=success,criterion_1=success>=4,local_mobility=dict(stable=float(np.mean([x['stable'] for x in m])),shift=float(np.mean([x['shift'] for x in m])),direction=direction,mse=avg,criterion=direction>=4 and avg['adaptive']['stable']<avg['fast']['stable'] and avg['adaptive']['shift']<avg['slow']['shift'])),indent=2))
