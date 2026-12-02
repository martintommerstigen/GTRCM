from fractions import Fraction as F
from itertools import product
n=0; probes=0; connected=0; ratios=0
for m in product(map(F,[1,2,3]),repeat=3):
 for a,b,c in product(map(F,[0,1,2]),repeat=3):
  K=((0,a,b),(a,0,c),(b,c,0));A=[[K[i][j]/m[i] for j in range(3)] for i in range(3)]
  assert A[0][1]*A[1][2]*A[2][0]==A[1][0]*A[2][1]*A[0][2]
  connected+=sum(x>0 for x in [a,b,c])>=2
  for i,j in product(range(3),repeat=2):
   if K[i][j]:
    assert A[j][i]/A[i][j]==m[i]/m[j];ratios+=1
  def acc(x,scale=1):return [sum(scale*K[i][j]*(x[j]-x[i]) for j in range(3))/(scale*m[i]) for i in range(3)]
  for x in product(map(F,[-1,0,1]),repeat=3):
   v=acc(x);assert v==acc(x,3)
   assert sum(m[i]*v[i] for i in range(3))==0
   for i,j in product(range(3),repeat=2):
    if i==j:continue
    y=list(x);y[j]+=F(2,3)
    assert acc(y)[i]-v[i]==A[i][j]*F(2,3)
    probes+=1
   n+=1
imp=0
for m,k,j in product(map(F,[1,2,3]),map(F,[1,2,3]),map(F,[-2,-1,1,2])):
 dv=j/m;dw=-j/k
 assert m*dv+k*dw==0 and -dw/dv==m/k
 imp+=1
print('CONFIGURATIONS',n,'PROBES',probes,'CONNECTED_MASS_GRAPHS',connected,'RATIO_CHECKS',ratios,'IMPULSES',imp)
print('PASS')
