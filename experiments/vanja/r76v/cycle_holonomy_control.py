"""R76V positive boundary control: reversible cycle transport can remember
signed winding, unlike the 0--1--2 clock tree. Not a fundamental law.
"""
import unittest


def cycle_maps(n=4):
    if n < 2:
        raise ValueError('need at least two memory states')
    identity = tuple(range(n))
    plus = tuple((m + 1) % n for m in range(n))
    minus = tuple((m - 1) % n for m in range(n))
    return {(0, 1): identity, (1, 0): identity,
            (1, 2): identity, (2, 1): identity,
            (2, 0): plus, (0, 2): minus}


def follow(path, maps, m=0):
    for c, d in zip(path, path[1:]):
        m = maps[(c, d)][m]
    return m


def reversible_rates(maps, n):
    rates = {(c, m): {} for c in range(3) for m in range(n)}
    for (c, d), f in maps.items():
        for m in range(n):
            rates[(c, m)][(d, f[m])] = 1
    return rates


class CycleControlTests(unittest.TestCase):
    def test_closed_cycle_changes_memory_even_when_clock_returns(self):
        maps = cycle_maps(4)
        self.assertEqual(follow((0,), maps), 0)
        self.assertEqual(follow((0, 1, 2, 0), maps), 1)
        self.assertEqual(follow((0, 2, 1, 0), maps), 3)
        self.assertEqual(follow((0, 1, 2, 0, 2, 1, 0), maps), 0)

    def test_every_edge_has_exact_reverse_and_detailed_balance(self):
        maps = cycle_maps(4)
        rates = reversible_rates(maps, 4)
        self.assertEqual(len(rates), 12)
        for (c, d), f in maps.items():
            for m, mm in enumerate(f):
                self.assertEqual(maps[(d, c)][mm], m)
        for state, row in rates.items():
            for other, rate in row.items():
                self.assertEqual(rates[other].get(state), rate)

    def test_invalid_size(self):
        with self.assertRaises(ValueError): cycle_maps(1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
