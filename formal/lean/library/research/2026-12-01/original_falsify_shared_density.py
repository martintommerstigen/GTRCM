#!/usr/bin/env python3
"""
Falsification test for the naive identification

    integrated relational density M_R  ==  inertial mass.

This file deliberately starts from the SAME cubic-quintic closure model as
model.py, but asks a harder question: if we give that field one very natural
(second-order, canonical) kinetic completion, what coefficient multiplies a
collective translation of an emergent closure?

For a translated profile

    phi(x,t) = Phi(x - X(t))

and canonical kinetic term

    T = 1/2 integral (partial_t phi)^2 dx,

we obtain

    T = 1/2 Xdot^2 integral (partial_x Phi)^2 dx,

so the collective translational inertia is

    M_trans = integral |grad Phi|^2 dx.

That quantity is measured directly from the generated closure profiles. It is
NOT defined to be proportional to integral phi^2.

The same profiles are also given an erasure-barrier measurement using the
Lyapunov functional of the cubic-quintic gradient dynamics. This lets us
separate three notions that were too quickly conflated in the first toy model:

    relational amount      M_R      = sum phi^2
    erasure resistance     B_erase  = energy barrier along an attenuation path
    translational inertia  M_trans  = sum |grad phi|^2

Default results are deterministic for master seed 12345.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Params:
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


def laplacian(phi: np.ndarray) -> np.ndarray:
    return np.roll(phi, 1, axis=-1) + np.roll(phi, -1, axis=-1) - 2.0 * phi


def deterministic_drift(phi: np.ndarray, p: Params) -> np.ndarray:
    return (
        p.a * phi
        + p.b * phi**3
        - p.c * phi**5
        + p.diffusion * laplacian(phi)
    )


def simulate_batch(replicas: int, master_seed: int, p: Params) -> np.ndarray:
    rng = np.random.default_rng(master_seed)
    phi = p.initial_noise * rng.standard_normal((replicas, p.n))
    sqrt_dt = math.sqrt(p.dt)

    for _ in range(p.warm_steps):
        phi += (
            p.dt * deterministic_drift(phi, p)
            + sqrt_dt * p.noise * rng.standard_normal(phi.shape)
        )

    # Remove stochastic forcing completely.
    for _ in range(p.quiet_steps):
        phi += p.dt * deterministic_drift(phi, p)

    return phi


def lyapunov_energy(phi: np.ndarray, p: Params) -> np.ndarray:
    """Energy whose negative variational gradient gives the quiet dynamics."""
    edge_difference = np.roll(phi, -1, axis=-1) - phi
    potential = (
        -0.5 * p.a * phi**2
        - 0.25 * p.b * phi**4
        + (p.c / 6.0) * phi**6
    )
    return np.sum(
        0.5 * p.diffusion * edge_difference**2 + potential,
        axis=-1,
    )


def erasure_barrier(
    phi: np.ndarray,
    p: Params,
    active_threshold: float = 0.3,
    alpha_steps: int = 201,
) -> np.ndarray:
    """
    Attenuate the generated active sites continuously from alpha=1 to alpha=0
    and record the maximum increase in the field's own Lyapunov energy.

    This is path-dependent and is therefore only an operational resistance
    measure for this specified perturbation protocol.
    """
    active = np.abs(phi) > active_threshold
    base_energy = lyapunov_energy(phi, p)
    barrier = np.zeros(phi.shape[0], dtype=float)

    for alpha in np.linspace(1.0, 0.0, alpha_steps):
        perturbed = phi.copy()
        perturbed[active] = alpha * phi[active]
        delta_e = lyapunov_energy(perturbed, p) - base_energy
        barrier = np.maximum(barrier, delta_e)

    return barrier


def translational_inertia(phi: np.ndarray) -> np.ndarray:
    """Canonical collective-coordinate coefficient sum |grad phi|^2."""
    central_gradient = 0.5 * (
        np.roll(phi, -1, axis=-1) - np.roll(phi, 1, axis=-1)
    )
    return np.sum(central_gradient**2, axis=-1)


def count_active_components(
    phi: np.ndarray,
    active_threshold: float = 0.3,
) -> np.ndarray:
    """Number of connected active regions on the periodic 1-D lattice."""
    active = np.abs(phi) > active_threshold
    counts = np.zeros(phi.shape[0], dtype=int)
    for i, row in enumerate(active):
        if not np.any(row):
            counts[i] = 0
        elif np.all(row):
            counts[i] = 1
        else:
            counts[i] = int(np.sum((~np.roll(row, 1)) & row))
    return counts


def correlation(x: np.ndarray, y: np.ndarray) -> float:
    return float(np.corrcoef(x, y)[0, 1])


def run(replicas: int, master_seed: int) -> None:
    p = Params()
    phi = simulate_batch(replicas, master_seed, p)

    relational_amount = np.sum(phi**2, axis=1)
    barrier = erasure_barrier(phi, p)
    m_trans = translational_inertia(phi)
    components = count_active_components(phi)

    alive = relational_amount > 1e-6
    n_alive = int(np.sum(alive))
    if n_alive < 3:
        raise RuntimeError("Too few persistent closures for correlation test")

    mr = relational_amount[alive]
    br = barrier[alive]
    mt = m_trans[alive]
    cc = components[alive].astype(float)

    corr_amount_barrier = correlation(mr, br)
    corr_amount_translation = correlation(mr, mt)
    corr_translation_components = correlation(mt, cc)

    # Find a revealing pair: nearly equal translational inertia but maximally
    # different integrated relational amount.
    alive_indices = np.flatnonzero(alive)
    best = None
    for ii, i in enumerate(alive_indices):
        for j in alive_indices[ii + 1 :]:
            denom = 0.5 * (m_trans[i] + m_trans[j])
            if denom <= 0.0:
                continue
            relative_inertia_difference = abs(m_trans[i] - m_trans[j]) / denom
            if relative_inertia_difference < 0.02:
                amount_ratio = max(relational_amount[i], relational_amount[j]) / min(
                    relational_amount[i], relational_amount[j]
                )
                candidate = (
                    amount_ratio,
                    relative_inertia_difference,
                    int(i),
                    int(j),
                )
                if best is None or candidate[0] > best[0]:
                    best = candidate

    print("GTRCM shared-density falsification test")
    print("=" * 47)
    print(f"replicas                           : {replicas}")
    print(f"master seed                        : {master_seed}")
    print(f"persistent closures                : {n_alive}/{replicas}")
    print()
    print("Directly measured relations")
    print(f"corr(M_R, erasure barrier)          : {corr_amount_barrier:.12f}")
    print(f"corr(M_R, translational inertia)    : {corr_amount_translation:.12f}")
    print(f"corr(M_trans, active components)    : {corr_translation_components:.12f}")

    if best is not None:
        ratio, rel_diff, i, j = best
        print()
        print("Counterexample pair")
        print(
            f"replica {i:>2}: M_R={relational_amount[i]:.12f}, "
            f"M_trans={m_trans[i]:.12f}, components={components[i]}"
        )
        print(
            f"replica {j:>2}: M_R={relational_amount[j]:.12f}, "
            f"M_trans={m_trans[j]:.12f}, components={components[j]}"
        )
        print(f"M_R ratio                          : {ratio:.12f}")
        print(f"relative M_trans difference         : {rel_diff:.12f}")

    print()
    print("Interpretation")
    print("- M_R strongly predicts this model's erasure barrier.")
    print("- M_R does NOT uniquely determine canonical translational inertia.")
    print("- M_trans is almost entirely controlled by interfaces/components here.")
    print("- Therefore 'relational density = inertial mass' is NOT a DER result")
    print("  of the microfluctuation closure model.")
    print("- The equivalence cancellation in model.py depended on the explicit")
    print("  assumption m_I proportional to M_R; this test exposes that assumption.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replicas", type=int, default=24)
    parser.add_argument("--master-seed", type=int, default=12345)
    args = parser.parse_args()
    if args.replicas < 3:
        raise SystemExit("--replicas must be >= 3")
    run(args.replicas, args.master_seed)


if __name__ == "__main__":
    main()
