#!/usr/bin/env python3
"""Andreas G10: contradiction-driven individuation without a hidden answer catalog.

Goal
----
Start from a coarse relational model in which a source has one persistent
orientation across all observations:

    report = source_state XOR event_state.

When the history becomes inconsistent, do NOT immediately append an arbitrary
exception. Instead:

1. derive candidate refinements from *available provenance fields*;
2. keep multiple refinements alive when they explain the same contradiction;
3. choose a cross-combination probe where those refinements predict differently;
4. challenge the provisional winner on a second independent cross-combination;
5. only if both one-field refinements fail, compose the implicated fields into
   a joint individuation axis;
6. require the chosen refinement to predict a later observation on a different
   event before calling it reusable learning.

Negative control:
A per-observation trace_id refinement can fit any finite report history by
giving every observation its own source-state variable. It therefore does not
count as reusable representation learning unless it constrains a future trace.

REP/DEM only. The available provenance keys and the rule "refine by equality
classes of observed metadata" are architectural assumptions.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Iterable


# ---------------------------------------------------------------------------
# XOR constraint solver
# ---------------------------------------------------------------------------

class ParityDSU:
    """Union-find with XOR parity between nodes."""

    def __init__(self) -> None:
        self.parent: dict[tuple, tuple] = {}
        self.rank: dict[tuple, int] = {}
        self.parity: dict[tuple, int] = {}

    def _add(self, node: tuple) -> None:
        if node not in self.parent:
            self.parent[node] = node
            self.rank[node] = 0
            self.parity[node] = 0

    def find(self, node: tuple) -> tuple[tuple, int]:
        self._add(node)
        parent = self.parent[node]
        if parent == node:
            return node, 0
        root, up = self.find(parent)
        self.parity[node] ^= up
        self.parent[node] = root
        return self.parent[node], self.parity[node]

    def add_constraint(self, a: tuple, b: tuple, xor_value: int) -> bool:
        if xor_value not in (0, 1):
            raise ValueError("binary constraint required")

        ra, pa = self.find(a)
        rb, pb = self.find(b)

        if ra == rb:
            return (pa ^ pb) == xor_value

        root_xor = xor_value ^ pa ^ pb

        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
            self.parity[ra] = root_xor
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
            self.parity[rb] = root_xor
        else:
            self.parent[ra] = rb
            self.parity[ra] = root_xor
            self.rank[rb] += 1

        return True

    def relation(self, a: tuple, b: tuple) -> int | None:
        ra, pa = self.find(a)
        rb, pb = self.find(b)
        if ra != rb:
            return None
        return pa ^ pb


# ---------------------------------------------------------------------------
# Observations and refinements
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Row:
    source: str
    event: int
    context: int
    channel: int
    trace_id: str
    report: int


@dataclass(frozen=True)
class Refinement:
    """How source identity is individuated for prediction."""

    axes: tuple[str, ...]

    @property
    def name(self) -> str:
        if not self.axes:
            return "source"
        return "source×" + "×".join(self.axes)

    def source_group(self, row: Row) -> tuple:
        values = tuple(getattr(row, axis) for axis in self.axes)
        return ("source", row.source, *values)


@dataclass(frozen=True)
class Fit:
    refinement: Refinement
    consistent: bool
    dsu: ParityDSU | None
    source_groups: int

    def predict(self, row: Row) -> int | None:
        if not self.consistent or self.dsu is None:
            return None
        return self.dsu.relation(
            self.refinement.source_group(row),
            ("event", row.event),
        )


def fit(rows: Iterable[Row], refinement: Refinement) -> Fit:
    dsu = ParityDSU()
    groups: set[tuple] = set()

    for row in rows:
        group = refinement.source_group(row)
        groups.add(group)
        if not dsu.add_constraint(group, ("event", row.event), row.report):
            return Fit(
                refinement=refinement,
                consistent=False,
                dsu=None,
                source_groups=len(groups),
            )

    return Fit(
        refinement=refinement,
        consistent=True,
        dsu=dsu,
        source_groups=len(groups),
    )


# ---------------------------------------------------------------------------
# Hidden test harness
# ---------------------------------------------------------------------------

def hidden_feature(function: int, context: int, channel: int) -> int:
    """Four-bit truth table ordered 00,01,10,11."""
    index = 2 * context + channel
    return (function >> index) & 1


def hidden_report(
    *,
    source: str,
    event: int,
    context: int,
    channel: int,
    event_truth: tuple[int, ...],
    source_a_base: int,
    source_b_base: int,
    hidden_function: int,
) -> int:
    if source == "A":
        orientation = (
            source_a_base
            ^ hidden_feature(hidden_function, context, channel)
        )
    elif source == "B":
        orientation = source_b_base
    else:
        raise ValueError("unknown source")

    return event_truth[event] ^ orientation


def make_training_history(
    *,
    event_truth: tuple[int, ...],
    source_a_base: int,
    source_b_base: int,
    hidden_function: int,
) -> list[Row]:
    """Only diagonal context/channel combinations are initially observed.

    context == channel means several different refinements are observationally
    equivalent in the initial history.
    """
    rows: list[Row] = []
    trace = 0

    # A and B both observe events 0 and 1 in both diagonal regimes.
    for context in (0, 1):
        channel = context
        for source in ("A", "B"):
            for event in (0, 1):
                rows.append(
                    Row(
                        source=source,
                        event=event,
                        context=context,
                        channel=channel,
                        trace_id=f"train-{trace}",
                        report=hidden_report(
                            source=source,
                            event=event,
                            context=context,
                            channel=channel,
                            event_truth=event_truth,
                            source_a_base=source_a_base,
                            source_b_base=source_b_base,
                            hidden_function=hidden_function,
                        ),
                    )
                )
                trace += 1

    # B provides a stable relational bridge to later query events.
    for event in (2, 3):
        for context in (0, 1):
            channel = context
            rows.append(
                Row(
                    source="B",
                    event=event,
                    context=context,
                    channel=channel,
                    trace_id=f"train-{trace}",
                    report=hidden_report(
                        source="B",
                        event=event,
                        context=context,
                        channel=channel,
                        event_truth=event_truth,
                        source_a_base=source_a_base,
                        source_b_base=source_b_base,
                        hidden_function=hidden_function,
                    ),
                )
            )
            trace += 1

    return rows


def query_row(
    *,
    event: int,
    context: int,
    channel: int,
    trace_id: str,
    event_truth: tuple[int, ...],
    source_a_base: int,
    source_b_base: int,
    hidden_function: int,
) -> Row:
    return Row(
        source="A",
        event=event,
        context=context,
        channel=channel,
        trace_id=trace_id,
        report=hidden_report(
            source="A",
            event=event,
            context=context,
            channel=channel,
            event_truth=event_truth,
            source_a_base=source_a_base,
            source_b_base=source_b_base,
            hidden_function=hidden_function,
        ),
    )


# ---------------------------------------------------------------------------
# Contradiction-driven representation growth
# ---------------------------------------------------------------------------

BASE = Refinement(())
CONTEXT = Refinement(("context",))
CHANNEL = Refinement(("channel",))
TRACE = Refinement(("trace_id",))
JOINT = Refinement(("context", "channel"))


def eligible_hidden_functions() -> tuple[int, ...]:
    """Functions that force a contradiction in the base source-only model.

    Training only observes (context,channel) = (0,0) and (1,1).
    We require different hidden source orientations on those two points.
    """
    return tuple(
        function
        for function in range(16)
        if hidden_feature(function, 0, 0)
        != hidden_feature(function, 1, 1)
    )


def is_context_only(function: int) -> bool:
    return (
        hidden_feature(function, 0, 0)
        == hidden_feature(function, 0, 1)
        and hidden_feature(function, 1, 0)
        == hidden_feature(function, 1, 1)
    )


def is_channel_only(function: int) -> bool:
    return (
        hidden_feature(function, 0, 0)
        == hidden_feature(function, 1, 0)
        and hidden_feature(function, 0, 1)
        == hidden_feature(function, 1, 1)
    )


def choose_disagreement_probe(
    history: list[Row],
    candidates: tuple[Refinement, ...],
    pool: tuple[Row, ...],
) -> Row | None:
    """Choose the first probe on which live reusable candidates disagree.

    A candidate that cannot predict the probe (None) is not allowed to create
    fake disagreement. It remains possible but contributes no reusable
    predictive constraint at that point.
    """
    live = [fit(history, r) for r in candidates]
    live = [m for m in live if m.consistent]

    for probe in pool:
        predictions = {
            model.predict(probe)
            for model in live
            if model.predict(probe) is not None
        }
        if predictions == {0, 1}:
            return probe

    return None


def reusable_candidates(
    history: list[Row],
    candidates: tuple[Refinement, ...],
    validation_probe: Row,
) -> tuple[Refinement, ...]:
    """Consistent models that make an actual prediction on a new trace."""
    out = []
    for candidate in candidates:
        model = fit(history, candidate)
        if model.consistent and model.predict(validation_probe) is not None:
            out.append(candidate)
    return tuple(out)


def run_one_hidden_world(
    *,
    event_truth: tuple[int, ...],
    source_a_base: int,
    source_b_base: int,
    hidden_function: int,
) -> dict:
    history = make_training_history(
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )

    # Initial coarse individuation fails.
    assert not fit(history, BASE).consistent

    # Contradiction generates one-field refinements from available provenance.
    assert fit(history, CONTEXT).consistent
    assert fit(history, CHANNEL).consistent

    # The per-observation exception refinement also fits, but has no
    # predictive relation to a never-before-seen trace ID.
    assert fit(history, TRACE).consistent

    # Candidate probe pool contains the two off-diagonal combinations.
    q01 = query_row(
        event=2,
        context=0,
        channel=1,
        trace_id="q01",
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )
    q10 = query_row(
        event=2,
        context=1,
        channel=0,
        trace_id="q10",
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )

    chosen = choose_disagreement_probe(
        history,
        (CONTEXT, CHANNEL, TRACE),
        (q01, q10),
    )
    assert chosen == q01

    context_before = fit(history, CONTEXT).predict(q01)
    channel_before = fit(history, CHANNEL).predict(q01)
    trace_before = fit(history, TRACE).predict(q01)

    assert context_before in (0, 1)
    assert channel_before in (0, 1)
    assert context_before != channel_before
    assert trace_before is None

    # First cross probe selects a provisional one-field winner.
    history_after_q1 = history + [q01]
    single_after_q1 = tuple(
        candidate
        for candidate in (CONTEXT, CHANNEL)
        if fit(history_after_q1, candidate).consistent
    )
    assert len(single_after_q1) == 1
    provisional = single_after_q1[0]

    # IMPORTANT: do not canonize after the same probe that selected it.
    # Challenge on the other unused cross combination.
    provisional_prediction_q2 = fit(
        history_after_q1,
        provisional,
    ).predict(q10)
    assert provisional_prediction_q2 in (0, 1)

    history_after_q2 = history_after_q1 + [q10]
    surviving_single = tuple(
        candidate
        for candidate in (CONTEXT, CHANNEL)
        if fit(history_after_q2, candidate).consistent
    )

    hidden_is_single = is_context_only(hidden_function) or is_channel_only(
        hidden_function
    )

    if hidden_is_single:
        assert len(surviving_single) == 1
        selected = surviving_single[0]
        grew_joint = False
    else:
        # Both one-field refinements have now been falsified by the combined
        # history. Representation grows by composing exactly the axes that
        # were implicated by the failed alternatives.
        assert surviving_single == ()
        assert fit(history_after_q2, JOINT).consistent
        selected = JOINT
        grew_joint = True

    # Independent event transfer: selected representation must constrain a
    # later trace on a different event, not merely refit the contradiction.
    validation = query_row(
        event=3,
        context=0,
        channel=1,
        trace_id="validation-new-event",
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )

    selected_model = fit(history_after_q2, selected)
    selected_prediction = selected_model.predict(validation)
    assert selected_prediction == validation.report

    # Singleton trace refinement remains consistent, but cannot predict the
    # new trace. It is a fit-only exception model, not reusable learning.
    trace_model = fit(history_after_q2, TRACE)
    assert trace_model.consistent
    assert trace_model.predict(validation) is None

    return {
        "hidden_function": hidden_function,
        "hidden_is_single": hidden_is_single,
        "provisional": provisional.name,
        "selected": selected.name,
        "grew_joint": grew_joint,
        "validation_prediction": selected_prediction,
    }


def exhaustive_hidden_world_check() -> dict:
    functions = eligible_hidden_functions()
    assert len(functions) == 8

    single_functions = [
        f for f in functions if is_context_only(f) or is_channel_only(f)
    ]
    interaction_functions = [
        f for f in functions if f not in single_functions
    ]
    assert len(single_functions) == 4
    assert len(interaction_functions) == 4

    runs = 0
    single_runs = 0
    joint_runs = 0

    for hidden_function in functions:
        for event_truth in product((0, 1), repeat=4):
            for source_a_base, source_b_base in product((0, 1), repeat=2):
                result = run_one_hidden_world(
                    event_truth=tuple(event_truth),
                    source_a_base=source_a_base,
                    source_b_base=source_b_base,
                    hidden_function=hidden_function,
                )
                runs += 1
                if result["grew_joint"]:
                    joint_runs += 1
                else:
                    single_runs += 1

    # 8 functions * 16 event truth assignments * 4 source-base assignments.
    assert runs == 512
    assert single_runs == 256
    assert joint_runs == 256

    return {
        "runs": runs,
        "single_runs": single_runs,
        "joint_runs": joint_runs,
    }


def decline_control() -> None:
    """If the independent challenge is refused, provisional != learned."""
    event_truth = (0, 1, 1, 0)
    source_a_base = 0
    source_b_base = 1
    hidden_function = 0b0011  # context-only under our bit ordering

    history = make_training_history(
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )

    q01 = query_row(
        event=2,
        context=0,
        channel=1,
        trace_id="decline-q01",
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )
    q10 = query_row(
        event=2,
        context=1,
        channel=0,
        trace_id="decline-q10",
        event_truth=event_truth,
        source_a_base=source_a_base,
        source_b_base=source_b_base,
        hidden_function=hidden_function,
    )

    after_q1 = history + [q01]
    survivor = tuple(
        r for r in (CONTEXT, CHANNEL) if fit(after_q1, r).consistent
    )
    assert len(survivor) == 1

    # q10 is declined: no row is inserted.
    after_decline = list(after_q1)
    assert after_decline == after_q1

    # The candidate is still only provisional because it has not survived
    # an independent off-diagonal challenge.
    assert fit(after_decline, survivor[0]).consistent
    assert fit(after_decline, survivor[0]).predict(q10) in (0, 1)


def singleton_vacuity_check() -> int:
    """Any finite report pattern is consistent after one group per trace."""
    skeleton = (
        ("A", 0),
        ("A", 0),
        ("A", 1),
        ("B", 0),
        ("B", 1),
        ("B", 1),
        ("A", 2),
        ("B", 2),
    )

    checked = 0
    for reports in product((0, 1), repeat=len(skeleton)):
        rows = []
        for i, ((source, event), report_value) in enumerate(
            zip(skeleton, reports)
        ):
            rows.append(
                Row(
                    source=source,
                    event=event,
                    context=i % 2,
                    channel=(i // 2) % 2,
                    trace_id=f"unique-{i}",
                    report=report_value,
                )
            )

        assert fit(rows, TRACE).consistent
        checked += 1

    assert checked == 256
    return checked


def main() -> None:
    stats = exhaustive_hidden_world_check()
    decline_control()
    arbitrary = singleton_vacuity_check()

    print(
        "PASS exhaustive hidden worlds =",
        stats["runs"],
        "(8 contextual laws x 16 event states x 4 source bases)",
    )
    print(
        "PASS one-field reusable representation sufficient in",
        stats["single_runs"],
        "runs",
    )
    print(
        "PASS contradiction-driven joint individuation required in",
        stats["joint_runs"],
        "runs",
    )
    print(
        "PASS selected representation predicts independent later event in all runs"
    )
    print(
        "PASS declined independent challenge leaves provisional candidate uncanonized"
    )
    print(
        "PASS singleton trace refinement fits all",
        arbitrary,
        "arbitrary finite report histories",
    )
    print(
        "PASS singleton trace refinement predicts new trace = unresolved, not learned"
    )
    print(
        "RESULT: contradiction can generate a new operational individuation axis, "
        "but unconstrained individuation trivializes falsification. Reusable "
        "learning requires a new distinction to constrain at least one later "
        "or counterfactual relation beyond the observation that created it."
    )


if __name__ == "__main__":
    main()
