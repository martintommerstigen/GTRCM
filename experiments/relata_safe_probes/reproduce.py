#!/usr/bin/env python3
"""Finite model audit: relative relata, nonfunctional comparison,
safe synchronization versus unsafe discrimination.
Python standard library only. No physical GEN claims.
"""
from collections import Counter, deque
from itertools import product

OLD = {
    "0": (0, 0, 2),
    "1": (1, 2, 2),
}
NEW = {
    "0": (0, 3, 0, 0, 4),
    "a": (1, 4, 4, 4, 4),
    "b": (2, 4, 4, 2, 4),
}
PROJECTION = {"0": "0", "a": "1", "b": "1"}
OLD_LIFT = {c: OLD[PROJECTION[c]] for c in "0ab"}


def follow(state, word, generators=NEW):
    for letter in word:
        state = generators[letter][state]
    return state


def compose(transform, generator):
    return tuple(generator[state] for state in transform)


def generated_monoid(generators, state_count):
    start = tuple(range(state_count))
    found = {start: ""}
    queue = deque([start])
    while queue:
        parent = queue.popleft()
        for letter, transformation in generators.items():
            child = compose(parent, transformation)
            if child not in found:
                found[child] = found[parent] + letter
                queue.append(child)
    return found


def joint_monoid():
    start = (tuple(range(5)), tuple(range(3)))
    found = {start: ""}
    queue = deque([start])
    while queue:
        left, right = queue.popleft()
        for letter in "0ab":
            next_pair = (
                compose(left, NEW[letter]),
                compose(right, OLD_LIFT[letter]),
            )
            if next_pair not in found:
                found[next_pair] = found[(left, right)] + letter
                queue.append(next_pair)
    return found


def shortest_words(left, right, max_length=7):
    first_distinguishing = None
    first_synchronizing = None
    for n in range(1, max_length + 1):
        for chars in product("0ab", repeat=n):
            word = "".join(chars)
            a, b = follow(left, word), follow(right, word)
            if first_distinguishing is None and (a == 4) != (b == 4):
                first_distinguishing = word
            if first_synchronizing is None and a == b != 4:
                first_synchronizing = word
        if first_distinguishing is not None and first_synchronizing is not None:
            return first_distinguishing, first_synchronizing
    raise AssertionError("Expected separating and synchronizing words")


def reachable_safe_beliefs(start=frozenset((1, 2))):
    queue = deque([start])
    found = {start: ""}
    while queue:
        belief = queue.popleft()
        for letter in "0ab":
            nxt = frozenset(NEW[letter][s] for s in belief)
            if 4 in nxt:
                continue
            if nxt not in found:
                found[nxt] = found[belief] + letter
                queue.append(nxt)
    return found


def accepted_word_counts(max_length):
    counts = [1, 0, 0, 0]
    result = []
    for _ in range(max_length + 1):
        result.append(sum(counts))
        next_counts = [0, 0, 0, 0]
        for state, count in enumerate(counts):
            for letter in "0ab":
                next_state = NEW[letter][state]
                if next_state != 4:
                    next_counts[next_state] += count
        counts = next_counts
    return result


def run_audit():
    old = generated_monoid(OLD, 3)
    new = generated_monoid(NEW, 5)
    both = joint_monoid()
    assert len(old) == 6, len(old)
    assert len(new) == 19, len(new)
    assert len(both) == 23, len(both)
    fibers = Counter(left for left, right in both)
    assert Counter(fibers.values()) == Counter({1: 18, 5: 1})

    # Formal difference: 0a is rejected from A and permitted from B.
    assert follow(1, "0a") == 4
    assert follow(2, "0a") == 1
    distinguish, synchronize = shortest_words(1, 2)
    assert distinguish == "0a", distinguish
    assert synchronize == "00", synchronize
    assert follow(1, "0b") == follow(2, "0b") == 2
    assert not any(follow(1, w) == follow(2, w) != 4 for w in "0ab")

    beliefs = reachable_safe_beliefs()
    assert len(beliefs) == 6, beliefs
    assert beliefs[frozenset((0,))] == "00"
    assert beliefs[frozenset((2,))] == "0b"
    assert accepted_word_counts(10) == [
        1, 3, 5, 10, 19, 37, 71, 137, 264, 509, 981,
    ]

    # Separate recoverable-refusal extension.
    # A complete 0a diagnostic costs c=1; rejection costs L=2 more.
    # A reserve of >=1 must remain afterward in both hypotheses.
    for initial in range(1, 9):
        safe = all(
            initial - 1 - (2 if follow(s, "0a") == 4 else 0) >= 1
            for s in (1, 2)
        )
        assert safe == (initial >= 4)

    return {
        "old_monoid": len(old),
        "new_monoid": len(new),
        "joint_monoid": len(both),
        "joint_fibers": dict(Counter(fibers.values())),
        "shortest_formal_distinguishing_word": distinguish,
        "shortest_safe_synchronizing_word": synchronize,
        "alternative_safe_synchronizing_word": "0b",
        "reachable_safe_beliefs": len(beliefs),
        "min_initial_reserve_for_recoverable_probe_c1_L2": 4,
        "accepted_word_counts_0_to_10": accepted_word_counts(10),
    }


if __name__ == "__main__":
    for key, value in run_audit().items():
        print(f"{key}: {value}")
