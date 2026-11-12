"""GTRCM R66: finite-mass reciprocal sensor with a real mechanical record coordinate.

A conditional five-body harmonic network, exact Fraction tests. No GTRCM-GEN.
Run: python3 experiments/vanja/r66/finite_sensor.py
"""
from fractions import Fraction as F
import unittest

# x1, x2, mediator a, actuator b, sensor s
B=(F(1),F(0),F(0),F(-1),F(0))
R=(F(0),F(0),F(0),F(-1),F(1)) # physically relative sensor deformation s-b
A={'k1':F(2),'k2':F(3),'mu':F(1)}
D={'k1':F(4),'k2':F(12,7),'mu':F(8,7)}

def dot(x,y):return sum((a*b for a,b in zip(x,y)),F(0))
def mv(mat,x):return tuple(dot(row,x) for row in mat)
def model(k1=F(2),k2=F(3),mu=F(1),ka=F(5),m1=F(1),m2=F(1),mb=F(1),ks=F(2),kr=F(3),ms=F(1)):
    masses=tuple(map(F,(m1,m2,mu,mb,ms)))
    edges=((0,2,F(k1)),(1,2,F(k2)),(0,3,F(ka)),(1,4,F(ks)),(4,3,F(kr)))
    if min(masses)<=0 or min(k for _,_,k in edges)<=0:raise ValueError('positive parameters required')
    L=[[F(0) for _ in range(5)] for _ in range(5)]
    for i,j,k in edges:
        L[i][i]+=k;L[j][j]+=k;L[i][j]-=k;L[j][i]-=k
    return masses,L

def solve(mat, rhs):
    n=len(rhs)
    a=[list(map(F,row))+[F(rhs[i])] for i,row in enumerate(mat)]
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None:raise ZeroDivisionError('singular')
        a[j],a[p]=a[p],a[j]
        d=a[j][j];a[j]=[v/d for v in a[j]]
        for i in range(n):
            if i!=j:
                d=a[i][j];a[i]=[x-d*y for x,y in zip(a[i],a[j])]
    return tuple(row[-1] for row in a)

def response(z,readout=B,drive=B,params=None):
    m,L=model(**(params or {}));z=F(z)
    mat=[[L[i][j]-(z*m[i] if i==j else 0) for j in range(5)] for i in range(5)]
    return dot(readout,solve(mat,drive))

def static_displacement(drive=B,params=None):
    # Fix b=0 to quotient global translation; force is internal, sum drive = 0.
    m,L=model(**(params or {}))
    ids=(0,1,2,4)
    x=solve([[L[i][j] for j in ids] for i in ids],[drive[i] for i in ids])
    full=[F(0)]*5
    for i,v in zip(ids,x):full[i]=v
    return tuple(full)

def acceleration(x,params=None):
    m,L=model(**(params or {}));forces=mv(L,tuple(map(F,x)))
    return tuple(-v/mm for v,mm in zip(forces,m))

def energy(x,v,params=None):
    m,L=model(**(params or {}));x=tuple(map(F,x));v=tuple(map(F,v))
    return (dot(v,tuple(mm*vv for mm,vv in zip(m,v)))+dot(x,mv(L,x)))/2

def derivative_energy(x,v,params=None):
    m,L=model(**(params or {}));v=tuple(map(F,v));a=acceleration(x,params)
    return dot(v,tuple(mm*aa for mm,aa in zip(m,a)))+dot(v,mv(L,tuple(map(F,x))))

class Tests(unittest.TestCase):
    def test_r65_alias_parameters(self):
        for p in (A,D):self.assertEqual(F(p['k1']*p['k2'],p['k1']+p['k2']),F(6,5))
    def test_translations(self):
        _,L=model();self.assertEqual(mv(L,(F(1),)*5),(F(0),)*5)
        self.assertEqual(sum(B),0);self.assertEqual(sum(R),0)
    def test_symmetric(self):
        _,L=model();self.assertTrue(all(L[i][j]==L[j][i] for i in range(5) for j in range(5)))
    def test_total_impulse(self):
        for p in (A,D):
            m,_=model(**p)
            self.assertEqual(dot(m,acceleration((1,2,3,4,5),p)),0)
    def test_energy(self):
        for p in (A,D):self.assertEqual(derivative_energy((1,2,3,4,5),(5,4,3,2,1),p),0)
    def test_positive_energy(self):
        self.assertGreater(energy((1,0,2,3,4),(1,2,3,4,5)),0)
    def test_static_sensor_record(self):
        for p in (A,D):
            x=static_displacement(params=p)
            self.assertEqual(dot(B,x),F(5,28))
            self.assertEqual(dot(R,x),F(1,28))
            self.assertEqual(F(3)*dot(R,x),F(3,28))
    def test_sensor_loading_static(self):
        self.assertNotEqual(dot(B,static_displacement()),F(1,5))
        self.assertEqual(F(1,5)-dot(B,static_displacement()),F(3,140))
    def test_static_force_record_identity(self):
        for p in (A,D):
            x=static_displacement(params=p)
            # spring force on b from sensor is kr*(s-b), exactly kr times sensor deformation
            self.assertEqual(F(3)*(x[4]-x[3]),F(3,28))
            self.assertEqual(F(2)*(x[1]-x[4]),F(3)*(x[4]-x[3]))
    def test_sensor_zero_if_disconnected(self):
        # ks=0 is a controlled boundary limit; model enforces positive springs.
        for p in (A,D):
            vals=[dot(R,static_displacement(params={**p,'ks':F(1,n)})) for n in (10,100,1000)]
            self.assertGreater(vals[0],vals[1]);self.assertGreater(vals[1],vals[2]);self.assertGreater(vals[2],0)
    def test_reciprocity(self):
        for p in (A,D):
            for z in (F(-1),F(1,2),F(1)):
                self.assertEqual(response(z,R,B,p),response(z,B,R,p))
    def test_negative_z_collocated(self):
        for p in (A,D):
            for z in (F(-3),F(-1),F(-1,10)):
                self.assertGreater(response(z,B,B,p),0)
    def test_mass_sum(self):
        for p in (A,D):
            self.assertLess(abs(F(10**8)*response(-10**8,B,B,p)-F(2)),F(1,1000))
    def test_sensor_cross_sign_not_passivity(self):
        # Cross-port sign need not match positive collocated spectral residues.
        self.assertGreater(response(F(63,20),B,B,A),0)
        self.assertLess(response(F(63,20),R,B,A),0)
    def test_dynamic_alias_broken(self):
        self.assertEqual(response(1,B,B,A),F(49,242))
        self.assertEqual(response(1,B,B,D),F(183,881))
        self.assertEqual(response(1,R,B,A),F(7,242))
        self.assertEqual(response(1,R,B,D),F(20,881))
        self.assertNotEqual(response(1,R,B,A),response(1,R,B,D))
    def test_sensor_mass_changes_signal(self):
        self.assertEqual(response(1,R,B,{'ms':F(1)}),F(7,242))
        self.assertEqual(response(1,R,B,{'ms':F(2)}),F(12,733))
    def test_closed_impulse(self):
        m,_=model();J=F(3,7)
        v=tuple(J*b/mm for b,mm in zip(B,m))
        self.assertEqual(dot(m,v),0)
        self.assertEqual(energy((0,)*5,v),J*J)
    def test_invalid(self):
        with self.assertRaises(ValueError):model(ms=0)
        with self.assertRaises(ValueError):model(ks=0)

if __name__=='__main__':unittest.main(verbosity=2)
