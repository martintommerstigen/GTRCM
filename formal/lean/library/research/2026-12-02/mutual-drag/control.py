from fractions import Fraction as F
from itertools import product
from math import exp,isclose
def center(m,n,u,v):return (m*u+n*v)/(m+n)
def pair(m,n,q,u,v):
    c=center(m,n,u,v)
    return c+n/(m+n)*q*(u-v),c-m/(m+n)*q*(u-v)
def E(m,n,u,v):return (m*u*u+n*v*v)/2
count=0
for m,n,u,v,q,p in product(map(F,[1,2,5]),map(F,[1,2,5]),map(F,[-3,-1,0,1,3]),map(F,[-3,-1,0,1,3]),[F(0),F(1,4),F(1,2),F(1)],[F(0),F(1,4),F(1,2),F(1)]):
    a,b=pair(m,n,q,u,v)
    x,y=pair(m,n,p,a,b)
    assert m*a+n*b==m*u+n*v
    assert a-b==q*(u-v)
    assert (x,y)==pair(m,n,p*q,u,v)
    assert E(m,n,u,v)-E(m,n,a,b)==m*n/(m+n)*(1-q*q)*(u-v)**2/2
    assert E(m,n,u,v)>=E(m,n,a,b)>=E(m,n,x,y)
    count+=5
print('EXACT_RATIONAL_CHECKS',count)
count=0
for m,n,k,u,v,t in product([1.,2.,5.],[1.,2.,5.],[.25,1.,3.],[-2.,0.,3.],[-2.,0.,3.],[0.,.1,1.,4.]):
    L=k*(1/m+1/n)
    def vel(t):return pair(m,n,exp(-L*t),u,v)
    def sep(t):return 2+(u-v)*(1-exp(-L*t))/L
    def forced(t):return 1.5/L+(u-v-1.5/L)*exp(-L*t)
    h=1e-5
    a,b=vel(t)
    ap,bp=vel(t+h);am,bm=vel(t-h)
    for actual,expected in [((ap-am)/(2*h),-k/m*(a-b)),((bp-bm)/(2*h),k/n*(a-b)),((sep(t+h)-sep(t-h))/(2*h),a-b),((forced(t+h)-forced(t-h))/(2*h),1.5-L*forced(t))]:
        assert isclose(actual,expected,rel_tol=1e-6,abs_tol=1e-7),(actual,expected)
        count+=1
print('FINITE_DIFFERENCE_CHECKS',count,'PASS')
