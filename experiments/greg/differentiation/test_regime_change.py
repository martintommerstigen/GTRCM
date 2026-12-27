"""New negative and robustness tests: noise, hidden regime change.
Run: OPENBLAS_NUM_THREADS=1 python3 -B test_regime_change.py path/to/greg_felt_hoere.py
"""
import unittest,json
import numpy as np
from test_differentiation import pair,later,N,scope
from residual_lens import ResidualLens

def train(seed,sign=1.,key=scope,noise=.12):
    rng=np.random.default_rng(seed)
    f=ResidualLens(N,key);g=ResidualLens(N,key)
    ident=0
    for _ in range(640):
        X=pair(rng);Y=np.array([sign*later(x) for x in X])+rng.normal(0,noise,2)
        YY=Y if rng.integers(0,2) else Y[::-1]
        for x,y,yy in zip(X,Y,YY):
            ident+=1;f.observe(ident,key,x,0.,y);g.observe(ident,key,x,0.,yy)
    f.seal();g.seal()
    return f,g
def eval_pair(f,g,seed,sign=1.,key=scope,noise=.12):
    rng=np.random.default_rng(seed);b=e=h=0.
    for _ in range(320):
        for x in pair(rng,shifted=True):
            y=sign*later(x)+rng.normal(0,noise)
            b+=y*y;e+=(f.predict(key,x,0.)-y)**2;h+=(g.predict(key,x,0.)-y)**2
    return (1-e/b,1-h/b)
class TestRegime(unittest.TestCase):
    def test_noisy_contingent_yoked(self):
        results=[]
        for seed in range(261232,261237):
            f,g=train(seed);a,b=eval_pair(f,g,seed+500)
            results.append(dict(seed=seed,contingent_gain=a,yoked_gain=b))
            self.assertGreaterEqual(a,.5);self.assertLess(b,.2)
        print("noisy",json.dumps(results))
    def test_frozen_history_can_be_harmful_in_new_regime(self):
        f,g=train(261240,noise=0.);w=f.w.copy()
        old=eval_pair(f,g,261441,noise=0.)[0]
        reversed_gain=eval_pair(f,g,261441,sign=-1.,noise=0.)[0]
        self.assertGreater(old,.99);self.assertLess(reversed_gain,-2.9)
        # New context identity provided by experiment, not discovered by lens.
        changed=('distinct-available-context','executed-contact')
        f2,g2=train(261242,sign=-1.,key=changed,noise=0.)
        fixed=eval_pair(f2,g2,261441,sign=-1.,key=changed,noise=0.)[0]
        self.assertGreater(fixed,.99);self.assertTrue(np.array_equal(w,f.w))
        self.assertEqual(f2.predict(scope,np.linspace(-1,1,N),.625),.625)
        print("drift",json.dumps(dict(old_gain=old,frozen_new_gain=reversed_gain,
              known_new_scope_gain=fixed,old_weights_unchanged=True)))
if __name__=='__main__':unittest.main(verbosity=2)
