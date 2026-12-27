"""New isolated, continuous physical software-world evaluation of learned motion."""
import argparse
import hashlib
import json
from pathlib import Path
from random import Random
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns
import numpy as np

from choose_probe import load_host
from motion_transfer import run, features
from motion_model import Motion
from shadow6 import snapshot, canonical
from revisit import DIRS


def numpy_reference(artifact,mode,ground,x,z,dx,dz):
    grid=np.array([np.nan if h is None else h for h in ground]).reshape(22,25).T[None,:,:]
    pos=np.array([[x,z]],float)
    prev=np.array([[dx,dz]],float);prev/=np.linalg.norm(prev)
    n=0
    for t in range(artifact['max_steps']):
        f=features(grid,pos,prev,mode!='none')
        p=f@np.array(artifact['weights'][mode][int(t>0)])
        length=np.linalg.norm(p)
        if length>artifact['max_step']:p*=artifact['max_step']/length
        dest=np.clip(pos+p,[0,0],[24,21])
        prev=dest-pos
        if np.linalg.norm(prev)<artifact['min_step']:break
        pos=dest;n+=1
    px,pz=pos[0]
    value=np.clip((round(px)-x)*dx+(round(pz)-z)*dz,-8,8)
    return float(px),float(pz),int(value),n


def verify(artifact):
    rng=Random(660)
    cases=0;dev=0.
    for _ in range(24):
        g=[rng.randrange(-12,13) if rng.random()>.1 else None for _ in range(550)]
        x,z=rng.randrange(25),rng.randrange(22)
        dx,dz=rng.choice(DIRS)
        for k in ('learned','none'):
            expected=numpy_reference(artifact,k,g,x,z,dx,dz)
            obtained=Motion(artifact,k).forecast(g,x,z,dx,dz)
            dev=max(dev,*[abs(a-b) for a,b in zip(expected,obtained)])
            cases+=1
    assert dev<1e-8
    return cases,dev


def challenge(host,artifact,seed):
    rng=Random(seed)
    models={k:Motion(artifact,k) for k in ('learned','none','yoked')}
    errors={k:[] for k in models}; endpoints={k:[] for k in models}
    durations=[]
    with TemporaryDirectory(prefix='a66-') as td:
        world=host(root=Path(td));ticket=0
        def ask(kind,x,z,d):
            nonlocal ticket
            ticket+=1
            return world.apply(0,ticket,1,kind,x,z,*d,'probe')
        def press():
            ask('press',rng.randrange(25),rng.randrange(22),rng.choice(DIRS))
        for _ in range(500):press()
        for _ in range(200):
            for _ in range(rng.randrange(4)):press()
            x,z=rng.randrange(25),rng.randrange(22);d=rng.choice(DIRS)
            g=list(world.height)
            shifted=np.roll(np.array(g).reshape(22,25),(7,11),axis=(0,1)).ravel().tolist()
            pre={}
            for k,model in models.items():
                t=perf_counter_ns()
                pre[k]=model.forecast(shifted if k=='yoked' else g,x,z,*d)
                if k=='learned':durations.append((perf_counter_ns()-t)/1e6)
            r=ask('roll',x,z,d)
            assert g==world.height
            for k,(px,pz,value,_) in pre.items():
                errors[k].append(abs(value-r['value']))
                endpoints[k].append((abs(px-r['path'][-1][0])+abs(pz-r['path'][-1][1]))/2)
        world.close()
    return dict(seed=seed,receipts=ticket,mae={k:sum(v)/len(v) for k,v in errors.items()},
                endpoint_mae={k:sum(v)/len(v) for k,v in endpoints.items()},
                ms_median=median(durations),ms_p95=sorted(durations)[189])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('host_file',type=Path)
    parser.add_argument('--artifact',type=Path)
    args=parser.parse_args()
    artifact={}
    historic=run(snapshot(),artifact)
    # No raw data or sensory history saved. Local research file only.
    if args.artifact is not None:
        from motion_artifact import save_new,research_path
        save_new(research_path(Path(__file__).resolve().parent,args.artifact),artifact)
    result=dict(historical=historic,weight_sha256=hashlib.sha256(canonical(artifact)).hexdigest(),
                reference=verify(artifact),challenge=[challenge(load_host(args.host_file),artifact,s) for s in range(300,303)])
    print(json.dumps(result,sort_keys=True))
