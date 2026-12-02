from math import cos,sin,pi,isclose
from itertools import product
H=((1,0,-.5,0),(0,-1,0,-.5),(-.5,0,0,0),(0,-.5,0,0))
def v(t):return (cos(t),sin(t),cos(3*t),sin(3*t))
def k(t,u):return cos(t-u)+cos(3*(t-u))
def d(t,u):return cos(t+u)-(cos(t-3*u)+cos(3*t-u))/2
def cov(t,u,e):
    a,b=v(t),v(u)
    return sum(a[i]*((i==j)+e*H[i][j])*b[j] for i,j in product(range(4),repeat=2))
checks=0
for t,u in product([i*pi/64 for i in range(-64,65)],repeat=2):
    assert isclose(cov(t,u,.5),k(t,u)+.5*d(t,u),abs_tol=1e-12)
    assert isclose(cov(t,t,.5),2.,abs_tol=1e-12)
    checks+=2
assert isclose(cov(0,pi/3,.5)-k(0,pi/3),3/8,abs_tol=1e-12)
assert isclose(cov(pi/3,2*pi/3,.5)-k(pi/3,2*pi/3),-3/4,abs_tol=1e-12)
print('COMPARISONS',checks+2,'PASS')
print('same lag pi/3: baseline',k(0,pi/3),'A',cov(0,pi/3,.5),'B',cov(pi/3,2*pi/3,.5))
