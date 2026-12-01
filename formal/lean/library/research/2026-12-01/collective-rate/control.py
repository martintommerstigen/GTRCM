from fractions import Fraction as F
from itertools import combinations, product
from math import asin,sin,pi,sqrt
V=set(range(4));E=list(combinations(range(4),2))
def comp(edges,start):
    seen={start}
    while True:
        nxt=seen|{v for u,v in edges if u in seen}|{u for u,v in edges if v in seen}
        if seen==nxt:return seen
        seen=nxt
trees=[e for e in combinations(E,3) if comp(e,0)==V]
assert len(trees)==16
cuts=[set(s) for n in (1,2,3) for s in combinations(V,n)]
cases=passcuts=strict=0;worst=0.
for edges,d,m in product(trees,product((-1,0,1),repeat=4),[(1,1,1,1),(1,2,1,2),(2,1,2,1)]):
    v=sum(F(d[i],m[i]) for i in V)/sum(F(1,m[i]) for i in V)
    z=[(v-d[i])/m[i] for i in V]
    assert sum(z)==0
    cutok=all(abs(sum(z[i] for i in S))<=sum((u in S)!=(w in S) for u,w in edges) for S in cuts)
    j={}
    for u,w in edges:
        S=comp([e for e in edges if e!=(u,w)],u)
        j[u,w]=sum(z[i] for i in S)
    assert cutok==all(abs(x)<=1 for x in j.values())
    cases+=1
    if not cutok:continue
    passcuts+=1
    strict+=all(abs(x)<1 for x in j.values())
    theta={0:0.}
    while len(theta)<4:
        for (u,w),f in j.items():
            if u in theta and w not in theta:theta[w]=theta[u]+asin(float(f))
            elif w in theta and u not in theta:theta[u]=theta[w]-asin(float(f))
    for i in V:
        actual=d[i]+m[i]*sum(sin(theta[k]-theta[i]) for k in V if tuple(sorted((i,k))) in edges)
        worst=max(worst,abs(actual-float(v)))
        assert abs(actual-float(v))<1e-12
print('trees',len(trees),'cases',cases,'cut feasible',passcuts,'strict',strict,'max residual',worst)
# triangle, all cuts possible, but gradient phases on a real lift
# impose a stronger constraint than free edge flows
d=[F(19,10),F(-19,10),F(0)]
for n in (1,2):
    for S in combinations(range(3),n):
        assert abs(sum(d[i] for i in S))<=2
assert F(19,10)>1+sqrt(2)/2
print('triangle cut passes; cohesive maximum',1+sqrt(2)/2,'required',1.9)
print('PASS')
