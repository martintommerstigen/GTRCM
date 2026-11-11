#!/usr/bin/env python3
"""C34: independent finite check of Kaja's 2026-10-18 operational-order toy.
No original source imported. Model primitives are assumed, not derived from GTRCM.
"""
from itertools import product

STATES = tuple(product((0, 1), repeat=3))

def transition(state, symbol):
    a, b, m = state
    if symbol == 'A':
        return (1-a, b, m)
    if symbol == 'B':
        return (a, b ^ int(m == 0 or a == 1), m)
    if symbol == 'W':
        return (a, b, int(m == 1 or (a == 1 and b == 0)))
    raise ValueError(symbol)

def trace(state, sequence):
    outputs = [state[:2]]
    for action in sequence:
        state = transition(state, action)
        outputs.append(state[:2])
    return tuple(outputs)

def signature(state, max_length):
    return tuple(trace(state, seq)
                 for n in range(max_length+1)
                 for seq in product('AB', repeat=n))

def archive_read_and_restore(state, write=True):
    before = state
    for action in 'AB':
        state = transition(state, action)
    external_record = state[1] if write else 0
    for action in 'BA':
        state = transition(state, action)
    return before, state, external_record

def run():
    classes = [len({signature(s, n) for s in STATES}) for n in range(4)]
    assert classes == [4, 6, 8, 8], classes
    u = (1, 0, 0)
    t = transition(u, 'W')
    assert t == (1, 0, 1)
    assert trace(u, ()) == trace(t, ())
    assert trace(u, 'A') == trace(t, 'A')
    assert trace(u, 'B') == trace(t, 'B')
    assert trace(u, 'AB') != trace(t, 'AB')
    assert all(archive_read_and_restore(s)[0] == archive_read_and_restore(s)[1]
               for s in STATES)
    au = archive_read_and_restore(u)
    at = archive_read_and_restore(t)
    assert (au[2], at[2]) == (1, 0)
    assert archive_read_and_restore(u, write=False)[2] == archive_read_and_restore(t, write=False)[2] == 0
    assert all((transition(transition(s, 'W'), 'W') == transition(s, 'W')) for s in STATES)
    for s in STATES:
        ab = tuple(trace(s, 'AB')[-1])
        ba = tuple(trace(s, 'BA')[-1])
        assert (ab != ba) == (s[2] == 1)
    print('PASS C34: 8 states; partitions 4/6/8/8; two-step witness;')
    print('all 8 restored; external archive distinguishes U/T; write-cut negative;')
    print('history-conditioned order effect; W idempotent.')

if __name__ == '__main__':
    run()
