"""A bounded source receipt ledger, candidate only. No raw stream archive.
Timestamps establish engineering causal ordering, not an innate Greg-time sense.
A receipt is new to the field, not necessarily a measurement of its present body.
"""
from dataclasses import dataclass,asdict
from collections import deque
import math,json

@dataclass(frozen=True)
class Receipt:
    epoch:str
    measured:int
    available:int
    values:tuple

@dataclass(frozen=True)
class View:
    state:str
    context:tuple|None      # last observation available at this frame, not current truth
    receipts:tuple          # all distinct new receipts, never silently collapse
    synchronous:tuple       # subset with producer timestamp in the frame
    degraded:bool           # conflict/gap; no sole legacy target if ambiguous

class SourceLedger:
    def __init__(self,width,epoch,capacity=16):
        if width<1 or capacity<1:raise ValueError("shape")
        self.width=width;self.epoch=epoch;self.capacity=capacity
        self.last=None;self.visible=None;self.frame_end=-1;self.received=-1
        self.pending=deque();self.faults=deque();self.dropped=0;self.tainted=False

    def ingest(self,epoch,measured,available,values):
        if type(available) is not int or available<self.received or available<=self.frame_end:
            raise ValueError("no retroactive receipt")
        self.received=available
        if epoch!=self.epoch:
            self._fault(available);return "epoch_unknown"
        try:
            a=tuple(float(x) for x in values)
            if len(a)!=self.width or not all(math.isfinite(x) for x in a):raise ValueError
            if type(measured) is not int or not 0<=measured<=available:raise ValueError
        except (ValueError,TypeError,OverflowError):
            self._fault(available);return "unknown"
        if self.last and measured<self.last.measured:
            self._fault(available);return "regression"
        if self.last and measured==self.last.measured:
            if a==self.last.values:return "duplicate"
            # A conflict cannot retract an already-consumed observation.
            # Remove still-pending copy; mark next view degraded.
            self.pending=deque(r for r in self.pending if r.measured!=measured)
            self._fault(available);return "conflict"
        r=Receipt(epoch,measured,available,a);self.last=r
        if len(self.pending)==self.capacity:
            self.pending.popleft();self.dropped+=1;self._fault(available)
        self.pending.append(r);return "accepted"

    def _fault(self,t):
        if len(self.faults)==self.capacity:self.faults.popleft()
        self.faults.append(t)
    
    def frame(self,start,end):
        if type(start) is not int or type(end) is not int or end<=start or start<self.frame_end:
            raise ValueError("nonmonotonic frames")
        if self.frame_end>=0 and start>self.frame_end:
            # There was no paired frame for old receipts. Do not replay them.
            while self.pending and self.pending[0].available<=start:
                self.pending.popleft();self.dropped+=1
            self.tainted=True;self.visible=None
        self.frame_end=end
        got=[]
        while self.pending and self.pending[0].available<=end:
            got.append(self.pending.popleft())
        bad=False;last_fault=-1
        while self.faults and self.faults[0]<=end:
            last_fault=self.faults.popleft();bad=True
        if bad:self.tainted=True
        if got:
            self.visible=got[-1]
            if got[-1].available>last_fault:self.tainted=False
        synced=tuple(r for r in got if start<r.measured<=end)
        state=("unknown" if self.visible is None else "held") if not got else ("fresh" if len(synced)==len(got) else "delayed")
        if bad or self.tainted:state="unknown"
        return View(state,self.visible.values if self.visible else None,tuple(got),synced,bad or self.tainted)

    def state(self):
        # Operational trace. Pending unmatched receipts are NOT claimed as learned.
        # Preserve them for exact orderly continuation; caller may discard them
        # explicitly on an unobserved gap.
        enc=lambda r:asdict(r) if r is not None else None
        return dict(schema=1,width=self.width,epoch=self.epoch,capacity=self.capacity,
            last=enc(self.last),visible=enc(self.visible),frame_end=self.frame_end,received=self.received,
            pending=[enc(r) for r in self.pending],faults=list(self.faults),dropped=self.dropped,tainted=self.tainted)

    @classmethod
    def restore(cls,s):
        if s['schema']!=1:raise ValueError("schema")
        q=cls(s['width'],s['epoch'],s['capacity'])
        dec=lambda r:Receipt(r['epoch'],r['measured'],r['available'],tuple(r['values'])) if r else None
        q.last=dec(s['last']);q.visible=dec(s['visible']);q.frame_end=s['frame_end'];q.received=s['received']
        q.pending=deque(dec(r) for r in s['pending']);q.faults=deque(s['faults']);q.dropped=s['dropped'];q.tainted=s['tainted']
        return q

    def unknown_gap(self):
        n=len(self.pending);self.pending.clear();self.faults.clear()
        # Preserve deduplication cursor, but do not reuse pre-gap context as current.
        self.visible=None;self.dropped+=n;self.tainted=True
        return n
