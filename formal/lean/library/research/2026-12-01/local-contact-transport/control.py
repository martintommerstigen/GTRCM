from itertools import product,combinations
from collections import Counter
E=list(combinations(range(4),2));I={e:i for i,e in enumerate(E)}
def key(u,v):return tuple(sorted((u,v)))
def idx(u,v):return I[key(u,v)]
def has(m,u,v):return bool(m&(1<<idx(u,v)))
def oriented(a,u,v):return a[idx(u,v)]*(1 if u<v else -1)
def H(s):return s[0].bit_count()+sum(s[1])
def wedge(s,u,v,w):
    m,f,a=s
    if not(has(m,u,v) and has(m,v,w)):return s
    k=idx(u,w);active=has(m,u,w)
    if not active and not f[v]:return s
    p=oriented(a,u,v)+oriented(a,v,w)
    sign=1 if u<w else -1
    b=list(a);r=list(f)
    b[k]=(b[k]+sign*p*(-1 if active else 1))%4
    r[v]+=1 if active else -1
    return m^(1<<k),tuple(r),tuple(b)
def swap(s,u,v):
    m,f,a=s
    if not has(m,u,v):return s
    r=list(f);r[u],r[v]=r[v],r[u]
    return m,tuple(r),a
def comp(s,u,v,w,mode='phase'):
    m,f,a=s
    if not all(has(m,x,y) for x,y in [(u,v),(u,w),(w,v)]):return s
    flux=(oriented(a,u,v)-oriented(a,u,w)-oriented(a,w,v))%4
    return swap(s,u,v) if mode=='always' or (mode=='phase' and flux) else s
def gauge(s,g):
    m,f,a=s
    return m,f,tuple((a[k]+(g[u]-g[v])*has(m,u,v))%4 for k,(u,v) in enumerate(E))
A=[(wedge,(0,2,1)),(wedge,(0,2,1))]
B=[(wedge,(0,2,1)),(wedge,(0,3,1)),(swap,(3,1)),(swap,(1,2))]
def continuation(mode):return [(wedge,(0,2,1)),(comp,(0,1,2,mode)),(wedge,(2,1,3))]
def run(s,ops,reverse=True):
    x=s
    for fn,args in ops:
        y=fn(x,*args);assert H(y)==H(x) and min(y[1])>=0
        assert fn(y,*args)==x
        x=y
    if reverse:
        y=x
        for fn,args in reversed(ops):y=fn(y,*args)
        assert y==s
    return x
m=sum(1<<idx(*e) for e in [(0,2),(1,2),(0,3),(1,3)])
f=(1,0,1,0)
ct=Counter();prep=Counter();ctrl=Counter();cov=0
for a in product(range(4),repeat=6):
    s=(m,f,a)
    x,y=run(s,A),run(s,B)
    assert x==s and y[:2]==s[:2]
    F=(oriented(a,0,2)+oriented(a,2,1)-oriented(a,0,3)-oriented(a,3,1))%4
    assert y[2][idx(0,1)]==(a[idx(0,1)]+F)%4
    assert all(x[2][i]==y[2][i] for i in range(6) if i!=idx(0,1))
    u,v=run(x,continuation('phase')),run(y,continuation('phase'))
    z=(has(u[0],2,3),has(v[0],2,3));ct[z]+=1
    if a[idx(0,1)]==0:prep[z]+=1
    assert z==(a[0]!=0,(a[0]+F)%4!=0)
    for mode in ('never','always'):
        uu,vv=run(x,continuation(mode)),run(y,continuation(mode))
        ctrl[mode,has(uu[0],2,3),has(vv[0],2,3)]+=1
    no=run(s,B[:2]+continuation('phase'))
    assert not has(no[0],0,1) and not has(no[0],2,3)
    if a[0]==0 and a[-1]==0:
        for g in product(range(4),repeat=4):
            for ops in [A+continuation('phase'),B+continuation('phase')]:
                assert run(gauge(s,g),ops,False)==gauge(run(s,ops,False),g)
                cov+=1
print('all phase cases',dict(ct))
print('prepared offset 0',dict(prep))
print('controls',dict(ctrl))
print('whole protocol gauge checks',cov)
print('all 4096 no transport cases blocked; H conserved and inverse all runs')
a=(0,1,0,0,0,0);s=(m,f,a)
for label,ops in [('same path',A+continuation('phase')),('different paths',B+continuation('phase'))]:
 print(label)
 x=s
 for fn,args in ops:
    x=fn(x,*args)
    print(fn.__name__,args,'edges',[e for k,e in enumerate(E) if x[0]&(1<<k)],'resources',x[1],'01 phase/offset',x[2][0])
print('PASS')
