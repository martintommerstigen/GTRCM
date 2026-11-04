#!/usr/bin/env python3
"""Egil R1: finite reversible causal-cut test. Chosen REP, not fundamental physics."""
from itertools import permutations, product


def left(state):
    x, g, y = state
    return x, g ^ x, y


def right(state):
    x, g, y = state
    return x, g, y ^ g


OPS = {'L': left, 'R': right}


def run(state, word, ops=OPS):
    for a in word:
        state = ops[a](state)
    return state


def sig(word):
    return tuple(run((x, 0, 0), word)[2] for x in (0, 1))


def relabel(state, p):
    output = [None] * 3
    for old, new in enumerate(p):
        output[new] = state[old]
    return tuple(output)


def conjugate(fn, p):
    inv = tuple(p.index(i) for i in range(3))
    return lambda s: relabel(fn(relabel(s, inv)), p)


def all_words(n):
    return (''.join(a) for j in range(n + 1) for a in product('LR', repeat=j))


def main():
    states = list(product(range(2), repeat=3))
    for s in states:
        assert left(left(s)) == s
        assert right(right(s)) == s
        assert left(s)[0] == s[0] and left(s)[2] == s[2]
        assert right(s)[0] == s[0] and right(s)[1] == s[1]
    assert len({left(s) for s in states}) == 8
    assert len({right(s) for s in states}) == 8
    reverse_checks = 0
    for w in all_words(6):
        for s in states:
            assert run(run(s, w), w[::-1]) == s
            reverse_checks += 1
    assert sig('') == (0, 0)
    assert sig('L') == sig('R') == (0, 0)
    assert sig('LR') == (0, 1)
    assert sig('RL') == (0, 0)
    assert sig('LRRL') == (0, 0)
    by_depth = {depth: [w for w in all_words(depth) if sig(w)[0] != sig(w)[1]]
                for depth in range(5)}
    assert by_depth[0] == [] and by_depth[1] == []
    assert by_depth[2] == ['LR']
    broken = {'L': left, 'R': lambda s: s}
    assert tuple(run((x, 0, 0), 'LR', broken)[2] for x in (0, 1)) == (0, 0)
    alternative = {'L': lambda s: s, 'R': right}
    for w in all_words(1):
        assert tuple(run((x, 0, 0), w, alternative)[2] for x in (0, 1)) == sig(w)
    assert tuple(run((x, 0, 0), 'LR', alternative)[2] for x in (0, 1)) != sig('LR')
    covariance_checks = 0
    for p in permutations(range(3)):
        ops_p = {a: conjugate(f, p) for a, f in OPS.items()}
        for w in all_words(4):
            for s in states:
                assert run(relabel(s, p), w, ops_p) == relabel(run(s, w), p)
                covariance_checks += 1
    print('PASS: 8 states, 2 reversible local contacts')
    print('PASS: inverse composite probes:', reverse_checks)
    print('PASS: one-step blind, LR exposes (0,1), RL blind')
    print('PASS: causal cut and reversible disappearance of the record')
    print('PASS: alternative reversible law agrees through depth 1, not 2')
    print('PASS: relabeling covariance checks:', covariance_checks)
    print('discriminating words by depth 0..4:', {k: len(v) for k,v in by_depth.items()})
    print('LIMIT: states, contacts, output and law were imposed by researcher')


if __name__ == '__main__':
    main()
