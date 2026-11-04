#!/usr/bin/env python3
"""Kime R7 — mediated sensing and nested individuation, exact toy countermodel.

Martin/GTRCM provenance: P1a (something for something), operational access,
scale-relative individuation. No physical Gaia self or inner consciousness proved.
This representation assumes two binary environmental differences, sensor fidelity,
and a physically available comparator whenever 'paired' is requested.
"""
from itertools import product

WORLDS = tuple(product((0, 1), repeat=2))  # (UV, IR) differences
def view(world, repertoire):
    uv,ir = world
    # Direct eye has neither of these two sensitivity channels in the toy.
    eye = "visible_constant"
    if repertoire == "eye":
        return (eye,)
    if repertoire == "ir":
        # IR was transduced by a sensor to a visible readout.
        return (eye, "IR_blue" if ir == 0 else "IR_red")
    if repertoire == "ir_twice":
        c = "IR_blue" if ir == 0 else "IR_red"
        return (eye,c,c)
    if repertoire == "both":
        return (eye, "UV_low" if uv == 0 else "UV_high",
                "IR_blue" if ir == 0 else "IR_red")
    if repertoire == "parity_only":
        # Comparator allowed, but discards all except XOR.
        return (eye, "same" if uv == ir else "different")
    if repertoire == "conditional":
        # First IR changes whether UV probing is actually available.
        return (eye, "IR_blue" if ir == 0 else "IR_red",
                "UV_inaccessible" if ir == 0 else f"UV_{uv}")
    raise ValueError(repertoire)

def classes(repertoire):
    found = {}
    for w in WORLDS:
        found.setdefault(view(w, repertoire), []).append(w)
    return tuple(sorted((tuple(group) for group in found.values()),
                        key=lambda g: g[0]))

def effect_of_flip(repertoire, component):
    return sum(view(w,repertoire) != view(
        tuple(1-x if i == component else x for i,x in enumerate(w)),repertoire)
        for w in WORLDS)

def main():
    expected = {
        "eye":1,
        "ir":2,
        "ir_twice":2,
        "both":4,
        "parity_only":2,
        "conditional":3,
    }
    for rep,n in expected.items():
        got=len(classes(rep))
        assert got == n,(rep,got)
        print(f"{rep:14s} distinguishable_world_classes={got} UV_flip_effects={effect_of_flip(rep,0)} IR_flip_effects={effect_of_flip(rep,1)}")
    assert effect_of_flip("eye",0)==effect_of_flip("eye",1)==0
    assert effect_of_flip("ir",0)==0 and effect_of_flip("ir",1)==4
    assert effect_of_flip("both",0)==effect_of_flip("both",1)==4
    assert classes("ir")==classes("ir_twice") or len(classes("ir"))==len(classes("ir_twice"))
    assert len(classes("conditional"))==3
    assert classes("parity_only")!=classes("both")
    print("PASS: no direct receptors required for mediated IR discrimination")
    print("PASS: duplicate sensors do not increase distinguishability")
    print("PASS: physically gated UV inquiry changes future distinction repertoire")
    print("LIMIT: predefined sensor fidelity, symbol semantics, comparator and access rules")
if __name__ == "__main__":
    main()
