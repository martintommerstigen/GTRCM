#!/usr/bin/env python3
"""Kime R10 — finite, anonymous instrument-repertoire expansion.

A Core is given repeatable, opaque preparation handles and anonymous offered
sensor ports. It has NO semantic labels "UV", "IR", "temperature", "correct".
Only actual stable responses count, tested across repeated contacts.
It does NOT invent sensors or physical preparations; no Gaia subject is shown.

Provenance: Martin/GTRCM; related to Eik sensorimotor Gaia, Andreas AB5/6.
"""
from itertools import product
import random

# Three independent hidden environmental dimensions: analyst's REP only.
PREPS = tuple(product((0, 1), repeat=3))

def world_port(kind, state, repeat):
    a, b, c = state
    if kind == "base":
        return a
    if kind == "copy":
        return a
    if kind == "invariant":
        return 0
    if kind == "parity":
        return a ^ b
    if kind == "new_dim":
        return c
    if kind == "redundant":
        return b
    if kind == "noise":
        return (a ^ b ^ c ^ (repeat % 2))
    raise ValueError(kind)

# Anonymous labels are merely handles; no "physical type" labels to Core.
PORTS = {
    "a17": "copy",
    "q62": "noise",
    "x03": "parity",
    "m51": "new_dim",
    "z80": "redundant",
    "r14": "invariant",
}

def stable_sensor(port, preparation_order, repetitions=4):
    # Under a held repeatable preparation, physically stable sensors must
    # return the same response every time. This is an assumed capability.
    stable = []
    for state in preparation_order:
        responses = {world_port(port, state, k) for k in range(repetitions)}
        if len(responses) != 1:
            return None
        stable.append(next(iter(responses)))
    return tuple(stable)

def signature_classes(available):
    return len(set(zip(*available)))

def discover(order=PREPS, offers=PORTS):
    readings = [stable_sensor("base", order)]
    accepted = []
    denied = []
    history = [signature_classes(readings)]
    for opaque, kind in offers.items():
        measured = stable_sensor(kind, order)
        if measured is None:
            denied.append((opaque, "unstable"))
            continue
        count = signature_classes(readings+[measured])
        if count > history[-1]:
            readings.append(measured)
            accepted.append(opaque)
            history.append(count)
        else:
            denied.append((opaque, "no_new_distinction"))
    return accepted, denied, history

def main():
    accepted, denied, history = discover()
    assert accepted == ["x03", "m51"]
    assert history == [2,4,8], (accepted,history)
    assert len(denied)==4
    assert ("q62","unstable") in denied

    # Negative control: "sensors exist" but output never enters contact channel.
    # No new externally accessible class can arise.
    blocked = tuple((world_port("base",state,0),) for state in PREPS)
    assert len(set(blocked)) == 2

    # No label of the environmental axes is used in discovery; random
    # reordering of *prepared experiments* does not change the result.
    rng=random.Random(20412026)
    for _ in range(100):
        order=list(PREPS)
        rng.shuffle(order)
        acc,den,counts=discover(order=order)
        assert acc == accepted and counts == history and den == denied

    # The same evidence does not imply a unique individual: all readouts
    # could be centrally emulated by a single lookup table.
    table = {s: tuple(world_port(k,s,0)
              for k in ("base","parity","new_dim")) for s in PREPS}
    assert len(table)==8 and len(set(table.values()))==8

    print("anonymous accepted port handles:",accepted)
    print("anonymous rejected port handles and reasons:",denied)
    print("stable distinguishable classes under 3 preparations axes:",history)
    print("100 shuffled preparation orders: PASS")
    print("disconnected report/control channel remains at 2 classes: PASS")
    print("central lookup can exactly emulate accepted output: PASS")
    print("No semantic target 'IR' or reward for 'right' used.")
    print("LIMIT: finite offered ports, repeatable prepared differences and comparator assumed.")
if __name__=="__main__":
    main()
