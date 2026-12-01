from pathlib import Path
import sys,itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
sys.path.insert(0,str(Path('../reciprocal-translation/originals').resolve()))
from hex_embodied_instrument_chain_10bit_exact import forward,inverse,conserved
N=12; H=1<<N
states=list(itertools.product(range(64),(0,1),(0,1),(0,1),(0,1)))
labels=[s[0]&1 for s in states]
history=[]
for s in states:
    h=0
    for k in range(N):
        s=forward(*s)
        h|=s[4]<<k
    history.append(h)
d=np.zeros(H,dtype=np.int64)
for h,b in zip(history,labels):d[h]+=1 if b==0 else -1
assert sum(d)==0 and sum(abs(d))==1024
# Walsh spectrum S[a]=sum_h d[h](-1)^popcount(a&h)
S=d.copy()
for k in range(N):
    v=S.reshape(-1,2,1<<k)
    a,b=v[:,0,:].copy(),v[:,1,:].copy()
    v[:,0,:]=a+b;v[:,1,:]=a-b
assert S[0]==0
best1=int(np.argmax(abs(S)))
best=(-1,None)
for a in range(1,H-1):
    b=np.arange(a+1,H,dtype=np.int64)
    A=S[a];B=S[b];C=S[a^b]
    t=abs(A+B+C)+abs(-A+B-C)+abs(A-B-C)+abs(-A-B+C)
    j=int(np.argmax(t))
    if int(t[j])>best[0]:best=(int(t[j]),(a,int(b[j])))
def schedule(m):return [k+1 for k in range(N) if m>>k&1]
print('all one-bit masks',H-1,'all independent unordered two-bit mask pairs',(H-1)*(H-2)//2)
print('best one-bit',best1,schedule(best1),'TV',F(int(abs(S[best1])),1024))
print('best two-bit',best[1],[schedule(m) for m in best[1]],'TV',F(best[0],4096))
def direct(masks,blank):
    c=[Counter(),Counter()]
    n=len(masks);limit=1<<n
    if blank:mems=[0]
    else:mems=range(limit)
    for start,b in zip(states,labels):
        for init in mems:
            s=start;m=init
            for k in range(N):
                s=forward(*s)
                m^=sum((((mask>>k)&1)*s[4])<<j for j,mask in enumerate(masks))
                assert conserved(s[0])==conserved(start[0])
            c[b][m]+=1
            # Explicit physical inverse, reverse XOR before inverse gate.
            for k in reversed(range(N)):
                m^=sum((((mask>>k)&1)*s[4])<<j for j,mask in enumerate(masks))
                s=inverse(*s)
            assert (s,m)==(start,init)
    tv=F(sum(abs(c[0][m]-c[1][m]) for m in range(limit)),1024*len(mems))
    print('masks',masks,'blank',blank,'TV',tv,'counts',list(map(dict,c)))
    return tv
assert direct((best1,),True)==F(int(abs(S[best1])),1024)
assert direct(best[1],True)==F(best[0],4096)
assert direct((best1,),False)==0
assert direct(best[1],False)==0
print('PASS explicit memory forward and inverse; no change in original field dynamics')
