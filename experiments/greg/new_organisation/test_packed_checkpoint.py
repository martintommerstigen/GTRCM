import numpy as np
import json,tempfile,unittest,zipfile
from pathlib import Path
from packed_plastic import Plastic
from packed_checkpoint import write,load

class Test(unittest.TestCase):
    def test_continuity(self):
        a=Plastic(9001);rows=np.arange(0,a.n,100,dtype=np.uint32);ids=np.unique(a.src[rows].ravel())
        rng=np.random.default_rng(723)
        b=None
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.npz'
            for seq in range(1,1401):
                x=rng.uniform(-1,1,len(ids)).astype(np.float32)
                values=[]
                for f in (a,) if b is None else (a,b):
                    known=np.ones(len(ids),dtype=np.bool_)
                    if seq==873:
                        s=f.src[rows[:1]][0,0];known[ids==s]=False
                    f.offer(ids,seq,x,known)
                    v=f.val[f.src[rows]]
                    y=1.2*v[:,0]+.85*v[:,3 if seq<601 else 6]
                    values.append(f.predict(rows)[0].copy())
                    f.meet(rows,seq,y)
                if b is not None:
                    self.assertTrue(np.array_equal(*values))
                    self.assertEqual(a.edges_updated,b.edges_updated)
                    for k,v in vars(a).items():
                        if isinstance(v,np.ndarray):self.assertTrue(np.array_equal(v,getattr(b,k)),k)
                if seq in (73,600,849,1200):
                    write(a,p);b=load(p)
                    for k,v in vars(a).items():
                        if isinstance(v,np.ndarray):self.assertTrue(np.array_equal(v,getattr(b,k)),k)
            self.assertGreater(int(a.renewals.sum()),0)
            print('A4 continuity compared',1400-73,'steps; file bytes',p.stat().st_size,'renewals',int(a.renewals.sum()))
    def test_reject(self):
        a=Plastic(9001)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'ok.npz';write(a,p);q=Path(d)/'bad.npz'
            with np.load(p,allow_pickle=False) as f:
                data={k:f[k] for k in f.files}
            data['w'][0,0]=.1;np.savez(q,**data)
            with self.assertRaises(ValueError):load(q)
            data['w']=a.w.astype(np.float64);np.savez(q,**data)
            with self.assertRaises(ValueError):load(q)
            data['w']=a.w.copy();data.pop('credit');np.savez(q,**data)
            with self.assertRaises(ValueError):load(q)
            q.write_bytes(p.read_bytes()[:1000])
            with self.assertRaises((ValueError,zipfile.BadZipFile,EOFError)):load(q)
            self.assertEqual(load(p).edges_updated,0)
if __name__=='__main__':unittest.main(verbosity=2)
