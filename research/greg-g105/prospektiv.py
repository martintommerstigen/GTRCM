"""G105 follow-up: previously made predictions, scored against observed voice.
Group by trial before aggregating. Read and verify fixed generations only."""
import numpy as np
import json
from proeve import read
PAIRS=[
('g-9719451-a6663927e7784ecdac91c6ba39e3a5f6','dc1fd0147abe1669cf5ace1a69741a9b4ef1685196789dc952f34ebcd39a3305'),
('g-9749446-f09da8d3475140a4b8d5b7c2823fceec','5c5468fce71161e6a70f942c6b121ff5923ca048e4f7db850d9c465559502f35'),
('g-9779452-b14c141561a14808b7b7a093225373d0','3e1f741d824a21cdc3f1b76878ed6886f9a0c39aa18729eb33bee92553f231ff')]
if __name__=='__main__':
    for ident,digest in PAIRS:
        r=read(ident,digest);s=r['g94'];a=np.asarray(s['evals'],float)
        print(ident,'gyldig_w',r['gyldig_w'],'published',s['local_influence']['published'])
        for j in (0,1):
            a0=a[:,j];v=np.isfinite(a0).all(axis=2);rows=a0[v]
            trials=np.array([row[m].mean(axis=0) for row,m in zip(a0,v) if m.any()])
            f=a0[:,0];f=f[np.isfinite(f).all(axis=1)]
            print(('hearing','voice')[j],json.dumps(dict(trials=len(trials),cells=len(rows),cell_means=rows.mean(axis=0).round(6).tolist(),trial_means=trials.mean(axis=0).round(6).tolist(),joint_wins_base=int((trials[:,0]<trials[:,2]).sum()),joint_loses_base=int((trials[:,0]>trials[:,2]).sum()),firstrow_n=len(f),firstrow_means=f.mean(axis=0).round(6).tolist() if len(f) else None)))
