#!/usr/bin/env python3
"""
GTRCM toy experiment: microfluctuations -> persistent closure -> shared
inertial / source-strength proxy.

Status
------
This is a deliberately small REP/DER toy model. It does NOT derive physical
mass or gravity from GTRCM. It tests whether one explicit local relational
density can simultaneously support:

1. spontaneous nucleation from microfluctuations,
2. persistence after the fluctuations are removed,
3. an additive reconfiguration-cost coefficient,
4. an isotropic source field with an inverse-square exterior gradient in
   three effective spatial dimensions,
5. test-closure-independent acceleration when source coupling and inertia
   are both proportional to the same relational amount.

The assumptions that still need GEN-level justification are printed at the
end of the run.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class ClosureParams:
    n: int = 256
    dt: float = 0.02
    warm_steps: int = 12_000
    quiet_steps: int = 12_000
    a: float = -0.18
    b: float = 1.0
    c: float = 1.0
    diffusion: float = 0.12
    noise: float = 0.12
    initial_noise: float = 0.03


def laplacian_periodic_1d(phi: np.ndarray) -> np.ndarray:
    return np.roll(phi, 1) + np.roll(phi, -1) - 2.0 * phi


def closure_step(
    phi: np.ndarray,
    p: ClosureParams,
    rng: np.random.Generator,
    noise_amplitude: float,
) -> np.ndarray:
    """
    Cubic-quintic local dynamics with diffusion.

        dphi = [a phi + b phi^3 - c phi^5 + D Lap(phi)] dλ + η dW

    a < 0 makes phi=0 locally stable.
    b > 0, c > 0 permit a second finite-amplitude stable regime.
    Noise alone can kick local regions across the barrier.
    """
    lap = laplacian_periodic_1d(phi)
    drift = (
        p.a * phi
        + p.b * phi**3
        - p.c * phi**5
        + p.diffusion * lap
    )
    stochastic = (
        math.sqrt(p.dt) * noise_amplitude * rng.standard_normal(phi.shape)
        if noise_amplitude > 0.0
        else 0.0
    )
    return phi + p.dt * drift + stochastic


def simulate_closure(seed: int, p: ClosureParams) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    phi = p.initial_noise * rng.standard_normal(p.n)

    # Phase 1: only microfluctuations seed the finite-amplitude structures.
    for _ in range(p.warm_steps):
        phi = closure_step(phi, p, rng, p.noise)
    noisy = phi.copy()

    # Phase 2: remove the stochastic forcing. Anything left is maintained by
    # the deterministic local dynamics, not by continued noise.
    for _ in range(p.quiet_steps):
        phi = closure_step(phi, p, rng, 0.0)

    return noisy, phi


def relational_amount(phi: np.ndarray) -> float:
    # sigma = phi^2 is a positive local activity / constraint-density proxy.
    return float(np.sum(phi**2))


def radial_source_field(
    total_amount: float,
    width: float = 1.0,
    rmax: float = 20.0,
    n: int = 4_000,
    kappa: float = 1.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Lift a closure's integrated relational amount M_R into a spherically
    symmetric 3-D source density and evaluate

        -Δq = κ σ.

    For a compact source, outside the source:
        |∂_r q| = κ M_R / (4π r²).

    The 3-D geometry is an explicit regime assumption, not derived here.
    """
    r = np.linspace(1e-4, rmax, n)
    sigma = (
        total_amount
        / ((2.0 * np.pi) ** 1.5 * width**3)
        * np.exp(-0.5 * (r / width) ** 2)
    )
    dr = float(r[1] - r[0])
    enclosed = np.cumsum(4.0 * np.pi * sigma * r**2) * dr

    # q'(r) < 0 for q > 0 near the source and q -> 0 at infinity.
    grad_q = -kappa * enclosed / (4.0 * np.pi * r**2)

    # q(r) = integral_r^∞ |q'(s)| ds, with analytic 1/r tail after rmax.
    q = np.zeros_like(r)
    tail = kappa * total_amount / (4.0 * np.pi * r[-1])
    q[-1] = tail
    acc = tail
    abs_grad = np.abs(grad_q)
    for i in range(n - 2, -1, -1):
        acc += 0.5 * (abs_grad[i] + abs_grad[i + 1]) * (r[i + 1] - r[i])
        q[i] = acc

    return r, sigma, enclosed, q, grad_q


def equivalence_check(
    grad_q_magnitude: float,
    test_amounts: np.ndarray,
    coupling_per_relation: float = 1.0,
    inertia_per_relation: float = 1.0,
) -> np.ndarray:
    """
    Conditional DER:
      force = g * M_test * |∇q|
      inertia = μ * M_test
      acceleration = force / inertia

    If the same relational amount controls both coupling and reconfiguration
    cost, the test amount cancels.
    """
    force = coupling_per_relation * test_amounts * grad_q_magnitude
    inertia = inertia_per_relation * test_amounts
    return force / inertia


def run(seeds: int = 12) -> None:
    p = ClosureParams()

    rows = []
    for seed in range(seeds):
        noisy, quiet = simulate_closure(seed, p)
        m_noisy = relational_amount(noisy)
        m_quiet = relational_amount(quiet)
        rows.append((seed, m_noisy, m_quiet, m_quiet / m_noisy))

    arr = np.asarray([[r[1], r[2], r[3]] for r in rows], dtype=float)
    mean_noisy, mean_quiet, mean_ratio = arr.mean(axis=0)
    min_ratio = float(arr[:, 2].min())
    max_ratio = float(arr[:, 2].max())

    # Use the mean persisted closure amount as source strength for the
    # conditional field test.
    r, sigma3, enclosed, q, grad_q = radial_source_field(mean_quiet)

    exterior = r > 5.0
    inverse_square_const = r[exterior] ** 2 * np.abs(grad_q[exterior])
    invsq_rel_std = float(
        np.std(inverse_square_const) / np.mean(inverse_square_const)
    )

    probe_r = 8.0
    probe_idx = int(np.argmin(np.abs(r - probe_r)))
    test_amounts = np.asarray([0.5, 1.0, 2.0, 4.0])
    accelerations = equivalence_check(
        abs(float(grad_q[probe_idx])), test_amounts
    )
    accel_rel_spread = float(
        (accelerations.max() - accelerations.min()) / accelerations.mean()
    )

    dwell = np.exp(q)
    dwell_ratio = float(dwell[0] / dwell[-1])

    print("GTRCM microfluctuation / density toy experiment")
    print("=" * 52)
    print(f"seeds                         : {seeds}")
    print(f"mean M_R with noise           : {mean_noisy:.9f}")
    print(f"mean M_R after noise removed  : {mean_quiet:.9f}")
    print(f"mean persistence ratio        : {mean_ratio:.9f}")
    print(f"persistence ratio range       : [{min_ratio:.9f}, {max_ratio:.9f}]")
    print()
    print("Conditional 3-D source-field check")
    print(f"integrated 3-D source amount  : {enclosed[-1]:.9f}")
    print(f"r^2 |grad q| relative std r>5 : {invsq_rel_std:.9e}")
    print(f"dwell factor center/far       : {dwell_ratio:.9f}")
    print()
    print("Conditional equivalence check")
    for m, a in zip(test_amounts, accelerations):
        print(f"test M_R={m:>4.1f} -> acceleration={a:.12f}")
    print(f"relative acceleration spread  : {accel_rel_spread:.9e}")
    print()
    print("Interpretation")
    print("- Noise can nucleate finite-amplitude local structures.")
    print("- Those structures can persist after stochastic forcing is removed.")
    print("- If reconfiguration cost is additive in sigma=phi^2, inertia ∝ M_R.")
    print("- If the same sigma sources q through -Δq=κσ in 3-D, the exterior")
    print("  continuation bias is inverse-square.")
    print("- If a test closure couples relation-by-relation to q, its M_R")
    print("  cancels between force-like response and inertia.")
    print()
    print("NOT derived here")
    print("- why cubic-quintic closure dynamics follows from primitive relationing;")
    print("- why the human-accessible regime is effectively 3-D here;")
    print("- why -Δq=κσ is the correct generative law;")
    print("- why coupling to q must be universal relation-by-relation;")
    print("- the GR tensor structure, coefficients, or experimental predictions.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=12)
    args = parser.parse_args()
    if args.seeds < 1:
        raise SystemExit("--seeds must be >= 1")
    run(args.seeds)


if __name__ == "__main__":
    main()
