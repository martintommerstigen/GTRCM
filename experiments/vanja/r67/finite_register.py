"""R67: autonomous four-body bistable register and a finite reader.

Conditional classical mechanics (REP/DER/DEM), not GTRCM-GEN.
Run: python3 experiments/vanja/r67/finite_register.py
"""
from fractions import Fraction as F
from dataclasses import dataclass
import unittest


@dataclass(frozen=True)
class Params:
    alpha: F = F(4)
    a2: F = F(3, 2)
    K: F = F(2)
    kappa: F = F(2)
    Kl: F = F(2)
    rho: F = F(2)
    masses: tuple = (F(1), F(1), F(1), F(1))

    def __post_init__(self):
        if self.alpha <= 0 or self.a2 <= 0 or self.K <= 0 or self.kappa <= 0 or self.Kl <= 0 or self.rho < 0:
            raise ValueError("positive alpha,a2,K,kappa,Kl and nonnegative rho required")
        if len(self.masses) != 4 or min(self.masses) <= 0:
            raise ValueError("four positive masses required")


def relative(x):
    b, s, p, l = x
    return s-b, p-b, l-b


def potential(x, P=Params()):
    q, p, l = relative(x)
    return (P.alpha * (p*p-P.a2)**2 / 4 + P.K*q*q/2
            + P.kappa*(p-q)**2/2 + P.Kl*l*l/2 + P.rho*(p-l)**2/2)


def gradients(x, P=Params()):
    q, p, l = relative(x)
    gq = P.K*q + P.kappa*(q-p)
    gp = P.alpha*p*(p*p-P.a2) + P.kappa*(p-q) + P.rho*(p-l)
    gl = P.Kl*l + P.rho*(l-p)
    return (-gq-gp-gl, gq, gp, gl)


def forces(x, P=Params()):
    return tuple(-g for g in gradients(x, P))


def energy(x, v, P=Params()):
    return potential(x, P) + sum((m*vv*vv/2 for m, vv in zip(P.masses, v)), F(0))


def momentum(v, P=Params()):
    return sum((m*vv for m, vv in zip(P.masses, v)), F(0))


def effective_stiffness(P=Params()):
    return P.K*P.kappa/(P.K+P.kappa) + P.Kl*P.rho/(P.Kl+P.rho)


def wells(P=Params()):
    return max(F(0), P.a2 - effective_stiffness(P)/P.alpha)


def saddle_energy(P=Params()):
    return P.alpha*P.a2*P.a2/4


def barrier(P=Params()):
    w = wells(P)
    return P.alpha*w*w/4 if w > 0 else F(0)


def min_energy(P=Params()):
    return saddle_energy(P) - barrier(P)


def stationary_at(p, P=Params()):
    q = P.kappa*p/(P.K+P.kappa)
    l = P.rho*p/(P.Kl+P.rho)
    return (F(0), q, p, l)


def verlet(x0, v0, P=Params(), dt=0.001, steps=1000):
    """Finite-step demonstration, not an analytic proof."""
    x = list(map(float, x0))
    v = list(map(float, v0))
    masses = list(map(float, P.masses))
    e0 = float(energy(x, v, P))
    p0 = x[2]-x[0]
    crossings = []
    max_e_error = 0.0
    for j in range(steps):
        f = forces(x, P)
        v = [vv+0.5*dt*ff/mm for vv, ff, mm in zip(v, f, masses)]
        x = [xx+dt*vv for xx, vv in zip(x, v)]
        f = forces(x, P)
        v = [vv+0.5*dt*ff/mm for vv, ff, mm in zip(v, f, masses)]
        p = x[2]-x[0]
        if p0*p < 0:
            crossings.append((j+1)*dt)
        max_e_error = max(max_e_error, abs(float(energy(x, v, P))-e0))
        p0 = p
    return tuple(crossings), max_e_error, tuple(x), tuple(v)


class Tests(unittest.TestCase):
    def test_effective_reader_loading(self):
        P = Params()
        self.assertEqual(effective_stiffness(P), 2)
        self.assertEqual(wells(P), 1)
        self.assertEqual(saddle_energy(P), F(9,4))
        self.assertEqual(min_energy(P), F(5,4))
        self.assertEqual(barrier(P), 1)

    def test_equilibrium_and_reader_signal(self):
        for p in (-F(1), F(1)):
            x = stationary_at(p)
            self.assertEqual(x, (0, p/2, p, p/2))
            self.assertEqual(forces(x), (0,0,0,0))
            self.assertEqual(potential(x), F(5,4))
            self.assertEqual(x[3]-x[0], p/2)

    def test_no_reader_higher_barrier(self):
        P = Params(rho=F(0))
        self.assertEqual(wells(P), F(5,4))
        self.assertEqual(barrier(P), F(25,16))
        self.assertEqual(stationary_at(F(1),P)[3],0)

    def test_strong_reader_erases_two_well_structure(self):
        critical = Params(Kl=F(10),rho=F(10))
        strong = Params(Kl=F(12),rho=F(12))
        self.assertEqual(effective_stiffness(critical),6)
        self.assertEqual(wells(critical),0)
        self.assertEqual(effective_stiffness(strong),7)
        self.assertEqual(wells(strong),0)
        self.assertEqual(barrier(strong),0)

    def test_reader_weak_limit(self):
        weak = Params(rho=F(1,1000))
        p=F(1)
        l=stationary_at(p,weak)[3]
        self.assertEqual(l,F(1,2001))
        self.assertLess(effective_stiffness(weak),F(1001,1000))

    def test_saddle_minimization_exact(self):
        P=Params()
        self.assertEqual(potential((0,0,0,0),P),saddle_energy(P))
        for q,l in [(F(1),F(0)),(F(0),F(1)),(F(1,3),F(-1,2))]:
            self.assertGreater(potential((0,q,0,l),P),saddle_energy(P))

    def test_energy_below_saddle_protects_sign(self):
        x=stationary_at(-F(1))
        v=(F(0),F(1,2),F(0),F(0))
        self.assertEqual(energy(x,v),F(11,8))
        self.assertLess(energy(x,v),saddle_energy())

    def test_energy_above_saddle_not_sufficient_dark_mode(self):
        x=stationary_at(-F(1));v=(F(0),F(2),F(0),F(-2))
        self.assertEqual(energy(x,v),F(21,4))
        self.assertGreater(energy(x,v),saddle_energy())
        # Exact invariant: b=0, p=-1, q=-1/2+sin(2t), l=-1/2-sin(2t).
        for d in (F(-1),F(-1,2),F(0),F(1,2),F(1)):
            x=(F(0),-F(1,2)+d,F(-1),-F(1,2)-d)
            f=forces(x)
            self.assertEqual(f[0],0)
            self.assertEqual(f[2],0)
            self.assertEqual(f[1],-4*d)
            self.assertEqual(f[3],4*d)

    def test_translations_and_momentum(self):
        x=(F(2),F(3),F(-1),F(4))
        shifted=tuple(xx+F(7,3) for xx in x)
        self.assertEqual(potential(x),potential(shifted))
        self.assertEqual(forces(x),forces(shifted))
        self.assertEqual(sum(forces(x)),0)

    def test_energy_derivative_zero(self):
        x=(F(1),F(-2),F(3),F(5));v=(F(1,3),F(2),F(-1),F(5,2))
        f=forces(x);g=gradients(x)
        self.assertEqual(sum((vv*(ff+gg) for vv,ff,gg in zip(v,f,g)),F(0)),0)

    def test_recipient_backaction(self):
        x=(F(0),F(0),F(1),F(0))
        self.assertEqual(forces(x)[3],F(2))
        self.assertEqual(gradients(x)[2],F(2))
        self.assertEqual(sum(forces(x)),0)

    def test_switching_is_conditional_not_permanent(self):
        x=stationary_at(-F(1))
        crosses, err, xf, vf = verlet(x,(0,0,2.5,0),dt=0.001,steps=5000)
        self.assertGreaterEqual(len(crosses),2)
        self.assertGreater(crosses[0],0.45)
        self.assertLess(crosses[0],0.60)
        self.assertGreater(crosses[1],2.0)
        self.assertLess(err,1e-4)
        self.assertAlmostEqual(sum(vf),2.5,places=9)

    def test_low_energy_no_switch_numerical(self):
        x=stationary_at(-F(1))
        crosses, err, xf, vf=verlet(x,(0,0,0.5,0),dt=0.001,steps=4000)
        self.assertEqual(crosses, ())
        self.assertLess(err,1e-4)

    def test_reader_loading_changes_threshold(self):
        base=Params(rho=F(0));loaded=Params()
        self.assertGreater(barrier(base),barrier(loaded))
        self.assertGreater(wells(base),wells(loaded))

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):Params(alpha=0)
        with self.assertRaises(ValueError):Params(K=0)
        with self.assertRaises(ValueError):Params(rho=-1)
        with self.assertRaises(ValueError):Params(masses=(F(1),F(0),F(1),F(1)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
