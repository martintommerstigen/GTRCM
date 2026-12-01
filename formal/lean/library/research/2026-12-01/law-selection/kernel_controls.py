from fractions import Fraction as F
from itertools import product
checks=eq=loss=zero_output=0
for raw in product(range(5),repeat=2):
    if sum(raw)==0: continue
    p=tuple(F(x,sum(raw)) for x in raw)
    for u in product((-1,0,1),repeat=2):
        for a,b in product((F(0),F(1,4),F(1,2),F(3,4),F(1)),repeat=2):
            K=((a,1-a),(b,1-b))
            q=tuple(sum(p[i]*K[i][j] for i in range(2)) for j in range(2))
            m=tuple(sum(p[i]*K[i][j]*u[i] for i in range(2))/q[j] if q[j] else F(0) for j in range(2))
            fine=sum(p[i]*u[i]**2 for i in range(2))
            coarse=sum(q[j]*m[j]**2 for j in range(2))
            residual=sum(p[i]*K[i][j]*(u[i]-m[j])**2 for i in range(2) for j in range(2))
            assert fine-coarse==residual>=0
            assert (residual==0)==all(p[i]*K[i][j]==0 or u[i]==m[j] for i in range(2) for j in range(2))
            checks+=1
            eq+=residual==0
            loss+=residual>0
            zero_output+=0 in q
print('common-kernel score controls',checks,'equality',eq,'strict loss',loss,'zero output',zero_output)
# Center the scores to get genuine probability tangent directions.
checks=0
for raw in product(range(1,5),repeat=2):
    p=tuple(F(x,sum(raw)) for x in raw)
    for u in product((-1,0,1),repeat=2):
        avg=sum(p[i]*u[i] for i in range(2))
        dp=tuple(p[i]*(u[i]-avg) for i in range(2))
        assert sum(dp)==0
        for a,b in product((F(0),F(1,4),F(1,2),F(3,4),F(1)),repeat=2):
            K=((a,1-a),(b,1-b))
            q=tuple(sum(p[i]*K[i][j] for i in range(2)) for j in range(2))
            dq=tuple(sum(dp[i]*K[i][j] for i in range(2)) for j in range(2))
            assert sum(dq)==0
            assert all(q[j]>0 or dq[j]==0 for j in range(2))
            f=sum(dp[i]**2/p[i] for i in range(2))
            g=sum(dq[j]**2/q[j] for j in range(2) if q[j])
            assert f>=g
            checks+=1
print('centered probability tangent controls',checks,'passed')
