"""Fourth pass, after robust mobility. Can an additional actual sensed difference
become predictive, rather than only selecting old models? New seeds 200..205.
A/B/A, B is a novel relation. Compare adaptive candidate with real z vs yoked
z and x-only learning, and original 3-model robust bank. Stationary A+noise
control. Pre-registered: B MSE real z less than half of yoked and x-only; learned
bank not >20% worse than old in stationary control. All observations after
predictions. No labels, no action. RLS factor is engineered, not learned.
"""
import numpy as np,json
from meta_mobility import Bank,histories
from robust import RobustBank
class RLS:
    def __init__(self,d):self.w=np.zeros(d);self.P=np.eye(d)*5
    def predict(self,x):return self.w@x
    def observe(self,x,y):
        u=self.P@x; g=u/(.98+x@u)
        self.w+=g*(y-self.w@x); self.P=(self.P-np.outer(g,u))/.98
class Four(RobustBank):
    def __init__(self):Bank.__init__(self,sigmas=(.08,.15,.3,.6,1.2),k=4)
def run(seed,kind):
    rng=np.random.default_rng(seed); slopes=histories(rng)
    n=600;x=rng.normal(size=n);z=rng.normal(size=n);y=x+rng.normal(0,.12,n)
    if kind=="new": y[200:400]+=-.5*x[200:400]+.8*z[200:400]
    else:y+=rng.normal(0,.6,n)
    yoked=rng.permutation(z)
    sources={"real":np.c_[x,z],"yoked":np.c_[x,yoked],"x_only":x[:,None]}
    b={k:Four() for k in sources}; b["old"]=RobustBank()
    learn={k:RLS(v.shape[1]) for k,v in sources.items()}
    e={k:[] for k in b}; activation={k:[] for k in sources}
    for i,(a,target) in enumerate(zip(x,y)):
        # Neither event number nor latent regime is a feature.
        v=slopes*a
        for k,bank in b.items():
            inputs=v if k=="old" else np.r_[v,learn[k].predict(sources[k][i])]
            e[k].append((bank.predict(i,inputs)-target)**2)
            bank.observe(i,target)
            if k!="old":
                activation[k].append(float(bank.w@bank.p[:,-1]))
                learn[k].observe(sources[k][i],target)
    return dict(mse={k:float(np.mean(v[200:400] if kind=="new" else v)) for k,v in e.items()},
                active={k:float(np.mean(v[200:400] if kind=="new" else v)) for k,v in activation.items()})
results={k:[run(s,k) for s in range(200,206)] for k in ("new","stationary")}
agg={k:{f:{a:float(np.mean([r[f][a] for r in rs])) for a in rs[0][f]} for f in ("mse","active")} for k,rs in results.items()}
m=agg["new"]["mse"];n=agg["stationary"]["mse"]
criteria=m["real"]<.5*min(m["yoked"],m["x_only"]) and n["real"]<1.2*n["old"]
print(json.dumps(dict(aggregate=agg,criteria_pass=criteria),indent=2))
