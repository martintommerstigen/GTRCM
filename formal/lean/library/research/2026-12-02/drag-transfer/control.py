from fractions import Fraction as F
from itertools import product
R=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(4,5),F(3,5)),(F(3,5),F(-4,5)),(F(-3,5),F(4,5))]
X=list(map(F,range(-3,4)))
def T(q,s,x,y):return q*x-s*y,s*x+q*y
count=0
for (q,s),x,y,d in product(R,X,X,X):
    a,b=T(q,s,x,y)
    assert a*a+b*b==x*x+y*y
    assert T(q,-s,a,b)==(x,y)
    c,e=T(q,s,x+d,y)
    assert q*(c-a)==q*q*d
    assert T(q,s,c,e)[0]-T(q,s,a,b)[0]==(q*q-s*s)*d
    count+=4
print("EXACT_LOCAL",count)
count=0
for n in range(6):
    for w,x in product(product(R,repeat=n),X):
        a=x; deposits=[]; p=F(1)
        for q,s in w:
            a,b=T(q,s,a,F(0));deposits.append(b);p*=q
        assert a==p*x
        assert a*a+sum(b*b for b in deposits)==x*x
        count+=2
print("EXACT_HISTORY",count,"PASS")
