import json, math, random, tempfile, unittest
from pathlib import Path
from field import Field,canonical

def net(plastic=True):
    return Field(['a','b','c'],[('a','c'),('b','c')],feedback=['c'],plastic=plastic)
def contact(f,i,x,z,y):
    f.receive('a',0,i,3*i,x)
    f.receive('b',0,i,3*i+1,z)
    f.receive('c',0,i,3*i+2,y)
    return f.cells['c'].prediction
def state(f):return canonical(f.state())
def world(f,i,k,blocked=False,replay=None):
    proposed=f.pulse()
    actual=0. if blocked else proposed
    y=k*actual if replay is None else replay
    f.receive('a',0,i,3*i,actual);f.receive('c',0,i,3*i+2,y)
    return proposed,actual,y

class Test(unittest.TestCase):
    def test_new_contact(self):
        f=net();contact(f,0,.5,-.5,.4);old=state(f)
        self.assertFalse(f.receive('c',0,0,2,.9));self.assertEqual(old,state(f))
        self.assertFalse(f.receive('a',1,2,3,.3));self.assertEqual(old,state(f))
        f.receive('c',0,1,3,None);self.assertIsNone(f.cells['c'].value)
        count=f.cells['c'].learned;f.receive('c',0,2,4,0.)
        self.assertEqual(f.cells['c'].learned,count)
        f.gap('a',1);self.assertIsNone(f.cells['a'].value)
        self.assertFalse(f.receive('a',0,3,5,1.))
        f.receive('a',1,0,5,1.);self.assertEqual(f.cells['a'].value,1.)
    def test_stale_and_repeat_context(self):
        f=net();contact(f,0,1.,0.,1.);p=f.cells['c'].learned
        f.receive('c',0,1,3,1.);self.assertEqual(p,f.cells['c'].learned)
        f.receive('c',0,2,15,1.);self.assertEqual(p,f.cells['c'].learned)
        self.assertEqual(f.predict('c',15),0.)
    def test_activity_without_sense(self):
        f=net();v=[f.pulse() for _ in range(80)]
        self.assertGreater(max(v)-min(v),.1)
        self.assertEqual(sum(p.learned for p in f.cells.values()),0)
    def test_unnamed_learning_and_reversal(self):
        out=[]
        for seed in range(6):
            rng=random.Random(seed);p=net();q=net(False)
            for i in range(260):
                x,z=rng.uniform(-1,1),rng.uniform(-1,1);y=.7*x-.45*z
                contact(p,i,x,z,y);contact(q,i,x,z,y)
            # independent held-out examples, evaluate before updates
            e1=e0=0.
            for i in range(260,340):
                x,z=rng.uniform(-1,1),rng.uniform(-1,1);y=.7*x-.45*z
                for f in (p,q):
                    f.receive('a',0,i,3*i,x);f.receive('b',0,i,3*i+1,z)
                e1+=(p.predict('c',3*i+2)-y)**2;e0+=(q.predict('c',3*i+2)-y)**2
            self.assertLess(e1,.2*e0)
            old=p.cells['c'].links['a'].weight
            for i in range(340,600):
                x,z=rng.uniform(-1,1),rng.uniform(-1,1);contact(p,i,x,z,-.7*x+.45*z)
            new=p.cells['c'].links['a'].weight
            self.assertGreater(old,.5);self.assertLess(new,-.5)
            out.append((e1/80,e0/80,old,new))
        print('holdout/reversal',json.dumps(out))
    def test_output_is_changed_but_not_fit_to_self(self):
        p=net();q=net(False);rng=random.Random(19)
        for i in range(250):
            x,z=rng.uniform(-1,1),rng.uniform(-1,1);y=.7*x-.45*z
            contact(p,i,x,z,y);contact(q,i,x,z,y)
        # Same current contact; no previous motor pulse or reward from history.
        contact(p,250,.8,0.,.56);contact(q,250,.8,0.,.56)
        self.assertGreater(abs(p.pulse()-q.pulse()),.1)
        self.assertEqual(p.cells['a'].learned,0);self.assertEqual(q.cells['a'].learned,0)
    def test_contingency_vs_yoked(self):
        a=Field(['a','c'],[('a','c')],feedback=['c'])
        b=Field(['a','c'],[('a','c')],feedback=['c'])
        for i in range(100):
            _,_,y=world(a,i,.8);world(b,i,.8,replay=y)
            self.assertEqual(state(a),state(b))
        # Both same motor perturbation, only one actual sensor response follows it.
        # Counterfactual replay taken from a third, unperturbed identical copy.
        unperturbed=Field.from_state(a.state());_,_,yr=world(unperturbed,100,.8)
        _,_,ya=world(a,100,.8,blocked=True);_,_,yb=world(b,100,.8,blocked=True,replay=yr)
        self.assertNotEqual(ya,yb);self.assertNotEqual(state(a),state(b))
        self.assertGreater(abs(a.pulse()-b.pulse()),1e-5)
        print('contingency interruption',ya,yb)
    def test_continuity(self):
        f=net()
        for i in range(50):
            contact(f,i,math.sin(i),math.cos(i),.6*math.sin(i));f.pulse()
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'core.json';f.checkpoint(p);g=Field.restore(p)
            self.assertEqual(state(f),state(g))
            for i in range(50,250):
                if i==110:
                    for a in (f,g):a.receive('c',0,i,3*i+2,None);a.pulse()
                    continue
                for a in (f,g):contact(a,i,math.sin(i),math.cos(i),.6*math.sin(i));a.pulse()
                self.assertEqual(state(f),state(g))
            blob=json.loads(p.read_bytes());blob['payload']['motor']+=.01;p.write_text(json.dumps(blob))
            with self.assertRaises(ValueError):Field.restore(p)
            p.write_bytes(b'{')
            with self.assertRaises(ValueError):Field.restore(p)
    def test_receipt_abstention_no_pair(self):
        f=Field(['a','c'],[('a','c')])
        f.receive('a',0,0,10,1)
        f.receive('c',0,0,9,1)
        self.assertEqual(f.cells['c'].learned,0)
        f.receive('c',0,1,10,1)
        self.assertEqual(f.cells['c'].learned,1)
if __name__=='__main__':unittest.main(verbosity=2)
