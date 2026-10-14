"""Exact finite-network REP audit; steps are events, not fundamental time.

Run: python tmp/gtrcm_topology_dwell.py
No simulation, fitted parameters, or external data. Requires numpy.
"""
import json
import numpy as np


def network(kind, count=0):
    edges = [(i, i + 1) for i in range(10)]
    if kind == 'leaves':
        edges += [(5, 11 + i) for i in range(count)]
    elif kind == 'branch':
        edges += [(5, 11), (11, 12)]
    elif kind == 'bridge':
        edges += [(4, 11), (11, 6)]
    size = max(max(e) for e in edges) + 1
    W = np.zeros((size, size))
    for i, j in edges:
        W[i, j] += 1
        W[j, i] += 1
    D = np.diag(W.sum(axis=1))
    return D - W, D, W


def schur(L, D, s=0.):
    A = L + s * D
    if len(A) == 11:
        return A
    return A[:11, :11] - A[:11, 11:] @ np.linalg.solve(A[11:, 11:], A[11:, :11])


def stats(kind, count=0):
    L, D, W = network(kind, count)
    P = W / np.diag(D)[:, None]
    transient = [i for i in range(len(L)) if i not in (0, 10)]
    Q = P[np.ix_(transient, transient)]
    A = np.eye(len(Q)) - Q
    h = np.linalg.solve(A, P[transient, 10])
    steps = np.linalg.solve(A, np.ones(len(Q)))
    second_moment = np.linalg.solve(A, 2*steps - 1)
    hfull = np.zeros(len(L))
    hfull[10] = 1
    hfull[transient] = h
    unit_voltage_flux = float((L @ hfull)[10])
    baseL, baseD, _ = network('leaves')
    static = schur(L, D)
    eps = 1e-5
    mass = (schur(L, D, eps) - schur(L, D, -eps)) / (2 * eps)
    return {
        'case': kind, 'count': count,
        'right_absorption_from_3': float(h[transient.index(3)]),
        'expected_steps_from_3': float(steps[transient.index(3)]),
        'step_count_variance_from_3': float(second_moment[transient.index(3)] - steps[transient.index(3)]**2),
        'effective_resistance_0_10': 1 / unit_voltage_flux,
        'static_schur_change_max': float(np.max(np.abs(static - baseL))),
        'low_frequency_weight_at_5': float(mass[5, 5]),
        'low_frequency_added_total_weight': float(np.sum(mass - baseD)),
        'linear_solve_residual': float(max(np.max(np.abs(A @ h - P[transient, 10])),
                                           np.max(np.abs(A @ steps - 1))))
    }


def main():
    cases = [stats('leaves', n) for n in (0, 1, 2, 4, 16)]
    cases += [stats('branch'), stats('bridge')]
    for row in cases[:5]:
        n = row['count']
        assert abs(row['right_absorption_from_3'] - .3) < 1e-12
        assert abs(row['expected_steps_from_3'] - (21 + 3*n)) < 1e-10
        assert row['static_schur_change_max'] < 1e-12
        assert abs(row['low_frequency_weight_at_5'] - (2 + 2*n)) < 1e-7
    L, D, _ = network('leaves', 4)
    L0, D0, _ = network('leaves')
    exact_errors = []
    for s in (0, .01, .1, 1, 10):
        expected = L0 + s*D0
        expected[5, 5] += 4*s*(2+s)/(1+s)
        exact_errors.append(float(np.max(np.abs(schur(L, D, s) - expected))))
    # Same two added edges: one-port internal branch versus two-port bridge.
    L, D, _ = network('bridge')
    expected = L0.copy()
    v = np.zeros(11)
    v[4], v[6] = 1, -1
    expected += .5*np.outer(v, v)
    bridge_error = float(np.max(np.abs(schur(L, D) - expected)))
    assert bridge_error < 1e-12
    frequency_comparison = []
    for s in (.01, .1, 1, 10):
        row = {'s': s}
        for kind, count in [('leaves', 2), ('branch', 0)]:
            L, D, _ = network(kind, count)
            delta = float((schur(L, D, s) - L0 - s*D0)[5, 5])
            exact = (2*s*(2+s)/(1+s) if kind == 'leaves'
                     else 2*s*(1+s)*(2+s)/(1+4*s+2*s*s))
            assert abs(delta - exact) < 1e-12
            row[kind] = delta
        frequency_comparison.append(row)
    print(json.dumps({'cases': cases, 'exact_leaf_schur_errors': exact_errors,
                      'exact_bridge_schur_error': bridge_error,
                      'matched_mean_different_response': frequency_comparison,
                      'meaning': 'event counts and resistor/Markov REP, not physical clock or gravity'},
                     indent=2))


if __name__ == '__main__':
    main()
