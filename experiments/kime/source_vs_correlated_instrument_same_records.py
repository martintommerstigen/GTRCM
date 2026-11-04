#!/usr/bin/env python3
"""Kime R86: same collective asynchronous records can come from
SOURCE dynamics or from a COMMON CAUSE of correlated SENSOR errors.

PROVENANCE: Egil R59 (2026-11-04) supplies asynchronous local record
protocol from Kime R37 positive subset-flip CTMC. Andreas G30 demands
certified same-baseline interventions. New concrete Kime check:

Model S (source):
  n-bit world x0 evolves by time-homogeneous XOR-translation-invariant
  CTMC k_sigma(mask)=1+sigma*delta*(-1)^|mask|.
  each sensor i perfectly records world bit x_i(t_i).

Model A (apparatus):
  world is static except for deterministic physical controls;
  a shared apparatus noise source prepares Z=(Z1,...,Zn) with the
  exact ASYNCHRONOUS JOINT law of Model S at x0=0;
  sensor i locally writes y_i = world_i(t_i) XOR Zi.
  The sensor noise can be correlated across sensor channels;
  *each local sensor acts only on its own input and own noise bit*.
  Correlation requires a physically prepared common-cause ancilla
  (not an omniscient primitive observer).

The two models produce IDENTICAL FULL records for any deterministic
initial x0 and any deterministic time-controlled XOR source flips
applied prior to each observation. This follows from XOR translation
symmetry of Model S, not from a data-fitting heuristic.

A RESET of actual source state after first read and before remaining
reads BREAKS the equivalence: Model S resets its CTMC history and
the next source readout changes; Model A's preprepared apparatus noise
does not reset with the source, so its readout remains as before.

This is not a literal physical claim that sensors are so conspiratorial;
it proves that source-vs-instrument origin is not identified by
full observational time records and translation-only interventions.

ASSUMED: global n-bit coordinate representation, CTMC rates, external
clock, common-cause noise preparation, local XOR sensors, and physical
reset implementability. No GTRCM GEN.
"""
import numpy as np
from math import exp,isclose
from itertools import product
from scipy.linalg import expm

def rates(n,sign,delta=.5):
    return {mask:1+sign*delta*(-1)**mask.bit_count()
            for mask in range(1,1<<n)}

def build(n,sign):
    size=1<<n;Q=np.zeros((size,size),float)
    for x in range(size):
        for mask,r in rates(n,sign).items():
            Q[x,x^mask]+=r
        Q[x,x]=-sum(rates(n,sign).values())
    assert np.max(abs(Q.sum(axis=1)))<1e-12
    return Q

def observed_source(n,sign,times,controls=(),reset_at=None,x0=0):
    size=1<<n
    Q=build(n,sign)
    rows=np.zeros((size,size)); rows[x0,0]=1.
    events=[(t,1,i) for i,t in enumerate(times)]
    events+= [(t,0,mask) for t,mask in controls]
    if reset_at is not None:events.append((reset_at,-1,0))
    events.sort(key=lambda e:(e[0],e[1]))
    last=0
    for t,typ,value in events:
        assert t>=last
        rows=expm(Q.T*(t-last))@rows
        if typ==0:
            rows=rows[np.array([x^value for x in range(size)]),:]
        elif typ==-1:
            rr=np.zeros_like(rows)
            rr[0,:]=rows.sum(axis=0)
            rows=rr
        else:
            rr=np.zeros_like(rows)
            for w in range(size):
                for rec in range(size):
                    rr[w,rec^(((w>>value)&1)<<value)]+=rows[w,rec]
            rows=rr
        last=t
        assert abs(rows.sum()-1)<2e-11
    return rows.sum(axis=0)

def offset_record(n,times,controls=(),x0=0,reset_at=None):
    bits=[(x0>>i)&1 for i in range(n)]
    schedule=sorted(controls)
    mask=0
    for j,t in enumerate(times):
        v=x0
        for time,b in schedule:
            if time<=t:v^=b
        if reset_at is not None and reset_at<=t:
            # compare source-world reset: this branch intentionally
            # only meaningful for x0=0 and no preceding controls
            v=0
            for time,b in schedule:
                if reset_at<time<=t:v^=b
        mask|= ((v>>j)&1)<<j
    return mask

def joint_instrument(base,n,times,controls=(),x0=0,reset_at=None):
    # The physically distinct model has a source without CTMC,
    # same deterministic x0/controls but pre-generated correlated Zi.
    offset=offset_record(n,times,controls,x0,reset_at)
    return np.array([base[y^offset] for y in range(1<<n)])

def tv(p,q):return .5*np.sum(np.abs(p-q))

def main():
    n=3;times=(.1,.15,.2)
    for sign in (+1,-1):
        base=observed_source(n,sign,times)
        assert abs(base.sum()-1)<2e-11 and min(base)>0
        physical=joint_instrument(base,n,times)
        assert tv(base,physical)<2e-12
        print('sign',sign,'unperturbed source vs correlated apparatus full-record TV',tv(base,physical))
        count=0
        for x0 in range(1<<n):
            for controls in ((),((.03,1),),((.08,3),(.13,2),(.18,4)),
                             ((.01,7),(.06,5),(.17,6))):
                world=observed_source(n,sign,times,controls=controls,x0=x0)
                app=joint_instrument(base,n,times,controls=controls,x0=x0)
                assert tv(world,app)<1e-11,(sign,x0,controls,tv(world,app))
                count+=1
        print('PASS initial preparations + predetermined XOR interventions:',count)
        tau=.125
        reset_source=observed_source(n,sign,times,reset_at=tau)
        reset_instrument=joint_instrument(base,n,times,reset_at=tau)
        assert tv(reset_source,reset_instrument)>.1
        marginal_before=sum(base[y] for y in range(1<<n) if (y>>1)&1)
        marginal_source=sum(reset_source[y] for y in range(1<<n) if (y>>1)&1)
        marginal_instr=sum(reset_instrument[y] for y in range(1<<n) if (y>>1)&1)
        assert isclose(marginal_before,marginal_instr,rel_tol=1e-13)
        assert abs(marginal_source-marginal_instr)>.2
        print('   source RESET t=0.125, next sensor t=.15,',
              'P(y1=1) source=',round(marginal_source,9),
              'apparatus=',round(marginal_instr,9),
              'FULL TV=',round(tv(reset_source,reset_instrument),9))
    print('PASS distinct SAME-OBSERVATION causal mechanisms and a prepared reset discriminator.')
    print('Source/law inference REQUIRES sensor/noise provenance plus physically valid reset intervention.')
if __name__=='__main__':main()
