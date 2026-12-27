"""Compare reference and vectorized ring with varied synthesized contacts."""
import unittest,time,json
import numpy as np
from tagged_ring import TaggedRing
from vector_tagged_ring import VectorTaggedRing
class TestVector(unittest.TestCase):
    def test_randomized_reference_equivalence(self):
        rng=np.random.default_rng(261227);a=TaggedRing(64);b=VectorTaggedRing(64);cursor=0
        for n in range(250):
            if rng.integers(0,3)==0:start=max(0,cursor-int(rng.integers(1,120)))
            else:start=cursor+int(rng.integers(0,10))
            k=int(rng.integers(0,100));x=rng.integers(-4,5,k,dtype=np.int16)
            cursor=max(cursor,start+k)
            self.assertEqual(a.ingest(start,x,n),b.ingest(start,x,n))
            for attr in ("tag","data","valid","available"):
                self.assertTrue(np.array_equal(getattr(a,attr),getattr(b,attr)),(n,attr))
            self.assertEqual(a.latest,b.latest)
            beg=max(0,a.latest-20);end=max(0,a.latest+1)
            self.assertTrue(np.array_equal(a.known(beg,end,n),b.known(beg,end,n)))
            x1=a.window(beg,end,n);x2=b.window(beg,end,n)
            if x1 is None:self.assertIsNone(x2)
            else:self.assertTrue(np.array_equal(x1,x2))
    def test_short_cost_probe(self):
        data=np.zeros(5120,dtype=np.int16)
        times={}
        for cls in (TaggedRing,VectorTaggedRing):
            r=cls(64000);t=time.perf_counter()
            for k in range(20):r.ingest(k*5120,data,k)
            times[cls.__name__]=(time.perf_counter()-t)*1000
        print("isolated_ms_20_chunks",json.dumps(times))
if __name__=='__main__':unittest.main(verbosity=2)
