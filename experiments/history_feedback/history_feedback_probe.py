#!/usr/bin/env python3
"""GTRCM: controlled archive-memory feedthrough probe.

Standalone experiment launcher for exact historical Git blobs.
Run in a local clone with NumPy installed. Nothing modifies source files.

By default, code is loaded from the immutable archive commit using git show.
For development only: --source-dir reads local source copies instead.
The latter is not an authenticated reproduction of GitHub blobs.

Status: DEM for specific toy implementations, not GEN and not a test of
consciousness or of relationing without prior mathematical relata.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
from pathlib import Path

ARCHIVE_COMMIT = '32ad892c650235e55a0f0edcea0afe10e6e14ebf'
ARCHIVE_DIR = 'archive/Pythonscripts'
SOURCES = {
    'stored_only': ('Core-model.py', 'bce6cacaf863b1a54724cb1222bd53716a73b68f'),
    'coupled_viscous': ('core_model.py', '76af1f823daaa515ac050a97670b2b739e61823e'),
    'coupled_metabolic': ('core_toy_model.py', '151ab5f38d53e2412d75847a62298ad8fbcebb53'),
}


def load_model(kind, source_dir=None):
    name, expected = SOURCES[kind]
    if source_dir:
        contents = (Path(source_dir) / name).read_bytes()
        status = 'local source (UNVERIFIED if SHA differs)'
    else:
        selector = f'{ARCHIVE_COMMIT}:{ARCHIVE_DIR}/{name}'
        try:
            contents = subprocess.check_output(['git', 'show', selector], stderr=subprocess.PIPE)
        except (OSError, subprocess.CalledProcessError) as exc:
            raise SystemExit(
                f'Cannot read {selector}: {exc}. '
                f'Fetch the archive branch with git fetch origin archive/525-mac-2026-10-07.'
            )
        status = 'exact archived Git source'
    digest = hashlib.sha1(f'blob {len(contents)}\0'.encode() + contents).hexdigest()
    if source_dir is None and digest != expected:
        raise AssertionError(f'Historical source hash mismatch {name}: {digest} != {expected}')
    ns = {'__name__': 'gtrcm_archive_' + kind}
    exec(compile(contents, name, 'exec'), ns)
    return ns['CoreToyModel'], {'file': name, 'sha': digest, 'expected_sha': expected, 'status': status}


def trial(kind, cls, historical_integral, steps=1, input_value=0.9, initial_energy=0.5, stimuli=None, input_energy=0.1):
    # Synchronized intervention states, not histories generated from primitive relationing.
    # Stochastic forcing disabled.
    if kind == 'stored_only':
        model = cls(noise_sensitivity=0.0, seed=17)
        model.C, model.E, model.I = 0.65, initial_energy, historical_integral

        def step():
            model.step({'info': input_value, 'energy': input_energy})
        def read():
            return (float(model.C), float(model.E), float(model.I))

    elif kind == 'coupled_viscous':
        model = cls(genome_noise_sensitivity=0.0)
        model.coherence, model.energy, model.integral = 0.65, initial_energy, historical_integral
        model.prev_C = 0.30  # normalized C = 2*(0.65-.5)=.30

        def step():
            model.step(energy=input_energy, coherence=input_value, entropy=0.0)
        def read():
            return (float(model.coherence), float(model.energy), float(model.integral))

    elif kind == 'coupled_metabolic':
        model = cls(coherence=0.65, energy=initial_energy, genome_noise_sensitivity=0.0)
        model.coherence_integral = historical_integral
        model.prev_C = 0.65

        def step():
            model.step({'coherence': input_value, 'energy': input_energy, 'entropy': 0.0})
        def read():
            return (float(model.C), float(model.E), float(model.coherence_integral))
    else:
        raise ValueError(kind)

    trajectory = []
    if stimuli is None:
        stimuli = [input_value] * steps
    if len(stimuli) != steps:
        raise ValueError('stimuli length must equal steps')
    for input_value in stimuli:
        step()
        trajectory.append(read())
    return trajectory


def integral_for_sequence(sequence, initial=0.5):
    val = initial
    for c in sequence:
        val = 0.98 * val + 0.02 * c
    return val


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-dir', help='Local source copies (not automatically authenticated)')
    parser.add_argument('--steps', type=int, default=6)
    args = parser.parse_args()
    if args.steps < 1:
        parser.error('--steps must be >= 1')

    outputs = {}
    for kind in SOURCES:
        if args.source_dir and not (Path(args.source_dir) / SOURCES[kind][0]).exists():
            outputs[kind] = {'status': 'not tested; local file missing'}
            continue
        cls, provenance = load_model(kind, args.source_dir)
        low = trial(kind, cls, 0.1, args.steps)
        high = trial(kind, cls, 0.9, args.steps)
        same_physics_first = all(math.isclose(low[0][i], high[0][i], rel_tol=0, abs_tol=1e-13) for i in (0,1))
        difference = abs(low[0][0] - high[0][0])
        if kind == 'stored_only':
            assert same_physics_first, 'Non-feedback model unexpectedly sensitive to I'
            for j in range(args.steps):
                assert all(math.isclose(low[j][i], high[j][i], rel_tol=0, abs_tol=1e-13) for i in (0,1))
        else:
            assert difference > 1e-8, f'Feedback model not sensitive to history: {kind}'

        quiet_low = trial(kind, cls, 0.1, steps=2, initial_energy=0.245, stimuli=[0.65, 0.9], input_energy=0.0)
        quiet_high = trial(kind, cls, 0.9, steps=2, initial_energy=0.245, stimuli=[0.65, 0.9], input_energy=0.0)
        quiet_first = abs(quiet_low[0][0] - quiet_high[0][0])
        active_second = abs(quiet_low[1][0] - quiet_high[1][0])
        assert quiet_first < 1e-12, (kind, 'silent probe unexpectedly sensitive', quiet_first)
        if kind == 'stored_only':
            assert active_second < 1e-12
        else:
            assert active_second > 1e-8, (kind, 'hidden difference not activated', active_second)

        outputs[kind] = {
            **provenance,
            'C_next_I_0.1': low[0][0], 'C_next_I_0.9': high[0][0],
            'C_next_absolute_difference': difference,
            'E_next_absolute_difference': abs(low[0][1] - high[0][1]),
            'C_after_steps_I_0.1': low[-1][0], 'C_after_steps_I_0.9': high[-1][0],
            'silent_probe_first_C_difference': quiet_first,
            'after_discriminating_probe_C_difference': active_second,
            'history_changes_immediate_C': difference > 1e-8,
            'passes_expected_feedback_check': True,
        }

    # Synthetic register histories, not claimed reachable within the dynamics.
    hist_a = [0.4, 0.6, 0.55, 0.55]
    hist_b = [0.5, 0.502, 0.55, 0.55]
    ia, ib = integral_for_sequence(hist_a), integral_for_sequence(hist_b)
    assert hist_a != hist_b
    assert math.isclose(ia, ib, rel_tol=0, abs_tol=1e-14)
    outputs['history_collision'] = {
        'A': hist_a, 'B': hist_b, 'I_A': ia, 'I_B': ib,
        'last_two_C_identical': hist_a[-2:] == hist_b[-2:],
        'distinct_histories_collapse_in_scalar_integral': True,
        'note': 'synthetic memory-register input sequences; no reachability claim',
    }
    print(json.dumps(outputs, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
