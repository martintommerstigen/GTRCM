"""Test historical composition of learned local relation on received log.
Train on first half of event receipts; frozen model and no event-sequence archive
during testing; known local world estimate is corrected at actual observations.
"""
from world_receipts import events, observations, ROOT, inside
from collections import defaultdict,Counter
import statistics as st,random,json
def fit(rows):
    roles=defaultdict(list);spec=defaultdict(list)
    for before,after,(sign,role) in rows:
        v=(after-before)*sign
        roles[role].append(v);spec[(role,sign*before)].append(v)
    def pred(before,sign,role):
        s=spec.get((role,round(sign*before)),[])
        x=roles.get(role,[]);prior=sum(x)/len(x) if x else 0
        return before+sign*(sum(s)+3*prior)/(len(s)+3)
    return pred
def evaluate(test,p,pctrl):
    last={};est={};ctrl={};count={};errors=defaultdict(list);gen=None;unknown=0;gaps=0
    for r in test:
        k=r['kind'];g=r['generation'];expected=int(k=='press' and r.get('changed') is True)
        if gen is not None and g-gen!=expected:
            last.clear();est.clear();ctrl.clear();count.clear();gaps+=1
        gen=g
        x,z,dx,dz=(r[j] for j in ('x','z','dx','dz'))
        if k=='press' and r.get('changed') is True:
            sign=1 if (dx or dz)>0 else -1
            for q in ((x,z),(x+1,z),(x-1,z),(x,z+1),(x,z-1)):
                if q not in last: continue
                role=int(q==(x,z));est[q]=p(est[q],sign,role);ctrl[q]=pctrl(ctrl[q],sign,role);count[q]+=1
        elif k=='look':
            for u,a in zip((-1,0,1),r['texture']):
                q=x+u*dx,z+u*dz
                if a is None:unknown+=1;continue
                if q in last:
                    errors[min(3,count[q])].append((abs(a-last[q]),abs(a-est[q]),abs(a-ctrl[q])))
                last[q]=est[q]=ctrl[q]=a;count[q]=0
    return {'gaps':gaps,'unknown':unknown,'groups':{str(k):{'n':len(v),'last':st.mean(x[0] for x in v),'learned':st.mean(x[1] for x in v),'yoked':st.mean(x[2] for x in v)} for k,v in sorted(errors.items())}}
def main():
    rows=list(events(ROOT));split=len(rows)//2;n,train=observations(rows[:split]);f=[q[2] for q in train];random.Random(9928).shuffle(f)
    r=evaluate(rows[split:],fit(train),fit([(q[0],q[1],x) for q,x in zip(train,f)]))
    print(json.dumps({'events':len(rows),'train_one_touch_pairs':len(train),'test':r},indent=2))
if __name__=='__main__':main()
