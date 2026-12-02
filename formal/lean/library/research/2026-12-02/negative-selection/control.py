from itertools import product
N=range(3);s=(0,2,1)
Rall=list(product((False,True),repeat=9))
def at(R,x,y):return R[3*x+y]
def cov(R):return all(at(R,x,y)==at(R,s[x],s[y]) for x,y in product(N,repeat=2))
Rs=[R for R in Rall if cov(R)]
Ps=list(product((False,True),repeat=3))
Fs=list(product(N,repeat=3))
pc=0;nc=0;alt=0;uc=0;sel=0;broken=0;empty=0
for R in Rs:
 Y=[y for y in N if at(R,0,y)]
 empty+=not Y
 broken+=bool(Y) and all(s[y]!=y for y in Y)
 for P in Ps:
  po=any(P[y] for y in Y);ne=all(P[y] for y in Y)
  assert po==any(P[s[y]] for y in Y)
  assert ne==all(P[s[y]] for y in Y)
  pc+=1
  if all(not(P[y] and P[s[y]]) for y in N) and Y:
   assert not ne;nc+=1
   if po:assert any(not P[y] for y in Y);alt+=1
 for f in Fs:
  if len({f[y] for y in Y})<=1:
   assert all(f[s[y]]==f[y] for y in Y);uc+=1
  if all(at(R,x,f[x]) for x in N) and all(f[s[x]]==s[f[x]] for x in N):
   assert s[f[0]]==f[0];sel+=1
cc=0
for R,S in product(Rs,repeat=2):
 T=tuple(any(at(R,x,y) and at(S,y,z) for y in N) for x,z in product(N,repeat=2))
 assert cov(T);cc+=1
for P in Ps:
 if all(P[y]==P[s[y]] for y in N):assert P[1]==P[2]
print('RELATIONS',len(Rall),'COVARIANT',len(Rs),'PREDICATES',pc,'NO_NECESSARY_SIDE',nc,'ALTERNATIVE',alt)
print('UNIQUE_CONSEQUENCE',uc,'EQUIVARIANT_SELECTORS',sel,'COMPOSITIONS',cc)
print('EMPTY_FIXED_INPUT',empty,'ONLY_ASYMMETRIC_OUTCOMES',broken)
# all outcomes asymmetric, full repertoire symmetric
R=(False,True,True)*3
assert cov(R) and all(s[y]!=y for y in N if at(R,0,y))
assert all(not at(R,0,0) for _ in N)
print('PASS')
