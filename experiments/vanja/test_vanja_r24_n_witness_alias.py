"""Vanja R24: exact tests of arbitrary-size witness aliasing.

Purely represented latent-class model; not a physical experiment.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import unittest

PA = F(1, 19)  # true occupancy in A
PB = F(9, 19)  # true occupancy in B
F0, S1 = F(3, 10), F(3, 5)
ALPHA, BETA = F(1, 190), F(2, 19)  # B: P(H=1|B=0), P(H=1|B=1)
WF, WS = F(1, 4), F(3, 4)  # independent source-side witness


def bern_product(bits, rate):
    return rate ** sum(bits) * (1-rate) ** (len(bits)-sum(bits))


def p_a(bits):
    return (1-PA)*bern_product(bits,F0)+PA*bern_product(bits,S1)


def q_b(bits, b):
    hrate = BETA if b else ALPHA
    return (1-hrate)*bern_product(bits,F0)+hrate*bern_product(bits,S1)


def p_b(bits):
    return (1-PB)*q_b(bits,0)+PB*q_b(bits,1)


def joint_with_source_witness(bits,w,world):
    ans=F(0)
    for b in (0,1):
        prior=(1-(PA if world=='A' else PB)) if b==0 else (PA if world=='A' else PB)
        witness=(WS if w else 1-WS) if b else (WF if w else 1-WF)
        xs=bern_product(bits,S1 if b else F0) if world=='A' else q_b(bits,b)
        ans+=prior*witness*xs
    return ans


def cov_cond_b(b):
    h=BETA if b else ALPHA
    return h*(1-h)*(S1-F0)**2


def triple_moment(n=3):
    assert n==3
    # 3 identical sensors, standard mixture of products
    m=F0+PA*(S1-F0)
    return sum(p_a(bits)*((bits[0]-m)*(bits[1]-m)*(bits[2]-m)) for bits in product((0,1),repeat=3))


def pair_cov(i,j,n=4):
    m=F0+PA*(S1-F0)
    return sum(p_a(bits)*(bits[i]-m)*(bits[j]-m) for bits in product((0,1),repeat=n))


def bayes_error_b_given_h():
    # B's posterior cannot be recovered from even an infinite sequence of H-only witnesses
    masses=[(1-PB)*(1-ALPHA), PB*(1-BETA), (1-PB)*ALPHA, PB*BETA]
    return min(masses[0],masses[1])+min(masses[2],masses[3])


class WitnessAlias(unittest.TestCase):
    def test_01_weight_identity(self):
        self.assertEqual((1-PB)*ALPHA+PB*BETA,PA)

    def test_02_strict_positive_contrast(self):
        self.assertEqual((BETA-ALPHA)*(S1-F0),F(3,100))
        self.assertTrue(0<ALPHA<BETA<1)

    def test_03_conditional_dependence(self):
        for b in (0,1):
            self.assertGreater(cov_cond_b(b),0)

    def test_04_through_11_all_full_laws(self):
        for n in range(1,9):
            with self.subTest(n=n):
                self.assertEqual(sum(p_a(bits) for bits in product((0,1),repeat=n)),1)
                self.assertEqual(sum(p_b(bits) for bits in product((0,1),repeat=n)),1)
                self.assertTrue(all(p_a(bits)==p_b(bits) for bits in product((0,1),repeat=n)))

    def test_12_three_sensor_moment_inversion(self):
        c=pair_cov(0,1,3)
        t=triple_moment()
        R=t*t/c**3
        self.assertEqual(R,(1-2*PA)**2/(PA*(1-PA)))
        self.assertEqual(F(1,1)/(R+4),PA*(1-PA))
        self.assertGreater(t,0)

    def test_13_four_sensor_tetrads(self):
        self.assertEqual(pair_cov(0,1)*pair_cov(2,3),pair_cov(0,2)*pair_cov(1,3))
        self.assertEqual(pair_cov(0,1)*pair_cov(2,3),pair_cov(0,3)*pair_cov(1,2))

    def test_14_h_is_not_b(self):
        self.assertEqual(PB*BETA/PA,F(18,19))
        self.assertEqual(PB*(1-BETA)/(1-PA),F(17,38))
        self.assertEqual(bayes_error_b_given_h(),F(154,361))

    def test_15_source_witness_breaks_alias(self):
        a=sum(joint_with_source_witness(bits,1,'A') for bits in product((0,1),repeat=3))
        b=sum(joint_with_source_witness(bits,1,'B') for bits in product((0,1),repeat=3))
        self.assertEqual(abs(a-b),F(4,19))
        self.assertNotEqual(a,b)

    def test_16_joint_witness_normalized(self):
        for world in ('A','B'):
            self.assertEqual(sum(joint_with_source_witness(bits,w,world) for bits in product((0,1),repeat=4) for w in (0,1)),1)

    def test_17_full_joint_tv_at_least_marginal(self):
        tv=sum(abs(joint_with_source_witness(bits,w,'A')-joint_with_source_witness(bits,w,'B')) for bits in product((0,1),repeat=3) for w in (0,1))/2
        self.assertGreaterEqual(tv,F(4,19))

    def test_18_adaptive_probe_policies(self):
        # At each stage, choose number of available H-only sensors as function of past outcomes.
        # Full joint law is identical because each stage is an iid H-mixture in both worlds.
        for depth in range(1,5):
            for policy in range(3):
                a={'':F(1)};b={'':F(1)}
                for t in range(depth):
                    aa={};bb={}
                    for history in a:
                        n=1+((len(history)+history.count('1')+policy)%3)
                        for bits in product((0,1),repeat=n):
                            k=history+''.join(map(str,bits))
                            aa[k]=aa.get(k,F(0))+a[history]*p_a(bits)
                            bb[k]=bb.get(k,F(0))+b[history]*p_b(bits)
                    a,b=aa,bb
                self.assertEqual(a,b)
                self.assertEqual(sum(a.values()),1)

    def test_19_asymmetric_three_witness_inversion(self):
        p=F(1,5)
        fs=(F(1,10),F(1,5),F(1,4))
        ss=(F(1,2),F(7,10),F(3,4))
        law={}
        for bits in product((0,1),repeat=3):
            l0=l1=F(1)
            for i,x in enumerate(bits):
                l0*=fs[i] if x else 1-fs[i]
                l1*=ss[i] if x else 1-ss[i]
            law[bits]=(1-p)*l0+p*l1
        means=[sum(v*bits[i] for bits,v in law.items()) for i in range(3)]
        cs={(i,j):sum(v*(bits[i]-means[i])*(bits[j]-means[j]) for bits,v in law.items()) for i,j in ((0,1),(0,2),(1,2))}
        t=sum(v*(bits[0]-means[0])*(bits[1]-means[1])*(bits[2]-means[2]) for bits,v in law.items())
        R=t*t/(cs[0,1]*cs[0,2]*cs[1,2])
        self.assertEqual(1/(R+4),p*(1-p))
        ds=[]
        for i,j,k in ((0,1,2),(1,0,2),(2,0,1)):
            squared=cs[min(i,j),max(i,j)]*cs[min(i,k),max(i,k)]/(cs[min(j,k),max(j,k)]*p*(1-p))
            numerator,denominator=isqrt(squared.numerator),isqrt(squared.denominator)
            self.assertEqual(numerator*numerator,squared.numerator)
            self.assertEqual(denominator*denominator,squared.denominator)
            ds.append(F(numerator,denominator))
        self.assertEqual(tuple(means[i]-p*ds[i] for i in range(3)),fs)
        self.assertEqual(tuple(means[i]+(1-p)*ds[i] for i in range(3)),ss)

    def test_20_generic_positive_alias_families(self):
        for p_a,p_b in ((F(1,8),F(1,2)),(F(1,5),F(3,5)),(F(1,3),F(2,3))):
            # Strictly positive P(H=1|B=0) and P(H=1|B=1).
            a=p_a/2
            b=(p_a-(1-p_b)*a)/p_b
            self.assertTrue(0<a<b<1)
            self.assertEqual((1-p_b)*a+p_b*b,p_a)
            for n in (1,2,3,5):
                for bits in product((0,1),repeat=n):
                    p0=bern_product(bits,F0);p1=bern_product(bits,S1)
                    left=(1-p_a)*p0+p_a*p1
                    right=(1-p_b)*((1-a)*p0+a*p1)+p_b*((1-b)*p0+b*p1)
                    self.assertEqual(left,right)


if __name__=='__main__':
    unittest.main(verbosity=2)
