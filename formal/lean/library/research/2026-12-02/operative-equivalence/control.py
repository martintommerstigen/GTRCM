from itertools import product
from collections import Counter
S=range(3)
r=(0,0,1)
pairs=list(product(S,repeat=2))
options=[[None]+[z for z in S if r[z]==(r[x]^r[y])] for x,y in pairs]
groups={(a,b):[(x,y) for x,y in pairs if (r[x],r[y])==(a,b)] for a,b in product(range(2),repeat=2)}
counts=Counter()
checks=Counter()
for vals in product(*options):
    T=dict(zip(pairs,vals))
    A={k:any(T[p] is not None for p in ps) for k,ps in groups.items()}
    exact=all((T[x,y] is not None)==A[r[x],r[y]] for x,y in pairs)
    counts['models']+=1
    counts['exact']+=exact
    counts['all_semantic_pairs']+=all(A.values())
    counts['all_semantic_pairs_but_not_exact']+=all(A.values()) and not exact
    def op(a,b):
        return a^b if a is not None and b is not None and A[a,b] else None
    def step(x,y):
        return T[x,y] if x is not None and y is not None else None
    def read(x):
        return r[x] if x is not None else None
    pair_ok=all(read(step(x,y))==op(r[x],r[y]) for x,y in pairs)
    assert pair_ok==exact
    checks['pair_law']+=len(pairs)
    if exact:
        for x,y,z in product(S,repeat=3):
            assert read(step(step(x,y),z))==op(op(r[x],r[y]),r[z])
            assert read(step(x,step(y,z)))==op(r[x],op(r[y],r[z]))
            checks['two_joins']+=2
        for w,x,y,z in product(S,repeat=4):
            a,b,c,d=map(read,(w,x,y,z))
            concrete=[step(step(step(w,x),y),z),step(step(w,step(x,y)),z),step(step(w,x),step(y,z)),step(w,step(step(x,y),z)),step(w,step(x,step(y,z)))]
            abstract=[op(op(op(a,b),c),d),op(op(a,op(b,c)),d),op(op(a,b),op(c,d)),op(a,op(op(b,c),d)),op(a,op(b,op(c,d)))]
            assert list(map(read,concrete))==abstract
            checks['three_joins']+=5
assert counts=={'models':3888,'exact':204,'all_semantic_pairs':1440,'all_semantic_pairs_but_not_exact':1408},counts
print(dict(counts))
print(dict(checks))
print('PASS')
