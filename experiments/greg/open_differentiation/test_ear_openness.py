"""Real Greg extractor vs an additional open raw frame path; synthetic waveform.
No music, playback or real audio used. Unlabelled other sensor is a numerical
relation in this experiment; latent direction only used in held-out evaluation.
"""
import sys,pathlib,numpy as np,json
from ordered_relations import OrderedBank
sys.path.insert(0,str(pathlib.Path.home()/'.local/share/greg-omen/2026-12-10-live/group-monsterbro'))
import greg_felt_hoere as H
def run(s):
    rng=np.random.default_rng(s);n=700
    z=rng.choice([-1.,1.],n);base=rng.normal(0,1,H.BLOKK)+np.linspace(-1,1,H.BLOKK)
    raw0=base+rng.normal(0,.18,(n,H.BLOKK));raw=np.array([a if v>0 else a[::-1] for a,v in zip(raw0,z)])
    f=H._rader(raw);f0=H._rader(raw0);assert np.max(abs(f-f0))<1e-10
    b=rng.normal(size=6);other=z[:,None]*b+rng.normal(0,.35,(n,6))
    perm=rng.permutation(500)
    results={}
    for kind,x in [('raw',raw),('fixed',f)]:
        for condition in ('contingent','yoked'):
            model=OrderedBank()
            for i in range(500):
                model.contact('ear',i,x[i]);model.contact('other',i,other[i if condition=='contingent' else perm[i]])
            p=np.array([model.map('ear','other',a) for a in x[500:]])
            y=np.array([model.sources['other'].project(a) for a in other[500:]])
            e=model.edges[('ear','other')]
            results[kind+'_'+condition]=dict(paired=float(np.mean(np.sum(p*y,axis=1))),strength=float(np.linalg.norm(e.C)),corr=float(np.sum(p*y)/np.sqrt(np.sum(p*p)*np.sum(y*y)+1e-12)))
    return results
if __name__=='__main__':
    # New seeds; preregistered criterion: raw/contingent paired transfer and
    # strength both exceed raw/yoked and fixed/contingent in at least 5/6.
    r=[run(s) for s in range(400,406)]
    k=sum(all(x['raw_contingent'][f]>max(x['raw_yoked'][f],x['fixed_contingent'][f]) for f in ('paired','strength')) for x in r)
    print(json.dumps(dict(results={a:{f:float(np.mean([x[a][f] for x in r])) for f in r[0][a]} for a in r[0]},criteria_pass=k>=5,count=k),indent=2))
