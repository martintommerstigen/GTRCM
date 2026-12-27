import random,math,json,tempfile,unittest
from pathlib import Path
from field import canonical
from recruit import RecruitField

def net():
    return RecruitField(['p','q','r','s','z'],{'z':['p','q','r','s']},feedback=['z'])
def contact(f,i,vals,y):
    for j,(s,x) in enumerate(vals.items()):f.receive(s,0,i,6*i,x)
    f.receive('z',0,i,6*i+1,y)
    return f.cells['z'].prediction

class Test(unittest.TestCase):
    def test_gap(self):
        a=RecruitField(['a','c'],{'c':['a']})
        a.connect('a','c');a.receive('a',0,0,0,1);a.receive('c',0,0,1,1)
        n=a.cells['c'].learned;a.gap('c',1);a.receive('c',1,0,2,1)
        self.assertEqual(a.cells['c'].learned,n)
    def test_partial(self):
        a=RecruitField(['a','b','c'],{'c':['a','b']})
        a.connect('a','c');a.connect('b','c')
        for i in range(200):
            a.receive('a',0,i,3*i,(-1)**i);a.receive('b',0,i,3*i+1,(-1)**(i//2));a.receive('c',0,i,3*i+2,(-1)**i+(-1)**(i//2))
        old=a.cells['c'].links['b'].weight
        a.receive('a',0,200,600,None);a.receive('b',0,200,601,1);a.receive('c',0,200,602,2)
        self.assertEqual(a.cells['c'].links['b'].weight,old)
        self.assertFalse(a.known['c']);self.assertEqual(a.cells['c'].current,0)
        self.assertEqual(a.cells['c'].value,2.)
    def test_growth(self):
        results=[]
        for seed in range(6):
            rng=random.Random(seed+2000);f=net()
            for i in range(300):
                vals={p:rng.uniform(-1,1) for p in ('p','q','r','s')};contact(f,i,vals,.8*vals['p'])
            self.assertEqual(set(f.cells['z'].links),{'p'})
            g=RecruitField.from_state(f.state());g.recruit=False
            h=RecruitField.from_state(f.state())
            # A genuinely new port, given as a possible local contact, not a
            # forced predictive edge. Independent distractors have same range.
            for a in (f,g,h):
                a.add_port('u');a.offer_neighbor('u','z')
            for i in range(300,650):
                # Same measurement time for simultaneous sources; receipt order is the sequence of calls.
                vals={p:rng.uniform(-1,1) for p in ('p','q','r','s','u')};y=.8*vals['p']-1.1*vals['u']
                for a in (f,g,h):
                    for j,(s,x) in enumerate(vals.items()):
                        a.receive(s,0,i,6*i,rng.uniform(-1,1) if a is h and s=='u' else x)
                    a.receive('z',0,i,6*i+1,y)
            self.assertEqual(set(f.cells['z'].links),{'p','u'})
            self.assertEqual(set(g.cells['z'].links),{'p'})
            self.assertNotIn('u',h.cells['z'].links)
            scores=[0.,0.,0.]
            for i in range(650,730):
                vals={p:rng.uniform(-1,1) for p in ('p','q','r','s','u')};y=.8*vals['p']-1.1*vals['u']
                for j,a in enumerate((f,g,h)):
                    for k,(s,x) in enumerate(vals.items()):
                        a.receive(s,0,i,6*i,rng.uniform(-1,1) if a is h and s=='u' else x)
                    scores[j]+=(a.predict('z',6*i+1)-y)**2/80
            self.assertLess(scores[0],.2*scores[1]);self.assertLess(scores[0],.2*scores[2])
            results.append(dict(seed=seed,mse=scores,links=list(f.cells['z'].links),yoked_links=list(h.cells['z'].links)))
        print('recruitment',json.dumps(results))
    def test_state(self):
        f=net();rng=random.Random(40);contacts=[]
        for i in range(300):
            v={p:rng.uniform(-1,1) for p in ('p','q','r','s')};contacts.append((i,v,v['p']*.8))
        for row in contacts[:17]:contact(f,*row)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'a1.json';f.checkpoint(p);g=RecruitField.restore(p)
            self.assertEqual(canonical(f.state()),canonical(g.state()))
            for row in contacts[17:]:
                contact(f,*row);contact(g,*row)
                self.assertEqual(canonical(f.state()),canonical(g.state()))
    def test_actual_motor_contact(self):
        f=RecruitField(['a','c'],{'c':['a']},feedback=['c'])
        for i in range(500):
            action=f.pulse();f.receive('a',0,i,3*i,action);f.receive('c',0,i,3*i+1,.8*action)
        before=f.cells['c'].links['a'].weight
        for i in range(500,1000):
            action=f.pulse();f.receive('a',0,i,3*i,action);f.receive('c',0,i,3*i+1,-.8*action)
        after=f.cells['c'].links['a'].weight
        self.assertGreater(before,.7);self.assertLess(after,-.7)
        print('actual motor loop before/after',before,after)
    def test_age_and_order(self):
        a=RecruitField(['p','q','z'],{'z':['p','q']})
        a.connect('p','z')
        a.cells['z'].links['p'].weight=.8
        a.receive('p',0,0,10,1.)
        a.receive('q',0,0,10,.5)
        a.receive('z',0,0,15,2.)
        self.assertFalse(a.known['z'])
        self.assertEqual(a.cells['z'].learned,0)
        a.receive('p',0,1,20,1.)
        a.receive('z',0,1,19,2.)
        self.assertFalse(a.known['z'])
        a.receive('z',0,2,21,.8)
        self.assertTrue(a.known['z'])
        b=net();c=net()
        rng=random.Random(880)
        for i in range(180):
            vals={p:rng.uniform(-1,1) for p in ('p','q','r','s')}
            contact(b,i,vals,.8*vals['p'])
            contact(c,i,dict(reversed(list(vals.items()))),.8*vals['p'])
        self.assertEqual(set(b.cells['z'].links),{'p'})
        self.assertEqual(set(c.cells['z'].links),{'p'})
        self.assertAlmostEqual(b.cells['z'].links['p'].weight,c.cells['z'].links['p'].weight,places=12)
if __name__=='__main__':unittest.main(verbosity=2)
