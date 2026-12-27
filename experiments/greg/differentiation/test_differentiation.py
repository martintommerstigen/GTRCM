"""Synthetic derivative experiment using the exact pure _rader source.
Run: OPENBLAS_NUM_THREADS=1 python3 -B test_differentiation.py /.../greg_felt_hoere.py
No import of live module or user sound. No audio output.
"""
import ast, pathlib, sys, unittest, json
import numpy as np
from residual_lens import ResidualLens

SOURCE=pathlib.Path(sys.argv.pop(1))
tree=ast.parse(SOURCE.read_text())
names={'RATE','BLOKK','FREQ','C','HANN'}
body=[q for q in tree.body if (isinstance(q,ast.Assign) and len(q.targets)==1
       and isinstance(q.targets[0],ast.Name) and q.targets[0].id in names)
       or (isinstance(q,ast.FunctionDef) and q.name=='_rader')]
env={'np':np};exec(compile(ast.Module(body=body,type_ignores=[]),str(SOURCE),'exec'),env)
rader=env['_rader'];N=env['BLOKK']
t=np.arange(N)
# hidden simulated relation with a later sensor, not desired output/reward.
# The learner never receives this kernel.
kernel=np.exp(-(N-1-t)/26.)-np.exp(-t/26.)
kernel/=np.linalg.norm(kernel)
scope=('local-legacy-neighbourhood','executed-contact')
def norm(x):
    x=x-x.mean();return x/max(np.linalg.norm(x),1e-12)
def pair(rng, shifted=False):
    # Original non-musical numerical transients with variable locations,
    # shapes, amplitude and sign. No sound from Greg/user is read.
    x=rng.normal(0,0.15 if shifted else .08,N)
    for _ in range(3 if shifted else 2):
        c=rng.uniform(5,N-6);w=rng.uniform(1.,14. if shifted else 8.)
        x+=rng.uniform(-2,2)*np.exp(-.5*((t-c)/w)**2)
    x*=rng.uniform(.3,2.5)
    return np.stack([x,x[::-1]])
def later(x):
    return .8*np.dot(norm(x),kernel)
def metrics(seed):
    rng=np.random.default_rng(seed)
    a=ResidualLens(N,scope);yoke=ResidualLens(N,scope)
    ident=0
    for _ in range(320):
        X=pair(rng);Y=np.array([later(x) for x in X])
        # within-pair random re-pairing preserves exact pair marginal
        # and same old nine features, breaks reliable contingent ordering.
        YY=Y if rng.integers(0,2) else Y[::-1]
        for x,y,yy in zip(X,Y,YY):
            ident+=1;a.observe(ident,scope,x,0.,y);yoke.observe(ident,scope,x,0.,yy)
    a.seal();yoke.seal()
    base=good=bad=0.
    for _ in range(160):
        for x in pair(rng,shifted=True):
            y=later(x);base+=y*y
            good+=(a.predict(scope,x,0.)-y)**2
            bad+=(yoke.predict(scope,x,0.)-y)**2
            # no actuation or transfer to untested legacy context
            assert a.predict(('other','executed-contact'),x,.375)==.375
            assert a.predict(('local-legacy-neighbourhood','no-contact'),x,-.125)==-.125
    saved=a.w.copy();gram=a.gram.copy()
    assert not a.observe(ident,scope,np.ones(N),0.,1.)
    assert not a.observe(ident+1,scope,np.ones(N),0.,None)
    assert np.array_equal(saved,a.w) and np.array_equal(gram,a.gram)
    return dict(seed=seed,base_mse=base/320,contingent_mse=good/320,
                yoked_mse=bad/320,contingent_gain=1-good/base,yoked_gain=1-bad/base,
                fresh_contacts=a.count,weights=a.w.size,stored_stats_bytes=a.gram.nbytes+a.cross.nbytes)

class TestDifferentiation(unittest.TestCase):
    def test_actual_ear_reversal_equivalence(self):
        rng=np.random.default_rng(1)
        X=np.concatenate([pair(rng) for _ in range(128)])
        A=rader(X)[::2];B=rader(X)[1::2]
        self.assertTrue(np.allclose(A,B,rtol=1e-9,atol=1e-9))
        self.assertTrue(np.any(np.abs(X[::2]-X[1::2])>.1))
        print("ear max absolute reverse difference",float(np.max(np.abs(A-B))))
    def test_contingent_split_yoked_retention(self):
        results=[metrics(i+261227) for i in range(5)]
        print(json.dumps(results))
        for r in results:
            self.assertGreaterEqual(r["contingent_gain"],.8)
            self.assertLess(r["yoked_gain"],.2)
    def test_unknown_is_not_observed_zero(self):
        f=ResidualLens(N,scope);x=np.linspace(-1,1,N)
        self.assertFalse(f.observe(1,scope,x,0.,None))
        self.assertEqual(f.count,0)
        self.assertTrue(f.observe(2,scope,x,1.,0.))
        self.assertEqual(f.count,1)
        f.seal();self.assertLess(f.predict(scope,x,1.),.001)
    def test_provisional_is_not_operative_until_sealed(self):
        f=ResidualLens(N,scope);x=np.linspace(-1,1,N)
        f.observe(1,scope,x,0.,1.)
        self.assertEqual(f.predict(scope,x,0.),0.)
        f.seal();self.assertGreater(f.predict(scope,x,0.),.999)
if __name__=='__main__':unittest.main(verbosity=2)
