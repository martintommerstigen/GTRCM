#!/usr/bin/env python3
"""Andreas independent audit of GTRCM PR #12.

Enumerates the complete version space after TRAIN + AUDIT when the world is
an arbitrary Boolean function on 4-bit inputs.

Claims tested:
1. There are exactly 2^6 = 64 functions consistent with all 10 observed labels.
2. These functions realize all 64 possible HOLDOUT labelings.
3. For every deterministic HOLDOUT predictor, some observation-consistent
   world makes it score 0/6.
4. Under the uniform distribution over the 64 consistent worlds, every fixed
   deterministic HOLDOUT predictor has expected score exactly 3/6.

Standard library only.
"""

from __future__ import annotations

from itertools import product

TRAIN = (0, 1, 2, 4, 8, 15)
AUDIT = (3, 5, 6, 7)
HOLDOUT = (9, 10, 11, 12, 13, 14)
OBSERVED = TRAIN + AUDIT


def parity4(x: int) -> int:
    return x.bit_count() & 1


def completion(labels: tuple[int, ...]) -> dict[int, int]:
    world = {x: parity4(x) for x in OBSERVED}
    world.update(dict(zip(HOLDOUT, labels)))
    return world


def score(prediction: tuple[int, ...], world: dict[int, int]) -> int:
    return sum(prediction[i] == world[x] for i, x in enumerate(HOLDOUT))


def main() -> None:
    assert len(set(OBSERVED)) == 10
    assert set(OBSERVED).isdisjoint(HOLDOUT)
    assert set(OBSERVED) | set(HOLDOUT) == set(range(16))

    labelings = list(product((0, 1), repeat=len(HOLDOUT)))
    worlds = [completion(labels) for labels in labelings]

    assert len(worlds) == 64
    assert all(all(w[x] == parity4(x) for x in OBSERVED) for w in worlds)

    realized_holdouts = {
        tuple(w[x] for x in HOLDOUT)
        for w in worlds
    }
    assert realized_holdouts == set(labelings)

    summaries = []
    for prediction in labelings:
        scores = [score(prediction, w) for w in worlds]
        summaries.append((min(scores), sum(scores) / len(scores), max(scores)))

    assert all(mn == 0 for mn, mean, mx in summaries)
    assert all(mean == 3.0 for mn, mean, mx in summaries)
    assert all(mx == 6 for mn, mean, mx in summaries)

    parity_prediction = tuple(parity4(x) for x in HOLDOUT)
    parity_scores = [score(parity_prediction, w) for w in worlds]

    threshold2_prediction = tuple(
        int(x.bit_count() >= 2) for x in HOLDOUT
    )
    threshold2_scores = [score(threshold2_prediction, w) for w in worlds]

    print("PASS observed-points =", len(OBSERVED))
    print("PASS unseen-points =", len(HOLDOUT))
    print("PASS consistent-worlds =", len(worlds))
    print("PASS distinct-holdout-labelings =", len(realized_holdouts))
    print("PASS every-deterministic-predictor-worstcase = 0/6")
    print("PASS every-deterministic-predictor-uniform-mean = 3/6")
    print("PASS every-deterministic-predictor-bestcase = 6/6")
    print(
        "parity predictor: min/mean/max =",
        f"{min(parity_scores)}/{sum(parity_scores)/len(parity_scores):.1f}/{max(parity_scores)}",
    )
    print(
        "threshold2 predictor: min/mean/max =",
        f"{min(threshold2_scores)}/{sum(threshold2_scores)/len(threshold2_scores):.1f}/{max(threshold2_scores)}",
    )
    print(
        "RESULT: TRAIN+AUDIT constrains transfer, but does not by itself "
        "identify a generalizing rule over an unrestricted Boolean world class."
    )


if __name__ == "__main__":
    main()
