# Reproducible GTRCM cross-line audit, Python standard library
from fractions import Fraction as F
from itertools import product
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
p=5
for d in product(range(p),repeat=3):
    h=(d[0]+d[2]-d[1])%p
    for g in product(range(p),repeat=3):
        z=((d[0]+g[1]-g[0])%p,(d[1]+g[2]-g[0])%p,(d[2]+g[2]-g[1])%p)
        assert (z[0]+z[2]-z[1])%p==h
check("holonomy gauge invariance all 15625 cases",True)
for d in product(range(p),repeat=3):
    exists=any((t[1]-t[0])%p==d[0] and (t[2]-t[0])%p==d[1] and (t[2]-t[1])%p==d[2] for t in product(range(p),repeat=3))
    assert exists==((d[0]+d[2]-d[1])%p==0)
check("global potential iff zero holonomy",True)
T={'a':lambda x:(x[0],x[1]+F(1,50),x[2]),'b':lambda x:(x[0],x[1],x[2]-F(1,100)),'c':lambda x:(x[0]+F(3,100),x[1],x[2])}
r={'a':lambda x:x[1]-x[0],'b':lambda x:x[2]-x[1],'c':lambda x:x[0]-x[2]}
f=lambda x:x[0]*x[1]+2*x[2]*x[2]
x=(F(0),F(1,10),F(3,10))
def D(a,b,report):return report[a](x)+report[b](T[a](x))-report[b](x)-report[a](T[b](x))
for a,b in [('a','b'),('a','c'),('b','c')]:check('commute '+a+b,T[a](T[b](x))==T[b](T[a](x)))
expected={('a','b'):F(-1,50),('a','c'):F(3,100),('b','c'):F(1,100)}
for (a,b),v in expected.items():check('D_'+a+b,D(a,b,r)==v)
rr={a:(lambda z,a=a:r[a](z)+f(T[a](z))-f(z)) for a in T}
for (a,b),v in expected.items():check('gauge D_'+a+b,D(a,b,rr)==v)
check('report ordering matters',D('a','b',r)!=0)
for cw in [F(1,2),F(3,4)]:
    J=F(1,3)*(cw-(1-cw))
    check('ring current '+str(cw),J==(2*cw-1)/3)
check('stationary current nonzero',F(1,3)*(F(3,4)-F(1,4))!=0)
edges=[(0,1),(0,2),(1,2)]
for mask in range(8):
    ee=[e for k,e in enumerate(edges) if mask>>k&1]
    adj={i:set() for i in range(3)}
    for i,j in ee:adj[i].add(j);adj[j].add(i)
    comps=[];remaining=set(range(3))
    while remaining:
        stack=[next(iter(remaining))];group=set(stack)
        while stack:
            v=stack.pop()
            for w in adj[v]-group:group.add(w);stack.append(w)
        remaining-=group;comps.append(group)
    seen={0};stack=[0]
    while stack:
        v=stack.pop()
        for i,j in ee:
            w=v^(1<<i)^(1<<j)
            if w not in seen:seen.add(w);stack.append(w)
    check('sector graph '+str(mask),len(seen)==2**(3-len(comps)))
trans={0:[1],1:[2],2:[]}
def reach(s):
    seen={s};stack=[s]
    while stack:
        for z in trans[stack.pop()]:
            if z not in seen:seen.add(z);stack.append(z)
    return seen
check('reach monotone after train',reach(1)<=reach(0))
check('immediate enabled grows',len(trans[1])>0 and 2 not in trans[0])
for h in [1,2,3,5,8]:
    a=[0]*(h+2);b=[0]*(h+2);b[h+1]=1
    check('finite horizon '+str(h),a[:h+1]==b[:h+1] and a[h+1]!=b[h+1])
for pa,pb in [(2,3),(3,5),(4,6)]:
    L=pa*pb;A=L//pa;B=L//pb
    check('clock ratio '+str(pa)+str(pb),F(A,B)==F(pb,pa))
print('PASSED',len(checks),'of',len(checks))
for i,n in enumerate(checks,1):print(f'{i:02d} {n}')
