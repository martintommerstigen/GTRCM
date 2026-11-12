"""Reproducible cross-scale contact witness for GTRCM (REP/DEM, not GEN).

A brief bounded intervention changes the basin reached by a much longer
relaxation. No empirical plate tectonics, biology, or sentience is modeled.
The discrete update and threshold are CHOSEN, not derived from ontology.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Outcome:
    impulse: float
    pulse_duration: float
    initial: float
    after_pulse: float
    after_relaxation: float
    regime: str


def step(x: float, alpha: float = 0.1) -> float:
    """Explicit Euler step for the *assumed* double-well drift x - x**3."""
    if not 0 < alpha < 0.5:
        raise ValueError("require 0 < alpha < 0.5")
    if not -2.0 <= x <= 2.0:
        raise ValueError("x outside this demonstrator's declared domain")
    return x + alpha * (x - x**3)


def run(impulse: float, *, pulse_duration: float = 0.001,
        initial: float = -1.0, steps: int = 400) -> Outcome:
    """The pulse is an instantaneous jump, not a solved force trajectory.

    Its nominal intensity is impulse / pulse_duration. The demonstration
    assumes that this idealized impulse can be physically supplied.
    """
    if not 0 < pulse_duration < 1:
        raise ValueError("pulse_duration must be positive and under one model unit")
    if not isinstance(steps, int) or not 1 <= steps <= 10000:
        raise ValueError("steps outside reproducibility range")
    if not -2 <= initial <= 2:
        raise ValueError("initial outside declared domain")
    if not -2 <= initial + impulse <= 2:
        raise ValueError("jump outside declared domain")
    x = initial + impulse
    for _ in range(steps):
        x = step(x)
    regime = "positive" if x > 0.95 else "negative" if x < -0.95 else "unresolved"
    return Outcome(impulse, pulse_duration, initial, initial + impulse, x, regime)


def compressed_seconds(years: float, *,
                       reference_years: float = 600_000_000,
                       reference_seconds: float = 4.0) -> float:
    """Only a unit reparameterization; cannot establish causal importance."""
    if years < 0 or reference_years <= 0 or reference_seconds <= 0:
        raise ValueError("nonnegative years and positive reference scale required")
    return years / reference_years * reference_seconds


if __name__ == "__main__":
    for a in (0.0, 0.8, 1.0, 1.2):
        out = run(a)
        print(f"impulse={out.impulse:.1f}; after={out.after_pulse:+.4f}; "
              f"relaxed={out.after_relaxation:+.6f}; regime={out.regime}")
    print(f"80 yr at 600 Myr / 4 s = {compressed_seconds(80):.9f} seconds")
