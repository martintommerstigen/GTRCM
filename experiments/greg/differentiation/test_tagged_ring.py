"""Synthetic exact Utring class and tagged replacement tests.
No live data/devices. Temporary PCM is generated numeric constant samples only.
Run python3 -B test_tagged_ring.py path/to/greg_felt_hoere.py.
"""
import ast, pathlib, sys, tempfile, os, unittest
import numpy as np
from tagged_ring import TaggedRing
SOURCE=pathlib.Path(sys.argv.pop(1))
node=next(q for q in ast.parse(SOURCE.read_text()).body if isinstance(q,ast.ClassDef) and q.name=='Utring')

def ar(*values):return np.array(values,dtype=np.int16)

class TestRing(unittest.TestCase):
    def test_actual_legacy_wrap_gap_false_presence(self):
        with tempfile.TemporaryDirectory() as td:
            path=pathlib.Path(td)/'synthetic.pcm'
            env={'UT':path,'os':os,'np':np,'RATE':8000,'NS':10**9}
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(SOURCE),'exec'),env)
            ring=env['Utring'](); start=8000*1000
            def publish(end,val):
                path.write_bytes(np.full(5120,val,dtype='<i2').tobytes())
                os.utime(path,ns=(end*125000,end*125000))
                self.assertTrue(ring.les())
            for k in range(13):
                publish(start+(k+1)*5120-1,k+1)
            self.assertTrue(ring.har.all())
            last=ring.siste; gap=800
            publish(last+gap+5120,100)
            indices=np.arange(last+1,last+gap+1)%ring.N
            # These were not written in the latest wrap, but historical flags
            # and old bytes survive. This is the actual current source class.
            self.assertTrue(ring.har[indices].all())
            self.assertTrue(np.all(ring.x[indices]!=100))
            print("legacy stale present samples",len(indices),
                  "legacy values",sorted(set(ring.x[indices].tolist())))
    def test_wrap_gap_refused_and_real_zero_known(self):
        r=TaggedRing(16);r.ingest(0,np.arange(16,dtype=np.int16),1)
        r.ingest(20,ar(0,5,6,7),2)
        self.assertIsNone(r.window(16,20,2))
        self.assertTrue(np.array_equal(r.known(16,24,2),[0,0,0,0,1,1,1,1]))
        self.assertEqual(r.window(20,21,2).tolist(),[0])
        self.assertIsNone(r.window(0,4,2))
    def test_valid_overlap_idempotent(self):
        r=TaggedRing(8);r.ingest(10,ar(2,3,4),10)
        a=r.ingest(11,ar(3,4,5),11)
        self.assertEqual(a,dict(fresh=1,held=2,conflict=0,expired=0))
        self.assertEqual(r.window(10,14,11).tolist(),[2,3,4,5])
    def test_conflict_not_silently_healed(self):
        r=TaggedRing(8);r.ingest(10,ar(1),10);r.ingest(10,ar(2),11)
        self.assertIsNone(r.window(10,11,11))
        r.ingest(10,ar(1),12);self.assertIsNone(r.window(10,11,12))
    def test_late_availability_not_prior(self):
        r=TaggedRing(8);r.ingest(10,ar(1),10);r.ingest(12,ar(3),12)
        self.assertIsNone(r.window(10,13,12))
        r.ingest(11,ar(2),15)
        self.assertIsNone(r.window(10,13,12))
        self.assertEqual(r.window(10,13,15).tolist(),[1,2,3])
    def test_expired_chunk_never_overwrites_new(self):
        r=TaggedRing(4);r.ingest(10,ar(1,2,3,4),10)
        r.ingest(14,ar(5,6,7,8),11)
        a=r.ingest(10,ar(0,0,0,0),12)
        self.assertEqual(a["expired"],4)
        self.assertEqual(r.window(14,18,12).tolist(),[5,6,7,8])
    def test_future_and_exclusive_boundary(self):
        r=TaggedRing(4);r.ingest(10,ar(1,2),15)
        self.assertIsNone(r.window(10,12,14))
        self.assertEqual(r.window(10,12,15).tolist(),[1,2])
        self.assertIsNone(r.window(10,13,15))
if __name__=='__main__':unittest.main(verbosity=2)
