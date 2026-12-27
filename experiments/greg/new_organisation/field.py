"""A0: isolated local activity and plasticity experiment. Standard library only.

No semantic classes, external rewards, network, hardware access or live Greg.
Contact field is a chosen finite REP. Receipt order is instrumentation.
"""
from dataclasses import dataclass, field, asdict
import hashlib, json, math, os, tempfile
from pathlib import Path

@dataclass
class Link:
    weight: float=0.
    pair: tuple|None=None
    available_pairs: int=0

@dataclass
class Cell:
    epoch: int=0
    seq: int=-1
    at: int=-1
    value: float|None=None
    current: float=0.
    prediction: float=0.
    learned: int=0
    links: dict=field(default_factory=dict)

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

class Field:
    def __init__(self, ports, links=(), feedback=(), *, eta=.12, horizon=4, plastic=True):
        if len(set(ports))!=len(ports) or not ports: raise ValueError('ports')
        self.cells={p:Cell() for p in ports}
        self.feedback=tuple(feedback)
        if any(p not in self.cells for p in self.feedback):raise ValueError('feedback')
        self.eta=eta;self.horizon=horizon;self.plastic=plastic
        self.osc=[.23,.41];self.motor=0.;self.pulses=0
        for src,dst in links:self.connect(src,dst)
    def connect(self,src,dst):
        if src==dst or src not in self.cells or dst not in self.cells:raise ValueError('link')
        if src in self.cells[dst].links:raise ValueError('duplicate link')
        self.cells[dst].links[src]=Link()
    def add_port(self,name):
        if name in self.cells:raise ValueError('duplicate port')
        self.cells[name]=Cell()
    def gap(self,name,new_epoch):
        c=self.cells[name]
        if type(new_epoch) is not int or new_epoch<=c.epoch:raise ValueError('epoch')
        c.epoch=new_epoch;c.seq=-1;c.at=-1;c.value=None;c.current=0.;c.prediction=0.
        # Retain learned parameters. No pair crosses a source epoch boundary.
        for l in c.links.values():l.pair=None
        for p in self.cells.values():
            if name in p.links:p.links[name].pair=None
    def context(self,name,at):
        return {s:(o.value,(o.epoch,o.seq)) for s in self.cells[name].links
                if (o:=self.cells[s]).value is not None and 0<=at-o.at<=self.horizon}
    def predict(self,name,at):
        c=self.cells[name]
        return sum(c.links[s].weight*x for s,(x,_) in self.context(name,at).items())
    def receive(self,name,epoch,seq,at,value):
        c=self.cells[name]
        if any(type(v) is not int for v in (epoch,seq,at)) or seq<0 or at<0:raise ValueError('metadata')
        if epoch!=c.epoch or seq<=c.seq or at<c.at:return False
        if value is not None and (type(value) not in (int,float) or not math.isfinite(value) or abs(value)>8):raise ValueError('value')
        c.seq=seq;c.at=at
        if value is None:
            c.value=None;c.current=0.;c.prediction=0.
            # A missing target is not another observation, and old source
            # context is not reused to bridge an unobserved target interval.
            for s,l in c.links.items():
                o=self.cells[s];l.pair=(o.epoch,o.seq)
            return True
        ctx=self.context(name,at)
        c.prediction=sum(c.links[s].weight*x for s,(x,_) in ctx.items())
        err=float(value)-c.prediction
        c.value=float(value);c.current=math.tanh(err)
        eligible={s:(x,k) for s,(x,k) in ctx.items() if c.links[s].pair!=k}
        if eligible:
            denom=.05+sum(x*x for x,_ in eligible.values())
            for s,(x,k) in eligible.items():
                l=c.links[s];l.pair=k;l.available_pairs+=1
                if self.plastic:l.weight=max(-4.,min(4.,l.weight+self.eta*err*x/denom))
            if self.plastic:c.learned+=1
        return True
    def pulse(self):
        # Autonomous, bounded activity; a chosen 2D oscillator, not a claim
        # that circadian rhythm or volition has been generated from GTRCM.
        x,y=self.osc
        self.osc=[.9800665778412416*x-.19866933079506122*y,
                  .19866933079506122*x+.9800665778412416*y]
        current=sum(self.cells[p].current for p in self.feedback)/max(1,len(self.feedback))
        self.motor=math.tanh(.60*self.motor+.32*self.osc[0]+.38*current)
        for p in self.feedback:self.cells[p].current*=.5
        self.pulses+=1
        return self.motor
    def state(self):
        return dict(schema=1,eta=self.eta,horizon=self.horizon,plastic=self.plastic,
                    feedback=list(self.feedback),osc=list(self.osc),motor=self.motor,
                    pulses=self.pulses,cells={p:asdict(c) for p,c in self.cells.items()})
    @classmethod
    def from_state(cls,s):
        if s['schema']!=1 or type(s['plastic']) is not bool:raise ValueError('schema')
        if not (0<s['eta']<=1 and type(s['horizon']) is int and s['horizon']>=0):raise ValueError('config')
        f=cls(list(s['cells']),feedback=s['feedback'],eta=s['eta'],horizon=s['horizon'],plastic=s['plastic'])
        if len(s['osc'])!=2 or not all(math.isfinite(x) for x in [*s['osc'],s['motor']]) or type(s['pulses']) is not int or s['pulses']<0:raise ValueError('activity')
        f.osc=list(s['osc']);f.motor=s['motor'];f.pulses=s['pulses']
        for p,raw in s['cells'].items():
            d=dict(raw);links=d.pop('links')
            c=Cell(**d)
            if any(type(x) is not int for x in (c.epoch,c.seq,c.at,c.learned)) or c.epoch<0 or c.seq< -1 or c.at< -1 or c.learned<0:raise ValueError('cell')
            if not all(math.isfinite(x) for x in (c.current,c.prediction)) or (c.value is not None and not math.isfinite(c.value)):raise ValueError('cell finite')
            for src,rawlink in links.items():
                if src==p or src not in f.cells:raise ValueError('edge')
                l=Link(**rawlink)
                if l.pair is not None:
                    if len(l.pair)!=2 or any(type(x) is not int for x in l.pair):raise ValueError('pair')
                    l.pair=tuple(l.pair)
                if not math.isfinite(l.weight) or abs(l.weight)>4 or type(l.available_pairs) is not int or l.available_pairs<0:raise ValueError('weight')
                c.links[src]=l
            f.cells[p]=c
        return f
    def checkpoint(self,path):
        path=Path(path);payload=self.state();data=canonical(payload)
        blob=canonical({'sha256':hashlib.sha256(data).hexdigest(),'payload':payload})
        fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.a0-')
        try:
            with os.fdopen(fd,'wb') as stream:
                stream.write(blob);stream.flush();os.fsync(stream.fileno())
            os.replace(tmp,path)
            fd=os.open(path.parent,os.O_RDONLY)
            try:os.fsync(fd)
            finally:os.close(fd)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
    @classmethod
    def restore(cls,path):
        blob=json.loads(Path(path).read_bytes())
        if hashlib.sha256(canonical(blob['payload'])).hexdigest()!=blob['sha256']:raise ValueError('hash')
        return cls.from_state(blob['payload'])
