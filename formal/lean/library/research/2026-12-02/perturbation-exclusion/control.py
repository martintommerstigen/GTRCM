from fractions import Fraction as F
from itertools import product
def matmul(A,B):
 return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
rates=list(map(F,['-2','-1','-1/2','0','1/2','1','2']))
epsilons=list(map(F,['0','1/40','1/4','1/2','1']))
n=pure=positive_det=zero_res=frac_checks=0
for a,b,c in product(range(7),range(-6,7),range(7)):
 if b*b>a*c:continue
 for t,u in product(rates,repeat=2):
  A=a+2*t*b+t*t*c;B=u*(b+t*c);C=u*u*c
  assert matmul(matmul([[1,t],[0,u]],[[a,b],[b,c]]),[[1,0],[t,u]])==[[A,B],[B,C]]
  D=A*C-B*B
  assert A>=0 and C>=0 and D==u*u*(a*c-b*b) and D>=0
  n+=1
  if D>0:assert a>0;positive_det+=1
  if not a:
   assert b==0 and D==0
   pure+=1
   if c>0 and t!=0 and u==0:assert A>0 and C==B==0;zero_res+=1
  if A+C>0:
   for e in epsilons:
    assert (C/(A+C)<=e)==((1-e)*C<=e*A)
    if not a and c>0 and C/(A+C)<=e:assert (1-e)*u*u<=e*t*t
    frac_checks+=1
joint=excluded=illustrative=0
for q,e,u,c,eps in product(map(F,['0','1/100','1/20','1/10','1/2','1']),map(F,['0','1/10','1']),rates,[1,2,10],epsilons):
 if q>e:continue
 t=q/(1+q);T=(e/(1+e))**2;U=u*u
 assert t*t<=T
 A=t*t*c;C=u*u*c
 if A+C<=0:continue
 if eps*T<(1-eps)*U:
  assert C/(A+C)>eps;excluded+=1
 if q<=F(1,10) and u*u>=F(1,4):
  assert C/(A+C)>=F(121,125);illustrative+=1
 joint+=1
alias=0
for A,t in product(map(F,['1/100','1','100']),[F(1,2**k) for k in range(20)]):
 c=A/(t*t)
 assert t*t*c==A
 alias+=1
print('COVARIANCE_CASES',n,'PURE',pure,'POSITIVE_DET',positive_det,'PURE_ZERO_RESIDUAL',zero_res,'FRACTION_CHECKS',frac_checks)
print('JOINT_CASES',joint,'EXCLUDED',excluded,'ILLUSTRATIVE',illustrative,'ALIASES',alias)
print('PASS')
