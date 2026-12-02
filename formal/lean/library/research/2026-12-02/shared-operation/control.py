from itertools import product
from functools import lru_cache
@lru_cache(None)
def shapes(n):
    if n==1:return (None,)
    return tuple((p,q) for k in range(1,n) for p in shapes(k) for q in shapes(n-k))
def fill(shape,values):
    if shape is None:return next(values)
    return tuple(fill(t,values) for t in shape)
def value(t):
    if isinstance(t,int):return t
    return value(t[0])^value(t[1])
def evaluate(t,h,mode,rev=False):
    if isinstance(t,int):return (h,t)
    p,q=t
    ordered=(q,p) if rev else (p,q)
    a=evaluate(ordered[0],h,mode,rev)
    if a is None:return None
    b=evaluate(ordered[1],a[0],mode,rev)
    if b is None:return None
    x,y=(b[1],a[1]) if rev else (a[1],b[1])
    k=b[0]+(1 if mode=='feedback' and x else -1)
    return None if k<0 else (k,x^y)
def effects(t,rev=False):
    if isinstance(t,int):return []
    p,q=t
    return (effects(q,rev)+effects(p,rev) if rev else effects(p,rev)+effects(q,rev))+[1 if value(p) else -1]
def predicted(t,h,rev):
    es=effects(t,rev)
    k=h
    for d in es:
        k+=d
        if k<0:return None
    return k,value(t)
checks=0
diff=0
cases=0
for n in range(1,7):
    for s in shapes(n):
        for v in product((0,1),repeat=n):
            t=fill(s,iter(v));cases+=1
            for h in range(7):
                for rev in (False,True):
                    expected=(h-n+1,value(t)) if h>=n-1 else None
                    assert evaluate(t,h,'spend',rev)==expected
                    assert evaluate(t,h,'feedback',rev)==predicted(t,h,rev)
                    checks+=2
                a=evaluate(t,h,'feedback')
                b=evaluate(t,h,'feedback',True)
                if (a is None)!=(b is None):diff+=1
                if a is not None and b is not None:assert a==b
assert evaluate(((1,0),(0,1)),0,'feedback')==(1,0)
assert evaluate(((0,1),(1,0)),0,'feedback') is None
print('TREE_ASSIGNMENTS',cases,'COMPARISONS',checks,'ORDER_AVAILABILITY_DIFFERENCES',diff,'PASS')
