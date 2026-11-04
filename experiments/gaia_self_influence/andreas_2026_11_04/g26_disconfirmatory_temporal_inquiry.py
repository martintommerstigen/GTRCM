#!/usr/bin/env python3
"""Andreas G26: uniqueness triggers challenge, not closure.

G25 showed a self-sealing failure:
with K4 and assumed temporal audit-error budget t=1, a greedy Core that stops
at the first unique explanation becomes uniquely wrong in 112/120 worlds with
two actual bad audits.

G26 compares three epistemic stages:

EARLY
    Stop at first non-AMBIGUOUS explanation state.

EXHAUST
    Treat uniqueness as provisional and audit every still-available K4 edge,
    unless the model already becomes CONTRADICTION.

PREMISE_CHALLENGE
    After physical evidence is exhausted, recompute the same observations
    under budget t+1. This adds no evidence. It only tests whether uniqueness
    depends sharply on the chosen budget premise.

For worlds that truly obey t<=1, exhausting audits must preserve the correct
candidate. For worlds violating the budget with exactly two errors, extra
physical challenge should expose some contradictions but cannot expose all:
K4 has genuine one-error/two-error syndrome aliasing from G18/G19.

REP/DEM/NEG only.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import combinations


Edge = tuple[int, int]
EDGES: tuple[Edge, ...] = tuple(combinations(range(4), 2))


def cut_space() -> tuple[int, ...]:
    out = set()
    for subset in range(16):
        q = 0
        for i, (u, v) in enumerate(EDGES):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                q |= 1 << i
        out.add(q)
    result = tuple(sorted(out))
    assert len(result) == 8
    return result


CUTS = cut_space()


def explanations(observed: dict[Edge, int], budget: int) -> tuple[int, ...]:
    out = []
    for q in CUTS:
        errors = 0
        for edge, report in observed.items():
            bit = (q >> EDGES.index(edge)) & 1
            errors += bit != report
        if errors <= budget:
            out.append(q)
    return tuple(out)


def state(candidates: tuple[int, ...]) -> str:
    if not candidates:
        return "CONTRADICTION"
    if candidates == (0,):
        return "ZERO_ONLY"
    if len(candidates) == 1:
        return "UNIQUE_NONZERO"
    return "AMBIGUOUS"


@dataclass(frozen=True)
class Choice:
    edge: Edge
    count0: int
    count1: int


def choose_edge(
    observed: dict[Edge, int],
    budget: int,
) -> Choice | None:
    choices = []
    for edge in EDGES:
        if edge in observed:
            continue
        h0 = dict(observed)
        h0[edge] = 0
        h1 = dict(observed)
        h1[edge] = 1
        c0 = len(explanations(h0, budget))
        c1 = len(explanations(h1, budget))
        choices.append((max(c0, c1), c0 + c1, edge, c0, c1))

    if not choices:
        return None
    _, _, edge, c0, c1 = min(choices)
    return Choice(edge=edge, count0=c0, count1=c1)


def report(true_q: int, bad_edges: tuple[Edge, ...], edge: Edge) -> int:
    bit = (true_q >> EDGES.index(edge)) & 1
    return bit ^ int(edge in bad_edges)


@dataclass
class Run:
    true_q: int
    bad_edges: tuple[Edge, ...]
    early_observed: dict[Edge, int]
    full_observed: dict[Edge, int]
    early_candidates: tuple[int, ...]
    full_t1_candidates: tuple[int, ...]
    full_t2_candidates: tuple[int, ...]

    @property
    def early_state(self) -> str:
        return state(self.early_candidates)

    @property
    def full_t1_state(self) -> str:
        return state(self.full_t1_candidates)

    @property
    def full_t2_state(self) -> str:
        return state(self.full_t2_candidates)


def run(true_q: int, bad_edges: tuple[Edge, ...]) -> Run:
    observed: dict[Edge, int] = {}
    early_snapshot: dict[Edge, int] | None = None
    early_candidates: tuple[int, ...] | None = None

    while len(observed) < len(EDGES):
        current = explanations(observed, 1)
        if early_snapshot is None and state(current) != "AMBIGUOUS":
            early_snapshot = dict(observed)
            early_candidates = current

        # Even after uniqueness, continue disconfirmatory physical auditing.
        if state(current) == "CONTRADICTION":
            break

        choice = choose_edge(observed, 1)
        if choice is None:
            break

        observed[choice.edge] = report(true_q, bad_edges, choice.edge)

    current = explanations(observed, 1)
    if early_snapshot is None and state(current) != "AMBIGUOUS":
        early_snapshot = dict(observed)
        early_candidates = current

    assert early_snapshot is not None
    assert early_candidates is not None

    return Run(
        true_q=true_q,
        bad_edges=bad_edges,
        early_observed=early_snapshot,
        full_observed=dict(observed),
        early_candidates=early_candidates,
        full_t1_candidates=explanations(observed, 1),
        full_t2_candidates=explanations(observed, 2),
    )


def valid_worlds_check() -> dict:
    error_patterns = [()]
    error_patterns.extend((edge,) for edge in EDGES)

    runs = [
        run(q, tuple(errors))
        for q in CUTS
        for errors in error_patterns
    ]
    assert len(runs) == 56

    for r in runs:
        assert len(r.full_observed) == 6
        assert len(r.full_t1_candidates) == 1
        assert r.full_t1_candidates[0] == r.true_q

    early_queries = Counter(len(r.early_observed) for r in runs)
    full_queries = Counter(len(r.full_observed) for r in runs)
    budget2_counts = Counter(len(r.full_t2_candidates) for r in runs)
    budget2_states = Counter(r.full_t2_state for r in runs)

    # No-error worlds remain unique under t=2 because K4 code distance is 3.
    # Single-error worlds become ambiguous when t is relaxed to 2.
    robust_to_t2 = sum(
        len(r.full_t2_candidates) == 1
        and r.full_t2_candidates[0] == r.true_q
        for r in runs
    )
    premise_sensitive = len(runs) - robust_to_t2

    assert robust_to_t2 == 8
    assert premise_sensitive == 48

    return {
        "worlds": len(runs),
        "early_query_histogram": dict(sorted(early_queries.items())),
        "full_query_histogram": dict(sorted(full_queries.items())),
        "budget2_candidate_count_histogram": dict(sorted(budget2_counts.items())),
        "budget2_state_histogram": dict(sorted(budget2_states.items())),
        "robust_unique_through_budget2": robust_to_t2,
        "unique_at_t1_but_premise_sensitive_at_t2": premise_sensitive,
    }


def two_error_worlds_check() -> dict:
    runs = [
        run(q, tuple(errors))
        for q in CUTS
        for errors in combinations(EDGES, 2)
    ]
    assert len(runs) == 120

    early_wrong = sum(
        len(r.early_candidates) == 1
        and r.early_candidates[0] != r.true_q
        for r in runs
    )
    early_correct = sum(
        len(r.early_candidates) == 1
        and r.early_candidates[0] == r.true_q
        for r in runs
    )

    full_t1_states = Counter(r.full_t1_state for r in runs)
    full_t1_wrong = sum(
        len(r.full_t1_candidates) == 1
        and r.full_t1_candidates[0] != r.true_q
        for r in runs
    )
    full_t1_correct = sum(
        len(r.full_t1_candidates) == 1
        and r.full_t1_candidates[0] == r.true_q
        for r in runs
    )
    full_t1_contradiction = sum(
        r.full_t1_state == "CONTRADICTION"
        for r in runs
    )

    full_t2_states = Counter(r.full_t2_state for r in runs)
    full_t2_contains_truth = sum(
        r.true_q in r.full_t2_candidates
        for r in runs
    )
    full_t2_unique = sum(
        len(r.full_t2_candidates) == 1
        for r in runs
    )

    # G25 numbers are intentionally recovered at the early stage.
    assert early_wrong == 112
    assert early_correct == 8

    # Exhaustive K4 evidence catches the two-error-only syndrome class but
    # cannot distinguish all common one/two-error syndrome aliases.
    assert full_t1_wrong == 96
    assert full_t1_correct == 0
    assert full_t1_contradiction == 24

    # Relaxing to the true budget keeps the actual q alive in every case,
    # but K4 cannot uniquely correct t=2.
    assert full_t2_contains_truth == 120
    assert full_t2_unique == 0
    assert full_t2_states == Counter({"AMBIGUOUS": 120})

    return {
        "worlds": len(runs),
        "early_wrong_unique": early_wrong,
        "early_correct_unique": early_correct,
        "after_full_audit_t1_states": dict(sorted(full_t1_states.items())),
        "after_full_audit_t1_wrong_unique": full_t1_wrong,
        "after_full_audit_t1_correct_unique": full_t1_correct,
        "after_full_audit_t1_contradiction": full_t1_contradiction,
        "after_budget2_challenge_states": dict(sorted(full_t2_states.items())),
        "budget2_contains_true_q": full_t2_contains_truth,
        "budget2_unique": full_t2_unique,
    }


def one_extra_challenge_effect_check() -> dict:
    """Measure only the worlds where early uniqueness occurred after 5 audits."""
    valid_errors = [()]
    valid_errors.extend((edge,) for edge in EDGES)

    valid_runs = [run(q, tuple(e)) for q in CUTS for e in valid_errors]
    invalid_runs = [run(q, tuple(e)) for q in CUTS for e in combinations(EDGES, 2)]

    valid_five = [r for r in valid_runs if len(r.early_observed) == 5]
    invalid_five = [r for r in invalid_runs if len(r.early_observed) == 5]

    assert len(valid_five) == 24
    assert len(invalid_five) == 56

    valid_changed_state = sum(r.early_state != r.full_t1_state for r in valid_five)
    invalid_changed_state = sum(r.early_state != r.full_t1_state for r in invalid_five)
    invalid_became_contradiction = sum(
        r.full_t1_state == "CONTRADICTION"
        for r in invalid_five
    )

    assert valid_changed_state == 0
    assert invalid_changed_state > 0

    return {
        "valid_early_unique_at_5": len(valid_five),
        "valid_changed_after_last_edge": valid_changed_state,
        "two_error_early_unique_at_5": len(invalid_five),
        "two_error_changed_after_last_edge": invalid_changed_state,
        "two_error_became_contradiction_after_last_edge": invalid_became_contradiction,
    }


def main() -> None:
    valid = valid_worlds_check()
    invalid = two_error_worlds_check()
    challenge = one_extra_challenge_effect_check()

    print("PASS valid budget<=1 worlds =", valid)
    print("PASS exact-two budget-violation worlds =", invalid)
    print("PASS one-extra-challenge effect =", challenge)
    print(
        "RESULT: post-uniqueness physical challenge helps but cannot remove a "
        "wrong error-budget premise. In valid worlds, exhausting all six K4 "
        "audits preserves the correct unique drift. In two-error worlds, full "
        "auditing converts 24 cases to CONTRADICTION and reduces wrong unique "
        "claims from 112 to 96, but 96 aliases remain. Recomputing the same "
        "full evidence under budget2 makes all 120 ambiguous while retaining "
        "the true drift. Therefore Core needs both disconfirmatory continuation "
        "and premise-sensitivity reporting; neither is a substitute for new "
        "physical access or a justified error-process model."
    )


if __name__ == "__main__":
    main()
