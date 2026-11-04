#!/usr/bin/env python3
"""Andreas G25: active temporal inquiry over explanation sets.

Builds on G23.

For K4 and an explicitly assumed temporal audit-error budget t=1, Core has
eight possible full relational-drift patterns (the K4 cut space modulo global
node-flip gauge).

At each step Core sees only the reports already obtained. For every available
unaudited pair e it simulates both possible next reports and counts the
surviving G23 explanation candidates:

    Q_t(history + e=0)
    Q_t(history + e=1)

It chooses the edge minimizing, lexicographically:

    max(|Q0|,|Q1|),
    |Q0|+|Q1|,
    edge.

No hidden true drift or hidden audit-error position enters query selection.

The investigation includes:
1. all 56 worlds that actually obey budget<=1;
2. all 120 worlds with exactly two bad audits, violating the model;
3. every possible one-edge permanent refusal under valid worlds;
4. a silence no-go: if silence changes no planning state, deterministic Core
   asks the same first edge forever;
5. a non-semantic remedy: temporary unresponsive/cooldown state changes query
   scheduling without fabricating a report or permanent refusal.

REP/DEM/NEG only. Query objective and error budget are architectural choices.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import combinations


Edge = tuple[int, int]
EDGES: tuple[Edge, ...] = tuple(combinations(range(4), 2))


def cut_space() -> tuple[int, ...]:
    values = set()
    for subset in range(1 << 4):
        q = 0
        for i, (u, v) in enumerate(EDGES):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                q |= 1 << i
        values.add(q)
    out = tuple(sorted(values))
    assert len(out) == 8
    return out


CUTS = cut_space()


def explanations(
    observed: dict[Edge, int],
    budget: int,
) -> tuple[int, ...]:
    out = []
    for q in CUTS:
        mismatches = 0
        for edge, report in observed.items():
            i = EDGES.index(edge)
            prediction = (q >> i) & 1
            if prediction != report:
                mismatches += 1
        if mismatches <= budget:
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
    worst: int
    total: int


def choose_edge(
    observed: dict[Edge, int],
    budget: int,
    *,
    forbidden: frozenset[Edge] = frozenset(),
    cooldown: frozenset[Edge] = frozenset(),
) -> Choice | None:
    choices = []

    for edge in EDGES:
        if edge in observed or edge in forbidden or edge in cooldown:
            continue

        h0 = dict(observed)
        h0[edge] = 0
        h1 = dict(observed)
        h1[edge] = 1

        c0 = len(explanations(h0, budget))
        c1 = len(explanations(h1, budget))

        choices.append(
            Choice(
                edge=edge,
                count0=c0,
                count1=c1,
                worst=max(c0, c1),
                total=c0 + c1,
            )
        )

    if not choices:
        return None

    return min(
        choices,
        key=lambda c: (c.worst, c.total, c.edge),
    )


def error_mask(edges: tuple[Edge, ...]) -> int:
    value = 0
    for edge in edges:
        value |= 1 << EDGES.index(edge)
    return value


def report_for_world(
    true_q: int,
    bad_edges: tuple[Edge, ...],
    edge: Edge,
) -> int:
    i = EDGES.index(edge)
    qbit = (true_q >> i) & 1
    bad = int(edge in bad_edges)
    return qbit ^ bad


@dataclass
class Run:
    true_q: int
    bad_edges: tuple[Edge, ...]
    observed: dict[Edge, int]
    queries: list[Choice]
    final_candidates: tuple[int, ...]
    final_state: str

    @property
    def correct_unique(self) -> bool:
        return (
            len(self.final_candidates) == 1
            and self.final_candidates[0] == self.true_q
        )

    @property
    def wrong_unique(self) -> bool:
        return (
            len(self.final_candidates) == 1
            and self.final_candidates[0] != self.true_q
        )


def run_world(
    true_q: int,
    bad_edges: tuple[Edge, ...],
    *,
    budget: int = 1,
    forbidden: frozenset[Edge] = frozenset(),
) -> Run:
    observed: dict[Edge, int] = {}
    queries: list[Choice] = []

    while True:
        candidates = explanations(observed, budget)
        current_state = state(candidates)

        if current_state != "AMBIGUOUS":
            return Run(
                true_q=true_q,
                bad_edges=bad_edges,
                observed=observed,
                queries=queries,
                final_candidates=candidates,
                final_state=current_state,
            )

        choice = choose_edge(
            observed,
            budget,
            forbidden=forbidden,
        )
        if choice is None:
            return Run(
                true_q=true_q,
                bad_edges=bad_edges,
                observed=observed,
                queries=queries,
                final_candidates=candidates,
                final_state=current_state,
            )

        queries.append(choice)
        observed[choice.edge] = report_for_world(
            true_q,
            bad_edges,
            choice.edge,
        )


def valid_budget_worlds_check() -> dict:
    runs: list[Run] = []

    error_patterns = [()]
    error_patterns.extend((edge,) for edge in EDGES)
    assert len(error_patterns) == 7

    for true_q in CUTS:
        for bad_edges in error_patterns:
            run = run_world(true_q, bad_edges)
            runs.append(run)

            # Model premise is true, so Core must never contradict and must
            # end on the actual relational drift.
            assert run.final_state in ("ZERO_ONLY", "UNIQUE_NONZERO")
            assert run.correct_unique
            assert len(run.queries) <= 6

    assert len(runs) == 56

    query_hist = Counter(len(run.queries) for run in runs)
    state_hist = Counter(run.final_state for run in runs)

    return {
        "worlds": len(runs),
        "query_histogram": dict(sorted(query_hist.items())),
        "state_histogram": dict(sorted(state_hist.items())),
        "max_queries": max(query_hist),
        "mean_queries": sum(len(run.queries) for run in runs) / len(runs),
    }


def two_error_violation_check() -> dict:
    runs = []

    for true_q in CUTS:
        for bad_edges in combinations(EDGES, 2):
            runs.append(run_world(true_q, tuple(bad_edges)))

    assert len(runs) == 8 * 15 == 120

    outcome = Counter(run.final_state for run in runs)
    correct_unique = sum(run.correct_unique for run in runs)
    wrong_unique = sum(run.wrong_unique for run in runs)
    ambiguous = sum(run.final_state == "AMBIGUOUS" for run in runs)
    contradiction = sum(run.final_state == "CONTRADICTION" for run in runs)

    # Budget violation must be able to create false confidence; preserve this
    # rather than "fixing" it away.
    assert wrong_unique > 0

    return {
        "worlds": len(runs),
        "outcomes": dict(sorted(outcome.items())),
        "correct_unique": correct_unique,
        "wrong_unique": wrong_unique,
        "ambiguous": ambiguous,
        "contradiction": contradiction,
        "query_histogram": dict(sorted(Counter(len(r.queries) for r in runs).items())),
    }


def one_permanent_refusal_check() -> dict:
    error_patterns = [()]
    error_patterns.extend((edge,) for edge in EDGES)

    outcome = Counter()
    correct = 0
    unresolved = 0
    wrong = 0
    checked = 0

    for forbidden_edge in EDGES:
        forbidden = frozenset({forbidden_edge})

        for true_q in CUTS:
            for bad_edges in error_patterns:
                run = run_world(
                    true_q,
                    bad_edges,
                    forbidden=forbidden,
                )
                checked += 1
                outcome[run.final_state] += 1

                if run.correct_unique:
                    correct += 1
                elif run.wrong_unique:
                    wrong += 1
                else:
                    unresolved += 1

                # Under a true <=1 audit-error world and a missing pair, Core
                # must never become uniquely wrong.
                assert not run.wrong_unique

    assert checked == 6 * 56

    return {
        "checked": checked,
        "outcomes": dict(sorted(outcome.items())),
        "correct_unique": correct,
        "unresolved": unresolved,
        "wrong_unique": wrong,
    }


def silence_loop_no_go() -> dict:
    observed: dict[Edge, int] = {}

    first = choose_edge(observed, 1)
    assert first is not None

    # Silence means: no report, no refusal, no other planning state.
    second = choose_edge(observed, 1)
    third = choose_edge(observed, 1)

    assert second == first
    assert third == first

    # A separate scheduling-only "unresponsive/cooldown" trace changes the
    # next query without claiming the edge is physically forbidden.
    cooldown = frozenset({first.edge})
    alternate = choose_edge(observed, 1, cooldown=cooldown)
    assert alternate is not None
    assert alternate.edge != first.edge

    # Once cooldown expires and no other evidence exists, the first edge again
    # becomes the deterministic optimum.
    after_cooldown = choose_edge(observed, 1)
    assert after_cooldown == first

    return {
        "first_edge": first.edge,
        "repeats_without_state_change": True,
        "alternate_under_temporary_cooldown": alternate.edge,
        "returns_after_cooldown": after_cooldown.edge,
    }


def query_policy_truth_independence_check() -> dict:
    """Same observed history => same next query in all hidden worlds."""
    histories: dict[tuple[tuple[Edge, int], ...], Edge | None] = {}
    checked = 0

    error_patterns = [()]
    error_patterns.extend((edge,) for edge in EDGES)

    for true_q in CUTS:
        for bad_edges in error_patterns:
            run = run_world(true_q, bad_edges)

            observed: dict[Edge, int] = {}
            for choice in run.queries:
                key = tuple(sorted(observed.items()))
                proposed = choose_edge(observed, 1)
                edge = None if proposed is None else proposed.edge

                if key in histories:
                    assert histories[key] == edge
                else:
                    histories[key] = edge

                observed[choice.edge] = report_for_world(
                    true_q,
                    bad_edges,
                    choice.edge,
                )
                checked += 1

    return {
        "decision_instances_checked": checked,
        "distinct_observed_histories": len(histories),
    }


def main() -> None:
    valid = valid_budget_worlds_check()
    violated = two_error_violation_check()
    refusal = one_permanent_refusal_check()
    silence = silence_loop_no_go()
    independence = query_policy_truth_independence_check()

    print("PASS valid budget<=1 hidden worlds =", valid)
    print("PASS exact-two budget-violation worlds =", violated)
    print("PASS one permanent refusal across valid worlds =", refusal)
    print("PASS silence scheduling no-go =", silence)
    print("PASS policy hidden-truth independence =", independence)
    print(
        "RESULT: explanation-set inquiry can choose temporal audits without a "
        "truth oracle and resolves every four-node world that actually obeys "
        "budget<=1 when all pairs remain available. But the same policy can "
        "become uniquely wrong when the budget premise is violated. A permanent "
        "refusal preserves uncertainty rather than fabricating a report. Pure "
        "silence is a different problem: if it changes no scheduling state, a "
        "deterministic planner repeats the same request forever, so unresponsive "
        "must be represented separately from both refusal and observation."
    )


if __name__ == "__main__":
    main()
