import unittest
import math
import numpy as np
from soelve_quantum_bridge import audit, coin, walk_step, witness_interferometer,dispersion

class PhysicsTests(unittest.TestCase):
    def test_walk(self):
        data=audit(n=97,steps=24,theta=.09)
        self.assertEqual(data['lattice']['signals_outside_internal_event_cone'],0)

    def test_unitary_coin(self):
        for th in [0.,.03,.3,1.3,math.pi]:
            c=coin(th)
            self.assertTrue(np.allclose(c.conj().T@c,np.eye(2),atol=1e-14))

    def test_witness(self):
        for phase in np.linspace(-2*math.pi,2*math.pi,25):
            bare,_=witness_interferometer(float(phase),False)
            observed,_=witness_interferometer(float(phase),True)
            self.assertAlmostEqual(float(bare[0]),math.cos(phase/2)**2,places=13)
            self.assertAlmostEqual(float(observed[0]),.5,places=13)

    def test_dispersion(self):
        self.assertAlmostEqual(dispersion(0.,0.),0.)
        self.assertAlmostEqual(dispersion(0.,.2),.2)

if __name__=='__main__': unittest.main()
