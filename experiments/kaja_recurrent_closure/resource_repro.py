#!/usr/bin/env python3
"""Finite robust resource/sensor game. REP/DER/NEG; not fundamental physics."""
from collections import deque, Counter
from itertools import product

def next_belief(q,a,cap,c,g,post,retain,read):
    out={}
    for x,e,phase,m in q:
        if phase==0:
            if a!='sense' or e<c:return None
            y=x if read=='truth' else 0
            following=(x,) if post=='keep' else ((1-x,) if post=='flip' else (0,1))
            for xx in following:
                z=y if retain else None
                out.setdefault(z,set()).add((xx,e-c,1,z))
        else:
            if a not in ('act0','act1') or int(a[-1])!=x:return None
            for xx in (0,1):
                out.setdefault('next',set()).add((xx,min(cap,e+g),0,None))
    return tuple(map(frozenset,out.values()))

def wins(cap,c,g,post='flip',retain=True,read='truth'):
    root=frozenset((x,cap,0,None) for x in (0,1))
    todo=deque([root]); nodes={root}; edges={}
    while todo:
        q=todo.popleft();edges[q]=[]
        for a in (('sense',) if next(iter(q))[2]==0 else ('act0','act1')):
            children=next_belief(q,a,cap,c,g,post,retain,read)
            if children is None:continue
            edges[q].append(children)
            for z in children:
                if z not in nodes:nodes.add(z);todo.append(z)
    w=set(nodes)
    while True:
        w1={q for q in w if any(all(z in w for z in children)
                               for children in edges[q])}
        if w1==w:return root in w
        w=w1

def run():
    totals=Counter()
    for B,c,g in product(range(6),range(1,4),range(5)):
        result=wins(B,c,g)
        assert result==(B>=c and g>=c)
        totals[result]+=1
    assert totals=={True:38,False:52}
    modes=(('flip',True,'truth'),('keep',True,'truth'),
           ('random',True,'truth'),('flip',False,'truth'),
           ('flip',True,'constant'))
    modal=Counter()
    for B,c,g in product(range(1,6),range(1,4),range(5)):
        for post,mem,read in modes:
            result=wins(B,c,g,post,mem,read)
            expected=B>=c and g>=c and post!='random' and mem and read=='truth'
            assert result==expected
            modal[result]+=1
    assert modal=={True:76,False:299}
    print('PASS 90 resource cases, 375 modality cases',dict(totals),dict(modal))

if __name__=='__main__':run()
