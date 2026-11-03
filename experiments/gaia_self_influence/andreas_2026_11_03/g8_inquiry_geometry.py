#!/usr/bin/env python3
"""Andreas G8: inquiry geometry for a provenance-preserving binary Core.

This module operationalizes the source-truth gauge result.

Latent variables
----------------
source orientation s_i in {0,1}
event value       t_j in {0,1}
observed report   r_ij = s_i XOR t_j

The Core does NOT receive s_i or t_j. It only receives report constraints.

Before asking a new source-event question, the Core can classify the probe:

- BRIDGE:
  source and event are in different relational components.
  Any consistent answer joins components and halves the number of latent
  assignments.

- CYCLE_TEST:
  source and event are already connected.
  The current history predicts exactly one report. Matching it adds no new
  latent discrimination; contradicting it falsifies the current fixed-
  orientation model/history combination.

An explicit anchor t_j=value is modeled as a constraint to a special GROUND
node fixed by convention to 0:

- GAUGE_BREAK:
  the event component is not yet anchored; a valid anchor removes one free
  component bit.

- ANCHOR_CHECK:
  the component is already anchored; a new anchor can only confirm or
  contradict the existing absolute orientation.

A decline changes no constraint.

REP/DEM only. Real sources need authentication, cost, nonbinary uncertainty,
changing reliability, and independent physical provenance.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ProbeKind(str, Enum):
    BRIDGE = "BRIDGE"
    CYCLE_TEST = "CYCLE_TEST"
    GAUGE_BREAK = "GAUGE_BREAK"
    ANCHOR_CHECK = "ANCHOR_CHECK"


@dataclass(frozen=True)
class Probe:
    kind: ProbeKind
    source: int | None = None
    event: int | None = None
    predicted: int | None = None


@dataclass(frozen=True)
class Outcome:
    accepted: bool
    contradiction: bool
    changed_solution_count: bool
    before_solutions: int
    after_solutions: int
    reason: str


class ParityDSU:
    """Disjoint set with XOR parity: parity[x] = value(x) XOR value(parent[x])."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.parity = [0] * n

    def find(self, x: int) -> tuple[int, int]:
        if self.parent[x] == x:
            return x, 0
        root, up = self.find(self.parent[x])
        self.parity[x] ^= up
        self.parent[x] = root
        return self.parent[x], self.parity[x]

    def relation(self, a: int, b: int) -> int | None:
        ra, pa = self.find(a)
        rb, pb = self.find(b)
        if ra != rb:
            return None
        return pa ^ pb

    def add_constraint(self, a: int, b: int, xor_value: int) -> tuple[bool, bool]:
        """Return (accepted, merged_components). No mutation on contradiction."""
        if xor_value not in (0, 1):
            raise ValueError("binary xor_value required")

        ra, pa = self.find(a)
        rb, pb = self.find(b)

        if ra == rb:
            return ((pa ^ pb) == xor_value, False)

        root_xor = xor_value ^ pa ^ pb  # value(ra) XOR value(rb)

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

        return True, True


class InquiryCore:
    def __init__(self, sources: int, events: int):
        if sources <= 0 or events <= 0:
            raise ValueError("positive source/event counts required")
        self.sources = sources
        self.events = events
        self.ground = sources + events
        self.dsu = ParityDSU(self.ground + 1)
        self.journal: list[dict] = []

    def source_node(self, source: int) -> int:
        if not 0 <= source < self.sources:
            raise ValueError("source out of range")
        return source

    def event_node(self, event: int) -> int:
        if not 0 <= event < self.events:
            raise ValueError("event out of range")
        return self.sources + event

    def free_components(self) -> int:
        """Number of latent components not fixed relative to GROUND."""
        ground_root, _ = self.dsu.find(self.ground)
        roots = {
            self.dsu.find(node)[0]
            for node in range(self.ground)
        }
        return len({r for r in roots if r != ground_root})

    def solution_count(self) -> int:
        return 1 << self.free_components()

    def classify_report_probe(self, source: int, event: int) -> Probe:
        a = self.source_node(source)
        b = self.event_node(event)
        predicted = self.dsu.relation(a, b)
        if predicted is None:
            return Probe(ProbeKind.BRIDGE, source=source, event=event)
        return Probe(
            ProbeKind.CYCLE_TEST,
            source=source,
            event=event,
            predicted=predicted,
        )

    def classify_anchor_probe(self, event: int) -> Probe:
        b = self.event_node(event)
        predicted = self.dsu.relation(b, self.ground)
        if predicted is None:
            return Probe(ProbeKind.GAUGE_BREAK, event=event)
        return Probe(
            ProbeKind.ANCHOR_CHECK,
            event=event,
            predicted=predicted,
        )

    def accept_report(
        self,
        source: int,
        event: int,
        report: int,
        *,
        provenance: str,
    ) -> Outcome:
        if not provenance:
            raise ValueError("provenance required")
        probe = self.classify_report_probe(source, event)
        before = self.solution_count()
        accepted, merged = self.dsu.add_constraint(
            self.source_node(source),
            self.event_node(event),
            report,
        )
        after = self.solution_count()

        if not accepted:
            reason = "report contradicts existing relational cycle"
        elif probe.kind is ProbeKind.BRIDGE:
            reason = "bridge joined two components"
        else:
            reason = "cycle report confirmed existing relation"

        outcome = Outcome(
            accepted=accepted,
            contradiction=not accepted,
            changed_solution_count=(after != before),
            before_solutions=before,
            after_solutions=after,
            reason=reason,
        )
        self.journal.append(
            {
                "action": "report",
                "probe_kind": probe.kind.value,
                "source": source,
                "event": event,
                "report": report,
                "predicted_before": probe.predicted,
                "provenance": provenance,
                "outcome": outcome.__dict__,
            }
        )
        if not accepted:
            assert after == before
        if accepted and merged:
            assert after * 2 == before
        return outcome

    def accept_anchor(
        self,
        event: int,
        value: int,
        *,
        provenance: str,
    ) -> Outcome:
        if not provenance:
            raise ValueError("provenance required")
        probe = self.classify_anchor_probe(event)
        before = self.solution_count()
        accepted, merged = self.dsu.add_constraint(
            self.event_node(event),
            self.ground,
            value,
        )
        after = self.solution_count()

        if not accepted:
            reason = "anchor contradicts existing anchored orientation"
        elif probe.kind is ProbeKind.GAUGE_BREAK:
            reason = "anchor fixed one component relative to GROUND"
        else:
            reason = "anchor confirmed existing absolute orientation"

        outcome = Outcome(
            accepted=accepted,
            contradiction=not accepted,
            changed_solution_count=(after != before),
            before_solutions=before,
            after_solutions=after,
            reason=reason,
        )
        self.journal.append(
            {
                "action": "anchor",
                "probe_kind": probe.kind.value,
                "event": event,
                "value": value,
                "predicted_before": probe.predicted,
                "provenance": provenance,
                "outcome": outcome.__dict__,
            }
        )
        if not accepted:
            assert after == before
        if accepted and merged:
            assert after * 2 == before
        return outcome

    def decline(self, probe: Probe, *, provenance: str) -> None:
        if not provenance:
            raise ValueError("provenance required")
        before = self.solution_count()
        self.journal.append(
            {
                "action": "decline",
                "probe_kind": probe.kind.value,
                "source": probe.source,
                "event": probe.event,
                "provenance": provenance,
                "solutions_before_after": [before, before],
            }
        )
        assert self.solution_count() == before

    def absolute_event(self, event: int) -> int | None:
        return self.dsu.relation(self.event_node(event), self.ground)

    def absolute_source_orientation(self, source: int) -> int | None:
        return self.dsu.relation(self.source_node(source), self.ground)


def hidden_report(
    source_orientation: tuple[int, ...],
    event_truth: tuple[int, ...],
    source: int,
    event: int,
) -> int:
    return source_orientation[source] ^ event_truth[event]


def experiment() -> None:
    # Hidden only in the test harness. InquiryCore never sees these arrays.
    hidden_sources = (0, 1, 0)
    hidden_events = (0, 1, 1)

    core = InquiryCore(sources=3, events=3)
    assert core.solution_count() == 64  # six unconstrained latent bits

    # Three isolated source-event pairs: each answer is a BRIDGE.
    for source, event in ((0, 0), (1, 1), (2, 2)):
        probe = core.classify_report_probe(source, event)
        assert probe.kind is ProbeKind.BRIDGE
        result = core.accept_report(
            source,
            event,
            hidden_report(hidden_sources, hidden_events, source, event),
            provenance="synthetic_hidden_world",
        )
        assert result.accepted

    assert core.solution_count() == 8  # three free components

    # Join pair-components. These are guaranteed relational discrimination.
    for source, event in ((0, 1), (1, 2)):
        probe = core.classify_report_probe(source, event)
        assert probe.kind is ProbeKind.BRIDGE
        result = core.accept_report(
            source,
            event,
            hidden_report(hidden_sources, hidden_events, source, event),
            provenance="synthetic_hidden_world",
        )
        assert result.accepted

    assert core.solution_count() == 2
    assert core.free_components() == 1

    # Once connected, an ordinary report can no longer reduce the last gauge.
    cycle_probe = core.classify_report_probe(1, 0)
    assert cycle_probe.kind is ProbeKind.CYCLE_TEST
    correct_cycle = hidden_report(hidden_sources, hidden_events, 1, 0)
    assert cycle_probe.predicted == correct_cycle

    # A source may decline. No fake observation and no information gain.
    core.decline(cycle_probe, provenance="synthetic_decline")
    assert core.solution_count() == 2

    # A contradictory reply falsifies the present relational model/history.
    contradiction = core.accept_report(
        1,
        0,
        1 - correct_cycle,
        provenance="synthetic_adversarial_reply",
    )
    assert contradiction.contradiction
    assert core.solution_count() == 2

    # A matching cycle answer confirms consistency but still cannot fix gauge.
    confirmation = core.accept_report(
        1,
        0,
        correct_cycle,
        provenance="synthetic_hidden_world",
    )
    assert confirmation.accepted
    assert not confirmation.changed_solution_count
    assert core.solution_count() == 2

    # An explicitly privileged calibration anchor breaks the final symmetry.
    anchor_probe = core.classify_anchor_probe(0)
    assert anchor_probe.kind is ProbeKind.GAUGE_BREAK
    anchored = core.accept_anchor(
        0,
        hidden_events[0],
        provenance="synthetic_privileged_calibration",
    )
    assert anchored.accepted
    assert core.solution_count() == 1

    # With the anchor, all latent values become inferable in this model.
    assert tuple(core.absolute_event(j) for j in range(3)) == hidden_events
    assert (
        tuple(core.absolute_source_orientation(i) for i in range(3))
        == hidden_sources
    )

    # A later false anchor is detected and does not rewrite the accepted state.
    false_anchor = core.accept_anchor(
        1,
        1 - hidden_events[1],
        provenance="synthetic_false_anchor",
    )
    assert false_anchor.contradiction
    assert core.solution_count() == 1

    print("PASS initial latent solutions: 64")
    print("PASS three pair reports: 64 -> 8")
    print("PASS two bridge inquiries: 8 -> 2")
    print("PASS connected network: ordinary report probes are CYCLE_TEST, not gauge-breaking")
    print("PASS explicit decline: no synthetic observation, 2 -> 2")
    print("PASS adversarial cycle reply: contradiction detected, 2 -> 2")
    print("PASS confirming cycle reply: model consistency checked, 2 -> 2")
    print("PASS explicit calibration anchor: GAUGE_BREAK, 2 -> 1")
    print("PASS all hidden values recovered only after anchor")
    print("PASS false later anchor rejected, 1 -> 1")
    print("RESULT: probe value is structural before the answer: bridge, model test, or gauge break.")


if __name__ == "__main__":
    experiment()
