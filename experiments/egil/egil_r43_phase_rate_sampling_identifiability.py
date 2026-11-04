#!/usr/bin/env python3
"""Egil R43: an actual relative generator is not identifiable from one clock probe.

Within the CHOSEN coherent two-level contact model
 |psi_w(a)> = (|0> + exp(-i*w*a)|1>)/sqrt(2)
X and Y comparators can reconstruct a physical relative phase at a known
probe clock setting. If all probes use only integer a, then w and w+2*pi*n
produce identical FULL coherent states at all such probe times.

One additional coherent comparison at irrational-related clock setting
a=sqrt(2) removes those aliases for a model with one constant frequency;
the environment and calibration must physically realize that probe.

X-only comparisons cannot identify phase orientation: +w/-w have same
cosine records even if queried at arbitrary times; Y comparator provides
the missing physical distinction.
"""
import json
import math
import cmath
import sympy as s

w=s.pi/3
I=s.I

def result_sym(w,a):
    x=(1+s.cos(w*a))/2
    y=(1-s.sin(w*a))/2
    return s.simplify(x),s.simplify(y)

def state_num(omega,t):
    return (1/math.sqrt(2),cmath.exp(-1j*omega*t)/math.sqrt(2))

def same_state(u,v,tol=1e-11):
    return all(abs(a-b)<tol for a,b in zip(u,v))

def audit():
    # X-only phase frequencies +w and -w are physically aliased.
    x_p,y_p=result_sym(w,1)
    x_n,y_n=result_sym(-w,1)
    assert x_p==x_n==s.Rational(3,4)
    assert s.simplify(y_p-(2-s.sqrt(3))/4)==0
    assert s.simplify(y_n-(2+s.sqrt(3))/4)==0
    assert s.simplify(y_n-y_p-s.sqrt(3)/2)==0

    base=2*math.pi/5
    alias=base+2*math.pi
    for integer_time in range(-10,11):
        assert same_state(state_num(base,integer_time),
                          state_num(alias,integer_time))
    irr_t=math.sqrt(2)
    separation=abs(state_num(base,irr_t)[1]-state_num(alias,irr_t)[1])
    assert separation>.5
    # Analytic identifiability statement:
    # delta*w * 1 = 2pi*n, delta*w*sqrt(2)=2pi*m -> n*sqrt(2)=m,
    # where n,m integers. Irrationality implies n=m=0.
    assert s.sqrt(2).is_irrational is True

    # Even complete phase tomography cannot identify a common global
    # carrier frequency: one must bring a physically coherent comparator.
    return {
       "status":"PASS",
       "same_X_for_plus_minus_frequency":"3/4",
       "Y_positive_phase_orientation":str(y_p),
       "Y_negative_phase_orientation":str(y_n),
       "X_only_cannot_determine_phase_orientation":True,
       "integer_clock_alias":"base w=2pi/5 and w+2pi indistinguishable over 21 chosen times",
       "irrational_clock_probe_a":"sqrt(2)",
       "irrational_probe_complex_amplitude_separation":separation,
       "uniqueness_with_complete_coherent_phase_and_incommensurate_probes":
          "Unique constant real w modulo global phase if both coherent comparisons are calibrated",
       "limits":"Selected Hilbert/Born/coherent sources, ideal probe times, constant w and no noise; not a GTRCM law for physical value of w."
    }
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
