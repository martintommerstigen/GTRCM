"""R60: within-arity geometry contrast; conditional second-cumulant identifiability.

No GTRCM generative law, gravity, or empirical nature data. Standard library only.
All v are VARIANCES, not standard deviations.
"""
import itertools
import math
import unittest

A = (1, 1, -2)
B = (1, 2, -3)
C = (2, 1, -3)


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def pair_widths(v, k2):
    if len(v)!=3 or min(*v,k2)<=0:
        raise ValueError('positive three profile variances and pair kernel required')
    return (v[0]+v[1]+k2, v[0]+v[2]+k2, v[1]+v[2]+k2)


def contact_width(v, k3, a):
    if len(v)!=3 or len(a)!=3 or min(*v,k3)<=0 or sum(a)!=0 or all(z==0 for z in a):
        raise ValueError('positive variances and nontrivial translation-invariant contact required')
    return sum(x*x*y for x,y in zip(a,v))+k3


def recover(s12,s13,s23,ta,tb):
    """Invert pair + two geometry widths, K2 and K3 unrelated but K3 common to A,B."""
    d1=s12-s23   # v1-v3
    d2=s12-s13   # v2-v3
    qa=sum(z*z for z in A)
    qb=sum(z*z for z in B)
    v3=(tb-ta-sum((b*b-a*a)*d for a,b,d in zip(A,B,(d1,d2,0))))/(qb-qa)
    v1=v3+d1
    v2=v3+d2
    k2=s12-v1-v2
    k3=ta-sum(ai*ai*vi for ai,vi in zip(A,(v1,v2,v3)))
    if min(v1,v2,v3,k2,k3)<=0:
        raise ValueError('observations incompatible with positive variances')
    return v1,v2,v3,k2,k3


def gauge(v,k2,k3a,k3b,delta):
    vp=tuple(x+delta for x in v)
    k2p=k2-2*delta
    k3ap=k3a-sum(z*z for z in A)*delta
    k3bp=k3b-sum(z*z for z in B)*delta
    if min(*vp,k2p,k3ap,k3bp)<=0:
        raise ValueError('nonpositive gauge shift')
    return vp,k2p,k3ap,k3bp


def gaussian(y,v):
    return math.exp(-y*y/(2*v))/math.sqrt(2*math.pi*v)


def force(x,v,k3,a,amplitude=1.):
    y=dot(x,a)
    t=contact_width(v,k3,a)
    return tuple(amplitude*ai*y*gaussian(y,t)/t for ai in a)


def determinant_int(matrix):
    n=len(matrix)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)) *
               math.prod(matrix[i][p[i]] for i in range(n))
               for p in itertools.permutations(range(n)))


class GeometryContrast(unittest.TestCase):
    def test_rank_five_determinant(self):
        rows=[[1,1,0,1,0],[1,0,1,1,0],[0,1,1,1,0],
              [1,1,4,0,1],[1,4,9,0,1]]
        self.assertEqual(determinant_int(rows),-8)

    def test_recover_two_independent_kernels(self):
        v=(1.,2.,3.); k2=5.; k3=11.
        s=pair_widths(v,k2)
        ta=contact_width(v,k3,A)
        tb=contact_width(v,k3,B)
        self.assertEqual((*s,ta,tb),(8.,9.,10.,26.,47.))
        self.assertEqual(recover(*s,ta,tb),(*v,k2,k3))

    def test_multiple_parameter_sets(self):
        for v,k2,k3 in [((1.,2.,3.),5.,11.),((0.5,2.2,9.7),1.1,0.9),((3.,3.,3.),2.,4.)]:
            got=recover(*pair_widths(v,k2),contact_width(v,k3,A),contact_width(v,k3,B))
            for x,y in zip(got,(*v,k2,k3)):
                self.assertAlmostEqual(x,y,places=12)

    def test_pair_plus_one_triple_cannot_identify(self):
        v=(1.,2.,3.); k2=9.; k3a=19.; k3b=31.
        vp,k2p,k3ap,k3bp=gauge(v,k2,k3a,k3b,1.)
        self.assertEqual(pair_widths(v,k2),pair_widths(vp,k2p))
        self.assertEqual(contact_width(v,k3a,A),contact_width(vp,k3ap,A))
        self.assertNotEqual(v,vp)

    def test_second_geometry_breaks_shared_triple_kernel_gauge(self):
        v=(1.,2.,3.); k2=9.; k3=19.; delta=1.
        vp=tuple(x+delta for x in v)
        self.assertEqual(pair_widths(v,k2),pair_widths(vp,k2-2*delta))
        self.assertEqual(contact_width(vp,k3-6*delta,A),contact_width(v,k3,A))
        self.assertEqual(contact_width(vp,k3-6*delta,B)-contact_width(v,k3,B),8*delta)

    def test_geometry_specific_kernel_restores_gauge(self):
        v=(1.,2.,3.); k2=9.; ka=19.; kb=31.
        vp,k2p,kap,kbp=gauge(v,k2,ka,kb,1.)
        self.assertEqual(pair_widths(v,k2),pair_widths(vp,k2p))
        self.assertEqual(contact_width(v,ka,A),contact_width(vp,kap,A))
        self.assertEqual(contact_width(v,kb,B),contact_width(vp,kbp,B))
        self.assertNotEqual((v,k2,ka,kb),(vp,k2p,kap,kbp))

    def test_equal_norm_geometries_do_not_break_gauge(self):
        a=(1,1,-2); c=(1,-2,1)
        self.assertEqual(dot(a,a),dot(c,c))
        v=(1.,2.,3.); vp=(2.,3.,4.); k3=19.
        for coeff in (a,c):
            self.assertEqual(contact_width(v,k3,coeff),contact_width(vp,k3-6,coeff))

    def test_kernel_free_heldout_identity(self):
        v=(1.,2.,3.); k2=5.; k3=11.
        s12,s13,s23=pair_widths(v,k2)
        observed=contact_width(v,k3,C)-contact_width(v,k3,B)
        self.assertEqual(observed,3*(s13-s23))
        self.assertEqual(observed,-3.)

    def test_heldout_detects_geometry_drift(self):
        v=(1.,2.,3.); k2=5.; k3=11.
        s12,s13,s23=pair_widths(v,k2)
        bad=contact_width(v,k3+0.5,C)-contact_width(v,k3,B)
        self.assertNotAlmostEqual(bad,3*(s13-s23))

    def test_normalized_spectral_width_amplitude_free(self):
        v=(1.,2.,3.); k3=11.
        for a in (A,B,C):
            width=contact_width(v,k3,a)
            for amp in (0.2,7.0):
                p=0.3
                at0=amp
                atp=amp*math.exp(-width*p*p/2)
                self.assertAlmostEqual(-2*math.log(atp/at0)/p**2,width,places=12)

    def test_non_gaussian_second_cumulant(self):
        # Independent centered Rademacher Z_i and W, no Gaussian assumption.
        v=(1.,2.,3.); k3=11.
        for a in (A,B):
            values=[]
            for signs in itertools.product((-1.,1.),repeat=4):
                values.append(sum(ai*signs[i]*math.sqrt(v[i]) for i,ai in enumerate(a))+
                              signs[3]*math.sqrt(k3))
            mu=sum(values)/len(values)
            var=sum((z-mu)**2 for z in values)/len(values)
            self.assertAlmostEqual(var,contact_width(v,k3,a),places=12)

    def test_translation_invariance_and_recoil(self):
        v=(1.,2.,3.); k3=11.; x=(0.2,-0.7,1.4)
        for a in (A,B,C):
            f=force(x,v,k3,a)
            self.assertAlmostEqual(sum(f),0.,places=14)
            for h in (-4.,3.):
                for z,w in zip(f,force(tuple(xi+h for xi in x),v,k3,a)):
                    self.assertAlmostEqual(z,w,places=14)

    def test_force_matches_potential_gradient(self):
        x=(0.2,-0.7,1.4); v=(1.,2.,3.); k3=11.; h=1e-5
        for a in (A,B):
            actual=force(x,v,k3,a)
            for i in range(3):
                xp=list(x);xm=list(x);xp[i]+=h;xm[i]-=h
                expected=-(gaussian(dot(xp,a),contact_width(v,k3,a))-
                           gaussian(dot(xm,a),contact_width(v,k3,a)))/(2*h)
                self.assertAlmostEqual(actual[i],expected,delta=2e-11)

    def test_correlation_breaks_independent_variance_sum(self):
        v=(1.,1.,1.); k3=1.
        independent=contact_width(v,k3,A)
        # Z1=Z2=Z3=R with variance 1, a dot Z=0 for translation-invariant a.
        correlated=1.
        self.assertEqual(independent,7.)
        self.assertNotEqual(independent,correlated)

    def test_invalid_domain_and_inversion(self):
        with self.assertRaises(ValueError): pair_widths((1.,0.,3.),5.)
        with self.assertRaises(ValueError): contact_width((1.,2.,3.),0.,A)
        with self.assertRaises(ValueError): contact_width((1.,2.,3.),5.,(1,1,1))
        with self.assertRaises(ValueError): recover(8.,9.,10.,26.,20.)
        with self.assertRaises(ValueError): gauge((1.,2.,3.),5.,10.,11.,1.)


if __name__=='__main__':
    unittest.main(verbosity=2)
