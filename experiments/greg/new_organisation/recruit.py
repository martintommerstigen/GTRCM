"""A1 adds bounded local recruitment and missing-contact guards to A0.
Not a general autonomous architecture. No live I/O or GPU.
"""
from dataclasses import dataclass,asdict
import math
from field import Field, Link

@dataclass
class Candidate:
    pair: tuple|None=None
    n: int=0
    xy: float=0.
    xx: float=0.
    yy: float=0.
    @property
    def strength(self):
        return self.xy/math.sqrt(max(1e-12,self.xx*self.yy))
    def see(self,x,y,key):
        if key==self.pair:return
        self.pair=key;self.n+=1
        self.xy=.94*self.xy+.06*x*y
        self.xx=.94*self.xx+.06*x*x
        self.yy=.94*self.yy+.06*y*y

class RecruitField(Field):
    def __init__(self,ports,neighborhood,feedback=(),*,capacity=2,recruit=True,**kw):
        super().__init__(ports,feedback=feedback,**kw)
        self.capacity=capacity;self.recruit=recruit
        self.candidates={p:{} for p in ports}
        self.known={p:True for p in ports}
        self.recruited=0
        for target,sources in neighborhood.items():
            for src in sources:self.offer_neighbor(src,target)
    def add_port(self,name):
        super().add_port(name);self.candidates[name]={};self.known[name]=True
    def offer_neighbor(self,src,target):
        if src==target or src not in self.cells or target not in self.cells:raise ValueError('neighbor')
        if src in self.candidates[target]:raise ValueError('duplicate neighbor')
        self.candidates[target][src]=Candidate()
    def gap(self,name,new_epoch):
        super().gap(name,new_epoch)
        # Don't train new-epoch response against the old source observation.
        c=self.cells[name]
        for s,l in c.links.items():
            o=self.cells[s];l.pair=(o.epoch,o.seq)
        for s,k in self.candidates[name].items():
            o=self.cells[s];k.pair=(o.epoch,o.seq)
        self.known[name]=False
    def receive(self,name,epoch,seq,at,value):
        c=self.cells[name]
        # Input validation delegated to base, including duplicate/epoch rules.
        ctx=self.context(name,at)
        missing=any(s not in ctx and abs(l.weight)>.05 for s,l in c.links.items())
        original=self.plastic
        # Partial evidence cannot be treated as a known residual of the full
        # local model. The actual sensor value remains available to other cells.
        if missing:self.plastic=False
        try:accepted=super().receive(name,epoch,seq,at,value)
        finally:self.plastic=original
        if not accepted:return False
        self.known[name]=value is not None and not missing
        if not self.known[name]:
            c.current=0.
            for s,k in self.candidates[name].items():
                o=self.cells[s];k.pair=(o.epoch,o.seq)
            return True
        if not (self.recruit and self.plastic):return True
        residual=float(value)-c.prediction
        for s,k in self.candidates[name].items():
            if s in c.links:continue
            o=self.cells[s]
            if o.value is not None and 0<=at-o.at<=self.horizon:
                k.see(o.value,residual,(o.epoch,o.seq))
        if len(c.links)<self.capacity:
            eligible=[(abs(k.strength),s,k) for s,k in self.candidates[name].items()
                      if s not in c.links and k.n>=24 and abs(k.strength)>=.70]
            if eligible:
                _,s,k=max(eligible,key=lambda row:(row[0],row[1]))
                self.connect(s,name);c.links[s].pair=k.pair
                self.recruited+=1
        return True
    def state(self):
        d=super().state()
        d['a1']=dict(capacity=self.capacity,recruit=self.recruit,recruited=self.recruited,
                     known=dict(self.known),candidates={p:{s:asdict(k) for s,k in cs.items()} for p,cs in self.candidates.items()})
        return d
    @classmethod
    def from_state(cls,s):
        base=Field.from_state(s);extra=s['a1']
        f=cls.__new__(cls);f.__dict__.update(base.__dict__)
        f.capacity=extra['capacity'];f.recruit=extra['recruit'];f.recruited=extra['recruited'];f.known=dict(extra['known'])
        if type(f.capacity) is not int or f.capacity<1 or type(f.recruit) is not bool or set(f.known)!=set(f.cells) or not all(type(k) is bool for k in f.known.values()):raise ValueError('A1 config')
        if type(f.recruited) is not int or f.recruited<0 or set(extra['candidates'])!=set(f.cells):raise ValueError('A1 state')
        f.candidates={}
        for p,cs in extra['candidates'].items():
            f.candidates[p]={}
            for src,d in cs.items():
                if src==p or src not in f.cells:raise ValueError('candidate')
                k=Candidate(**d)
                if k.pair is not None:
                    if len(k.pair)!=2 or any(type(x) is not int for x in k.pair):raise ValueError('candidate pair')
                    k.pair=tuple(k.pair)
                if type(k.n) is not int or k.n<0 or not all(math.isfinite(x) for x in (k.xy,k.xx,k.yy)) or min(k.xx,k.yy)<0:raise ValueError('candidate state')
                f.candidates[p][src]=k
        return f
