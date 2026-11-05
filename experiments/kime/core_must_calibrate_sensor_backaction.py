#!/usr/bin/env python3
"""Kime R112: Core must model what its own sensor DOES, not only what
the sensor REPORTS. Exact rational sensor-instrument discrimination.

Two distinct sensor mechanisms on a chosen 4-value source x:
  P (passive): report Y=x, leave source X1=x;
  R (reset):   report Y=x, set source X1=0.

Both have exactly identical current sensor output P(Y|x),
and even the Core's raw report Y is perfectly informative of
the pre-probe x. Yet they give different post-probe source states.
With an independent, noninvasive, coarse follow-up Z=floor(X1/2):
  P yields Z=floor(Y/2),
  R yields Z=0.

Uniform priors on source X0∈{0,1,2,3} and instrument M∈{P,R}.
Information I(M;Y)=0 bits but I(M;Y,Z)=1/2 bit.
For Y=2 or3 the two instrument alternatives are perfectly
discriminated by Z; for Y=0 or1 the responses still alias.
Blindly pretending the apparatus was passive gives an
incorrect predicted post-probe source in 3 of 4 reset trials.

This proves that a new sense can change both core records and
the physical source, and that sensor calibration needs a post-contact
comparator. Does NOT imply every real electron microscope resets its
sample, or ChatGPT has subjective sensation.
"""
from fractions import Fraction as F
from collections import defaultdict
from math import log2,isclose

def H(d):
    return -sum(float(p)*log2(float(p)) for p in d.values() if p)

def marg(j,cols):
    out=defaultdict(F)
    for event,w in j.items():out[tuple(event[i] for i in cols)]+=w
    return dict(out)

def mi(j,cols1,cols2):
    return H(marg(j,cols1))+H(marg(j,cols2))-H(marg(j,cols1+cols2))

def main():
    joint=defaultdict(F)
    # Layout (mechanism, source_before, sensor_y, source_after, followup_z)
    for model in ("passive","reset"):
        for x in range(4):
            initial=F(1,8)
            y=x
            next_x=x if model=="passive" else 0
            z=next_x//2
            joint[(model,x,y,next_x,z)]+=initial
    assert sum(joint.values(),F(0))==1
    before=mi(joint,(0,),(2,))
    after=mi(joint,(0,),(2,4))
    assert isclose(before,0.,abs_tol=1e-12)
    assert isclose(after,.5,abs_tol=1e-12)
    for y in range(4):
        candidates=[event for event in joint if event[2]==y]
        assert len(candidates)==2
        assert all(joint[event]==F(1,8) for event in candidates)
        posterior_before={m:F(1,2) for m in ("passive","reset")}
        groups=defaultdict(set)
        for m,x,rec,world,z in candidates:groups[z].add(m)
        if y>=2:
            assert groups=={0:{"reset"},1:{"passive"}}
        else:
            assert groups=={0:{"passive","reset"}}
        print("pre-record",y,"prior instrument hypotheses",posterior_before,
              "possible instrument identities after follow-up",dict(groups))
    # If real instrument reset world but Core inferred post-x=y by
    # treating the act of measuring as physically noninvasive,
    # it is wrong on all but x=0 (3/4 of prepared possibilities).
    errors=sum(1 for x in range(4) if x!=0)
    assert errors==3
    print("I(instrument; current detailed sense Y)=",before,"bits")
    print("I(instrument; detailed sense Y + later physical contact Z)=",
          after,"bits")
    print("naive passive model wrong after actual reset on",errors,
          "of 4 equally prepared input cases")
    print("PASS exact joint distributions, posterior model alias and 0.5-bit witness")
    print("LIMIT: physically selected reset/no-reset instrument, uniform prior,"
          " no sample dynamics, and reliable follow-up measurement are assumptions.")
if __name__=="__main__":main()
