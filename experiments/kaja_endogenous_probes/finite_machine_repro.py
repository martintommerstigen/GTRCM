#!/usr/bin/env python3
"""GTRCM finite probing: pairwise vs adaptive vs preset (REP/DER/NEG).
Run python3 finite_machine_repro.py; Python stdlib only.
"""
from collections import Counter, deque
from itertools import product, permutations
from math import log2

def pair(M,n,k,i,j):
    todo=[(i,j)];seen=set(todo)
    while todo:
        s,t=todo.pop()
        for a in range(k):
            (x,u),(y,v)=M[a*n+s],M[a*n+t]
            if x!=y:return True
            if (u,v) not in seen:
                seen.add((u,v));todo.append((u,v))
    return False

def adaptive(M,n,k,safe=lambda a,s:True):
    root=tuple((i,i) for i in range(n))
    pending=deque([root]); nodes={root}; edges={}
    while pending:
        B=pending.popleft();branches=[]
        for a in range(k):
            groups={}
            for origin,s in B:
                if not safe(a,s):break
                o,t=M[a*n+s];groups.setdefault(o,[]).append((origin,t))
            else:
                kids=tuple(tuple(sorted(v)) for v in groups.values())
                branches.append(kids)
                for c in kids:
                    if c not in nodes:nodes.add(c);pending.append(c)
        edges[B]=branches
    depth={b:0 for b in nodes if len(b)==1}
    while root not in depth:
        new={b:1+max(depth[c] for c in branch)
             for b in nodes if b not in depth for branch in edges[b]
             if all(c in depth for c in branch)}
        if not new:break
        depth.update(new)
    return depth.get(root)

def preset(M,n,k):
    root=(tuple(range(n)),tuple([0]*n))
    todo=deque([(root,0)]);seen={root}
    while todo:
        (states,labels),steps=todo.popleft()
        if len(set(labels))==n:return steps
        for a in range(k):
            ns=tuple(M[a*n+s][1] for s in states)
            os=tuple(M[a*n+s][0] for s in states)
            pairs=tuple(zip(labels,os))
            ids={v:i for i,v in enumerate(sorted(set(pairs)))}
            key=(ns,tuple(ids[v] for v in pairs))
            if key not in seen:seen.add(key);todo.append((key,steps+1))
    return None

def run():
    n=3;k=2
    reset=tuple((v&1,v//2) for v in (0,0,1,0,1,0))
    pairs=((0,1),(0,2),(1,2))
    assert all(pair(reset,n,k,i,j) for i,j in pairs)
    assert adaptive(reset,n,k) is None
    counts=Counter();depths=Counter()
    for code in product(range(6),repeat=6):
        M=tuple((c&1,c//2) for c in code)
        if not all(pair(M,n,k,i,j) for i,j in pairs):
            counts["pairwise_failed"]+=1;continue
        counts["pairwise_possible"]+=1
        d=adaptive(M,n,k)
        if d is None:counts["pairwise_but_no_adaptive"]+=1
        else:
            counts["adaptive_possible"]+=1
            depths[d]+=1
            assert preset(M,n,k)==d
    assert counts=={"pairwise_failed":11016,"pairwise_possible":35640,
                   "pairwise_but_no_adaptive":4536,"adaptive_possible":31104},counts
    assert depths=={2:29376,3:1728},depths
    rev=Counter()
    for p0,p1 in product(permutations(range(3)),repeat=2):
        for out in product((0,1),repeat=6):
            M=tuple((out[a*3+s],(p0,p1)[a][s])
                    for a in range(2) for s in range(3))
            if all(pair(M,n,k,i,j) for i,j in pairs):
                assert preset(M,n,k) is not None
                rev["pairwise_and_preset"]+=1
            else:rev["not_pairwise"]+=1
    assert rev=={"pairwise_and_preset":2016,"not_pairwise":288},rev
    M4=((0,0),(0,1),(1,2),(1,3),
        (0,0),(1,1),(0,2),(0,2),
        (0,0),(0,0),(0,2),(1,3))
    guard=lambda a,s:a==0 or (a==1 and s<2) or (a==2 and s>=2)
    assert adaptive(M4,4,3)==2 and preset(M4,4,3) is None
    assert adaptive(M4,4,3,guard)==2
    reversible4=tuple((M4[a*4+s][0],s) for a in range(3) for s in range(4))
    assert adaptive(reversible4,4,3,guard)==2
    assert preset(reversible4,4,3) is not None # if guard removed
    f=lambda a,s:int(s==2) if a==0 else int(s==1)
    global_step=lambda a,s,e,m:(e,s,m^f(a,s))
    assert len({global_step(0,s,e,m)
                for s,e,m in product(range(3),range(3),range(2))})==18
    first=[global_step(0,s,0,0) for s in range(3)]
    assert len({(w,m) for w,e,m in first})==2
    rewind=[(e,w,m) for w,e,m in first]
    sig=[(first[s][2],global_step(1,*rewind[s])[2]) for s in range(3)]
    assert len(set(sig))==3
    crypt=log2(3)+(2/3*log2(2/3)+1/3*log2(1/3))
    assert abs(crypt-2/3)<1e-12
    print("PASS: 46656 deterministic machines + 2304 permutation machines")
    print("Counts:",dict(counts),"winning depths:",dict(depths))
    print("Permutation-only counts:",dict(rev))
    print("4-state adaptive depth 2; no preset; reversible safe adaptive depth 2")
    print("Unrecoverable information in effective reset model:",crypt,"bits")

if __name__=="__main__":run()
