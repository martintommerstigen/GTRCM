"""Receiver-qualified transfer across partially matching native geometries.
One omitted observed coordinate at a time is an engineering REP, not a
proof of indifference. Source response never replaces a learned exact row.
No effect labels, history or clock are created by this module.
"""
import hashlib, math
ACTIONS=('create','remove','write','drain')
DIM=4 # presence, occupancy, capacity, atomic unit; request stays matched
N=17
RETENTION=.97
def components(key):
    p,action=key.rsplit(':',1)
    if not p.startswith('desktop:omenG') or action not in ACTIONS:raise ValueError('geometry')
    xs=tuple(map(int,p[len('desktop:omenG'):].split(',')))
    if len(xs)!=5:raise ValueError('geometry dimensions')
    return action,xs
def average(ps):
    return [sum(p[j] for p in ps)/len(ps) for j in range(N)]
def prediction(row):
    f,s,g=row;q=1/(1+math.exp(-g))
    return [q*x+(1-q)*y for x,y in zip(f,s)]
def loss(p,y):
    return sum((x-(j==y+8))**2 for j,x in enumerate(p))
def prominent(p):
    j=max(range(N),key=lambda n:p[n])
    return j if sum(p[max(0,j-1):j+2])>=.6 else None
def fingerprint(k):
    # Retain only a witness that support spans a second receiving context.
    return hashlib.sha256(k.encode()).hexdigest()[:16]
class Transfer:
    def __init__(self,state=None):
        self.st={}
        if state is None:return
        if not isinstance(state,dict) or len(state)>len(ACTIONS)*DIM:raise ValueError('transfer schema')
        for k,e in state.items():
            if k not in {a+':'+str(i) for a in ACTIONS for i in range(DIM)} or not isinstance(e,list) or len(e)!=4:raise ValueError('transfer key')
            gain,risk,first,varied=e
            if (type(gain) not in (int,float) or type(risk) not in (int,float) or not math.isfinite(gain) or not math.isfinite(risk)
                or not -67<=gain<=67 or not 0<=risk<=67 or not isinstance(first,str) or len(first)!=16
                or any(x not in '0123456789abcdef' for x in first) or type(varied) is not bool):raise ValueError('transfer state')
            self.st[k]=[float(gain),float(risk),first,varied]
    def forecast(self,rows,key):
        act,x=components(key)
        base=[];pools=[[] for _ in range(DIM)]
        for k,row in rows.items():
            if k==key:continue
            a,z=components(k)
            if a!=act:continue
            p=prediction(row)
            base.append(p)
            dif=[i for i,(q,r) in enumerate(zip(x,z)) if q!=r]
            if len(dif)==1 and dif[0]<DIM:pools[dif[0]].append(p)
        baseline=average(base) if base else [1/N]*N
        candidates={};admitted=[]
        for i,ps in enumerate(pools):
            if not ps:continue
            ps_mean=average(ps)
            q={prominent(p) for p in ps}
            # Conflicting or weak source dispositions are not an established
            # equivalent relation. Still expose the candidate to the receiver's
            # actual comparison; never use it for an operative prediction.
            name=act+':'+str(i)
            candidates[name]=ps_mean
            e=self.st.get(name)
            if e and e[3] and len(q)==1 and None not in q and e[0]>0:
                weight=max(0.,min(1.,e[0]/max(1.,e[1])))
                if weight>0:admitted.append((weight,ps_mean,name))
        if admitted:
            s=sum(w for w,_,_ in admitted)
            p=[sum(w*r[j] for w,r,_ in admitted)/s for j in range(N)]
            # Different licensed projections may contradict one another.
            q={prominent(r) for _,r,_ in admitted}
            if len(q)==1 and None not in q:
                authority=max(w for w,_,_ in admitted)
                return baseline,candidates,p,authority,tuple(k for _,_,k in admitted)
        return baseline,candidates,None,0.,()
    def encounter(self,key,forecast,y):
        if type(y) is not int or y not in (-1,1):return False
        baseline,candidates,_,_,_=forecast
        prior_loss=loss(baseline,y);wit=fingerprint(key)
        for name,p in candidates.items():
            g,r,first,varied=self.st.get(name,[0.,0.,wit,False])
            self.st[name]=[RETENTION*g+prior_loss-loss(p,y),RETENTION*r+prior_loss,first,varied or wit!=first]
        return bool(candidates)
    def dump(self):return self.st
