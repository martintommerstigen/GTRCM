"""Local offline proof: actual observations before/after a changed environment.
No raw export, no active Greg edits, no predetermined target/utility.
The measured terrain producer schema defines affected locations and receipt order.
"""
from pathlib import Path
import json, collections, random, statistics, math, sys
ROOT=Path.home()/'.local/share/greg-omen/etterrom'
def events(root):
    # Freeze readable extents. Detect rotating aliases, not silently bridge gaps.
    files=[root/'live-actions.previous',root/'live-actions.jsonl']
    rows=[]
    for p in files:
        if not p.exists(): continue
        s=p.stat()
        with p.open('rb') as f:
            if (s.st_ino,s.st_dev)!=(__import__('os').fstat(f.fileno()).st_ino,__import__('os').fstat(f.fileno()).st_dev): raise RuntimeError('rotation during open')
            b=f.read(s.st_size)
        for l in b[:b.rfind(b'\n')+1].splitlines():
            try: rows.append(json.loads(l))
            except ValueError: raise RuntimeError('bad complete line')
    # Arrival order within producer must be explicit; no sorting into imagined order.
    seen=set(); prev_at=None
    for row in rows:
        ident=(row['at'],row['generation'],row['group'],row['id'],row['worker'])
        if ident in seen:continue
        seen.add(ident)
        if prev_at is not None and row['at']<prev_at:raise RuntimeError('clock went backwards / rotation')
        prev_at=row['at']; yield row
def inside(x,z):return 0<=x<25 and 0<=z<22
def observations(rows):
    # Only last actual value and bounded evidence of intervening contacts, no archive.
    last={}; touched={}; n=collections.Counter(); pairs=[]
    gen=None
    for r in rows:
        kind=r['kind']; g=r['generation'];dgen=(g-gen if gen is not None else None)
        expected=int(kind=='press' and r.get('changed') is True)
        if dgen is not None and dgen!=expected:
            last.clear();touched.clear();n['generation_gap']+=1
        gen=g
        x,z,dx,dz=(r[k] for k in ('x','z','dx','dz'))
        n['events']+=1;n[kind]+=1
        if kind=='press' and r.get('changed') is True:
            sign=1 if (dx or dz)>0 else -1
            for xx,zz in ((x,z),(x+1,z),(x-1,z),(x,z+1),(x,z-1)):
                if (xx,zz) not in last:continue
                key=(xx,zz); count,prior=touched.get(key,(0,None))
                # Store first press descriptor; multiple touches no one-press claim.
                touched[key]=(min(2,count+1),(sign,int(key==(x,z))) if count==0 else None)
        if kind=='look':
            if len(r['texture'])!=3: raise RuntimeError('schema')
            for u,actual in zip((-1,0,1),r['texture']):
                k=(x+u*dx,z+u*dz)
                if actual is None:
                    n['unknown_texture']+=1
                    continue
                if type(actual)!=int or not inside(*k):raise RuntimeError('invalid observation')
                if k in last:
                    count,feat=touched.get(k,(0,None))
                    n['paired']+=1;n['pairs_'+str(count)]+=1
                    if count==0:n['no_touch_changed']+=int(last[k]!=actual)
                    if count==1:
                        pairs.append((last[k],actual,feat))
                last[k]=actual;touched.pop(k,None)
    return n,pairs
def evaluate(pairs):
    split=len(pairs)//2;train,test=pairs[:split],pairs[split:]
    # Estimate signed realized deltas by center vs neighbor and prior value.
    # No numerical physical rule: shrink toward actual observed role means.
    def fit(training):
        roles=collections.defaultdict(list);specific=collections.defaultdict(list)
        for before,after,(sign,center) in training:
            v=(after-before)*sign
            roles[center].append(v);specific[(center,sign*before)].append(v)
        def pred(before,feat):
            sign,role=feat
            x=roles.get(role,[]);prior=sum(x)/len(x) if x else 0
            s=specific.get((role,sign*before),[])
            return before+sign*(sum(s)+3*prior)/(len(s)+3)
        return pred
    predictor=fit(train)
    e0=statistics.mean(abs(after-before) for before,after,feat in test)
    e1=statistics.mean(abs(after-predictor(before,feat)) for before,after,feat in test)
    # Yoked controls keep observations and feature marginals, break which press belonged to which observation.
    es=[]
    rng=random.Random(9127); features=[q[2] for q in train]
    for _ in range(20):
        f=features[:];rng.shuffle(f)
        p=fit([(q[0],q[1],y) for q,y in zip(train,f)])
        es.append(statistics.mean(abs(after-p(before,feat)) for before,after,feat in test))
    return {'train':len(train),'test':len(test),'mae_last':e0,'mae_contingent':e1,'mae_yoked_mean':statistics.mean(es),'mae_yoked_min':min(es)}
def main():
    n,p=observations(events(ROOT)); result={'counts':dict(n),'test':evaluate(p) if len(p)>=30 else {'insufficient':len(p)}}
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
