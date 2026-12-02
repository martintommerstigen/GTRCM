from itertools import product, permutations
S=list(product((0,1),repeat=2))
A=(0,1)
def relation(kind,x,y,z):
    return (kind=='free' or (x[1] if kind=='left' else y[1])) and z==(x[0]^y[0],0)
def left(R,x,y,z,w):return any(R(x,y,u) and R(u,z,w) for u in S)
def right(R,x,y,z,w):return any(R(y,z,u) and R(x,u,w) for u in S)
def available(R,a,b,c):return any(R(x,y,z) and (x[0],y[0],z[0])==(a,b,c) for x,y,z in product(S,repeat=3))
def semleft(R,a,b,c,d):return any(available(R,a,b,e) and available(R,e,c,d) for e in A)
counts={}
for kind in ('left','right','free'):
    R=lambda x,y,z:relation(kind,x,y,z)
    E=[(x,y,z) for x,y,z in product(S,repeat=3) if R(x,y,z)]
    assert all(z[0]==x[0]^y[0] for x,y,z in E)
    assert all(available(R,a,b,a^b) for a,b in product(A,repeat=2))
    L={(x,y,z,w) for x,y,z,w in product(S,repeat=4) if left(R,x,y,z,w)}
    Q={(x,y,z,w) for x,y,z,w in product(S,repeat=4) if right(R,x,y,z,w)}
    assert all(w[0]==x[0]^y[0]^z[0] for x,y,z,w in L|Q)
    assert all(semleft(R,a,b,c,a^b^c) for a,b,c in product(A,repeat=3))
    assert (len(E),len(L),len(Q))=={'left':(8,0,16),'right':(8,16,0),'free':(16,64,64)}[kind]
    for p in permutations(S):
        f=dict(zip(S,p));g={v:k for k,v in f.items()}
        U=lambda x,y,z:R(g[x],g[y],g[z])
        for x,y,z,w in product(S,repeat=4):
            assert left(R,x,y,z,w)==left(U,f[x],f[y],f[z],f[w])
            assert right(R,x,y,z,w)==right(U,f[x],f[y],f[z],f[w])
    counts[kind]=(len(E),len(L),len(Q))
print('EDGES, LEFT WITNESSES, RIGHT WITNESSES',counts)
print('ALL 24 RENAMINGS x 3 MODELS x 256 QUADRUPLES x 2 BRACKETINGS =',24*3*256*2,'PASS')
