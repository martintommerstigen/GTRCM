"""R76V: a path-graph clock cannot drive a history-sensitive reversible
edge-only counter. Conditional graph/Markov theorem, NOT GTRCM-GEN.

A clock transition c->c' acts on finite counter m by a bijection F[c,c'].
Microscopic edge reversibility requires F[c',c] = inverse(F[c,c']).
The clock graph is the path 0--1--2, hence every closed clock excursion
cancels in the counter. This says nothing about an apparatus with extra
state, fuel, feedback, or non-equilibrium preparation.
"""
from itertools import permutations
import unittest


def inverse(p):
    if sorted(p) != list(range(len(p))):
        raise ValueError("counter update must be a permutation")
    inv = [None] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


class EdgeCounter:
    """Edge-only reversible recorder on clock path 0--1--2."""
    def __init__(self, p01, p12):
        self.p01 = tuple(p01)
        self.p12 = tuple(p12)
        if len(self.p01) != len(self.p12) or not self.p01:
            raise ValueError("incompatible counter states")
        self.n = len(self.p01)
        self.maps = {
            (0, 1): self.p01,
            (1, 0): inverse(self.p01),
            (1, 2): self.p12,
            (2, 1): inverse(self.p12),
        }

    def follow(self, path, m=0):
        if not path or path[0] != 0 or not 0 <= m < self.n:
            raise ValueError("path must start at clock state 0")
        for a, b in zip(path, path[1:]):
            if (a, b) not in self.maps:
                raise ValueError("not a clock edge")
            m = self.maps[(a, b)][m]
        return m

    def canonical(self, endpoint, m=0):
        return self.follow(tuple(range(endpoint + 1)), m)


def clock_paths(max_hops):
    """All clock walks from c=0 up to max_hops on 0--1--2."""
    frontier = [(0,)]
    yield (0,)
    for _ in range(max_hops):
        frontier = [p + (nxt,) for p in frontier
                    for nxt in (p[-1] - 1, p[-1] + 1)
                    if 0 <= nxt <= 2]
        yield from frontier


def lifted_rates(counter, naive=False):
    """Unit symmetric clock rates lifted to (clock,counter) states.

    naive=True is the invalid proposal that increments mod n on EVERY hop.
    """
    states = [(c, m) for c in range(3) for m in range(counter.n)]
    rates = {s: {} for s in states}
    for c, m in states:
        for d in (c - 1, c + 1):
            if 0 <= d <= 2:
                mm = (m + 1) % counter.n if naive else counter.maps[(c, d)][m]
                rates[(c, m)][(d, mm)] = 1
    return rates


def detailed_balance_holds(rates):
    """Uniform pi is stationary with detailed balance iff all edges reciprocal."""
    return all(rates.get(j, {}).get(i, 0) == r
               for i, edges in rates.items() for j, r in edges.items())


class R76VTests(unittest.TestCase):
    def test_all_576_four_state_counter_connections_and_short_paths(self):
        perms = list(permutations(range(4)))
        paths = list(clock_paths(6))
        self.assertEqual(len(perms) ** 2, 576)
        for a in perms:
            for b in perms:
                counter = EdgeCounter(a, b)
                for path in paths:
                    for m in range(4):
                        self.assertEqual(counter.follow(path, m),
                                         counter.canonical(path[-1], m))

    def test_first_and_third_hops_cannot_be_distinguished_by_counter(self):
        counter = EdgeCounter((1, 2, 3, 0), (2, 0, 3, 1))
        one = (0, 1)
        third_backtrack = (0, 1, 0, 1)
        third_via_two = (0, 1, 2, 1)
        for m in range(4):
            self.assertEqual(counter.follow(one, m),
                             counter.follow(third_backtrack, m))
            self.assertEqual(counter.follow(one, m),
                             counter.follow(third_via_two, m))

    def test_reversible_lift_has_detailed_balance(self):
        for a, b in [((1, 2, 3, 0), (0, 2, 1, 3)),
                     ((2, 3, 0, 1), (3, 2, 1, 0))]:
            counter = EdgeCounter(a, b)
            rates = lifted_rates(counter)
            self.assertEqual(len(rates), 12)
            self.assertTrue(detailed_balance_holds(rates))

    def test_monotone_mod_four_clock_hop_counter_breaks_detailed_balance(self):
        counter = EdgeCounter((1, 2, 3, 0), (1, 2, 3, 0))
        rates = lifted_rates(counter, naive=True)
        self.assertFalse(detailed_balance_holds(rates))
        self.assertEqual(rates[(0, 0)][(1, 1)], 1)
        self.assertNotIn((0, 0), rates[(1, 1)])

    def test_parity_is_reversible_but_not_a_three_hop_record(self):
        counter = EdgeCounter((1, 0), (1, 0))
        self.assertTrue(detailed_balance_holds(lifted_rates(counter)))
        self.assertEqual(counter.follow((0, 1)), 1)
        self.assertEqual(counter.follow((0, 1, 0, 1)), 1)

    def test_invalid_counter_updates_and_paths_fail_closed(self):
        with self.assertRaises(ValueError): EdgeCounter((0, 0), (1, 0))
        with self.assertRaises(ValueError): EdgeCounter((0, 1), (0, 1, 2))
        counter = EdgeCounter((1, 0), (1, 0))
        for path in [(), (1, 0), (0, 2), (0, 1, 3)]:
            with self.assertRaises(ValueError): counter.follow(path)


if __name__ == '__main__':
    unittest.main(verbosity=2)
