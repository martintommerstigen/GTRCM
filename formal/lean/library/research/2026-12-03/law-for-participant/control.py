import numpy as np
# Uniform spin-motion coupling, resonant first-sideband, symmetric Dicke sector.
# H/hbar g has off-diagonal sqrt[(N-k)(k+1)] times oscillator ladder factor.
# Thermal initial oscillator occupation mean 1, spins all down.
def response(N,t,blue,cutoff=80):
    out=0.
    for n in range(cutoff):
        K=N if blue else min(N,n)
        if K==0: continue
        k=np.arange(K)
        off=np.sqrt((N-k)*(k+1)*(n+k+1 if blue else n-k))
        H=np.diag(off,1)+np.diag(off,-1)
        w,V=np.linalg.eigh(H)
        amp=V@(np.exp(-1j*w*t)*V[0,:])
        out+=2.**(-n-1)*np.dot(np.arange(K+1)/N,abs(amp)**2)
    return out
for N in (1,2,4,19):
 for t in (.02,.1,.3,.5,1.):
    r,b=response(N,t,False),response(N,t,True)
    est=r/(b-r)
    print(N,t,format(r,'.8f'),format(b,'.8f'),format(est,'.8f'))
    assert abs(r-response(N,t,False,120))<1e-12
    assert abs(b-response(N,t,True,120))<1e-12
    if N==1: assert abs(est-1)<1e-12
print('PASS, 40 cutoff comparisons + 5 one-ion exact-ratio checks')
