"""A6.7 continuing learning from actual successive room receipts.
No motor or active part is called. Save only two sufficient-statistic pairs.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory,mkstemp
import numpy as np

from motion_transfer import run,terrain,repeat,features,Fit
from motion_model import Motion
from shadow6 import Observer,snapshot,identity,canonical


class Continuing:
    def __init__(self,observer,artifact):
        self.observer=observer
        self.artifact=artifact
        if observer.cursor is None or artifact['train_end_at']>=observer.cursor[0]:
            raise ValueError('motion training must predate observer cursor')
        self.fits=[]
        for s in artifact['sufficient']:
            f=Fit(21)
            f.xx=np.array(s['xx'],float);f.xy=np.array(s['xy'],float);f.n=s['n']
            if f.xx.shape!=(21,21) or f.xy.shape!=(21,2) or not np.isfinite(f.xx).all() or not np.isfinite(f.xy).all():
                raise ValueError('sufficient state')
            self.fits.append(f)
        self.stats=Counter()

    def forecasts(self,grid,r):
        ground=[None if np.isnan(h) else float(h) for h in grid.T.ravel()]
        dynamic={**self.artifact,'weights':{**self.artifact['weights'],
                  'learned':[f.weight().tolist() for f in self.fits]}}
        args=(ground,r['x'],r['z'],r['dx'],r['dz'])
        return {k:Motion(a).forecast(*args) for k,a in
                [('frozen',self.artifact),('continuing',dynamic)]}

    def receive(self,r):
        # Need prior terrain state and generation continuity. No new vote
        # from an absent path, and no model learning from a duplicate.
        m=self.observer
        if identity(r)==m.cursor:
            return False
        if m.cursor is not None and r['at']<m.cursor[0]:
            raise ValueError('time')
        if r['kind']=='roll':
            self.stats['rolls']+=1
            if m.generation!=r['generation'] or not m.traces:
                self.stats['unknown']+=1
            else:
                _,grid=terrain(m)
                # Actual path and return are not read until after prediction.
                answers=self.forecasts(grid,r)
                path=np.array(r['path'],float)
                if (path.ndim!=2 or path.shape[1]!=2 or not len(path) or
                      not np.isfinite(path).all() or np.any(path<[0,0]) or np.any(path>[24,21])
                      or not np.array_equal(path[0],[r['x'],r['z']]) or
                      type(r['value']) is not int or not -8<=r['value']<=8):
                    raise ValueError('roll receipt')
                self.stats['compared']+=1
                for k,(_,_,value,_) in answers.items():
                    self.stats[k+'_abs_error']+=abs(value-r['value'])
                    self.stats[k+'_errors']+=int(value!=r['value'])
                if len(path)>1:
                    d=np.diff(path,axis=0)
                    direction=np.array([r['dx'],r['dz']],float)
                    direction/=np.linalg.norm(direction)
                    prev=np.vstack((direction,d[:-1]))
                    x=features(repeat(grid,len(d)),path[:-1],prev,True)
                    self.fits[0].add(x[:1],d[:1])
                    self.fits[1].add(x[1:],d[1:])
                    self.stats['learned_rolls']+=1
                    self.stats['learned_steps']+=len(d)
        return m.consume(r)

    def resume(self,rows):
        cur=self.observer.cursor
        ids=[identity(r) for r in rows]
        if cur in ids:
            start=ids.index(cur)+1
        else:
            if not rows or rows[-1]['at']<=cur[0]:
                raise ValueError('cursor missing')
            start=next(i for i,r in enumerate(rows) if r['at']>cur[0])
            self.observer.gap()
        for r in rows[start:]:
            self.receive(r)
        return len(rows)-start

    def state(self):
        return dict(schema=1,observer=self.observer.state(),artifact=self.artifact,
                    continuation=[dict(xx=f.xx.tolist(),xy=f.xy.tolist(),n=f.n) for f in self.fits],
                    stats=dict(self.stats))

    @classmethod
    def restore(cls,s):
        if s['schema']!=1:raise ValueError('schema')
        m=cls(Observer.restore(s['observer']),s['artifact'])
        for f,a in zip(m.fits,s['continuation'],strict=True):
            f.xx=np.array(a['xx'],float);f.xy=np.array(a['xy'],float);f.n=a['n']
            if f.xx.shape!=(21,21) or f.xy.shape!=(21,2) or not np.isfinite(f.xx).all() or not np.isfinite(f.xy).all():
                raise ValueError('continuation')
        m.stats=Counter(s['stats'])
        return m

    def save(self,path):
        s=self.state();b=canonical(dict(state=s,sha256=hashlib.sha256(canonical(s)).hexdigest()))
        fd,tmp=mkstemp(dir=path.parent,prefix='.a67-')
        try:
            with os.fdopen(fd,'wb') as f:
                f.write(b);f.flush();os.fsync(f.fileno())
            os.replace(tmp,path)
            d=os.open(path.parent,os.O_RDONLY)
            try:os.fsync(d)
            finally:os.close(d)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)

    @classmethod
    def load(cls,path):
        b=json.loads(path.read_bytes())
        if hashlib.sha256(canonical(b['state'])).hexdigest()!=b['sha256']:
            raise ValueError('checksum')
        return cls.restore(b['state'])


def main():
    local=Path(__file__).resolve().parent
    from motion_artifact import load as load_artifact, research_path
    parser=argparse.ArgumentParser()
    parser.add_argument('--artifact',type=Path)
    parser.add_argument('--observer',type=Path)
    parser.add_argument('--state',type=Path)
    args=parser.parse_args()
    generic=any(x is not None for x in (args.artifact,args.observer,args.state))
    if generic and any(x is None for x in (args.artifact,args.observer,args.state)):
        raise ValueError('provide artifact, observer and state together')
    cp=research_path(local,args.state) if generic else local/'A67_state.local.json'
    if generic:
        paths=[research_path(local,p) for p in (args.artifact,args.observer,args.state)]
        if len(set(paths))!=3:raise ValueError('distinct paths')
    rows=snapshot()
    if cp.exists():
        m=Continuing.load(cp)
        before=m.stats.copy()
        n=m.resume(rows)
        same=None
    elif generic:
        artifact=load_artifact(paths[0])
        start=Observer.load(paths[1])
        cutoff=artifact['train_end_at']
        if start.cursor[0]<=cutoff:
            i=next(i for i,r in enumerate(rows) if r['at']>cutoff)
            start.resume(rows[:i+1])
        m=Continuing(start,artifact)
        for f,w in zip(m.fits,artifact['weights']['learned'],strict=True):
            if np.max(abs(f.weight()-np.array(w)))>1e-8:raise ValueError('weights/statistics mismatch')
        before=Counter()
        n=m.resume(rows)
        same=None
    else:
        # A6.7.1: source log rotated; genuine old xx/xy cannot be recovered.
        # Preserve the learned weights, explicitly initialize a new prior.
        oldpath=local/'A6_motion_weights.local.json'
        old=json.loads(oldpath.read_bytes())
        if hashlib.sha256(canonical(old)).hexdigest()!='1a8c5acc32d49e49d949ea2462d88c555a38aaa069776e9cf2ccccb0f2f25346':
            raise ValueError('A6.6 weights changed')
        cutoff=oldpath.stat().st_mtime_ns
        artifact={**old,'train_end_at':cutoff,'prior':'isotropic pseudo-evidence, original xx/xy lost',
                  'sufficient':[]}
        xx=np.eye(21)*old['train']/21
        penalty=.1*np.eye(21);penalty[0,0]=0
        for w in old['weights']['learned']:
            xy=(xx+penalty)@np.array(w)
            artifact['sufficient'].append(dict(xx=xx.tolist(),xy=xy.tolist(),n=0))
        start=Observer.load(local/'A6_shadow_state.local.json')
        if start.cursor[0]<=cutoff:
            i=next(i for i,r in enumerate(rows) if r['at']>cutoff)
            start.resume(rows[:i+1])
        a=Continuing(start,artifact)
        for f,w in zip(a.fits,old['weights']['learned'],strict=True):
            assert np.max(abs(f.weight()-np.array(w)))<1e-12
        b=Continuing(Observer.restore(start.state()),artifact)
        cursor=next(i for i,r in enumerate(rows) if identity(r)==start.cursor)
        cut=cursor+1+(len(rows)-cursor-1)//2
        n=a.resume(rows)
        b.resume(rows[:cut])
        with TemporaryDirectory(prefix='a67-') as td:
            test=Path(td)/'state'
            b.save(test);b=Continuing.load(test);b.resume(rows)
            assert canonical(a.state())==canonical(b.state())
            before_replay=canonical(b.state())
            assert b.resume(rows)==0 and canonical(b.state())==before_replay
            content=json.loads(test.read_bytes());content['state']['schema']=9
            test.write_text(json.dumps(content))
            try:b.load(test)
            except ValueError:pass
            else:raise AssertionError('corrupt checkpoint')
        same=True;m=a;before=Counter()
    m.save(cp)
    stats=m.stats-before
    print(json.dumps(dict(receipts=n,delta=dict(stats),total=dict(m.stats),
                          mae={k:m.stats[k+'_abs_error']/m.stats['compared'] for k in
                               ('frozen','continuing')} if m.stats['compared'] else {},
                          checkpoint_identical=same,bytes=cp.stat().st_size),sort_keys=True))


if __name__=='__main__':
    main()
