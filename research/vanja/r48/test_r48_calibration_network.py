"""GTRCM R48: exact conditional source/instrument calibration-network controls.

REP/DER/NEG only. All rates and gains are chosen, not measured natural laws.
"""
from fractions import Fraction as F
import unittest

SOURCES = {"A": (F(1, 2), F(2)), "B": (F(3, 4), F(3, 2))}
GAINS = {"D1": (F(2), F(1, 2)), "D2": (F(4, 3), F(2, 3)), "D3": (F(3), F(3, 4))}


def observed(sources=SOURCES, gains=GAINS):
    return {(s, d): tuple(x*y for x, y in zip(src, gain))
            for s, src in sources.items() for d, gain in gains.items()}


def rank(matrix):
    a = [[F(v) for v in row] for row in matrix]
    if not a:
        return 0
    pivot_row = 0
    for c in range(len(a[0])):
        piv = next((r for r in range(pivot_row, len(a)) if a[r][c]), None)
        if piv is None:
            continue
        a[pivot_row], a[piv] = a[piv], a[pivot_row]
        x = a[pivot_row][c]
        a[pivot_row] = [v/x for v in a[pivot_row]]
        for r in range(len(a)):
            if r != pivot_row and a[r][c]:
                x = a[r][c]
                a[r] = [v-x*w for v, w in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def design_rank(edges, sources=("A", "B"), detectors=("D1", "D2")):
    names = [("s", s) for s in sources] + [("d", d) for d in detectors]
    return rank([[int(n == ("s", s) or n == ("d", d)) for n in names]
                 for s, d in edges])


def cross_product_ok(y, kind=0):
    return y[("A", "D1")][kind]*y[("B", "D2")][kind] == y[("A", "D2")][kind]*y[("B", "D1")][kind]


class CalibrationNetworkTest(unittest.TestCase):
    def test_r47_baseline_alias_recovered(self):
        y = observed()
        self.assertEqual(y[("A", "D1")], (F(1), F(1)))
        self.assertEqual(y[("B", "D2")], (F(1), F(1)))

    def test_crossed_detector_source_observations(self):
        y = observed()
        self.assertEqual(y[("A", "D2")], (F(2, 3), F(4, 3)))
        self.assertEqual(y[("B", "D1")], (F(3, 2), F(3, 4)))

    def test_each_event_type_has_cycle_constraint(self):
        y = observed()
        self.assertTrue(all(cross_product_ok(y, k) for k in (0, 1)))

    def test_one_corrupt_cycle_edge_rejects_separability(self):
        y = observed()
        y[("A", "D2")] = (y[("A", "D2")][0]+F(1, 100), y[("A", "D2")][1])
        self.assertFalse(cross_product_ok(y, 0))
        self.assertTrue(cross_product_ok(y, 1))

    def test_source_ratio_of_ratios_identified_without_absolute_anchor(self):
        y = observed()
        truth = (SOURCES["A"][1]/SOURCES["A"][0])/(SOURCES["B"][1]/SOURCES["B"][0])
        self.assertEqual(truth, F(2))
        for detector in ("D1", "D2", "D3"):
            a, b = y[("A", detector)], y[("B", detector)]
            self.assertEqual((a[1]/a[0])/(b[1]/b[0]), truth)

    def test_independent_gauge_per_event_type(self):
        y = observed()
        ca, cb = F(3, 2), F(2)
        src = {s: (v[0]*ca, v[1]*cb) for s, v in SOURCES.items()}
        gain = {d: (v[0]/ca, v[1]/cb) for d, v in GAINS.items()}
        self.assertEqual(observed(src, gain), y)
        self.assertNotEqual(src["A"][1]/src["A"][0], SOURCES["A"][1]/SOURCES["A"][0])
        self.assertEqual((src["A"][1]/src["A"][0])/(src["B"][1]/src["B"][0]), F(2))

    def test_single_cross_type_gain_anchor_recovers_dimensionless_ratio(self):
        y = observed()
        g_ratio = GAINS["D1"][1]/GAINS["D1"][0]
        self.assertEqual(g_ratio, F(1, 4))
        self.assertEqual((y[("A", "D1")][1]/y[("A", "D1")][0])/g_ratio, F(4))
        self.assertEqual((y[("B", "D1")][1]/y[("B", "D1")][0])/g_ratio, F(2))

    def test_connected_four_edge_graph_one_cycle_two_gauges(self):
        edges = [("A", "D1"), ("A", "D2"), ("B", "D1"), ("B", "D2")]
        self.assertEqual(design_rank(edges), 3)
        self.assertEqual(len(edges)-design_rank(edges), 1)
        self.assertEqual(2*(4-design_rank(edges)), 2)  # two independent rate-type gauges

    def test_tree_has_no_cycle_falsifier(self):
        edges = [("A", "D1"), ("A", "D2"), ("B", "D1")]
        self.assertEqual(design_rank(edges), 3)
        self.assertEqual(len(edges)-design_rank(edges), 0)
        # Any positive three edge measurements can be fit: set A source rate=1,
        # detector gains from A edges, then B source rate from B-D1.
        chosen = {edges[0]: F(2, 3), edges[1]: F(7, 5), edges[2]: F(11, 4)}
        ga = chosen[("A", "D1")]
        gb = chosen[("A", "D2")]
        src_b = chosen[("B", "D1")]/ga
        self.assertEqual(src_b*ga, chosen[("B", "D1")])
        self.assertEqual(gb, chosen[("A", "D2")])

    def test_disconnected_pairing_cannot_identify_relative_source_ratio(self):
        edges = [("A", "D1"), ("B", "D2")]
        self.assertEqual(design_rank(edges), 2)
        # With two connected components, even source A/B ratio per event type is free.
        self.assertEqual(4-design_rank(edges), 2)

    def test_three_by_three_cycle_count(self):
        edges = [(s, d) for s in ("A", "B", "C") for d in ("D1", "D2", "D3")]
        self.assertEqual(design_rank(edges, ("A", "B", "C"), ("D1", "D2", "D3")), 5)
        self.assertEqual(len(edges)-5, 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
