from itertools import combinations,product

def graphs(n):
 e=list(combinations(range(n),2))
 for bits in product((False,True),repeat=len(e)):
  yield [ab for ab,b in zip(e,bits) if b]

def components(n,E):
 c=list(range(n))
 for a,b in E:
  old=c[b];new=c[a]
  c=[new if x==old else x for x in c]
 return c

graphs_n=0;cuts=0;pairchecks=0;uniform=0
maps=0;preserving=0;testchecks=0;broken=0
for n in range(6):
 for E in graphs(n):
  c=components(n,E)
  P=[p for p in product((False,True),repeat=n) if all(p[a]==p[b] for a,b in E)]
  assert len(P)==2**len(set(c))
  uniform+=len(set(c))<=1
  graphs_n+=1;cuts+=len(P)
  for a,b in product(range(n),repeat=2):
   assert (c[a]==c[b])==all(p[a]==p[b] for p in P)
   assert (c[a]!=c[b])==any(p[a] and not p[b] for p in P)
   pairchecks+=1
  if n==4:
   for F in product(range(n),repeat=n):
    ok=all(c[F[a]]==c[F[b]] for a,b in E)
    assert ok==all(c[F[a]]==c[F[b]] for a,b in product(range(n),repeat=2) if c[a]==c[b])
    maps+=1;preserving+=ok
    bad=False
    for a,b in product(range(n),repeat=2):
     if c[a]!=c[b]:continue
     for p in P:
      testchecks+=1
      if p[F[a]]!=p[F[b]]:
       assert not ok;bad=True
    assert bad== (not ok)
    broken+=bad
print('GRAPHS',graphs_n,'ADMISSIBLE_CUTS',cuts,'PAIR_CHECKS',pairchecks,'SUBSINGLETON_CASES',uniform)
print('MAPS',maps,'PRESERVING',preserving,'NONPRESERVING',broken,'PREDICATE_CHECKS',testchecks)
for name,E in [('unbroken',[(0,1),(1,2),(2,3)]),('broken',[(0,1),(2,3)])]:
 c=components(4,E)
 P=[p for p in product((False,True),repeat=4) if all(p[a]==p[b] for a,b in E)]
 print(name,'COMPONENTS',len(set(c)),'NONTRIVIAL_CUTS',[p for p in P if any(p) and not all(p)])
assert len({True})==1
print('PASS')
