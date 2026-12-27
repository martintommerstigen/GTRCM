"""Revision after negative noise test. Student-t and wider noise hypotheses.
Criterion on NEW seeds 100..105: lower false mobility and MSE under stationary
high noise and outliers vs original bank, retain >50% improvement vs old in slow
A/B/A and mobility direction >=4/6. No changes to history models or inputs.
"""
import numpy as np,json
from meta_mobility import Bank,histories
class RobustBank(Bank):
    def __init__(self): super().__init__(sigmas=(.08,.15,.3,.6,1.2))
    def observe(self,event,y):
        if self.pending is None or self.pending[0]!=event:return False
        if y is not None and not np.isfinite(y):raise ValueError("nonfinite")
        _,a,w,p=self.pending;self.pending=None;self.last=event
        if y is None:return False
        z=(y-a[None,:])/self.sigma[:,None]
        ll=-2.5*np.log1p(z*z/4)-np.log(self.sigma[:,None])
        log=np.log(w[:,None])+np.log(np.maximum(p,1e-300))+ll
        joint=np.exp(log-log.max());joint/=joint.sum()
        self.w=joint.sum(1)
        self.p=np.divide(joint,self.w[:,None],out=p.copy(),where=self.w[:,None]>0)
        return True

def test(seed,kind):
    rng=np.random.default_rng(seed); slopes=histories(rng);n=600
    signs=np.ones(n); noise=.12
    if kind=="slow":signs[200:400]=-1
    if kind=="fast":
        i=0;s=1.
        while i<n:
            m=int(rng.integers(5,11)); signs[i:i+m]=s; i+=m;s=-s
    if kind=="high":noise=.6
    x=rng.normal(size=n);y=signs*x+rng.normal(0,noise,n)
    if kind=="outlier":y[::13]+=rng.normal(0,2.,len(y[::13]))
    if kind=="unseen":y=.5*x+(y-x)
    b={"original":Bank(),"robust":RobustBank()}
    e={k:[] for k in (*b,"old")}; m={k:[] for k in b}
    for i,(a,z) in enumerate(zip(x,y)):
        v=slopes*a
        e["old"].append((v[0]-z)**2)
        for key,bank in b.items():
            e[key].append((bank.predict(i,v)-z)**2);bank.observe(i,z);m[key].append(bank.mobility)
    return dict(mse={k:float(np.mean(v)) for k,v in e.items()},mobility={k:float(np.mean(v[100:])) for k,v in m.items()})
if __name__=="__main__":
    seeds=range(100,106); kinds=("slow","fast","high","outlier","unseen")
    allr={k:[test(s,k) for s in seeds] for k in kinds}
    agg={k:{f:{a:float(np.mean([r[f][a] for r in rs])) for a in rs[0][f]} for f in ("mse","mobility")} for k,rs in allr.items()}
    improvement=1-agg["slow"]["mse"]["robust"]/agg["slow"]["mse"]["old"]
    direction=sum(f["mobility"]["robust"]>s["mobility"]["robust"] for f,s in zip(allr["fast"],allr["slow"]))
    noise_pass=all(agg[k][f]["robust"]<agg[k][f]["original"] for k in ("high","outlier") for f in ("mse","mobility"))
    print(json.dumps(dict(aggregate=agg,improvement=improvement,direction=direction,noise_pass=noise_pass,criteria_pass=noise_pass and improvement>.5 and direction>=4),indent=2))
