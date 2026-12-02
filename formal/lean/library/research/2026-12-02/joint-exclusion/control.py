from itertools import product
bits=range(2); P=range(4); M=range(16)
def edge(m,a,b):return bool(m>>(2*a+b)&1)
def trans(m):return sum(1<<(2*b+a) for a,b in product(bits,repeat=2) if edge(m,a,b))
def prune(B,links):
 A=list(B)
 while True:
  C=[sum(1<<x for x in bits if A[i]>>x&1 and all(any(A[j]>>y&1 and edge(m,x,y) for y in bits) for k,j,m in links if k==i)) for i in range(3)]
  if C==A:return A
  A=C
models=jointcases=fp=pruned=0
symfp=sympruned=0
rotation=0
for r,s,t in product(M,repeat=3):
 links=[(0,1,r),(1,2,s),(2,0,t)]
 sym=links+[(j,i,trans(m)) for i,j,m in links]
 J=[a for a in product(bits,repeat=3) if all(edge(m,a[i],a[j]) for i,j,m in links)]
 E=any(edge(t,c,a) and any(edge(r,a,b) and edge(s,b,c) for b in bits) for a,c in product(bits,repeat=2))
 assert bool(J)==E
 assert E==any(edge(r,a,b) and any(edge(s,b,c) and edge(t,c,a) for c in bits) for b,a in product(bits,repeat=2))
 rotation+=1
 for B in product(P,repeat=3):
  good=[a for a in J if all(B[i]>>a[i]&1 for i in range(3))]
  A=prune(B,links); S=prune(B,sym)
  for a in good:assert all(A[i]>>a[i]&1 and S[i]>>a[i]&1 for i in range(3))
  assert all(S[i]&~A[i]==0 for i in range(3))
  models+=1;jointcases+=bool(good);fp+=bool(all(A) and not good);symfp+=bool(all(S) and not good)
  pruned+=sum(b.bit_count()-a.bit_count() for a,b in zip(A,B))
  sympruned+=sum(b.bit_count()-a.bit_count() for a,b in zip(S,B))
star=0
for r,s,b,c,a in product(M,M,P,P,bits):
 assert (any(b>>x&1 and edge(r,a,x) for x in bits) and any(c>>y&1 and edge(s,a,y) for y in bits))==any(b>>x&1 and c>>y&1 and edge(r,a,x) and edge(s,a,y) for x,y in product(bits,repeat=2))
 star+=1
# In a finite truncation, root survives exactly depth N+1; no
# uniform finite elimination depth exists for the unbounded model.
for N in range(65):
 A=set(range(N+1))|{-1}
 for depth in range(N+3):
  assert (-1 in A)==(depth<=N+1)
  assert {k for k in A if k>=0}==set(range(depth,N+1))
  A={k for k in A if any(j>=0 and (k==-1 or j<k) for j in A)}
print('MODELS',models,'JOINT',jointcases,'DIRECTED_FALSE_POSITIVE',fp,'BIDIRECTIONAL_FALSE_POSITIVE',symfp)
print('DIRECTED_PRUNED',pruned,'BIDIRECTIONAL_PRUNED',sympruned,'ROTATION',rotation,'STAR',star,'RANK_TRUNCATIONS',65)
print('PASS')
