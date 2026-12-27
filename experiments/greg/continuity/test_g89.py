"""G89 isolated transaction tests; no live paths."""
import unittest,tempfile,pathlib,json
import numpy as np
from greg_checkpoint_g89 import Store,legacy,digest,loadjson,validate
C=dict(M=8,C=3,dinn=5,tau=[.04,.1],seed=11)
def snap(n=10):
    rng=np.random.default_rng(n);return dict(weights=rng.normal(size=24).astype(np.float32),R=rng.normal(size=(256,5)),
        meta=dict(n=n,nnorm=n,mu=[0.]*5,var=[1.]*5,at=100),
        spor=dict(n=n+2,z=np.zeros((2,18)).tolist(),liv=np.zeros(18).tolist(),at=101),
        runtime={"version":1,"cursor":{"audio_frame":42}},arrays={"rf":np.array([[0.,np.nan]]),"mid":np.arange(9.)})
class TestG89(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.p=pathlib.Path(self.tmp.name);self.st=Store(self.p)
    def tearDown(self):self.tmp.cleanup()
    def equal(self,a,b):
        self.assertEqual(a["meta"],b["meta"]);self.assertEqual(a["spor"],b["spor"]);self.assertEqual(a["runtime"],b["runtime"])
        np.testing.assert_array_equal(a["weights"],b["weights"]);np.testing.assert_array_equal(a["R"],b["R"])
        for k in a["arrays"]:np.testing.assert_array_equal(a["arrays"][k],b["arrays"][k])
    def test_roundtrip_exact_and_mirror(self):
        s=snap();e=self.st.save(s,C);r,f=self.st.load(C);self.assertEqual(e,f);self.equal(s,r)
        self.assertEqual(digest(self.p/"oeyeblikk_oy5.npy"),digest(self.st.root/e["id"]/"weights.npy"))
        self.assertEqual(loadjson(self.p/"oeyeblikk_oy5.json"),s["meta"])
        self.assertEqual(loadjson(self.p/"oeyeblikk_spor.json"),s["spor"])
    def test_injected_failure_does_not_publish(self):
        e=self.st.save(snap(),C)
        for point in ("after_weights","before_current"):
            with self.assertRaises(RuntimeError):self.st.save(snap(11),C,point)
            self.assertEqual(self.st.load(C)[1],e);self.assertEqual(self.st.load(C)[0]["meta"]["n"],10)
        self.assertEqual(self.st.save(snap(12),C)["id"].split("-")[1],"12")
    def test_current_corruption_fails_closed_not_previous(self):
        self.st.save(snap(),C);e=self.st.save(snap(11),C)
        with (self.st.root/e["id"]/"weights.npy").open("r+b") as f:f.seek(-4,2);f.write(b"bad!")
        with self.assertRaises(ValueError):self.st.load(C)
    def test_wrong_layout_and_regression_refused(self):
        self.st.save(snap(),C)
        with self.assertRaises(ValueError):self.st.load(dict(C,seed=12))
        with self.assertRaises(ValueError):self.st.save(snap(9),C)
    def test_pending_final_stop_no_silent_rewind(self):
        self.st.save(snap(),C);self.st.mark_stop(11,13)
        with self.assertRaises(ValueError):self.st.load(C)
        self.st.save(snap(11),C)
        r,_=self.st.load(C);self.assertEqual(r["meta"]["n"],11);self.assertFalse(self.st.pending.exists())
    def test_retention_preserves_last_three(self):
        (self.st.root/"unrelated").mkdir()
        for n in range(10,15):self.st.save(snap(n),C)
        h=self.st.pointer()["history"];self.assertEqual(len(h),3)
        self.assertEqual(len(list(self.st.root.glob("g-*"))),3)
        self.assertTrue((self.st.root/"unrelated").is_dir())
        for e in h:self.st.read_entry(e,C)
    def test_legacy_requires_matching_final_stop(self):
        s=snap();self.st.save(s,C);l=self.p/"log";l.write_text(json.dumps(dict(hendelse="stopp",felt_n=[9],spor_n=12))+ "\n")
        with self.assertRaises(ValueError):legacy(self.p,C,s["R"],l)
        l.write_text(json.dumps(dict(hendelse="stopp",felt_n=[10],spor_n=12))+ "\n")
        r=legacy(self.p,C,s["R"],l);np.testing.assert_array_equal(r["weights"],s["weights"])
        self.assertEqual(r["spor"],s["spor"])
    def test_invalid_weights_do_not_commit(self):
        s=snap();s["weights"][0]=np.nan
        with self.assertRaises(ValueError):self.st.save(s,C)
        self.assertIsNone(self.st.pointer())
    def test_next_update_identical(self):
        s=snap()
        def step(state,x):
            state["weights"]+=np.float32(x);state["meta"]["n"]+=1
            state["spor"]["n"]+=1
            state["spor"]["liv"]=[v+x for v in state["spor"]["liv"]]
        for x in (.1,.2):step(s,x)
        self.st.save(s,C);r,_=self.st.load(C)
        for x in (-.1,.4,.3):step(s,x);step(r,x)
        self.equal(s,r)
if __name__=="__main__":unittest.main(verbosity=2)
