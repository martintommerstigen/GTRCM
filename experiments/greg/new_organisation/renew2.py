"""A2.1: local sustained partial evidence rather than instantaneous weight size."""
from dataclasses import dataclass,asdict
import math
from recruit import RecruitField,Candidate
from renew import RenewField

@dataclass
class Dependence:
    n:int=0
    xy:float=0.
    xx:float=0.
    yy:float=0.
    credit:int=0
    def see(self,x,y):
        self.n+=1;self.xy=.98*self.xy+.02*x*y
        self.xx=.98*self.xx+.02*x*x;self.yy=.98*self.yy+.02*y*y
        r=self.xy/math.sqrt(max(1e-12,self.xx*self.yy))
        self.credit=max(0,min(64,self.credit+(1 if self.n>=64 and abs(r)<=.20 else -2)))

class Renew2(RenewField):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.depend={p:{} for p in self.cells}
    def add_port(self,name):
        super().add_port(name);self.depend[name]={}
    def receive(self,name,epoch,seq,at,value):
        c=self.cells[name]
        ctx=self.context(name,at)
        pre={s:(l.weight,l.pair) for s,l in c.links.items()}
        learned=c.learned
        # Use A1's uptake, not A2's instantaneous weight release.
        result=RecruitField.receive(self,name,epoch,seq,at,value)
        if not result:return False
        if not self.known[name] or not self.plastic:return True
        if c.learned>learned and value is not None and set(pre)<=set(ctx):
            total=sum(pre[s][0]*ctx[s][0] for s in pre)
            for s,(w,key) in pre.items():
                x,k=ctx[s]
                if k==key:continue
                d=self.depend[name].setdefault(s,Dependence())
                d.see(x,float(value)-(total-w*x))
                self.peak[name][s]=max(abs(c.links[s].weight),self.peak[name].get(s,0.))
                self.low[name][s]=d.credit
        if len(c.links)<self.capacity or not self.recruit:return True
        eligible=[(abs(k.strength),s,k) for s,k in self.candidates[name].items()
                  if s not in c.links and k.n>=24 and abs(k.strength)>=.70]
        weak=[(d.credit,s,c.links[s]) for s,d in self.depend[name].items()
              if s in c.links and s in self.candidates[name] and d.credit>=32]
        if eligible and weak:
            _,old,l=max(weak,key=lambda row:(row[0],row[1]))
            _,new,k=max(eligible,key=lambda row:(row[0],row[1]))
            historic=self.dormant[name].get(old,{})
            self.dormant[name][old]={'weight':l.weight,'peak':max(self.peak[name].get(old,0.),historic.get('peak',0.)),
                'pairs':l.available_pairs,'times':historic.get('times',0)+1}
            del c.links[old];self.depend[name].pop(old,None)
            o=self.cells[old];self.candidates[name][old]=Candidate(pair=(o.epoch,o.seq));self.low[name][old]=0
            self.connect(new,name);c.links[new].pair=k.pair
            self.depend[name].pop(new,None);self.low[name][new]=0;self.recruited+=1;self.renewals+=1
        return True
    def state(self):
        d=super().state();d['a21']={p:{s:asdict(k) for s,k in v.items()} for p,v in self.depend.items()};return d
    @classmethod
    def from_state(cls,s):
        base=RenewField.from_state(s);f=cls.__new__(cls);f.__dict__.update(base.__dict__)
        f.depend={p:{a:Dependence(**d) for a,d in v.items()} for p,v in s['a21'].items()}
        if set(f.depend)!=set(f.cells):raise ValueError('depend state')
        for p,v in f.depend.items():
            for a,d in v.items():
                if a not in f.cells[p].links or type(d.n) is not int or d.n<0 or type(d.credit) is not int or not 0<=d.credit<=64 or not all(math.isfinite(x) for x in (d.xy,d.xx,d.yy)) or min(d.xx,d.yy)<0:raise ValueError('depend value')
        return f
