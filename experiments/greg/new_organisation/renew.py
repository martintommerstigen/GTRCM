"""A2: bounded local release and renewed contact.
The low-effect gate is a provisional REP, not a universal law.
"""
from recruit import RecruitField, Candidate
import math

class RenewField(RecruitField):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.low={p:{} for p in self.cells}
        self.peak={p:{} for p in self.cells}
        self.dormant={p:{} for p in self.cells}
        self.renewals=0
    def add_port(self,name):
        super().add_port(name)
        self.low[name]={};self.peak[name]={};self.dormant[name]={}
    def receive(self,name,epoch,seq,at,value):
        c=self.cells[name]
        before={s:l.available_pairs for s,l in c.links.items()}
        learned=c.learned
        result=super().receive(name,epoch,seq,at,value)
        if not result:return False
        if not self.known[name] or not self.plastic:return True
        # Unknown/missing/repeated contacts cannot give evidence of low effect.
        if c.learned>learned:
            for s,l in c.links.items():
                if l.available_pairs>before.get(s,0):
                    self.peak[name][s]=max(abs(l.weight),self.peak[name].get(s,0.))
                    self.low[name][s]=(self.low[name].get(s,0)+1) if abs(l.weight)<=.12 else 0
        if len(c.links)<self.capacity or not self.recruit:return True
        eligible=[(abs(k.strength),s,k) for s,k in self.candidates[name].items()
                  if s not in c.links and k.n>=24 and abs(k.strength)>=.70]
        weak=[(abs(l.weight),s,l) for s,l in c.links.items()
              if s in self.candidates[name] and self.low[name].get(s,0)>=32]
        if eligible and weak:
            _,old,l=min(weak,key=lambda row:(row[0],row[1]))
            _,new,k=max(eligible,key=lambda row:(row[0],row[1]))
            # One dormant record per candidate, not an archive. No stale weight
            # automatically reinstated, and no deletion of unrelated relations.
            historic=self.dormant[name].get(old,{})
            self.dormant[name][old]={'weight':l.weight,'peak':max(self.peak[name].get(old,0.),historic.get('peak',0.)),
                'pairs':l.available_pairs,'times':historic.get('times',0)+1}
            del c.links[old]
            o=self.cells[old];self.candidates[name][old]=Candidate(pair=(o.epoch,o.seq))
            self.low[name][old]=0
            self.connect(new,name);c.links[new].pair=k.pair
            self.low[name][new]=0;self.recruited+=1;self.renewals+=1
        return True
    def state(self):
        d=super().state()
        d['a2']={'low':{p:dict(v) for p,v in self.low.items()},'peak':{p:dict(v) for p,v in self.peak.items()},
                 'dormant':{p:{s:dict(r) for s,r in v.items()} for p,v in self.dormant.items()},'renewals':self.renewals}
        return d
    @classmethod
    def from_state(cls,s):
        base=RecruitField.from_state(s);extra=s['a2']
        f=cls.__new__(cls);f.__dict__.update(base.__dict__)
        f.low={p:dict(v) for p,v in extra['low'].items()}
        f.peak={p:dict(v) for p,v in extra['peak'].items()}
        f.dormant={p:{a:dict(r) for a,r in v.items()} for p,v in extra['dormant'].items()}
        f.renewals=extra['renewals']
        if type(f.renewals) is not int or f.renewals<0:raise ValueError('renewals')
        for m in (f.low,f.peak,f.dormant):
            if set(m)!=set(f.cells) or any(a not in f.cells or a==p for p,v in m.items() for a in v):raise ValueError('a2 state')
        for v in f.low.values():
            if any(type(z) is not int or z<0 for z in v.values()):raise ValueError('low')
        for v in f.peak.values():
            if any(not math.isfinite(z) or z<0 for z in v.values()):raise ValueError('peak')
        for p,v in f.dormant.items():
            for a,r in v.items():
                if a not in f.candidates[p] or not all(math.isfinite(r[k]) for k in ('weight','peak')) or any(type(r[k]) is not int or r[k]<0 for k in ('pairs','times')):raise ValueError('dormant')
        return f
