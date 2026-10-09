#!/usr/bin/env python3
"""Second-stage controlled probe: naturally accumulated toy history with register transplant.

This imports the immutable-source loader from history_feedback_probe.py.
All operations act on test-model copies; no source file is modified.
"""
import argparse
import copy
import json

from history_feedback_probe import load_model, SOURCES


def make_model(kind, cls):
    if kind == 'stored_only':
        m = cls(noise_sensitivity=0.0, seed=17)
        m.C, m.E = 0.65, 0.5
    elif kind == 'coupled_viscous':
        m = cls(genome_noise_sensitivity=0.0)
        m.coherence, m.energy, m.prev_C = 0.65, 0.5, 0.30
    elif kind == 'coupled_metabolic':
        m = cls(coherence=0.65, energy=0.5, genome_noise_sensitivity=0.0)
    return m


def advance(kind, model, coherence_signal):
    if kind == 'stored_only':
        model.step({'info': coherence_signal, 'energy': 0.1})
    elif kind == 'coupled_viscous':
        model.step(energy=0.1, coherence=coherence_signal, entropy=0.0)
    else:
        model.step({'coherence': coherence_signal, 'energy': 0.1, 'entropy': 0.0})


def get_register(kind, model):
    return float(getattr(model, {'stored_only':'I','coupled_viscous':'integral','coupled_metabolic':'coherence_integral'}[kind]))


def set_register(kind, model, value):
    setattr(model, {'stored_only':'I','coupled_viscous':'integral','coupled_metabolic':'coherence_integral'}[kind], value)


def get_state(kind, model):
    if kind == 'stored_only':
        return float(model.C), float(model.E)
    if kind == 'coupled_viscous':
        return float(model.coherence), float(model.energy)
    return float(model.C), float(model.E)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--source-dir', default=None)
    p.add_argument('--history-steps', type=int, default=24)
    p.add_argument('--probe', type=float, default=0.9)
    args = p.parse_args()
    if args.history_steps < 1:
        p.error('--history-steps must be >= 1')
    results = {}
    for kind in SOURCES:
        cls, provenance = load_model(kind, args.source_dir)
        a, b = make_model(kind, cls), make_model(kind, cls)
        for _ in range(args.history_steps):
            advance(kind, a, 0.2)
            advance(kind, b, 0.8)
        ia, ib = get_register(kind, a), get_register(kind, b)
        # Match all current variables by cloning a; intervene only on I.
        control, experimental = copy.deepcopy(a), copy.deepcopy(a)
        set_register(kind, experimental, ib)
        assert get_state(kind, control) == get_state(kind, experimental)
        advance(kind, control, args.probe)
        advance(kind, experimental, args.probe)
        ca, ea = get_state(kind, control)
        cb, eb = get_state(kind, experimental)
        diff = abs(ca-cb)
        if kind=='stored_only':
            assert diff < 1e-12
        else:
            assert diff > 1e-9
        results[kind] = {
            **provenance,
            'low_input_history_I':ia,
            'high_input_history_I':ib,
            'historical_integral_gap':abs(ia-ib),
            'matched_preprobe_CE':get_state(kind,a),
            'next_C_original_I':ca,
            'next_C_transplanted_I':cb,
            'next_C_absolute_difference':diff,
            'meaning':'counterfactual register transplant after distinct model-generated histories',
        }
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
