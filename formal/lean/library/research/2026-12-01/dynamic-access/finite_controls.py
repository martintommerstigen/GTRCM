from itertools import product
from collections import Counter

def partition(labels):
    return tuple(tuple(i for i,l in enumerate(labels) if l==v) for v in dict.fromkeys(labels))

def refine(obs, actions):
    n=len(obs); sig=tuple(obs); p=partition(sig); depth=0
    while True:
        block={x:i for i,b in enumerate(p) for x in b}
        q=partition(tuple((obs[x],*(block[t[x]] for t in actions)) for x in range(n)))
        assert all(set(b)<=set(p[block[b[0]]]) for b in q)
        if p==q: return depth,p
        assert len(q)>len(p)
        depth+=1; p=q

def word_partition(obs, actions, depth):
    n=len(obs); words=[w for k in range(depth+1) for w in product(range(len(actions)),repeat=k)]
    def read(x,w):
        for a in w: x=actions[a][x]
        return obs[x]
    return partition(tuple(tuple(read(x,w) for w in words) for x in range(n)))

for n,k in [(4,1),(3,2)]:
    hist=Counter(); count=0; maps=list(product(range(n),repeat=n))
    for obs in product(range(2),repeat=n):
        for actions in product(maps,repeat=k):
            d,p=refine(obs,actions); hist[d]+=1; count+=1
            assert d<=n-len(set(obs))
            assert p==word_partition(obs,actions,d)
            assert p==word_partition(obs,actions,d+2)
            congruent=all(obs[t[x]]==obs[t[y]] for x in range(n) for y in range(n) if obs[x]==obs[y] for t in actions)
            assert congruent==(d==0)
    print('n',n,'actions',k,'models',count,'stabilization depth histogram',sorted(hist.items()))
# Pair-specific plateau: same pair remains indistinguishable at depths 0..n-2,
# but differs later. Finite realization on exactly n states.
for n in range(3,33):
    obs=(1,)+(0,)*(n-1); t=tuple(max(0,x-1) for x in range(n)); d,p=refine(obs,(t,))
    assert d==n-2 and len(p)==n
    assert any(n-2 in b and n-1 in b for b in word_partition(obs,(t,),n-3))
    assert not any(n-2 in b and n-1 in b for b in p)
print('countdown finite sharpness cases',30,'passed')
