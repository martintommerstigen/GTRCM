"""Vanja R24b: rational Jacobian of a three-binary-witness two-class mixture."""
from fractions import Fraction as F
from itertools import product
import unittest


def prod(xs):
    z=F(1)
    for x in xs:z*=x
    return z


def jacobian(p, f, s):
    rows=[]
    for bits in list(product((0,1),repeat=3))[:-1]:
        a=prod(f[i] if bits[i] else 1-f[i] for i in range(3))
        b=prod(s[i] if bits[i] else 1-s[i] for i in range(3))
        row=[b-a]
        for rate,weight in ((f,1-p),(s,p)):
            for i in range(3):
                row.append(weight*(1 if bits[i] else -1)*prod(rate[j] if bits[j] else 1-rate[j] for j in range(3) if j!=i))
        rows.append(row)
    return rows


def determinant(m):
    a=[row[:] for row in m]
    n=len(a)
    result=F(1)
    for i in range(n):
        pivot=next((j for j in range(i,n) if a[j][i]),None)
        if pivot is None:return F(0)
        if pivot!=i:
            a[i],a[pivot]=a[pivot],a[i]
            result=-result
        v=a[i][i]
        result*=v
        for j in range(i+1,n):
            factor=a[j][i]/v
            for k in range(i+1,n):a[j][k]-=factor*a[i][k]
            a[j][i]=F(0)
    return result


class ThreeWitnessJacobian(unittest.TestCase):
    def test_interior_full_rank(self):
        p=F(1,5)
        f=[F(1,10),F(1,5),F(1,4)]
        s=[F(1,2),F(7,10),F(3,4)]
        self.assertEqual(determinant(jacobian(p,f,s)),F(16,390625))

    def test_uninformative_witness_singular(self):
        p=F(1,5)
        f=[F(1,10),F(1,5),F(1,4)]
        s=f[:]
        self.assertEqual(determinant(jacobian(p,f,s)),0)

    def test_degenerate_mixture_singular(self):
        f=[F(1,10),F(1,5),F(1,4)]
        s=[F(1,2),F(7,10),F(3,4)]
        self.assertEqual(determinant(jacobian(F(0),f,s)),0)
        self.assertEqual(determinant(jacobian(F(1),f,s)),0)


if __name__=='__main__':unittest.main(verbosity=2)
