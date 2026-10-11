#!/usr/bin/env python3
"""GTRCM REP/DER: identical first coarse probe, different later continuation.

Exact rational arithmetic; standard library only. No claim of ontological GEN,
physical learning, consciousness or naturally emergent individuation.
Run: python3 experiments/difference_retention/same_first_probe.py
"""
from fractions import Fraction as Q


def matrix_a():
    """Uniform six-position model; two preset groups of three."""
    return tuple(
        tuple(
            Q(0) if i == j
            else (Q(9, 20) if i // 3 == j // 3 else Q(1, 30))
            for j in range(6)
        )
        for i in range(6)
    )


def matrix_b():
    """Connected, heterogeneous model, still symmetric and loop-free."""
    weights = {
        (0, 1): Q(53, 100), (0, 2): Q(45, 100), (1, 2): Q(37, 100),
        (3, 4): Q(53, 100), (3, 5): Q(45, 100), (4, 5): Q(37, 100),
        (0, 3): Q(1, 50), (1, 4): Q(1, 10), (2, 5): Q(9, 50),
    }
    result = [[Q(0) for _ in range(6)] for _ in range(6)]
    for (i, j), weight in weights.items():
        result[i][j] = result[j][i] = weight
    return tuple(tuple(row) for row in result)


def transition(values, transition_matrix):
    return tuple(
        sum(values[i] * transition_matrix[i][j] for i in range(6))
        for j in range(6)
    )


def probability_original_group(p, steps):
    """Start uniformly over six positions; compare group sign at t=0 and t=k."""
    labels = (Q(1), Q(1), Q(1), Q(-1), Q(-1), Q(-1))
    evolved = labels
    for _ in range(steps):
        evolved = transition(evolved, p)
    autocorrelation = sum(a * b for a, b in zip(labels, evolved)) / 6
    return (Q(1) + autocorrelation) / 2


def conditional_stay_probability(p):
    """Pr(group G at time 2 | group G at times 0 and 1), uniform G start."""
    starting = (Q(1, 3), Q(1, 3), Q(1, 3), Q(0), Q(0), Q(0))
    first = transition(starting, p)
    survived = sum(first[:3])
    second = transition(first[:3] + (Q(0), Q(0), Q(0)), p)
    return sum(second[:3]) / survived


def cross_rates(p):
    return tuple(sum(p[i][j] for j in range(3, 6)) for i in range(3))


def validate(p):
    assert len(p) == 6 and all(len(row) == 6 for row in p)
    assert all(x >= 0 for row in p for x in row)
    assert all(sum(row) == 1 for row in p)
    assert all(p[i][j] == p[j][i] for i in range(6) for j in range(6))
    assert all(p[i][i] == 0 for i in range(6))
    assert sum(sum(row) for row in p) == 6
    assert sum(p[i][j] for i in range(6) for j in range(i + 1, 6)) == 3
    assert sum(p[i][j] for i in range(3) for j in range(3, 6)) == Q(3, 10)


def main():
    a, b = matrix_a(), matrix_b()
    for model in (a, b):
        validate(model)
    assert cross_rates(a) == (Q(1, 10),) * 3
    assert cross_rates(b) == (Q(1, 50), Q(1, 10), Q(9, 50))
    assert probability_original_group(a, 1) == Q(9, 10)
    assert probability_original_group(b, 1) == Q(9, 10)
    assert probability_original_group(a, 2) == Q(41, 50)
    assert probability_original_group(b, 2) == Q(3107, 3750)
    assert conditional_stay_probability(a) == Q(9, 10)
    assert conditional_stay_probability(b) == Q(6107, 6750)

    print("Both models: 6 positions, 0 self-loops, row sums 1,")
    print("undirected weight 3, cross-group weight 0.3.")
    print("Steps | Same original group A | Same original group B")
    for k in (1, 2, 3, 5, 10):
        pa = probability_original_group(a, k)
        pb = probability_original_group(b, k)
        print(f"{k:5d} | {float(pa):.9%} | {float(pb):.9%}")
    print("Pr(stay next | previously stayed), A:",
          conditional_stay_probability(a))
    print("Pr(stay next | previously stayed), B:",
          conditional_stay_probability(b))
    print("A is strongly lumpable for the given partition; B is not.")
    print("Both microstate transition rules are fixed: no learning rule exists.")


if __name__ == "__main__":
    main()
