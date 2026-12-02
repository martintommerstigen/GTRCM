from itertools import product
n=3
U=(1<<n)-1
pairs=list(product(range(n),repeat=2))
def successors(mask):
 return [set(j for j in range(n) if mask&(1<<(n*i+j))) for i in range(n)]
def pre(R,p):
 return sum(1<<i for i in range(n) if any(p>>j&1 for j in R[i]))
def greatest(R,p):
 B={(i,j) for i,j in pairs if (p>>i&1)==(p>>j&1)}
 while True:
  C={(i,j) for i,j in B if all(any((u,v) in B for v in R[j]) for u in R[i]) and all(any((u,v) in B for u in R[i]) for v in R[j])}
  if C==B:return B
  B=C
def generated(R,p):
 C={p,U}
 while True:
  D=C|{U^q for q in C}|{q&r for q in C for r in C}|{pre(R,q) for q in C}
  if C==D:return C
  C=D
models=0;checks=0;predicates=0;restriction=0
for mask in range(1<<9):
 R=successors(mask)
 for p in range(1<<n):
  B=greatest(R,p);C=generated(R,p)
  assert B=={(i,j) for i,j in pairs if all((q>>i&1)==(q>>j&1) for q in C)}
  assert all((i,i) in B for i in range(n))
  assert all((j,i) in B for i,j in B)
  assert all((i,k) in B for i,j,k in product(range(n),repeat=3) if (i,j) in B and (j,k) in B)
  assert B<=greatest(R,0)
  assert B<={(i,j) for i,j in pairs if (p>>i&1)==(p>>j&1)}
  models+=1;checks+=len(pairs);predicates+=len(C);restriction+=2
dc=0
for f in product(range(n),repeat=n):
 R=[{x} for x in f]
 for p in range(1<<n):
  B={(i,j) for i,j in pairs if (p>>i&1)==(p>>j&1)}
  while True:
   C={(i,j) for i,j in B if (f[i],f[j]) in B}
   if C==B:break
   B=C
  assert B==greatest(R,p);dc+=1
# Equal finite traces (all paths have length <= 2), different branching.
R={'p':{'s':{'r'}},'q':{'s':{'ra','rb'}},'r':{'a':{'end'},'b':{'end'}},'ra':{'a':{'end'}},'rb':{'b':{'end'}},'end':{}}
def traces(x):
 out={()}
 for a,ys in R[x].items():
  for y in ys:out|={(a,)+t for t in traces(y)}
 return out
assert traces('p')==traces('q')
def probe(x):return any('a' in R[y] and 'b' in R[y] for y in R[x].get('s',set()))
assert probe('p') and not probe('q')
print('MODELS',models,'PAIR_CHECKS',checks,'GENERATED_PREDICATES',predicates,'RESTRICTIONS',restriction,'DETERMINISTIC',dc)
print('TRACES',sorted(traces('p')),'BRANCHING_WITNESS',probe('p'),probe('q'))
print('PASS')
