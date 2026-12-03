import sympy as s
a,b=s.symbols('a b',real=True,positive=True)
H=s.Matrix([[0,a,0],[a,0,b],[0,b,0]])
assert (H**3-(a*a+b*b)*H).applyfunc(s.simplify)==s.zeros(3)
# at eigenphase pi, U=I-2 H^2/(a^2+b^2)
U=s.eye(3)-2*H**2/(a*a+b*b)
assert s.simplify(U*U.T)==s.eye(3)
v=U[:,0]
N=s.symbols('N',positive=True)
r=s.factor((2*v[0]**2+v[1]**2).subs({a**2:2,b**2:2*(1-1/N)}))
print('residual in n=2 sector:',r)
assert s.simplify(r-2/(2*N-1)**2)==0
print('PASS')
