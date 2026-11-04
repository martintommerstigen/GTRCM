#!/usr/bin/env python3
"""Kime R2: conditional exact observer equivalence; toy model, not physics GEN.
Original GTRCM ontology: Martin. The probe problem is related to Andreas G30.
"""
from itertools import product
from collections import Counter

ACTIONS = ("idle", "sample", "contact")

def run(implementation, hidden, actions, accepted=True):
    gate = 0
    core_register = 0
    skin_register = 0
    transcript = []
    internal = []
    for action in actions:
        if action == "contact" and accepted:
            gate = 1
        if action == "sample" and gate:
            if implementation == "core":
                core_register = hidden
            else:
                skin_register = hidden
        # Only externally observable output, through Skin.
        transcript.append(core_register if implementation == "core" else skin_register)
        internal.append(core_register)
    return tuple(transcript), tuple(internal)

def all_words(length, alphabet=ACTIONS):
    for n in range(length + 1):
        yield from product(alphabet, repeat=n)

def main():
    tested = 0
    observed_pairs = 0
    first_distinction = None
    for word in all_words(8):
        for h in (0, 1):
            a, _ = run("core", h, word)
            b, _ = run("skin", h, word)
            assert a == b, (h,word,a,b)
            tested += 1
        a0, _ = run("core", 0, word)
        a1, _ = run("core", 1, word)
        if a0 != a1:
            observed_pairs += 1
            if first_distinction is None:
                first_distinction = word
        for h in (0,1):
            a,_=run("core",h,word,accepted=False)
            assert not any(a), (h,word)
    assert tested == 2 * sum(3**n for n in range(9))
    assert first_distinction == ("contact","sample")
    # Base repertoire without contact cannot distinguish h=0 vs h=1.
    for word in all_words(8, ("idle","sample")):
        assert run("core",0,word)[0] == run("core",1,word)[0]
    # A truly independent Core-issued trace would differ between implementations,
    # but such a witness is not available through their current external behavior.
    w = ("contact","sample")
    external_core, inner_core = run("core",1,w)
    external_skin, inner_skin = run("skin",1,w)
    assert external_core == external_skin == (0,1)
    assert inner_core == (0,1) and inner_skin == (0,0)
    print("external Core-vs-Skin equivalence:",tested,"PASS")
    print("distinct hidden-bit word pairs:",observed_pairs)
    print("shortest h-discriminating protocol:",first_distinction)
    print("denied-contact negative controls: PASS")
    print("internal histories differ on same visible trace:",inner_core,inner_skin)
    print("scope: exact finite toy with predefined actions, no autonomous law-generation")

if __name__ == "__main__":
    main()
