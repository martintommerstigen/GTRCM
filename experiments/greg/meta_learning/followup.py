"""Follow-up after registered experiment: can noise masquerade as changing relation?
New test: keep relation +1, only change noise magnitude; also unseen slope=0.5.
No pass threshold post-hoc. Equal history, six seeds; report all comparisons.
"""
import numpy as np,json
from meta_mobility import Bank,histories
def run(seed,kind):
    rng=np.random.default_rng(seed); slopes=histories(rng)
    n=600;x=rng.normal(size=n)
    sigmas={"steady_low":.12,"steady_high":.6,"steady_outlier":.12,"unseen_half":.12}
    y=(.5 if kind=="unseen_half" else 1.)*x+rng.normal(0,sigmas[kind],n)
    if kind=="steady_outlier":
        y[::13]+=rng.normal(0,2.,len(y[::13]))
    b=Bank(); e=[]; old=[]; r=[]; noise=[]
    for i,(a,z) in enumerate(zip(x,y)):
        v=slopes*a
        e.append((b.predict(i,v)-z)**2);old.append((v[0]-z)**2)
        b.observe(i,z);r.append(b.mobility);noise.append(float(b.w@b.sigma))
    return [float(np.mean(q)) for q in [e,old,r[100:],noise[100:]]]
kinds=["steady_low","steady_high","steady_outlier","unseen_half"]
print(json.dumps({k:dict(zip(["meta_mse","old_mse","mobility","noise"],np.mean([run(s,k) for s in range(6)],axis=0))) for k in kinds},indent=2))
