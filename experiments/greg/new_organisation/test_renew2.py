import random,unittest, tempfile,json
from pathlib import Path
from field import canonical
from recruit import RecruitField
from renew2 import Renew2

def field(kind):
    return kind(['p','q','u','n','z'],{'z':['p','q','u','n']},feedback=['z'])
def run(f,i,vals,y=None):
    for s,x in vals.items():f.receive(s,0,i,2*i,x)
    pred=f.predict('z',2*i+1)
    if y is not None:f.receive('z',0,i,2*i+1,y)
    return pred
def sample(rng,mode):
    v={s:rng.uniform(-1,1) for s in ('p','q','u','n')}
    return v,1.2*v['p']+.85*v[mode]
class Test(unittest.TestCase):
    def test_renewal(self):
        reports=[]
        for seed in range(6):
            rng=random.Random(4000+seed);a=field(Renew2);b=field(RecruitField);i=0
            for mode in ('q','u','q'):
                for _ in range(600):
                    v,y=sample(rng,mode)
                    run(a,i,v,y);run(b,i,v,y);i+=1
                self.assertEqual(set(a.cells['z'].links),{'p',mode})
                self.assertEqual(set(b.cells['z'].links),{'p','q'})
                scores=[0.,0.]
                for _ in range(80):
                    v,y=sample(rng,mode)
                    for j,f in enumerate((a,b)):scores[j]+=(run(f,i,v)-y)**2/80
                    i+=1
                if mode=='u':self.assertLess(scores[0],.2*scores[1])
                reports.append({'seed':seed,'mode':mode,'mse':scores,'renewals':a.renewals})
            self.assertEqual(a.renewals,2)
            self.assertEqual(set(a.dormant['z']),{'q','u'})
        print('renewal',json.dumps(reports))
    def test_gap_not_low_effect(self):
        a=field(Renew2);rng=random.Random(81)
        for i in range(400):
            v,y=sample(rng,'q');run(a,i,v,y)
        l=a.low['z'].copy();n=a.renewals
        for i in range(400,500):
            v,y=sample(rng,'u');v['p']=None
            run(a,i,v,y)
        self.assertEqual(a.low['z'],l);self.assertEqual(a.renewals,n)
    def test_restart(self):
        a=field(Renew2);rng=random.Random(430)
        for i in range(1200):
            v,y=sample(rng,'q' if i<600 else 'u');run(a,i,v,y)
        self.assertGreater(a.renewals,0)
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'state.json';a.checkpoint(p);b=Renew2.restore(p)
            self.assertEqual(canonical(a.state()),canonical(b.state()))
            for i in range(1200,1800):
                v,y=sample(rng,'q')
                run(a,i,v,y);run(b,i,v,y);a.pulse();b.pulse()
                self.assertEqual(canonical(a.state()),canonical(b.state()))
    def test_noise(self):
        results=[]
        for seed in range(6):
            a=field(Renew2);rng=random.Random(5000+seed)
            for i in range(500):
                v,y=sample(rng,'q');run(a,i,v,y)
            for i in range(500,1500):
                v,y=sample(rng,'q');run(a,i,v,y+rng.uniform(-1.2,1.2))
            results.append((seed,a.renewals,list(a.cells['z'].links)))
            self.assertEqual(set(a.cells['z'].links),{'p','q'})
        print('constant noise',results)
if __name__=='__main__':unittest.main(verbosity=2)
