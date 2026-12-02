from decimal import Decimal as D,getcontext
from itertools import combinations
getcontext().prec=50
# CODATA 2022, published 2025, Table XXV (D3-D6), XXVI.
r,c,a,b=map(D,['4.59135925890e-9','3.0023694721e-9','86.9091805291','132.9054519585'])
ur,uc,ua,ub=map(D,['0.00000000065e-9','0.0000000012e-9','0.0000000065','0.0000000086'])
rho=D('0.1032')
# First-order relative uncertainty, small unreported correlations set zero.
s=[ur/r,uc/c,ua/a,ub/b]
R=r*a/(c*b)
var=sum(z*z for z in s)-2*rho*s[2]*s[3]
u=R*var.sqrt()
pred=r*a/b
upred=pred*(s[0]**2+s[2]**2+s[3]**2-2*rho*s[2]*s[3]).sqrt()
# Prediction does not use held-out Cs recoil, but AMDC masses may have upstream dependencies.
print('Cs recoil predicted from Rb + mass ratio:',pred,'u:',upred)
print('Cs recoil measured:',c,'u:',uc)
print('dimensionless closure:',R,'residual ppb:',(R-1)*D(10)**9,'u ppb:',u*D(10)**9,'z:',abs(R-1)/u)
print('arbitrary correlation upper bound on linearized u ppb:',R*sum(s)*D(10)**9,'lower bound on z:',abs(R-1)/(R*sum(s)))
print('all uncertainties scaled 2.5 z:',abs(R-1)/(u*D('2.5')))
# Author-reported inverses; offset from 137.035999 in units 1e-9.
data={'Cs':(D(46),D(27)),'Rb':(D(206),D(11)),'e':(D(166),D(15))}
for x,y in combinations(data,2):
 a,ua=data[x];b,ub=data[y]
 print('alpha pair',x,y,'z conditional zero cov',abs(a-b)/(ua**2+ub**2).sqrt())
for h in data:
 train=[v for k,v in data.items() if k!=h]
 w=sum(1/u**2 for _,u in train)
 mu=sum(x/u**2 for x,u in train)/w
 sig=(1/w).sqrt()
 x,u=data[h]
 print('alpha held-out',h,'prediction offset',mu,'u',sig,'signed z',(x-mu)/(u*u+sig*sig).sqrt())
assert R<1 and abs(R-1)>3*R*sum(s)
