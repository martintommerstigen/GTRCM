import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import numpy as np

from motion_artifact import save_new,load
from continuing_motion import Continuing
from shadow6 import Observer
from motion_transfer import Fit
from revisit import SIZE


class TestArtifact(unittest.TestCase):
    def test_new_generation(self):
        fits=[Fit(21),Fit(21)]
        for f in fits:f.add(np.eye(21),np.ones((21,2)))
        a=dict(schema=1,train_end_at=1, weights={'learned':[f.weight().tolist() for f in fits]},
               sufficient=[dict(xx=f.xx.tolist(),xy=f.xy.tolist(),n=f.n) for f in fits])
        with TemporaryDirectory() as td:
            p=Path(td)/'first'
            save_new(p,a)
            self.assertEqual(load(p),a)
            with self.assertRaises(FileExistsError):save_new(p,a)
            self.assertEqual(load(p),a)
            m=Observer((-12,12),[0]*SIZE)
            m.cursor=(2,0,0,0,0)
            c=Continuing(m,load(p))
            for f,v in zip(c.fits,a['weights']['learned']):
                self.assertTrue(np.array_equal(f.weight(),np.array(v)))
            m.cursor=(1,0,0,0,0)
            with self.assertRaises(ValueError):Continuing(m,a)
            b=json.loads(p.read_bytes());b['artifact']['train_end_at']=0;p.write_text(json.dumps(b))
            with self.assertRaises(ValueError):load(p)


if __name__=='__main__':
    unittest.main()
