#!/usr/bin/env python3
"""Egil R45 — phase cancellation selects *effective* stationary-action behavior.

Question: Can what looks like a 'law selecting paths' be a consequence of
the mutual phase effects of alternative changes, rather than a chooser?

Study the standard oscillatory Airy integral (distributional prescription)
  I(a,L) = ∫_R exp(i*L*(x^3/3-a*x)) dx
         = 2*pi*L^(-1/3)*Ai(-a*L^(2/3)).
Here x represents a possible local variation of a FIELD/HISTORY; it is
NOT a fundamental particle position. L = S_scale/hbar is assumed.

a=-1: no real stationary phase, amplitude exponentially suppressed.
a= 0: degenerate saddle/caustic with L^(-1/3) scaling.
a=+1: two real saddles; interference gives oscillating L^(-1/2) envelope.
The classical stationary condition is a derived SEMICLASSICAL effective
rule, not nature excluding all other histories a priori.

Also exact Gaussian-integral controls:
 J_s(L) = ∫ exp(-x²/2) exp(i L x²/2) dx
        = sqrt(2*pi)/(1-i L)^(1/2),
 J_n(L) = ∫ exp(-x²/2) exp(i L x) dx
        = sqrt(2*pi) exp(-L²/2).
Neither quantum phases nor the choice of action is derived from P0/P1a.

Thirty L configurations x three Airy phase regimes, and an independent
Gaussian family; two test formulations of local stationary phase. All
numerics are independently checkable with mpmath 1.3+.
"""
import json
import math
import mpmath as mp

mp.mp.dps=70
PARAMETERS=[1,2,3,4,5,8,10,12,16,20,24,30,32,40,48,56,
            64,72,80,90,100,110,120,130,140,150,160,180,200,256]
assert len(PARAMETERS)==30

def airy_phase(a,L):
    lam=mp.mpf(L)
    return 2*mp.pi*lam**(-mp.mpf(1)/3)*mp.airyai(
        -mp.mpf(a)*lam**(mp.mpf(2)/3))

def saddle_approx(L):
    lam=mp.mpf(L)
    return 2*mp.sqrt(mp.pi/lam)*mp.cos(2*lam/3-mp.pi/4)

def gaussian_stationary(L):
    lam=mp.mpf(L)
    return mp.sqrt(2*mp.pi)/mp.sqrt(1-1j*lam)

def gaussian_nonstationary(L):
    lam=mp.mpf(L)
    return mp.sqrt(2*mp.pi)*mp.exp(-lam**2/2)

def shifted_stationary(L,shift):
    lam=mp.mpf(L)
    x=mp.mpf(shift)
    return (mp.sqrt(2*mp.pi)/mp.sqrt(1-1j*lam)
           *mp.exp(1j*lam*x*x/2
                  -lam*lam*x*x/(2*(1-1j*lam))))

def main():
    assert all(x>0 for x in PARAMETERS)
    runs=[]
    approx_errors=[]
    for L in PARAMETERS:
        suppressed=airy_phase(-1,L)
        critical=airy_phase(0,L)
        two_saddles=airy_phase(1,L)
        approx=saddle_approx(L)
        osc_envelope=2*mp.sqrt(mp.pi/L)
        scaled_err=abs(two_saddles-approx)/osc_envelope
        if L>=32:
            assert scaled_err < mp.mpf(".015")
            approx_errors.append(float(scaled_err))
        # In absence of real saddles, source amplitude is rapidly
        # suppressed compared with the L^-1/3 caustic.
        assert suppressed > 0
        assert critical > 0
        if L>=16: assert abs(suppressed/critical)<mp.mpf(".0001")
        # At the caustic, the scaling is exactly L^-1/3.
        assert mp.almosteq(critical*mp.mpf(L)**(mp.mpf(1)/3),
                            2*mp.pi*mp.airyai(0))
        gs=gaussian_stationary(L)
        gn=gaussian_nonstationary(L)
        assert mp.almosteq(abs(gs),
          mp.sqrt(2*mp.pi)/(1+mp.mpf(L)**2)**(mp.mpf(1)/4))
        assert mp.almosteq(gn/mp.sqrt(2*mp.pi),mp.exp(-mp.mpf(L)**2/2))
        runs.append({
            "L":L,
            "no_real_stationary_abs":float(abs(suppressed)),
            "degenerate_stationary_abs":float(abs(critical)),
            "two_stationary_signed_amplitude":float(two_saddles),
            "two_saddle_asymptotic":float(approx),
            "scaled_asymptotic_error":float(scaled_err),
            "gaussian_stationary_abs":float(abs(gs)),
            "gaussian_nonstationary_abs":float(abs(gn)),
        })

    # Independent test of asymptotic stationary phase with a weight:
    # the response scales with the *actual* source's weight near its saddle,
    # not merely with the existence of a named candidate.
    shifts=[]
    for shift in (0,mp.mpf("0.5"),1,2):
        for L in (5,10,20,50,100):
            value=shifted_stationary(L,shift)
            predicted=mp.sqrt(2*mp.pi/L)*mp.exp(-mp.mpf(shift)**2/2)
            ratio=abs(value)/predicted
            if L>=50: assert abs(ratio-1)<mp.mpf(".06")
            shifts.append({"shift":str(shift),"L":L,
                           "exact_abs":float(abs(value)),
                           "local_saddle_asymptotic_abs":float(predicted),
                           "ratio":float(ratio)})

    # At the critical transition, ordinary non-degenerate
    # stationary-phase exponents cannot be used.
    ratio0=airy_phase(0,256)/airy_phase(0,32)
    assert mp.almosteq(ratio0,mp.mpf(8)**(-mp.mpf(1)/3))
    return {
        "status":"PASS",
        "parameter_configurations":len(PARAMETERS),
        "phase_cases":len(runs)*3,
        "independent_shifted_gaussian_cases":len(shifts),
        "number_nondegenerate_L_ge_32":len(approx_errors),
        "max_asymptotic_error_scaled_by_envelope_ge_32":max(approx_errors),
        "caustic_scaling_L_32_to_256":float(ratio0),
        "no_saddle_over_degenerate_L_16":float(
            airy_phase(-1,16)/airy_phase(0,16)),
        "no_saddle_over_degenerate_L_32":float(
            airy_phase(-1,32)/airy_phase(0,32)),
        "gaussian_L_10_stationary_over_nonstationary":
            float(abs(gaussian_stationary(10)/gaussian_nonstationary(10))),
        "Airy":runs,"Gaussian_shifted":shifts,
        "theorem_scope":"Known Airy stationary-phase/semiclassical mechanism with assumed coherent amplitudes and action; ordinary classical stationarity can be a CONSEQUENCE.",
        "negative":"Different actions a and couplings are all mathematically compatible; the mechanism does not select nature's action, Planck scale, quantum field or clock."}

if __name__=="__main__":
    print(json.dumps(main(),indent=2,ensure_ascii=False))
