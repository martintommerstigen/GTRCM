from itertools import product
def rows(m,n):return tuple((m>>(i*n))&((1<<n)-1) for i in range(n))
def closure(R,n):
 r=[R[i]|1<<i for i in range(n)]
 for k in range(n):
  for i in range(n):
   if r[i]>>k&1:r[i]|=r[k]
 return tuple(r)
def comp(A,B,n):
 return tuple(__import__('functools').reduce(int.__or__,(B[j] for j in range(n) if A[i]>>j&1),0) for i in range(n))
models=cases=overlap=closures=0
for m,k in product(range(512),repeat=2):
 n=3;E=rows(m,n);A=rows(k,n)
 W=closure(tuple(e|a for e,a in zip(E,A)),n)
 event=comp(comp(W,E,n),W,n)
 avoid=closure(A,n)
 doubled=tuple(a|(e<<n) for a,e in zip(A,E))+tuple((a|e)<<n for a,e in zip(A,E))
 D=closure(doubled,2*n)
 assert event==tuple(x>>n for x in D[:n])
 assert avoid==tuple(x&7 for x in D[:n])
 assert comp(event,W,n)==event
 models+=1;cases+=9;closures+=9
 overlap+=sum((e&a).bit_count() for e,a in zip(event,avoid))
invchecks=0
for m,k,P in product(range(16),range(16),range(4)):
 n=2;E=rows(m,n);A=rows(k,n)
 if any(e&~P for e in E):continue
 if any((E[i]|A[i])&~P for i in range(n) if P>>i&1):continue
 W=closure(tuple(e|a for e,a in zip(E,A)),n)
 event=comp(comp(W,E,n),W,n)
 assert all(e&~P==0 for e in event)
 invchecks+=1
print('MODELS',models,'FACTORIZATION_PAIR_CHECKS',cases,'EVENT_CLOSURE_CHECKS',closures,'OVERLAPPING_ENDPOINT_INSTANCES',overlap,'INVARIANT_MODELS',invchecks)
print('PASS')
