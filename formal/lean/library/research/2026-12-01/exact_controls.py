from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def measures(f):
    return (sum(x*x for x in f), sum(F(f[(i+1)%4]-f[(i-1)%4],2)**2 for i in range(4)), sum((f[(i+1)%4]-f[i])**2 for i in range(4)))
by_q, by_i = defaultdict(set), defaultdict(set)
blind=[]
for f in product(range(3),repeat=4):
    q,i,e=measures(f); by_q[q].add(i); by_i[i].add(q)
    if i==0 and e>0: blind.append(f)
assert measures((0,1,1,0))==(2,1,2)
assert measures((1,2,2,1))==(10,1,2)
assert measures((1,2,1,2))==(10,0,4)
print('profiles',3**4,'density_classes',len(by_q),'ambiguous_density_classes',sum(len(s)>1 for s in by_q.values()),'inertia_classes',len(by_i),'ambiguous_inertia_classes',sum(len(s)>1 for s in by_i.values()),'nonconstant_blind_profiles',len(blind))
# Independent rational test of joint L1 identity and output contraction.
vals=[F(i,4) for i in range(5)]
count=0
for p,q,a,b in product(vals, repeat=4):
    P=(p,1-p); Q=(q,1-q); K=((a,1-a),(b,1-b))
    before=sum(abs(x-y) for x,y in zip(P,Q))
    joint=sum(abs((P[x]-Q[x])*K[x][y]) for x in range(2) for y in range(2))
    out=sum(abs(sum((P[x]-Q[x])*K[x][y] for x in range(2))) for y in range(2))
    assert joint==before and out<=before
    count+=1
print('common_kernel_controls',count,'passed')
