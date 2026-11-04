#!/usr/bin/env python3
"""Andreas G23: fates of one operational distinction under anonymous dynamics.

Builds directly on G22.

We keep the same 256 permutation-equivariant totalistic Boolean rules on four
represented positions. For every rule, every 4-bit current configuration, and
every one-coordinate alternative, follow the PAIR of trajectories until:

- the two trajectories become identical: the distinction is extinguished; or
- the pair repeats: the distinction persists in a recurrent regime.

Persistence is then classified by the support of the distinction:

- fixed-support persistent: the same represented subset differs throughout
  the recurrent cycle;
- periodic-support persistent: the differing subset itself changes around the
  recurrent cycle.

The key GTRCM point is negative:
persistence is NOT required for a distinction to have been operationally real.
An extinguished distinction had a consequence-bearing difference before it
vanished.

A second point is positive:
persistent thing-like organization can be represented as persistence of a
distinction-pattern, including patterns whose support moves between carriers.

REP / DER / DEM / NEG. Not a claim that these Boolean rules are fundamental
physics or that persistence alone defines physical objects.
"""

from __future__ import annotations

from collections import Counter
from itertools import product


N = 4
RULE_KEYS = tuple((x, k) for x in (0, 1) for k in range(N))


def rule_from_bits(bits):
    return dict(zip(RULE_KEYS, bits))


def step(state, rule):
    return tuple(
        rule[
            (
                state[i],
                sum(state[j] for j in range(N) if j != i),
            )
        ]
        for i in range(N)
    )


def support(a, b):
    return tuple(i for i in range(N) if a[i] != b[i])


def classify_pair(base0, pert0, rule):
    """Return fate, transient length, cycle length, support history."""
    a, b = base0, pert0
    seen = {}
    supports = []
    t = 0

    while (a, b) not in seen:
        if a == b:
            return {
                "fate": "extinct",
                "transient": t,
                "cycle_length": 0,
                "supports": tuple(supports),
            }

        seen[(a, b)] = t
        supports.append(support(a, b))
        a, b = step(a, rule), step(b, rule)
        t += 1

    cycle_start = seen[(a, b)]
    cycle_supports = supports[cycle_start:]

    if len(set(cycle_supports)) == 1:
        fate = "persistent_fixed_support"
    else:
        fate = "persistent_periodic_support"

    return {
        "fate": fate,
        "transient": cycle_start,
        "cycle_length": len(cycle_supports),
        "supports": tuple(supports),
        "cycle_supports": tuple(cycle_supports),
    }


def all_one_difference_pairs():
    for base in product((0, 1), repeat=N):
        base = tuple(base)
        for source in range(N):
            pert = list(base)
            pert[source] ^= 1
            yield base, tuple(pert), source


def exhaustive_fate_check():
    counts = Counter()
    rules_with = {
        "extinct": set(),
        "persistent_fixed_support": set(),
        "persistent_periodic_support": set(),
    }
    extinction_time = Counter()
    recurrent_cycle_length = Counter()
    examples = {}
    moving_equal_cardinality_example = None

    for bits_raw in product((0, 1), repeat=8):
        bits = tuple(bits_raw)
        rule = rule_from_bits(bits)

        for base0, pert0, source in all_one_difference_pairs():
            result = classify_pair(base0, pert0, rule)
            fate = result["fate"]

            counts[fate] += 1
            rules_with[fate].add(bits)
            examples.setdefault(
                fate,
                {
                    "rule_bits": bits,
                    "base0": base0,
                    "pert0": pert0,
                    "source": source,
                    **result,
                },
            )

            if fate == "extinct":
                # The distinction existed at t0 even if it later vanishes.
                assert result["supports"]
                assert result["supports"][0] == (source,)
                extinction_time[result["transient"]] += 1
            else:
                recurrent_cycle_length[result["cycle_length"]] += 1

                cyc = result["cycle_supports"]
                if (
                    moving_equal_cardinality_example is None
                    and len(cyc) > 1
                    and len({len(s) for s in cyc}) == 1
                    and len(set(cyc)) > 1
                ):
                    moving_equal_cardinality_example = {
                        "rule_bits": bits,
                        "base0": base0,
                        "pert0": pert0,
                        "source": source,
                        **result,
                    }

    assert sum(counts.values()) == 256 * 16 * 4
    assert counts == {
        "extinct": 4800,
        "persistent_fixed_support": 7232,
        "persistent_periodic_support": 4352,
    }
    assert {k: len(v) for k, v in rules_with.items()} == {
        "extinct": 172,
        "persistent_fixed_support": 184,
        "persistent_periodic_support": 94,
    }
    assert extinction_time == {1: 2560, 2: 1920, 3: 320}
    assert recurrent_cycle_length == {1: 5600, 2: 5984}
    assert moving_equal_cardinality_example is not None

    return {
        "counts": counts,
        "rules_with": {k: len(v) for k, v in rules_with.items()},
        "extinction_time": extinction_time,
        "cycle_length": recurrent_cycle_length,
        "examples": examples,
        "moving": moving_equal_cardinality_example,
    }


def trace_example(example, steps=8):
    rule = rule_from_bits(example["rule_bits"])
    a = example["base0"]
    b = example["pert0"]
    rows = []

    for t in range(steps):
        rows.append((t, a, b, support(a, b)))
        a, b = step(a, rule), step(b, rule)

    return rows


def main():
    result = exhaustive_fate_check()

    print("PASS total one-difference trajectories =", sum(result["counts"].values()))
    print("PASS fate counts =", dict(result["counts"]))
    print("PASS rules supporting each fate =", result["rules_with"])
    print("PASS extinction times =", dict(result["extinction_time"]))
    print("PASS recurrent pair-cycle lengths =", dict(result["cycle_length"]))

    moving = result["moving"]
    print("PASS moving-support example rule =", moving["rule_bits"])
    print("PASS moving-support initial =", moving["base0"], moving["pert0"])
    print("PASS moving-support recurrent supports =", moving["cycle_supports"])
    print("TRACE moving-support")
    for row in trace_example(moving, 6):
        print(row)

    extinct = result["examples"]["extinct"]
    print("PASS transient distinction example rule =", extinct["rule_bits"])
    print("PASS transient support history =", extinct["supports"])
    print("PASS transient extinguishes after =", extinct["transient"], "updates")

    print(
        "RESULT: operational individuation and persistence are different "
        "questions. A distinction may vanish after being real for a relation; "
        "or it may settle into a fixed or moving recurrent distinction-pattern. "
        "Thing-like persistence can therefore be treated as a later regime "
        "property of distinctions, not as their admission criterion."
    )


if __name__ == "__main__":
    main()
