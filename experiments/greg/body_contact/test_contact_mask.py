"""Isolated CPU reference for G87 ABI, proposed G88 masks and event witnesses.
No live imports, no CUDA, no device or network access. Not production code.
"""
import itertools
import math
from fractions import Fraction as Q
import unittest

EPS = 1e-3

def read(w, active):
    assert active and len(set(active)) == len(active)
    return [sum(w[i][j] for i in active)/len(active) for j in range(len(w[0]))]

def step(w, active, target, eta=.1):
    """Same residual rule as greg_felt.cu k_read/k_update."""
    out = read(w, active)
    if not all(math.isfinite(x) for x in out+list(target)):
        raise ValueError("nonfinite field/target")
    for i in active:
        for j, t in enumerate(target):
            w[i][j] += eta*(t-out[j])

class MaskedField:
    """Append a separate mass for each independently masked output.
    Historical numerators and old shared mass are unchanged. Actual GPU ABI
    can learn this target unchanged if it uses the SAME raw felt_query out.
    Exact zero residual in masked coordinates, including their masses.
    """
    def __init__(self, legacy, masked):
        self.n = len(legacy[0])-1
        self.masked = tuple(sorted(set(masked)))
        if any(not 0 <= j < self.n for j in self.masked):
            raise ValueError("bad masked indices")
        if any(len(r)!=self.n+1 or not all(map(math.isfinite,r)) for r in legacy):
            raise ValueError("bad legacy")
        self.mass = {j:self.n+1+k for k,j in enumerate(self.masked)}
        self.w = [list(r)+[r[-1]]*len(self.masked) for r in legacy]
    def raw(self, active):
        return read(self.w,active)
    def predict(self, active):
        out = self.raw(active)
        mass = [out[self.mass.get(j,self.n)] for j in range(self.n)]
        return [out[j]/m if m>EPS else None for j,m in enumerate(mass)]
    def learn(self, active, y, valid, eta=.1):
        if len(y)!=self.n or len(valid)!=self.n:
            raise ValueError("bad target")
        out = self.raw(active)
        target = out.copy()
        for j in range(self.n):
            if j not in self.mass and not valid[j]:
                raise ValueError("unmasked output is unavailable")
            if valid[j]:
                if not math.isfinite(y[j]): raise ValueError("bad observed value")
                target[j]=y[j]
                if j in self.mass: target[self.mass[j]]=1.
        target[self.n]=1.
        step(self.w,active,target,eta)
        return target

class Witnesses:
    """Read-only conceptual ledger. Identity != timestamp. Stage != stage.
    None is absent/unknown; False is an explicitly witnessed negative.
    A physical witness requires a measured matching event, not just intent."""
    stages = ("offer","choice","accepted","rendered","heard")
    def __init__(self):
        self.events={}
    def put(self, ident, stage, t, value):
        if stage not in self.stages or value is None: raise ValueError("not a witness")
        key=ident,stage
        data=t,value
        if key in self.events:
            if self.events[key]!=data: raise ValueError("contradictory witness")
            return False
        self.events[key]=data
        return True
    def value(self, ident, stage):
        found=self.events.get((ident,stage))
        return found[1] if found is not None else None
    def frame(self, t, stage, width=20):
        return [ident for (ident,s),(u,v) in self.events.items()
                if s==stage and t-width<u<=t]

def opportunity(s,o,a,offered,eta=Q(1,10)):
    return (1-eta)*s+eta*a,(1-eta)*o+eta*offered

class TestMask(unittest.TestCase):
    def test_legacy_shared_mass_changes_held_body(self):
        w=[[.0,.1,.2]]  # sound, body numerator, shared mass
        old=read(w,[0]); self.assertEqual(old[1]/old[2],.5)
        # freeze body numerator, learn valid sound and global mass
        step(w,[0],[1.,old[1],1.])
        new=read(w,[0])
        self.assertEqual(new[1],old[1])
        self.assertAlmostEqual(new[1]/new[2],.1/.28)
        self.assertNotAlmostEqual(new[1]/new[2],.5)
    def test_migration_all_subsets(self):
        old=[[.31,.12,.22,.4],[.1,.2,.35,.7],[0.,0.,0.,0.]]
        f=MaskedField(old,[1,2])
        for k in range(1,4):
            for a in itertools.combinations(range(3),k):
                out=read(old,a)
                want=[v/out[-1] if out[-1]>EPS else None for v in out[:-1]]
                self.assertEqual(f.predict(a),want)
    def test_independent_masks_preserve_overlapping_predictions(self):
        f=MaskedField([[.1,.2,.3,.5],[.3,.1,.4,.8],[.2,.3,.4,.7]],[1,2])
        probes=list(itertools.chain.from_iterable(itertools.combinations(range(3),k) for k in range(1,4)))
        before=[f.predict(a)[1:] for a in probes]
        raw=[r.copy() for r in f.w]
        for i in range(50):
            f.learn([i%3,(i+1)%3],[.8,None,None],[True,False,False])
        self.assertEqual(before,[f.predict(a)[1:] for a in probes])
        for a,b in zip(raw,f.w):
            self.assertEqual([a[j] for j in [1,2,4,5]],[b[j] for j in [1,2,4,5]])
    def test_fresh_body_changes_only_observed_body(self):
        f=MaskedField([[.2,.1,.3,.5],[.2,.1,.3,.5]],[1,2])
        old=f.predict([0,1]); f.learn([0,1],[.4,.9,None],[True,True,False])
        new=f.predict([0,1])
        self.assertGreater(new[1],old[1]); self.assertEqual(new[2],old[2])
    def test_new_observation_equal_value_still_updates_mass(self):
        f=MaskedField([[.2,.1,.5]],[1]); x=f.predict([0])
        # fresh observation happens to agree exactly with prior prediction
        f.learn([0],[.4,.2],[True,True])
        self.assertAlmostEqual(f.predict([0])[1],x[1])
        self.assertGreater(f.raw([0])[3],.5)
    def test_missing_not_zero(self):
        f=MaskedField([[0.,0.,0.]],[1])
        for _ in range(10): f.learn([0],[.6,None],[True,False])
        self.assertIsNone(f.predict([0])[1])
        f.learn([0],[.6,0.],[True,True])
        self.assertEqual(f.predict([0])[1],0.)
    def test_nonfinite_valid_observation_refused_without_update(self):
        f=MaskedField([[.2,.1,.5]],[1]); x=[r.copy() for r in f.w]
        with self.assertRaises(ValueError): f.learn([0],[.4,float('nan')],[True,True])
        self.assertEqual(f.w,x)
    def test_negative_mass_all_targets_one(self):
        w=[[0.] for _ in range(8)]
        for active in ([0,1,2],[0,3,4],[1,5,6]):
            for _ in range(100):step(w,active,[1.])
        self.assertGreater(read(w,[0,1,7])[0],1.)
        step(w,[0,1,7],[1.])
        self.assertLess(w[7][0],0.)
    def test_mass_is_not_independent_receipt_count(self):
        w=[[0.]]
        for _ in range(100):step(w,[0],[1.])
        self.assertLess(w[0][0],1.)
        self.assertGreater(w[0][0],.9999)

class TestWitness(unittest.TestCase):
    def test_choice_not_accepted_not_rendered(self):
        w=Witnesses();w.put('a','offer',100,True);w.put('a','choice',100,True)
        self.assertIsNone(w.value('a','accepted'));self.assertIsNone(w.value('a','rendered'))
        w.put('a','accepted',110,False)
        self.assertFalse(w.value('a','accepted'));self.assertIsNone(w.value('a','heard'))
    def test_port_acceptance_not_heard(self):
        w=Witnesses();w.put('a','accepted',110,True)
        self.assertIsNone(w.value('a','rendered'));self.assertIsNone(w.value('a','heard'))
    def test_two_distinct_events_one_frame(self):
        w=Witnesses()
        w.put('a','offer',101,True);w.put('b','offer',101,True)
        self.assertEqual(set(w.frame(120,'offer')),{'a','b'})
        self.assertEqual(w.frame(140,'offer'),[])
    def test_duplicates_not_new(self):
        w=Witnesses();self.assertTrue(w.put('a','offer',100,True))
        self.assertFalse(w.put('a','offer',100,True))
        with self.assertRaises(ValueError):w.put('a','offer',100,False)
        self.assertEqual(w.frame(100,'offer'),['a'])

class TestOpportunity(unittest.TestCase):
    def test_effective_gain(self):
        eta=Q(1,10);o=Q(1,20);p=Q(3,5);s=o*p
        ss,oo=opportunity(s,o,1,1,eta)
        gain=eta/((1-eta)*o+eta)
        self.assertEqual(ss/oo,p+gain*(1-p))
        self.assertEqual(gain,Q(20,29))
        self.assertGreater(gain,eta)
    def test_nonoffer_same_ratio_thinner_mass(self):
        s,o=Q(3,5),Q(1)
        for _ in range(50):s,o=opportunity(s,o,0,0)
        self.assertEqual(s/o,Q(3,5))
        gain=Q(1,10)/(Q(9,10)*o+Q(1,10))
        self.assertGreater(gain,Q(95,100))
    def test_conditional_mean_no_consequence(self):
        p,o=Q(3,5),Q(1,20);s=p*o; eta=Q(1,10)
        ratios=[]
        for a in (0,1):
            ss,oo=opportunity(s,o,a,1,eta);ratios.append(ss/oo)
        self.assertEqual((1-p)*ratios[0]+p*ratios[1],p)
        gain=eta/((1-eta)*o+eta)
        h=sum(x*y*(1-y) for x,y in zip((1-p,p),ratios))
        self.assertEqual(h,(1-gain**2)*p*(1-p))

if __name__=="__main__":
    unittest.main(verbosity=2)
