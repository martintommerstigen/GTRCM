from fractions import Fraction as F
from itertools import product
def run(p,x,z):
 S=sum(p);W=sum(a*b for a,b in zip(p,x));s=z*z;m=W/S
 R=z*sum(a*b/(1+s*b) for a,b in zip(p,x))
 B=z*S*W/(S+s*W)
 gap=z*sum(a*s*(b-m)**2/((1+s*m)**2*(1+s*b)) for a,b in zip(p,x))
 assert B-R==gap
 assert 0<R<=B<=z*W
 assert S-z*R>0
 assert R*S/(z*(S-z*R))<=W
 assert (R==B)==all(a==0 or b==m for a,b in zip(p,x))
 q=2*z;Rq=q*sum(a*b/(1+q*q*b) for a,b in zip(p,x))
 assert Rq/q<=R/z
 return R,B,W
n=strict=0
for p,x,z in product(product(map(F,range(3)),repeat=3),product(map(F,('1/8','1/4','1/2','1','2')),repeat=3),map(F,('1/16','1/4','1','4'))):
 if sum(p)==0:continue
 R,B,W=run(p,x,z);n+=1;strict+=R<B
print('exact positive spectra',n,'strict envelope',strict,'equality',n-strict)
for z in map(F,('1/2','1/4','1/16','1/64')):
 S=F(1);R=F(1,2);W=R*S/(z*(S-z*R))
 rr,B,ww=run([S],[W/S],z)
 assert rr==B==R and W==ww
 print('target',R,'z',z,'minimum W',W,float(W))
for p,x in [([F(1)],[F(1)]),([F(1,2),F(1,2)],[F(1,2),F(3,2)])]:
 print('same S,W',p,x,'response z=1',run(p,x,F(1)))
# Ronja A,B c^2 / lambda weights, inverse squared frequencies
for l,c in [([F(4)],[F(4)]),([F(2),F(8)],[F(1,3),F(32,3)])]:
 p=[a/b for a,b in zip(c,l)];x=[1/b for b in l]
 print('Ronja S',sum(p),'W',sum(a*b for a,b in zip(p,x)),'R,B,W at z=1',run(p,x,F(1)))
print('PASS')
