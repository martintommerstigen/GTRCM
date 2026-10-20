#!/usr/bin/env python3
"""Check finite adversarial recurring-observation objective."""
from itertools import product

def pre(W,G):
    return {s for s,acts in G.items() if any(set(v)<=W for v in acts.values())}

def safe(G):
    z=set(G)
    while 1:
        y=z&pre(z,G)
        if y==z:return z
        z=y

def recur(G,F):
    z=set(G)
    while 1:
        y=set()
        while 1:
            a=z&((F&pre(z,G))|((set(G)-F)&pre(y,G)))
            if a==y:break
            y=a
        if y==z:return z
        z=y

def run():
    choices=((0,),(1,),(0,1))
    dif=[0,0,0,0]
    for code in product(range(3),repeat=4):
        graph={s:{a:choices[code[s*2+a]] for a in (0,1)} for s in (0,1)}
        for mask in range(4):
            accept={s for s in (0,1) if mask&(1<<s)}
            r=recur(graph,accept)
            b=safe(graph)
            assert r<=b
            dif[mask]+=r!=b
    assert dif==[81,36,36,0]
    print('PASS 324 games, safety vs recurrent probe difference',dif)

if __name__=='__main__':run()
