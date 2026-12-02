from itertools import product
n=3;U=(1<<n)-1;P=range(1<<n)
Rs=list(product(P,repeat=n))
def after(R,a):
 out=0
 for i in range(n):
  if a>>i&1:out|=R[i]
 return out
def pull(R,q):return sum(1<<i for i in range(n) if R[i]&~q==0)
checks=empty=nonempty=covered=0
for R in Rs:
 for a,q in product(P,repeat=2):
  assert (after(R,a)&~q==0)==(a&~pull(R,q)==0)
  checks+=1
 for a in P:
  if after(R,a)==0:
   empty+=1
   assert all(not R[i] for i in range(n) if a>>i&1)
   if a:nonempty+=1
   if all(R[i] for i in range(n) if a>>i&1):
    assert a==0;covered+=1
 for q in P:
  assert pull(R,0)&~pull(R,q)==0
comp=0
for R,S in product(Rs,repeat=2):
 T=tuple(after(S,r) for r in R)
 for q in P:
  assert pull(T,q)==pull(R,pull(S,q))
  comp+=1
 assert all(bool(T[i])==any(R[i]>>j&1 and S[j] for j in range(n)) for i in range(n))
print('RELATIONS',len(Rs),'TRANSPORT_CHECKS',checks,'EMPTY_TARGET',empty,'NONEMPTY_SOURCE',nonempty,'COVERED_EMPTY',covered,'COMPOSITION_PULLBACK_CHECKS',comp)
print('PASS')
