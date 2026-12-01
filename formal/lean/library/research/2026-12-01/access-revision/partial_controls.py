from itertools import product
from collections import Counter, deque
# Three represented preparations, two partial actions; 3 is a marker, not a state of nature.
N=3; bad=N
def canonical(signatures):
    d={}
    return tuple(d.setdefault(s,len(d)) for s in signatures)
def stable(obs,acts):
    p=canonical(obs); depth=0
    while True:
        q=canonical(tuple((p[x],*(p[a[x]] for a in acts)) for x in range(N+1)))
        if p==q:return p,depth
        assert len(set(q))>len(set(p))
        p=q;depth+=1
def bfs(obs,acts,x,y):
    seen={(x,y)}; q=deque([(x,y,0)])
    while q:
        u,v,d=q.popleft()
        if obs[u]!=obs[v]:return d
        for a in acts:
            z=(a[u],a[v])
            if z not in seen:seen.add(z);q.append((*z,d+1))
    return None
counts=Counter(); cases=checks=0
for entries in product(range(N+1),repeat=2*N):
    acts=(entries[:N]+(bad,),entries[N:]+(bad,))
    for o in product(range(2),repeat=N):
        obs=o+(2,)
        p,d=stable(obs,acts)
        bound=N-len(set(o))
        assert d<=bound
        counts[d]+=1;cases+=1
        for x,y in product(range(N),repeat=2):
            w=bfs(obs,acts,x,y)
            assert (w is None)==(p[x]==p[y])
            assert w is None or w<=bound
            checks+=1
print('partial systems',cases,'ordered pair checks',checks,'depth histogram',dict(sorted(counts.items())))
print('PASS: exact finite controls, undefined marker distinct, independent BFS')
