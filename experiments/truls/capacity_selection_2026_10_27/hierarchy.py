from collections import defaultdict,Counter
from fractions import Fraction as F
CAP=5
S=frozenset(((0,1),(0,2),(1,2)))
def d(G):return Counter(x for e in G for x in e)
def elig(G):
 D=d(G);return tuple(sorted(e for e in G if D[e[0]]<CAP and D[e[1]]<CAP))
def born(G,e):
 n=(len(G)+3)//2
 return G|frozenset(((e[0],n),(e[1],n)))
def h2(G):
 D=d(G); a=elig(G); A={y for x,y in G if x==0}|{x for x,y in G if y==0};B={y for x,y in G if x==1}|{x for x,y in G if y==1}
 return (len(G),D[0],D[1],len(A&B),len(a),sum(0 in e for e in a),sum(1 in e for e in a),int((0,1) in a))
def scalar(G):
 D=d(G);A=elig(G);num=Counter(x for e in A for x in e)
 return (len(A),sum(num[v] for v in num if D[v]==4),sum(num[v]**2 for v in num if D[v]==4),sum(D[u]==4 and D[v]==4 for u,v in A))
def distribution(G):
 a=elig(G)
 if not a:return ((0,F(1)),)
 c=Counter(len(elig(born(G,e))) for e in a)
 return tuple(sorted((z,F(v,len(a))) for z,v in c.items()))
G={S}
for n in range(3,10):
 print('n',n,'states',len(G))
 combos={}
 for g in G:
  key=h2(g)+scalar(g)
  p=distribution(g)
  if key in combos and combos[key][0]!=p:
   print('COUNTEREXAMPLE at',n,'key',key)
   print('A',sorted(combos[key][1]),'dist',combos[key][0])
   print('B',sorted(g),'dist',p)
   exit(0)
  combos[key]=(p,g)
 G={born(g,e) for g in G for e in elig(g)}
