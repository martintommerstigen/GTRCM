import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from continuous import choose, witness, Evidence
from revision import Revision
from shadow6 import Observer, Relation, Local, vote
from history_choice import History
from revisit import OFFSETS, DIRS


def amplitudes():
    return [5*(dx or dz) if (u,v)==(0,0) else 0 for u,v in OFFSETS for dx,dz in DIRS]


def item(at, kind, gen, value=None, d=1, x=12, z=10, changed=True):
    return dict(at=at, generation=gen, group=1, id=at, worker=1,
                kind=kind, x=x,z=z,dx=d,dz=0,changed=changed,
                texture=[None,value,None])


def stream():
    return [item(1,'look',0,12),item(2,'press',0,d=1,changed=False),
            item(3,'press',1,d=-1),item(4,'look',1,7),
            item(5,'press',2,d=1),item(6,'press',2,d=1,changed=False),
            item(7,'press',3,d=-1),item(8,'look',3,7),
            item(9,'press',4,d=-1),item(10,'look',4,2)]


class TestA6(unittest.TestCase):
    def model(self):
        return Observer((-12,12),amplitudes())

    def test_shortest(self):
        import random
        m=History((-12,12),amplitudes())
        for start in range(-12,13):
            seq,end,step=choose(m,start,random.Random(2))
            self.assertEqual(len({start,end,step}),3)
            self.assertLessEqual(len(seq),7)

    def test_asymmetric_witness(self):
        self.assertEqual(witness(12,12,7,7),0)
        self.assertEqual(vote(12,12,7,7),1)
        self.assertEqual(vote(12,12,7,12),0)
        self.assertEqual(vote(12,12,7,None),0)
        self.assertEqual(vote(12,7,7,7),0)
        self.assertEqual(vote(12,7,2,6),0)

    def test_two_distinct(self):
        r=Revision()
        r.learn('q',0,-10,-7,-7)
        for _ in range(10):
            r.learn('q',0,-10,-7,-7)
        self.assertEqual(r.choice('q'),0)
        r.learn('q',5,-5,-7,-7)
        self.assertEqual(r.choice('q'),1)
        r.learn('q',0,-10,-7,-10)
        self.assertEqual(r.choice('q'),1)
        r.learn('q',0,-10,-7,-7)
        self.assertNotIn('q',r.pending)
        # NEG: two different candidate-matched false returns can flip it.
        r.learn('q',0,-10,-7,-10)
        r.learn('q',5,-5,-7,-5)
        self.assertEqual(r.choice('q'),0)

    def test_local_transfer(self):
        r=Relation()
        r.observe_frame([('A',0,-10,-7,-7)])
        self.assertEqual(r.predict('new',-10,-7),-7)
        r.observe_frame([('A',5,-5,-7,-7)])
        self.assertEqual(r.local['A'].active,1)
        for i in range(6):
            r.observe_frame([('B',0,-10,-7,-10)])
            r.observe_frame([('B',5,-5,-7,-5)])
        self.assertEqual(r.predict('A',-10,-7),-7)
        self.assertEqual(r.predict('B',-10,-7),-10)

    def test_same_frame(self):
        r=Relation()
        r.observe_frame([('A',0,-10,-7,-7),('B',0,-10,-7,-7),
                         ('C',0,-10,-7,-7)])
        self.assertEqual(r.shared,1)
        r.observe_frame([('A',0,-10,-7,-10),('B',0,-10,-7,-7)])
        self.assertEqual(r.shared,1)

    def test_no_pending_over_gap(self):
        m=self.model()
        c=Local(1,-1,(0,-10,-7))
        m.relaxed.local['12,10']=c
        m.consume(item(1,'look',0,12))
        m.consume(item(2,'press',3))
        self.assertEqual(m.stats['gap'],1)
        self.assertFalse(m.traces)
        self.assertEqual(c.active,1)
        self.assertEqual(c.pending,0)
        self.assertIsNone(c.signature)

    def test_missing_unknown(self):
        m=self.model()
        m.consume(item(1,'look',0,12))
        m.consume(item(2,'look',0,None))
        self.assertNotIn('12,10',m.traces)
        f=OFFSETS.index((0,0))*8+DIRS.index((1,0))
        m=Observer((-12,12),amplitudes(),unknown=[f])
        m.consume(item(1,'look',0,12))
        m.consume(item(2,'press',1))
        self.assertFalse(m.traces)
        self.assertEqual(m.stats['unknown_transition'],1)

    def test_duplicate_and_gap(self):
        rows=stream()
        m=self.model()
        m.resume(rows[:4])
        before=m.state()
        self.assertEqual(m.resume(rows[:4]),0)
        self.assertEqual(m.state(),before)
        self.assertFalse(m.consume(rows[3]))
        self.assertEqual(m.stats['duplicate'],1)
        m.resume(rows[4:])
        self.assertEqual(m.stats['gap'],1)
        with self.assertRaises(ValueError):
            m.resume(rows[:2])

    def test_restore(self):
        rows=stream()
        a,b=self.model(),self.model()
        a.resume(rows)
        with TemporaryDirectory() as td:
            p=Path(td)/'state.json'
            b.resume(rows[:6]);b.save(p)
            b=Observer.load(p);b.resume(rows)
            self.assertEqual(a.state(),b.state())
            q=json.loads(p.read_text());q['state']['limits'][0]-=1
            p.write_text(json.dumps(q))
            with self.assertRaises(ValueError):
                Observer.load(p)

    def test_invalid_no_learn(self):
        m=self.model()
        m.consume(item(1,'look',0,12))
        before=m.state()
        row=item(2,'look',0,9);row['texture']=[None,'bad',None]
        with self.assertRaises(ValueError):m.consume(row)
        self.assertEqual(before,m.state())


if __name__=='__main__':
    unittest.main()
