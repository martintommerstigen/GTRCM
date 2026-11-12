"""GTRCM R59: conditional cross-arity identifiability, not fundamental gravity.

A shared contact kernel K acts on pair coordinate X_i-X_j and a genuine
connected triple coordinate X_i+X_j-2X_k. Independent centered profiles
with finite variance suffice for second-cumulant identities; Gaussian
profiles are an explicit dynamical realization. No nature data.
"""
import math
import unittest


def gaussian(x, variance):
    if variance <= 0:
        raise ValueError("positive variance required")
    return math.exp(-x*x/(2*variance))/math.sqrt(2*math.pi*variance)


def pair_width(vi, vj, vk):
    if min(vi, vj, vk) <= 0:
        raise ValueError("positive variances required")
    return vi + vj + vk


def triple_width(vi, vj, vk, kernel):
    if min(vi, vj, vk, kernel) <= 0:
        raise ValueError("positive variances required")
    return vi + vj + 4*vk + kernel


def normalized_spectrum(p, variance):
    return math.exp(-0.5*variance*p*p)


def width_from_spectrum(p, normalized_amplitude):
    if p == 0 or not 0 < normalized_amplitude <= 1:
        raise ValueError("nonzero p and positive normalized spectrum required")
    return -2*math.log(normalized_amplitude)/(p*p)


def recover_from_pair_and_triple(s12, s13, s23, t123):
    """Unique inverse under the SAME kernel variance for pairs and triple."""
    v3 = (t123-s12)/4
    v1 = v3+s12-s23
    v2 = v3+s12-s13
    kernel = s12-v1-v2
    if min(v1, v2, v3, kernel) <= 0:
        raise ValueError("data incompatible with positive shared Gaussian widths")
    return (v1, v2, v3, kernel)


def shifted(v, kernel, delta, triple_kernel=None):
    """Pair gauge; if triple_kernel is independent it can shift by -6 delta."""
    shifted_v = tuple(x+delta for x in v)
    pair_k = kernel-2*delta
    triple_k = (kernel if triple_kernel is None else triple_kernel)-6*delta
    if min(*shifted_v, pair_k, triple_k) <= 0:
        raise ValueError("shifted variances must be positive")
    return shifted_v, pair_k, triple_k


def triple_force(x1, x2, x3, v1, v2, v3, kernel, coupling=1):
    """Connected 3-body U= coupling*G_T(X1+X2-2X3)."""
    y = x1+x2-2*x3
    width = triple_width(v1,v2,v3,kernel)
    d = coupling*y/width*gaussian(y,width)
    return (d,d,-2*d)


def simpson(f, lo, hi, n=1200):
    if n < 2 or n % 2:
        raise ValueError("even positive n required")
    h=(hi-lo)/n
    return h/3*(f(lo)+f(hi)+sum((4 if j%2 else 2)*f(lo+j*h) for j in range(1,n)))


class CrossArityTests(unittest.TestCase):
    def test_recover_all_widths_without_absolute_amplitude(self):
        v=(1.,2.,3.); k=5.
        p12=pair_width(v[0],v[1],k)
        p13=pair_width(v[0],v[2],k)
        p23=pair_width(v[1],v[2],k)
        t=triple_width(*v,k)
        recovered=recover_from_pair_and_triple(p12,p13,p23,t)
        self.assertEqual(recovered,(1.,2.,3.,5.))

    def test_shape_widths_ignore_coupling_amplitude(self):
        for width in (8.,9.,10.,20.):
            for coupling in (0.3,7.5):
                p=0.5
                a0=coupling
                ap=coupling*normalized_spectrum(p,width)
                self.assertAlmostEqual(width_from_spectrum(p,ap/a0),width,places=12)

    def test_pair_gauge_survives_but_connected_triple_breaks(self):
        v=(1.,2.,3.); k=9.
        delta=1.
        vp=tuple(x+delta for x in v); kp=k-2*delta
        for i,j in ((0,1),(0,2),(1,2)):
            self.assertEqual(pair_width(v[i],v[j],k),pair_width(vp[i],vp[j],kp))
        self.assertEqual(triple_width(*vp,kp)-triple_width(*v,k),4*delta)

    def test_triple_contact_translation_invariance_and_recoil(self):
        args=(1.,2.,3.,5.)
        x=(0.2,-0.6,1.3)
        f=triple_force(*x,*args)
        self.assertAlmostEqual(sum(f),0.,places=15)
        for offset in (-10.,0.5,5.):
            fp=triple_force(*(z+offset for z in x),*args)
            for a,b in zip(f,fp):
                self.assertAlmostEqual(a,b,places=14)

    def test_triple_force_matches_gradient(self):
        x=(0.2,-0.6,1.3)
        v=(1.,2.,3.,5.)
        width=triple_width(*v)
        def U(q): return gaussian(q[0]+q[1]-2*q[2],width)
        h=1e-5
        force=triple_force(*x,*v)
        for j in range(3):
            plus=list(x); minus=list(x)
            plus[j]+=h;minus[j]-=h
            fd=-(U(plus)-U(minus))/(2*h)
            self.assertAlmostEqual(force[j],fd,delta=1e-11)

    def test_triple_kernel_independence_restores_blind_direction(self):
        v=(1.,2.,3.); k2=9.; k3=11.; delta=1.
        vp,k2p,k3p=shifted(v,k2,delta,triple_kernel=k3)
        for i,j in ((0,1),(0,2),(1,2)):
            self.assertEqual(pair_width(v[i],v[j],k2),pair_width(vp[i],vp[j],k2p))
        self.assertEqual(triple_width(*v,k3),triple_width(*vp,k3p))
        self.assertNotEqual(v,vp)

    def test_false_shared_kernel_inference_detected_by_held_out_contact(self):
        v=(1.,2.,3.); k2=9.; k3=11.
        widths=(pair_width(v[0],v[1],k2),pair_width(v[0],v[2],k2),
                pair_width(v[1],v[2],k2),triple_width(*v,k3))
        inferred=recover_from_pair_and_triple(*widths)
        self.assertNotEqual(inferred,(*v,k2))
        self.assertAlmostEqual(inferred[2]-v[2],(k3-k2)/4)

    def test_positivity_and_invalid_inversions(self):
        with self.assertRaises(ValueError): pair_width(0,2,5)
        with self.assertRaises(ValueError): triple_width(1,-1,3,5)
        with self.assertRaises(ValueError): recover_from_pair_and_triple(8,9,10,8)
        with self.assertRaises(ValueError): shifted((1,2,3),9,2,triple_kernel=11)
        with self.assertRaises(ValueError): width_from_spectrum(0,0.3)

    def test_analytic_triple_convolution_against_independent_quadrature(self):
        v1,v2,v3,k=0.5,1.2,0.8,2.1
        y=0.7
        inner=4*v3+k
        outer=simpson(lambda z1:gaussian(z1,v1)*
                      simpson(lambda z2:gaussian(z2,v2)*gaussian(y+z1+z2,inner),
                              -11,11,400),-11,11,400)
        self.assertAlmostEqual(outer,gaussian(y,triple_width(v1,v2,v3,k)),delta=2e-11)

    def test_nongaussian_finite_variance_cumulants(self):
        v=(1.,2.,3.); b=0.7; kernel=2*b*b
        h=0.0005
        def phi_pair(i,j,p):
            return (math.cos(math.sqrt(v[i])*p)*math.cos(math.sqrt(v[j])*p)
                    /(1+b*b*p*p))
        def phi_triple(p):
            return (math.cos(math.sqrt(v[0])*p)*math.cos(math.sqrt(v[1])*p)
                    *math.cos(2*math.sqrt(v[2])*p)/(1+b*b*p*p))
        def curvature(phi):
            return -(math.log(phi(h))-2*math.log(phi(0))+math.log(phi(-h)))/(h*h)
        s12=curvature(lambda p:phi_pair(0,1,p))
        s13=curvature(lambda p:phi_pair(0,2,p))
        s23=curvature(lambda p:phi_pair(1,2,p))
        t=curvature(phi_triple)
        for actual,expected in zip((s12,s13,s23,t),
                                   (pair_width(v[0],v[1],kernel),
                                    pair_width(v[0],v[2],kernel),
                                    pair_width(v[1],v[2],kernel),
                                    triple_width(*v,kernel))):
            self.assertAlmostEqual(actual,expected,delta=1e-5)
        for actual,expected in zip(recover_from_pair_and_triple(s12,s13,s23,t),
                                   (*v,kernel)):
            self.assertAlmostEqual(actual,expected,delta=1e-5)

    def test_correlated_profiles_break_variance_addition(self):
        independent_prediction=pair_width(1.,1.,1.)
        correlated_actual=1.
        self.assertEqual(independent_prediction,3.)
        self.assertNotEqual(independent_prediction,correlated_actual)

    def test_single_triple_suffices_with_three_crossed_pairs(self):
        for v,k in [((1.,2.,3.),5.),((0.5,4.,2.),9.),((2.,2.,2.),3.)]:
            s12=pair_width(v[0],v[1],k)
            s13=pair_width(v[0],v[2],k)
            s23=pair_width(v[1],v[2],k)
            t=triple_width(*v,k)
            got=recover_from_pair_and_triple(s12,s13,s23,t)
            for a,b in zip(got,(*v,k)):
                self.assertAlmostEqual(a,b,places=14)


if __name__=='__main__':
    unittest.main(verbosity=2)
