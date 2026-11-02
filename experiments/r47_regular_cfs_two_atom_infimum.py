#!/usr/bin/env python3
"""R47: exact regular two-atom CFS infimum in H=C^3, spin n=1.

Both local operators have trace 1 and signature (+,-); weights are 1/2.
S(e)>1/4 for each e>0 but tends to 1/4, while T(e)<2 for small e.
The pair is spectrally timelike but official CFS temporal C vanishes.
Status: conditional DER/NEG; not a generated physical update law.
"""
import sympy as s

def eigen_weights(A, B):
    """Absolute values of nonzero eigenvalues of AB, padded to 2n=2."""
    z=[]
    for lam, multiplicity in (A*B).eigenvals().items():
        if lam!=0:
            z.extend([s.simplify(s.Abs(lam))]*multiplicity)
    assert len(z)<=2
    return z+[s.S.Zero]*(2-len(z))

def L(A,B):
    z=eigen_weights(A,B)
    return s.simplify(sum(v*v for v in z)-s.Rational(1,2)*sum(z)**2)

def spectral_boundedness_kernel(A,B):
    return s.simplify(sum(eigen_weights(A,B))**2)

def run():
    e=s.symbols('e',positive=True)
    A=s.diag(1+e,-e,0)
    B=s.diag(0,1+e,-e)
    assert A.rank()==B.rank()==2
    assert s.trace(A)==s.trace(B)==1
    assert A*B==B*A
    assert s.simplify(L(A,A)-(1+2*e)**2/2)==0
    assert s.simplify(L(B,B)-(1+2*e)**2/2)==0
    assert s.simplify(L(A,B)-e**2*(1+e)**2/2)==0
    S=s.factor((L(A,A)+L(B,B)+2*L(A,B))/4)
    T=s.factor((spectral_boundedness_kernel(A,A)+
                spectral_boundedness_kernel(B,B)+
                2*spectral_boundedness_kernel(A,B))/4)
    assert s.simplify(S-((1+2*e)**2+e**2*(1+e)**2)/4)==0
    assert s.simplify(T-((1+2*e+2*e**2)**2+e**2*(1+e)**2)/2)==0
    assert s.limit(S,e,0,dir='+')==s.Rational(1,4)
    assert s.limit(T,e,0,dir='+')==s.Rational(1,2)
    assert s.factor(S-s.Rational(1,4))==e*(1+e)*(e**2+e+4)/4
    # AB eigenvalues are (-e(1+e), 0, 0), so nonzero timelike
    # spectral relation (two effective eigenvalues unequal in modulus).
    assert (A*B).eigenvals()=={-e*(e+1):1,s.S.Zero:2}
    # Temporal C is zero: A, B and their support projections commute.
    pi_A=s.diag(1,1,0)
    pi_B=s.diag(0,1,1)
    C_inside=B*A*pi_B*pi_A-A*B*pi_A*pi_B
    assert C_inside==s.zeros(3)
    assert s.trace(C_inside)==0
    for den in (10,100,1000,10000):
        v=s.Rational(1,den)
        assert S.subs(e,v)>s.Rational(1,4)
        assert T.subs(e,v)<2
    # General strict bound: any regular trace-one x has eigenvalues
    # (1+b,-b,0), b>0, so L(x,x)=(1+2b)^2/2>1/2.
    # Nonnegative pair L and positive normalized atom weights imply
    # S>(w1^2+w2^2)/2>=1/4. This sequence proves exact infimum.
    print('PASS R47 S(e)=',S)
    print('PASS R47 T(e)=',T)
    print('PASS R47 infimum 1/4 unattained in regular two-atom sector')
    print('PASS R47 timelike pair C=0, T<2 near e=0')

if __name__=='__main__':
    run()
