#!/usr/bin/env python3
"""Egil R0: reconstruct predictive distinctions from input-output histories.

REP/DEM only: the input alphabet, ordered probing, and response oracle are GIVEN.
No fundamental physical relata or laws are derived.
"""
from itertools import product

ACTIONS = ("u", "v")


def words(max_length):
    return tuple(
        "".join(items)
        for length in range(max_length + 1)
        for items in product(ACTIONS, repeat=length)
    )


def oracle(history, future, mode="ordered"):
    """Return only the responses emitted during 'future' after 'history'."""
    full = history
    emitted = []
    for a in future:
        former = full[-1] if full else None
        full += a
        fired = (mode == "ordered" and former == "u" and a == "v")
        emitted.append(int(fired))
    return tuple(emitted)


def causal_classes(histories, futures, mode):
    """Group histories by entire future response fingerprints."""
    classes = {}
    for h in histories:
        signature = tuple(oracle(h, w, mode) for w in futures)
        classes.setdefault(signature, []).append(h)
    return tuple(tuple(v) for v in classes.values())


def main():
    probes_one = [p for p in words(1) if len(p) == 1]
    probes_two = [p for p in words(2) if len(p) == 2]
    for p in probes_one:
        assert oracle("", p, "ordered") == oracle("", p, "null")
    separating = [
        p for p in probes_two
        if oracle("", p, "ordered") != oracle("", p, "null")
    ]
    assert separating == ["uv"], separating
    assert oracle("", "uv", "ordered") == (0, 1)
    assert oracle("", "vu", "ordered") == (0, 0)

    histories, futures = words(4), words(3)
    ordered = causal_classes(histories, futures, "ordered")
    null = causal_classes(histories, futures, "null")
    assert len(ordered) == 2, ordered
    assert len(null) == 1, null

    # Predictive classes follow from histories, not manually assigned hidden states.
    with_u = [h for h in histories if h.endswith("u")]
    without_u = [h for h in histories if not h.endswith("u")]
    assert {frozenset(c) for c in ordered} == {
        frozenset(with_u), frozenset(without_u)
    }

    # An orderless quotient loses a physically response-relevant distinction.
    assert sorted("uv") == sorted("vu")
    assert oracle("", "uv", "ordered") != oracle("", "vu", "ordered")

    # Negative control: hide second-step response.
    assert all(oracle("", p, "ordered")[:1] == oracle("", p, "null")[:1]
               for p in probes_two)

    print("PASS: 2/2 length-one probes indistinguishable")
    print("PASS: 1/4 length-two probes distinguish models (uv)")
    print("PASS: residual classes ordered=2, null=1")
    print("PASS: histories infer 'ends with u' without preassigned hidden states")
    print("PASS: order-erasing quotient is not response-closed")
    print("PASS: readout truncation removes the distinction")
    print("BOUNDARY: input symbols, response alphabet, order and oracle assumed")


if __name__ == "__main__":
    main()
