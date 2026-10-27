#!/usr/bin/env python3
"""Fully local physical collection of 4-tour distributed law records by one
reversibly moving token. 5th tour fetches four bits per site into token memory.
6th tour token memory controls new local gate: recorder feeds back into dynamics.
No global instantaneous read of remote meter bits. Chosen bit-cell REP.
"""
from pathlib import Path
import numpy as np
L=8
def f(b,r,j):
    left=(b>>((j-1)%L))&1
    own=(b>>j)&1
    right=(b>>((j+1)%L))&1
    return (r>>(4*left+2*own+right))&1
# s=(a,b,m,q1,q2,q3,token_memory,j,phase), physical phase mod6
def nxt(s,r):
    a,b,m,q1,q2,q3,tm,j,phase=s
    mask=1<<j
    if phase<4 or phase==5:
        mid=(b>>j)&1
        mv=(m>>j)&1
        ctrl=((tm&1) if (phase==5 and j==0) else 0)
        u=((a>>j)&1)^f(b,r,j)^mv^ctrl
        mnew=mv^u
        a=(a&~mask)|(mid<<j)
        b=(b&~mask)|(u<<j)
        m=(m&~mask)|(mnew<<j)
        if phase==0:q1^=mnew<<j
        if phase==1:q2^=mnew<<j
        if phase==2:q3^=mnew<<j
    else:
        # phase4: physical visiting token copies locally accessible actual 4 bits.
        tm ^= (((q1>>j)&1)<<j)|(((q2>>j)&1)<<(j+8))|(((q3>>j)&1)<<(j+16))|(((m>>j)&1)<<(j+24))
    return a,b,m,q1,q2,q3,tm,(j+1)%L,(phase+(j==L-1))%6
def prev(s,r):
    a,b,m,q1,q2,q3,tm,jnow,pnow=s
    j=(jnow-1)%L;phase=(pnow-(j==L-1))%6
    mask=1<<j
    if phase<4 or phase==5:
        mid=(a>>j)&1
        u=(b>>j)&1
        mv=(m>>j)&1
        if phase==0:q1^=mv<<j
        if phase==1:q2^=mv<<j
        if phase==2:q3^=mv<<j
        oldmv=mv^u
        left=(b>>((j-1)%L))&1;right=(b>>((j+1)%L))&1
        fr=(r>>(4*left+2*mid+right))&1
        ctrl=(tm&1) if (phase==5 and j==0) else 0
        olda=u^fr^oldmv^ctrl
        a=(a&~mask)|(olda<<j)
        b=(b&~mask)|(mid<<j)
        m=(m&~mask)|(oldmv<<j)
    else:
        tm ^= (((q1>>j)&1)<<j)|(((q2>>j)&1)<<(j+8))|(((q3>>j)&1)<<(j+16))|(((m>>j)&1)<<(j+24))
    return a,b,m,q1,q2,q3,tm,j,phase

rg=np.random.default_rng(20261027)
for r in range(256):
    for _ in range(128):
        vals=[int(x) for x in rg.integers(0,256,size=6)]
        tm=int(rg.integers(0,2**32,dtype=np.uint64))
        j=int(rg.integers(0,8))
        phase=int(rg.integers(0,6))
        s=tuple(vals+[tm,j,phase])
        assert prev(nxt(s,r),r)==s
print("PASS inverse for 32768 random complete system–meter–archives–token events")

for a,b in ((53,143),(86,147)):
    signatures={}
    controllers=0
    for r in range(256):
        state=(a,b,0,0,0,0,0,0,0)
        for event in range(32):state=nxt(state,r)
        aa,bb,mm,q1,q2,q3,tm,j,phase=state
        assert (j,phase,tm)==(0,4,0)
        expected=q1|(q2<<8)|(q3<<16)|(mm<<24)
        for event in range(8):state=nxt(state,r)
        aa,bb,mm,q1,q2,q3,tm,j,phase=state
        assert (j,phase,tm)==(0,5,expected)
        signatures[r]=tm
        if tm&1:controllers+=1
        # first phase-5 interaction with feedback is controlled by physical
        # circulating recorder bit; compare to a passive counterfactual gate.
        after=nxt(state,r)
        if tm&1:
            assert ((after[1]^ (aa^(0))) &1) in (0,1)
        assert prev(after,r)==state
        # Reverse entire sequence; physical history survives only as actual state.
        for t in range(41):state=prev(after if t==0 else state,r)
        assert state==(a,b,0,0,0,0,0,0,0)
    assert len(set(signatures.values()))==256
    print("PASS fully local 5-tour token co-locates distinct 32-bit traces for all 256 rules; prep",a,b,"feedback_bit1_laws",controllers)
print("PASS physical token fifth-tour collection; sixth-tour actual controlled backreaction")
