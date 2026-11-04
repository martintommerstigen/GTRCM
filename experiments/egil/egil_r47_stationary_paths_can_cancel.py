#!/usr/bin/env python3
"""Egil R47 — two individually stationary contributions can cancel EXACTLY.

The same Airy action S(x)=x^3/3-x has TWO real stationary points x=+1,-1.
Yet the complete coherent phase sum
 I(L)=2*pi*L^(-1/3)*Ai(-L^(2/3))
vanishes at infinitely many positive L values. At such contact phases,
even 'stationary' alternatives are individually insufficient to decide
whether a given effective response channel has nonzero amplitude.

The zeroes are A MATHEMATICAL oscillatory-integral property. This is NOT
a demonstrated physical zero in an actual lab channel without a specified
normalizable transition problem, and not a GTRCM Born-rule derivation.

Tests first 20 Airy zeros at 70-digit precision and their ±.001 detuning,
plus large-L stationary-phase nodal approximation.
"""
import mpmath as mp
import json
mp.mp.dps=80

def I(L):
    L=mp.mpf(L)
    return 2*mp.pi*L**(-mp.mpf(1)/3)*mp.airyai(-L**(mp.mpf(2)/3))

def run():
    data=[]
    for k in range(1,21):
        root=abs(mp.airyaizero(k))
        phase_scale=root**(mp.mpf(3)/2)
        exact=I(phase_scale)
        assert abs(exact)<mp.mpf("1e-67")
        detune=mp.mpf(".001")
        left=I(phase_scale-detune)
        right=I(phase_scale+detune)
        assert abs(left)>mp.mpf("1e-12")
        assert abs(right)>mp.mpf("1e-12")
        assert left*right<0
        semiclassical_zero=mp.mpf(3)*mp.pi/2*(k-mp.mpf("0.25"))
        fractional_error=abs(phase_scale-semiclassical_zero)/phase_scale
        if k>=5: assert fractional_error<mp.mpf(".001")
        data.append({
            "zero_index":k,
            "L_zero":float(phase_scale),
            "absolute_coherent_amplitude_at_zero":float(abs(exact)),
            "amplitude_at_minus_0_001":float(left),
            "amplitude_at_plus_0_001":float(right),
            "stationary_phase_predicted_zero":float(semiclassical_zero),
            "predicted_zero_fractional_error":float(fractional_error)
        })
    # Independent detector context: coherent vs path-distinguishing
    # comparison. Path amplitudes 1/sqrt(2) each, recombiner probabilities:
    phi=mp.pi
    coherent_p=(1+mp.cos(phi))/2
    whichway_p=mp.mpf("0.5")
    assert abs(coherent_p)<mp.mpf("1e-76")
    assert whichway_p==mp.mpf("0.5")
    return {"status":"PASS",
            "separate_stationary_roots":"x=±1",
            "Airy_coherent_zeros_tested":len(data),
            "neighbouring_nonzero_detunings_tested":2*len(data),
            "first_six_zeros":data[:6],
            "last_zero":data[-1],
            "path_interference_detector":{"coherent_dark_port":str(coherent_p),
                                          "with_recorded_whichway_port_probability":str(whichway_p)},
            "central_negative":"Stationarity is not a sufficient JA-selector; amplitudes from multiple stationary continuations may cancel in a particular physical comparison context.",
            "important_limit":"Oscillatory Airy amplitude is distributional; interpreting its zeros as observed probabilities requires a specified physical propagator and a normalized detector channel.",
            "not_derived":"Why the action, phase measure, quantization or observational comparator is physical."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,ensure_ascii=False))
