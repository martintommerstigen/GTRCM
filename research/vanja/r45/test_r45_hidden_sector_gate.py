#!/usr/bin/env python3
"""R45 narrow source-preserving negative controls, NOT a natural-physics test.

Original source: Inger Lise 2026-10-27, Git blob
58bc43c42eafdb593efcd63b0af863152b656a8d.
Checks published conditional formulas and frozen/relaxed comparison.
No novel mathematical result or independent natural data.
"""
import math
import unittest
from fractions import Fraction


def cosine_coefficient(function, harmonic, samples=16384):
    return (2.0 / samples) * sum(
        function(theta) * math.cos(harmonic * theta)
        for theta in (2 * math.pi * k / samples for k in range(samples))
    )


class R45HistoricalGate(unittest.TestCase):
    def test_primitive_budget_is_conditional(self):
        # Chosen plaquette: each primitive Wilson winding costs four links.
        self.assertEqual([k // 4 for k in (0, 4, 8, 12, 16)], [0, 1, 2, 3, 4])
        self.assertGreater(10, 16 // 4)

    def test_hidden_relaxation_creates_unbounded_effective_harmonics(self):
        # H_micro(F,h)=-h*cos(F); minimizing h yields -abs(cos(F)).
        for n in (1, 5, 10):
            exact = (4 / math.pi) * (-1) ** (n - 1) / (4 * n * n - 1)
            measured = cosine_coefficient(lambda f: abs(math.cos(f)), 2 * n)
            self.assertAlmostEqual(measured, exact, delta=2e-7)
            self.assertNotEqual(exact, 0)

    def test_frozen_hidden_sector_is_not_equilibrated_sector(self):
        # h fixed at +1 vs h relaxed; distinct chosen protocols.
        for n in (1, 5, 10):
            frozen = cosine_coefficient(math.cos, 2 * n)
            self.assertAlmostEqual(frozen, 0.0, delta=2e-12)
        f = 3 * math.pi / 4
        frozen_energy = -math.cos(f)
        relaxed_energy = -abs(math.cos(f))
        self.assertGreater(frozen_energy - relaxed_energy, 1.4)

    def test_training_alias_and_untrained_probe(self):
        # Existing 27 Oct four-angle internal-meter blind-harmonic example.
        g = Fraction(3, 10)
        hidden_harmonic = Fraction(17, 1000)
        for j in range(1, 5):
            self.assertAlmostEqual(math.sin(10 * math.pi * j / 5), 0.0, delta=2e-14)
        delta_x3 = 4 * g * 10 * hidden_harmonic
        self.assertEqual(delta_x3, Fraction(51, 250))

    def test_same_source_does_not_fix_inertia(self):
        # Recheck original M_eff(m) with unchanged static source.
        def m_eff(m):
            return Fraction(1) + Fraction(63, 512) + Fraction(25, 32) * m
        self.assertEqual(m_eff(Fraction(2)) - m_eff(Fraction(1, 2)), Fraction(75, 64))


if __name__ == "__main__":
    unittest.main(verbosity=2)
