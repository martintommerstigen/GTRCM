#!/usr/bin/env python3
"""Tiril's controlled reproduction of GTRCM simgeo_v7 (not the original program).
Source: GTRCM branch, source/rtx-lab/Sims/simgeo_v7_curiosity_resistance.py
Run: python reproduce.py --seeds 12 --steps 3000
Requires numpy; no network, GPU or user-machine access.
"""
import argparse
import hashlib
import json
import numpy as np

DT, INTERVAL, EPS = 0.1, 50, 1e-6


def simulate(seed, steps, variant='original', initial_energy=None):
    rng = np.random.default_rng(seed)
    n, d = 512, 3
    pos = rng.standard_normal((n, d))
    vel = rng.standard_normal((n, d)) * 0.1
    entropy = rng.random(n)
    energy = rng.random(n)
    if initial_energy is not None:
        energy[:] = initial_energy
    memory = np.zeros(d)
    resistance = 1.0
    log = []
    for step in range(steps + 1):
        if step % INTERVAL == 0:
            drift = pos.mean(axis=0) - memory
            usage = np.linalg.norm(drift)
            learning_rate = 0 if variant == 'no_memory' else 0.02
            memory += learning_rate * drift
            h = 0 if variant == 'no_habituation' else 0.02
            c = 0 if variant == 'no_curiosity' else 0.015
            delta = h * usage - c / (usage + EPS)
            resistance = float(np.clip(resistance + 0.01 * delta, 0.3, 1.5))
            log.append((float(usage), float(delta), float(resistance)))
        update = (memory - pos) / (resistance + EPS)
        noise = rng.standard_normal((n, d)) * 0.02
        vel += update * DT + noise
        pos += vel * DT
        entropy += np.linalg.norm(noise, axis=1) * 0.5 - 0.01 * np.linalg.norm(update, axis=1)
        np.clip(entropy, 0.0, 1.0, out=entropy)
        energy -= 0.001 + entropy * 0.005
        np.clip(energy, 0.0, 1.0, out=energy)
    q = np.array(log)
    digest = hashlib.sha256(pos.tobytes()+vel.tobytes()+memory.tobytes()
                            + np.float64(resistance).tobytes()).hexdigest()
    return dict(seed=seed, variant=variant, field_updates=len(log),
                fraction_negative=float(np.mean(q[:, 1] < 0)),
                final_resistance=resistance, median_usage=float(np.median(q[:, 0])),
                max_usage=float(np.max(q[:, 0])),
                final_memory_norm=float(np.linalg.norm(memory)),
                mean_energy=float(energy.mean()),
                fraction_energy_zero=float(np.mean(energy <= 0)),
                coherence_proxy=float(np.exp(-pos.var(axis=0).mean())),
                finite=bool(np.isfinite(pos).all()), motion_digest=digest)


def memory_probe():
    """Two exogenously imposed centroid histories, then identical present nodes."""
    m = 0.5 * (1 - (1 - 0.02)**50)
    # Same x, v and resistance=0.7, zero noise; only memory differs.
    difference = 2 * m * DT**2 / (0.7 + EPS)
    assert difference > 0
    return dict(prior_centroids=[-0.5, 0.5], steps_each=50,
                memory_states=[-m, m], next_position_difference=difference)


def field_indifference():
    """Different microstates have exactly the same aggregate statistics."""
    rng = np.random.default_rng(77)
    a = rng.normal(size=(512, 3))
    a -= a.mean(axis=0)
    b = -a
    assert np.allclose(a.mean(axis=0), b.mean(axis=0), atol=1e-14)
    # Field memory update and resistance depend ONLY on centroid and memory.
    return dict(position_difference_rms=float(np.sqrt(np.mean((a-b)**2))),
                memory_difference_bound=1e-14,
                qualification='Only aggregate field states equivalent, not node trajectories')


def size_probe():
    rng = np.random.default_rng(20261011)
    rows = []
    for n in [4, 8, 16, 64, 256, 512, 2048]:
        p = rng.normal(size=(1000, n, 3))
        u = np.linalg.norm(p.mean(axis=1), axis=1)
        delta = 0.02 * u - 0.015 / (u + EPS)
        rows.append(dict(n=n, samples=1000, median_usage=float(np.median(u)),
                         fraction_negative=float(np.mean(delta < 0))))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seeds', type=int, default=12)
    parser.add_argument('--steps', type=int, default=3000)
    args = parser.parse_args()
    variants = ['original', 'no_curiosity', 'no_habituation', 'no_memory']
    runs = [simulate(seed, args.steps, variant) for variant in variants
            for seed in range(args.seeds)]
    summary = {}
    cols = ['fraction_negative', 'final_resistance', 'median_usage',
            'coherence_proxy', 'fraction_energy_zero', 'final_memory_norm']
    for v in variants:
        rs = [x for x in runs if x['variant'] == v]
        summary[v] = {k: float(np.mean([x[k] for x in rs])) for k in cols}
        assert all(x['finite'] for x in rs)
    energy_checks = [dict(seed=s, identical_motion=(
        simulate(s, 300, initial_energy=0)['motion_digest'] ==
        simulate(s, 300, initial_energy=1)['motion_digest'])) for s in [0, 7, 31]]
    assert all(x['identical_motion'] for x in energy_checks)
    threshold = (-EPS + np.sqrt(EPS**2 + 4 * .015 / .02)) / 2
    result = dict(status='adapted equation reproduction, not execution of original',
                  seeds=args.seeds, steps_per_run=args.steps+1,
                  nominal_field_updates=1+args.steps//INTERVAL,
                  rng='np.random.default_rng; matched seeds across variants',
                  clock='integer tick at DT=0.1; original uses floating loop',
                  resistance_sign_threshold=float(threshold),
                  summary=summary, energy_checks=energy_checks,
                  memory_probe=memory_probe(), field_indifference=field_indifference(),
                  initial_size_probe=size_probe())
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
