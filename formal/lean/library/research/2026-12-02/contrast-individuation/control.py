from itertools import combinations,product
def graphs(n):
 edges=list(combinations(range(n),2))
 for bits in product([False,True],repeat=len(edges)):
  rows=[[False]*n for _ in range(n)]
  for (i,j),b in zip(edges,bits):rows[i][j]=rows[j][i]=b
  yield tuple(map(tuple,rows))
n_graph=0;n_co=0;n_bad=0;n_empty=0;n_pred=0
for n in range(6):
 for D in graphs(n):
  n_graph+=1
  profiles=set(D)
  assert (not any(map(any,D)))==(len(profiles)<=1)
  n_empty+=not any(map(any,D))
  co=all(not D[i][k] or D[i][j] or D[j][k] for i,j,k in product(range(n),repeat=3))
  same=all((not D[i][j])==(D[i]==D[j]) for i,j in product(range(n),repeat=2))
  assert co==same
  n_co+=co;n_bad+=not co
  for i,j,k,l in product(range(n),repeat=4):
   if D[i]==D[k] and D[j]==D[l]:assert D[i][j]==D[k][l]
  reps=[D.index(r) for r in profiles]
  q=[tuple(D[i][j] for j in reps) for i in reps]
  assert len(set(q))==len(q)
  R=tuple(tuple(reversed(r)) for r in reversed(D))
  for i,j in product(range(n),repeat=2):
   assert (D[i]==D[j])==(R[n-1-i]==R[n-1-j])
 for f in product([False,True],repeat=n):
  g=tuple(not v for v in f)
  assert all((f[i]!=f[j])==(g[i]!=g[j]) for i,j in product(range(n),repeat=2))
  assert any(f[i]!=f[j] for i,j in product(range(n),repeat=2))==(any(f) and not all(f))
  n_pred+=1
print('GRAPHS',n_graph,'COTRANS',n_co,'NONCOTRANS',n_bad,'EMPTY_CONTRAST',n_empty,'CUTS',n_pred)
loss=0;checks=0;pairloss=0
G=list(graphs(4))
for D,E in product(G,repeat=2):
 U=tuple(tuple(a or b for a,b in zip(x,y)) for x,y in zip(D,E))
 lost=False
 for i,j in combinations(range(4),2):
  tagged=(D[i],E[i])==(D[j],E[j])
  assert not tagged or D[i]==D[j]
  if D[i]!=D[j] and U[i]==U[j]:loss+=1;lost=True
  checks+=1
 pairloss+=lost
print('JOINT_CHECKS',checks,'UNTAGGED_LOSSES',loss,'GRAPH_PAIRS_WITH_LOSS',pairloss)
print('PASS')
