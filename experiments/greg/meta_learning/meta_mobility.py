"""Synthetic preregistered test: historical models with learned operative mobility.
No Greg input, action, reward, or persistent raw examples. Python 3 + NumPy.
"""
import json
import numpy as np

class Bank:
    def __init__(self, rhos=(0,.005,.025,.1,.35), sigmas=(.08,.15,.3), share=.005, k=3):
        self.rho=np.repeat(rhos,len(sigmas))
        self.sigma=np.tile(sigmas,len(rhos))
        self.k=k; self.share=share
        self.w=np.ones(len(self.rho))/len(self.rho)
        self.p=np.ones((len(self.rho), k))/k
        self.last=-1; self.pending=None

    def predict(self, event, predictions):
        if self.pending is not None or event<=self.last:
            raise ValueError("overlapping or repeated encounter")
        a=np.asarray(predictions,dtype=float).copy()
        if a.shape!=(self.k,) or not np.isfinite(a).all():
            raise ValueError("invalid predictions")
        w=(1-self.share)*self.w+self.share/len(self.w)
        p=(1-self.rho[:,None])*self.p+self.rho[:,None]/self.k
        self.pending=(event,a,w,p)
        return float(w@(p@a))

    def observe(self,event,y):
        if self.pending is None or self.pending[0]!=event:
            return False
        if y is not None and not np.isfinite(y):
            raise ValueError("nonfinite observation")
        _,a,w,p=self.pending; self.pending=None; self.last=event
        if y is None: # unknown is not a contact with a known outcome
            return False
        ll=-.5*((y-a[None,:])/self.sigma[:,None])**2-np.log(self.sigma[:,None])
        # Log-stable joint Bayesian update, preserving only statistics.
        log=np.log(w[:,None])+np.log(np.maximum(p,1e-300))+ll
        joint=np.exp(log-log.max()); joint/=joint.sum()
        self.w=joint.sum(1)
        self.p=np.divide(joint,self.w[:,None],out=p.copy(),where=self.w[:,None]>0)
        return True

    def state(self):
        if self.pending is not None: raise ValueError("unresolved encounter")
        return dict(rho=self.rho.tolist(),sigma=self.sigma.tolist(),share=self.share,k=self.k,
                    w=self.w.tolist(),p=self.p.tolist(),last=self.last)

    @classmethod
    def restore(cls,s):
        b=cls(k=s["k"]); b.rho=np.array(s["rho"]); b.sigma=np.array(s["sigma"])
        b.share=s["share"]; b.w=np.array(s["w"]); b.p=np.array(s["p"]); b.last=s["last"]; return b

    @property
    def mobility(self): return float(self.w@self.rho)

def test():
    b=Bank(); c=Bank()
    pred=[-.5,.5,0.]
    assert b.predict(10,pred)==c.predict(10,pred)
    b.observe(10,-.6); c.observe(10,.6)
    assert b.predict(11,pred)!=c.predict(11,pred)
    before=b.state() if b.pending is None else None
    before=b.w.copy(),b.p.copy()
    assert not b.observe(11,None) and not b.observe(11,1.)
    assert np.array_equal(b.w,before[0]) and np.array_equal(b.p,before[1])
    r=Bank.restore(json.loads(json.dumps(b.state())))
    assert b.predict(12,pred)==r.predict(12,pred)
    b.observe(12,-.5); r.observe(12,-.5); assert b.state()==r.state()
    try: b.predict(12,pred)
    except ValueError: pass
    else: raise AssertionError("duplicate accepted")
    b=Bank(); a=[.3,.3,.3]; assert abs(b.predict(1,a)-.3)<1e-12
    b.observe(1,7)
    assert abs(b.predict(2,a)-.3)<1e-12
    return True

def histories(rng):
    models=[]
    for s in (1.,-1.):
        x=rng.normal(size=150); y=s*x+rng.normal(0,.12,len(x))
        models.append(float(x@y/(x@x)))
    return np.array([*models,0.])

def run(seed,kind):
    rng=np.random.default_rng(seed); slopes=histories(rng)
    n=600
    if kind=="slow":
        signs=np.repeat([1.,-1.,1.],200)
    else:
        signs=[]; s=1.
        while len(signs)<n:
            signs.extend([s]*int(rng.integers(5,11)));s=-s
        signs=np.array(signs[:n])
    x=rng.normal(size=n); y=signs*x+rng.normal(0,.12,n)
    banks={"meta":Bank(),"fixed_rho_0.02":Bank([.02]),"fixed_rho_0.2":Bank([.2])}
    err={k:[] for k in (*banks,"old","zero")}; mob=[]
    for i,(a,z) in enumerate(zip(x,y)):
        potential=slopes*a
        predictions={k:b.predict(i,potential) for k,b in banks.items()}
        predictions.update(old=potential[0],zero=0.)
        for k,m in predictions.items():err[k].append((m-z)**2)
        for b in banks.values(): b.observe(i,z)
        mob.append(banks["meta"].mobility)
    return dict(seed=seed,kind=kind,mse={k:float(np.mean(v)) for k,v in err.items()},mobility=float(np.mean(mob[100:])))

if __name__=="__main__":
    assert test()
    results=[run(s,k) for s in range(6) for k in ("slow","fast")]
    slow=results[::2]; fast=results[1::2]
    improve=1-sum(r["mse"]["meta"] for r in slow)/sum(r["mse"]["old"] for r in slow)
    direction=sum(f["mobility"]>s["mobility"] for f,s in zip(fast,slow))
    avg=lambda rs:{k:float(np.mean([r["mse"][k] for r in rs])) for k in rs[0]["mse"]}
    print(json.dumps(dict(unit_test=True, slow_mse=avg(slow),fast_mse=avg(fast), slow_mobility=float(np.mean([r["mobility"] for r in slow])),fast_mobility=float(np.mean([r["mobility"] for r in fast])),improvement=improve,direction=direction,criteria_pass=bool(improve>.5 and direction>=4),results=results),indent=2))
