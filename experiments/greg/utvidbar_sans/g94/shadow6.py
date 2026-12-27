"""A6.2 bounded, passive afterroom observer. No service, no live file writes."""
import argparse
from collections import Counter
from dataclasses import dataclass, asdict
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

from history_choice import refine
from revisit import OFFSETS, DIRS, SIZE, pairs


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def identity(r):
    return tuple(r[k] for k in ('at', 'generation', 'group', 'id', 'worker'))


def snapshot():
    base = Path(__file__).resolve().parent.parent
    p = next(base / d for d in ('virksom_omverden', 'A-20261227-virksom-omverden')
             if (base / d / 'world_receipts.py').is_file())
    sys.path.insert(0, str(p))
    from world_receipts import events, ROOT
    return list(events(ROOT))


def vote(start, end, step, actual, strict=False):
    if actual is None or actual == start or end == step:
        return 0
    if strict and len({start, end, step}) != 3:
        return 0
    return 1 if actual == step else -1 if actual == end else 0


@dataclass
class Local:
    active: int = 0
    pending: int = 0
    signature: tuple | None = None

    def receive(self, sign, signature):
        if sign == 0:
            return
        if sign == self.active:
            self.pending, self.signature = 0, None
        elif self.pending != sign:
            self.pending, self.signature = sign, signature
        elif self.signature != signature:
            self.active = sign
            self.pending, self.signature = 0, None


class Relation:
    def __init__(self, strict=False):
        self.strict = strict
        self.shared = 0
        self.local = {}

    def predict(self, q, end, step):
        v = self.local.get(q)
        sign = v.active if v is not None and v.active else self.shared
        return step if sign > 0 else end

    def observe_frame(self, found):
        # Proposals from the same measurement become available together.
        signs = set()
        for q, start, end, step, actual in found:
            sign = vote(start, end, step, actual, self.strict)
            if sign:
                signs.add(sign)
                cell = self.local.setdefault(q, Local())
                cell.receive(sign, (start, end, step))
        if len(signs) == 1:
            self.shared = max(-4, min(4, self.shared+next(iter(signs))))
        return len(signs) == 1

    def gap(self):
        for c in self.local.values():
            c.pending, c.signature = 0, None

    def state(self):
        return dict(strict=self.strict, shared=self.shared,
                    local={q:asdict(c) for q,c in self.local.items()})

    @classmethod
    def restore(cls, s):
        m = cls(s['strict'])
        m.shared = s['shared']
        if not -4 <= m.shared <= 4:
            raise ValueError('shared')
        for q,c in s['local'].items():
            cell = Local(**c)
            if cell.signature is not None:
                cell.signature = tuple(cell.signature)
            if cell.active not in (-1,0,1) or cell.pending not in (-1,0,1):
                raise ValueError('local')
            m.local[q] = cell
        return m


@dataclass
class Seen:
    start: int
    total: int
    step: int
    touches: int = 0


class Observer:
    def __init__(self, limits, effects, unknown=()):
        self.lo, self.hi = limits
        self.effects = tuple(int(e) for e in effects)
        self.unknown = frozenset(int(f) for f in unknown)
        if self.lo >= self.hi or len(self.effects) != SIZE or not self.unknown.issubset(range(SIZE)):
            raise ValueError('model')
        self.strict, self.relaxed = Relation(True), Relation()
        self.traces = {}
        self.cursor = None
        self.generation = None
        self.stats = Counter()

    def bound(self, n):
        return min(self.hi, max(self.lo, n))

    def gap(self):
        self.traces.clear()
        self.strict.gap()
        self.relaxed.gap()
        self.generation = None
        self.stats['gap'] += 1

    @staticmethod
    def key(x,z):
        return f'{x},{z}'

    def consume(self, r):
        c = identity(r)
        if self.cursor == c:
            self.stats['duplicate'] += 1
            return False
        if self.cursor is not None and c[0] < self.cursor[0]:
            raise ValueError('chronology')
        kind, g = r['kind'], r['generation']
        if kind not in ('look','press','roll') or type(g) is not int:
            raise ValueError('receipt')
        if kind == 'press' and type(r.get('changed')) is not bool:
            raise ValueError('generation flag')
        x,z,dx,dz = [r[k] for k in ('x','z','dx','dz')]
        if any(type(v) is not int for v in (x,z,dx,dz)) or not (0<=x<25 and 0<=z<22):
            raise ValueError('coordinates')
        d = DIRS.index((dx,dz))
        observations = []
        if kind == 'look':
            for j, h in zip((-1,0,1),r['texture'],strict=True):
                a,b=x+j*dx,z+j*dz
                if h is not None and (type(h) is not int or not (0<=a<25 and 0<=b<22)):
                    raise ValueError('observation')
                observations.append((self.key(a,b),h))
        if self.generation is not None and g-self.generation != int(kind=='press' and r['changed']):
            self.gap()
        self.generation = g
        self.cursor = c
        self.stats[kind] += 1
        if kind == 'press':
            for i,(u,v) in enumerate(OFFSETS):
                q = self.key(x+u,z+v)
                f = i*8+d
                t = self.traces.get(q)
                if t is None:
                    continue
                if f in self.unknown:
                    self.traces.pop(q)
                    self.stats['unknown_transition'] += 1
                else:
                    amount = self.effects[f]
                    t.total += amount
                    t.step = self.bound(t.step+amount)
                    t.touches += int(amount != 0)
        found=[]
        for q,h in observations:
            t=self.traces.pop(q,None)
            if h is None:
                self.stats['missing'] += 1
                continue
            self.traces[q]=Seen(h,h,h)
            if t is None:
                self.stats['new'] += 1
                continue
            if t.touches == 0:
                self.stats['untouched'] += 1
                self.stats['untouched_changed'] += int(t.start != h)
                continue
            end, step=self.bound(t.total),t.step
            self.stats['revisits'] += 1
            self.stats['different_predictions'] += int(end != step)
            self.stats['changed'] += int(h!=t.start)
            self.stats['outside_candidates'] += int(h not in (end,step))
            self.stats['strict_witness'] += int(vote(t.start,end,step,h,True)!=0)
            self.stats['relaxed_witness'] += int(vote(t.start,end,step,h)!=0)
            for name,v in [('last',t.start),('end',end),('step',step),
                           ('strict',self.strict.predict(q,end,step)),
                           ('relaxed',self.relaxed.predict(q,end,step)),
                           ('shared',step if self.relaxed.shared>0 else end)]:
                self.stats[name+'_abs_error'] += abs(h-v)
                self.stats[name+'_errors'] += int(h!=v)
            found.append((q,t.start,end,step,h))
        # One global update, after all of the current measurements.
        self.stats['strict_frames'] += int(self.strict.observe_frame(found))
        self.stats['relaxed_frames'] += int(self.relaxed.observe_frame(found))
        return True

    def resume(self, rows):
        # Snapshot must have been ordered and deduplicated by events().
        if not rows:
            return 0
        if self.cursor is None:
            start = 0
        else:
            ids = [identity(r) for r in rows]
            if self.cursor in ids:
                start = ids.index(self.cursor)+1
            else:
                if rows[-1]['at'] <= self.cursor[0]:
                    raise ValueError('cursor absent, no proven newer receipts')
                start = next(i for i,r in enumerate(rows) if r['at']>self.cursor[0])
                self.gap()
        for r in rows[start:]:
            self.consume(r)
        return len(rows)-start

    def state(self):
        return dict(schema=1, limits=[self.lo,self.hi], effects=list(self.effects),
                    unknown=sorted(self.unknown), cursor=self.cursor,generation=self.generation,
                    traces={q:asdict(t) for q,t in self.traces.items()},
                    strict=self.strict.state(),relaxed=self.relaxed.state(),stats=dict(self.stats))

    @classmethod
    def restore(cls, s):
        if s['schema']!=1:
            raise ValueError('schema')
        m=cls(s['limits'],s['effects'],s['unknown'])
        m.cursor=tuple(s['cursor']) if s['cursor'] is not None else None
        m.generation=s['generation']
        m.traces={q:Seen(**t) for q,t in s['traces'].items()}
        m.strict=Relation.restore(s['strict']);m.relaxed=Relation.restore(s['relaxed'])
        m.stats=Counter(s['stats'])
        return m

    def save(self, path):
        path=Path(path)
        s=self.state()
        blob=canonical(dict(state=s,sha256=hashlib.sha256(canonical(s)).hexdigest()))
        fd,name=tempfile.mkstemp(dir=path.parent,prefix='.a6-')
        try:
            with os.fdopen(fd,'wb') as f:
                f.write(blob);f.flush();os.fsync(f.fileno())
            os.replace(name,path)
            d=os.open(path.parent,os.O_RDONLY)
            try: os.fsync(d)
            finally: os.close(d)
        finally:
            if os.path.exists(name): os.unlink(name)

    @classmethod
    def load(cls,path):
        b=json.loads(Path(path).read_bytes())
        if hashlib.sha256(canonical(b['state'])).hexdigest()!=b['sha256']:
            raise ValueError('checksum')
        return cls.restore(b['state'])


def initialize(rows):
    if len(rows)<6000:
        raise ValueError('need training receipts')
    train, limits, _=pairs(rows[:5100],lambda x:x<=13)
    model,*_=refine(train,limits)
    m=Observer(limits,model.effects,model.unknown)
    m.cursor=identity(rows[5099])
    m.generation=rows[5099]['generation']
    return m


def report(m, before, n):
    stats=dict(m.stats-before)
    count=stats.get('revisits',0)
    return dict(receipts=n, delta=stats,
                mae={k:stats.get(k+'_abs_error',0)/count for k in
                     ('last','end','step','strict','relaxed','shared')} if count else {},
                global_scores=[m.strict.shared,m.relaxed.shared],
                locals=[dict(Counter(c.active for c in rel.local.values()))
                        for rel in (m.strict,m.relaxed)],
                pending=len(m.traces))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('checkpoint',type=Path)
    args=parser.parse_args()
    cp=args.checkpoint.resolve()
    # Only the research directory can receive a checkpoint.
    if cp.parent!=Path(__file__).resolve().parent:
        raise ValueError('checkpoint must stay in research directory')
    rows=snapshot()
    m=Observer.load(cp) if cp.exists() else initialize(rows)
    before=m.stats.copy()
    n=m.resume(rows)
    m.save(cp)
    print(json.dumps(report(m,before,n),sort_keys=True))


if __name__=='__main__':
    main()
