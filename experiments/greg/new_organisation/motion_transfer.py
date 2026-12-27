"""A6.5: learn local motion transitions from completed earlier roll paths."""
import json
from itertools import product
import numpy as np
from shadow6 import snapshot, initialize

MODES=('none','last','learned','yoked')


def terrain(m):
    last=np.full((25,22),np.nan)
    now=last.copy()
    for q,t in m.traces.items():
        x,z=map(int,q.split(','))
        last[x,z]=t.start
        now[x,z]=m.relaxed.predict(q,m.bound(t.total),t.step)
    return last,now


def features(grids, pos, previous, with_shape):
    # Reusable local interpolation geometry, no gradient or dynamics given.
    base=np.column_stack((np.ones(len(pos)),previous))
    if not with_shape:
        return base
    ij=np.floor(pos).astype(int)
    part=pos-ij
    heights=[];known=[]
    n=np.arange(len(pos))
    for u,v in product((-1,0,1),repeat=2):
        total=np.zeros(len(pos));complete=np.ones(len(pos),bool)
        for dx,dz in product((0,1),repeat=2):
            w=(part[:,0] if dx else 1-part[:,0])*(part[:,1] if dz else 1-part[:,1])
            x=np.clip(ij[:,0]+u+dx,0,24)
            z=np.clip(ij[:,1]+v+dz,0,21)
            h=grids[n,x,z]
            complete &= np.isfinite(h) | (w==0)
            total+=w*np.nan_to_num(h,nan=0.0)
        heights.append(total);known.append(complete)
    heights=np.array(heights).T;known=np.array(known).T
    good=known & known[:,4:5]
    val=np.where(good,(heights-heights[:,4:5])/12,0)
    return np.column_stack((base,val,good))


class Fit:
    def __init__(self,d):
        self.xx=np.zeros((d,d));self.xy=np.zeros((d,2))
        self.n=0
    def add(self,x,y):
        self.xx+=x.T@x;self.xy+=x.T@y;self.n+=len(y)
    def weight(self):
        penalty=.1*np.eye(len(self.xx));penalty[0,0]=0
        return np.linalg.solve(self.xx+penalty,self.xy)


def repeat(grid,n):
    return np.broadcast_to(grid,(n,25,22))


def run(rows, artifact=None, train_only=False):
    if len(rows)<13000 or (not train_only and len(rows)<=13000):
        raise ValueError('training/test segment no longer available; retain existing artifact')
    m=initialize(rows)
    model={k:[Fit(3 if k=='none' else 21) for _ in range(2)] for k in MODES}
    rng=np.random.default_rng(65)
    max_norm=0.;min_norm=np.inf;max_steps=0
    ntrain=0;ntest=0
    test=[]
    for i,r in enumerate(rows[5100:],5100):
        if train_only and i>=13000:
            break
        training=i<13000 and r['x']<=13
        testing=i>=13000 and r['x']>=18
        if r['kind']=='roll' and (training or testing):
            raw,estimated=terrain(m)
            path=np.array(r['path'],float)
            direction=np.array([r['dx'],r['dz']],float)
            direction/=np.linalg.norm(direction)
            if training:
                ntrain+=1
                if len(path)>1:
                    d=np.diff(path,axis=0)
                    norm=np.linalg.norm(d,axis=1)
                    max_norm=max(max_norm,float(max(norm)))
                    min_norm=min(min_norm,float(min(norm)))
                    max_steps=max(max_steps,len(d))
                    prev=np.vstack((direction,d[:-1]))
                    shifted=np.roll(estimated,tuple(rng.integers(3,19,size=2)),axis=(0,1))
                    for k,grid in [('none',raw),('last',raw),('learned',estimated),('yoked',shifted)]:
                        x=features(repeat(grid,len(d)),path[:-1],prev,k!='none')
                        model[k][0].add(x[:1],d[:1])
                        model[k][1].add(x[1:],d[1:])
            else:
                ntest+=1
                test.append((path,direction,raw,estimated,r['value'],
                             (r['x'],r['z']), (r['dx'],r['dz'])))
        m.consume(r)
    w={k:[f.weight() for f in fits] for k,fits in model.items()}
    if artifact is not None:
        artifact.update(schema=1, weights={k:[v.tolist() for v in vv] for k,vv in w.items()},
                        min_step=min_norm,max_step=max_norm,max_steps=max_steps,train=ntrain,
                        train_end_at=rows[12999]['at'],
                        sufficient=[dict(xx=f.xx.tolist(),xy=f.xy.tolist(),n=f.n) for f in model['learned']])
    if train_only:
        return artifact
    result={'train':ntrain,'test':ntest,'steps':model['none'][1].n,
            'max_steps':max_steps,'min_step':min_norm,'max_step':max_norm,'scores':{}}
    origin=np.array([r[5] for r in test],float)
    direction=np.array([r[1] for r in test])
    dxy=np.array([r[6] for r in test])
    truth=np.array([r[4] for r in test])
    for k in MODES:
        which=2 if k in ('none','last') else 3
        grids=np.array([r[which] for r in test])
        one_abs=0.;one_count=0
        first_abs=0.;first_n=0
        for r,grid in zip(test,grids):
            path,direction_one=r[:2]
            d=np.diff(path,axis=0)
            if not len(d):continue
            prev=np.vstack((direction_one,d[:-1]))
            x=features(repeat(grid,len(d)),path[:-1],prev,k!='none')
            pred=np.vstack((x[:1]@w[k][0],x[1:]@w[k][1]))
            # Account for physical boundary before comparing the step.
            pred=np.clip(path[:-1]+pred,[0,0],[24,21])-path[:-1]
            first_abs+=float(np.abs(pred[0]-d[0]).sum());first_n+=2
            one_abs+=float(np.abs(pred-d).sum());one_count+=2*len(d)
        pos=origin.copy();prev=direction.copy();active=np.ones(len(pos),bool)
        executed=np.zeros(len(pos),int)
        for t in range(max_steps):
            f=features(grids,pos,prev,k!='none')
            pred=f@w[k][int(t>0)]
            norm=np.linalg.norm(pred,axis=1)
            pred*=np.minimum(1,max_norm/np.maximum(norm,1e-12))[:,None]
            dest=np.clip(pos+pred,[0,0],[24,21])
            delta=dest-pos
            active &= np.linalg.norm(delta,axis=1)>=min_norm
            executed+=active
            prev=np.where(active[:,None],delta,0)
            pos+=prev
        value=np.clip(np.sum((np.rint(pos)-origin)*dxy,axis=1),-8,8)
        endpoints=np.array([r[0][-1] for r in test])
        result['scores'][k]=dict(step_mae=one_abs/one_count,first_mae=first_abs/first_n,
                                  endpoint_mae=float(np.abs(pos-endpoints).mean()),
                                  value_mae=float(np.abs(value-truth).mean()),
                                  max_horizon=int(np.sum(executed==max_steps)))
    return result


if __name__=='__main__':
    print(json.dumps(run(snapshot()),sort_keys=True))
