"""A6.4. Transfer learned press/look effects to later ball consequences.
Train/test chronological and spatial separation. No native roll() as predictor.
"""
import json
from collections import defaultdict
from itertools import product
import numpy as np

from shadow6 import snapshot, initialize


def geometry(x,z,dx,dz,radius):
    positions=[(x+u*dx-v*dz,z+u*dz+v*dx)
               for u,v in product(range(-radius,radius+1),repeat=2)]
    valid=[0<=a<25 and 0<=b<22 for a,b in positions]
    # Directional and lateral distance to physical boundary. Bounded scale.
    rays=[]
    for a,b in ((dx,dz),(-dx,-dz),(-dz,dx),(dz,-dx)):
        rays.append(sum(0<=x+i*a<25 and 0<=z+i*b<22 for i in range(1,6))/5)
    return positions, valid, [int(dx!=0 and dz!=0),*rays]


def encode(m,r,radius,updated,relative):
    x,z,dx,dz=[r[k] for k in ('x','z','dx','dz')]
    positions,valid,base=geometry(x,z,dx,dz,radius)
    values=[]
    for (a,b),valid_point in zip(positions,valid):
        q=m.key(a,b);t=m.traces.get(q) if valid_point else None
        if t is None:
            values.append(None)
        else:
            values.append(m.relaxed.predict(q,m.bound(t.total),t.step) if updated else t.start)
    center=values[len(values)//2]
    known=[v is not None and (not relative or center is not None) for v in values]
    h=[(v-(center if relative else 0))/12 if k else 0 for v,k in zip(values,known)]
    return [*base,*h,*map(int,known),*map(int,valid)],sum(known),sum(valid)


def dataset(rows):
    m=initialize(rows)
    train,test=[],[]
    for i,r in enumerate(rows[5100:],5100):
        want=(i<13000 and r['x']<=13) or (i>=13000 and r['x']>=18)
        # All features predicted before consume; no model reads roll returns
        # except the measured training response and separate operator baseline.
        if r['kind']=='roll' and want:
            feats={}
            for radius in (1,2):
                for updated,relative in product((False,True),repeat=2):
                    feats[(radius,updated,relative)]=encode(m,r,radius,updated,relative)
            a=dict(features=feats, y=r['value'],direction=(r['dx'],r['dz']),
                   relation=r.get('relation'),geometry=geometry(r['x'],r['z'],r['dx'],r['dz'],1)[2])
            (train if i<13000 else test).append(a)
        m.consume(r)
    return train,test


def polynomial(x,quadratic):
    if quadratic:
        i,j=np.triu_indices(x.shape[1])
        x=np.column_stack([x,x[:,i]*x[:,j]])
    return np.column_stack([np.ones(len(x)),x])


def ridge(a,b,y,quadratic):
    a,b=polynomial(a,quadratic),polynomial(b,quadratic)
    # Sufficient stats in training, no example store in prediction model.
    penalty=2*np.eye(a.shape[1]);penalty[0,0]=0
    w=np.linalg.solve(a.T@a+penalty,a.T@y)
    return b @ w


def group_predictions(train,test,key):
    groups=defaultdict(list)
    for r in train:
        if r[key] is not None:groups[r[key]].append(r['y'])
    default=float(np.mean([r['y'] for r in train]))
    return [float(np.mean(groups[r[key]])) if groups[r[key]] else default for r in test]


def evaluate(train,test):
    y=np.array([r['y'] for r in train]);truth=np.array([r['y'] for r in test])
    rng=np.random.default_rng(641)
    yoked=y.copy()
    for d in sorted({r['direction'] for r in train}):
        i=np.array([i for i,r in enumerate(train) if r['direction']==d])
        yoked[i]=rng.permutation(y[i])
    def metric(v):
        v=np.clip(v,-8,8)
        return {'mae':float(np.mean(abs(v-truth))),
                'rmse':float(np.sqrt(np.mean((v-truth)**2)))}
    a=np.array([r['geometry'] for r in train]);b=np.array([r['geometry'] for r in test])
    result={'train':len(train),'test':len(test),'null':metric(np.zeros_like(truth)),
            'direction':metric(group_predictions(train,test,'direction')),
            'geometry':metric(ridge(a,b,y,True)),
            'producer_relation':metric(group_predictions(train,test,'relation')),
            'relation_known':[sum(r['relation'] is not None for r in rows) for rows in (train,test)],
            'candidates':{}}
    for k in train[0]['features']:
        a=np.array([r['features'][k][0] for r in train])
        b=np.array([r['features'][k][0] for r in test])
        full=[sum(r['features'][k][1]==r['features'][k][2] for r in rows) for rows in (train,test)]
        coverage=[float(np.mean([r['features'][k][1]/r['features'][k][2] for r in rows])) for rows in (train,test)]
        result['candidates'][str(k)]={'full':full,'coverage':coverage,
                                    'linear':metric(ridge(a,b,y,False)),
                                    'quadratic':metric(ridge(a,b,y,True)),
                                    'yoked_quadratic':metric(ridge(a,b,yoked,True))}
    return result


if __name__=='__main__':
    rows=snapshot()
    print(json.dumps(evaluate(*dataset(rows)),sort_keys=True))
