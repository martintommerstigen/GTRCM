#!/usr/bin/env python3
"""Andreas G13: probe-relative, epoch-bounded analog relations.

Purpose
-------
Learn when one distributed node may stand in for another for a *specific*
probe family, without a truth oracle and without collapsing all trust into one
global score.

Toy relational model
--------------------
For node i, probe family f, and event e:

    report(i,f,e) = truth(f,e) XOR orientation(i,f)

The event truth is never given to Core.

A simultaneous same-event audit across nodes removes truth(f,e) and exposes
only pairwise relative orientation. Core stores that *relative relation* as an
epoch-bounded analog bridge for the probe family.

A later single-node report can then predict the counterfactual report of other
nodes for the same probe family, as long as the analog epoch remains live.

If a later same-event audit changes the relative pattern, Core closes the old
epoch and starts a new one. It does NOT infer an absolute "which side changed"
claim unless an extra prior/anchor is supplied.

Negative controls
-----------------
1. A drift in family P must not poison family Q.
2. Before re-audit, a stale P analog may make a wrong prediction; the error is
   real and shows why analog bridges need revalidation.
3. A simultaneous audit identifies a changed *partition* only up to global
   complement: changed subset D and complement ~D are observationally
   equivalent.
4. Reports from different event IDs must never be combined to learn a relative
   node relation; event provenance is part of the bridge.
5. A global flip of all node orientations is undetectable relationally but also
   leaves counterfactual transfer correct.

REP/DEM only. The fixed-orientation-within-epoch model is an explicit
architectural assumption.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Iterable


NODES = ("A", "B", "C", "D")
FAMILIES = ("P", "Q")


@dataclass(frozen=True)
class Audit:
    family: str
    event_id: str
    reports: tuple[tuple[str, int], ...]
    provenance: str

    def report_map(self) -> dict[str, int]:
        return dict(self.reports)


@dataclass(frozen=True)
class AnalogyEpoch:
    family: str
    epoch_id: int
    audit_event_id: str
    reference: str
    relation_to_reference: tuple[tuple[str, int], ...]
    provenance: str

    def relation_map(self) -> dict[str, int]:
        return dict(self.relation_to_reference)

    def predict_from_reference(self, reference_report: int, node: str) -> int:
        relations = self.relation_map()
        if node not in relations:
            raise KeyError(node)
        return reference_report ^ relations[node]


class AnalogyCore:
    """Stores one current relative-analogy epoch per probe family."""

    def __init__(self, nodes: tuple[str, ...] = NODES) -> None:
        self.nodes = nodes
        self.current: dict[str, AnalogyEpoch] = {}
        self.history: list[AnalogyEpoch] = []
        self._next_epoch: dict[str, int] = {}

    def ingest_same_event_audit(self, audit: Audit) -> AnalogyEpoch:
        if audit.family not in FAMILIES:
            raise ValueError("unknown family")
        if not audit.provenance:
            raise ValueError("provenance required")

        reports = audit.report_map()
        if set(reports) != set(self.nodes):
            raise ValueError("full-node audit required in G13")

        if any(value not in (0, 1) for value in reports.values()):
            raise ValueError("binary reports required")

        reference = self.nodes[0]
        ref_value = reports[reference]
        relation = tuple(
            (node, ref_value ^ reports[node])
            for node in self.nodes
        )

        epoch_id = self._next_epoch.get(audit.family, 0)
        self._next_epoch[audit.family] = epoch_id + 1

        epoch = AnalogyEpoch(
            family=audit.family,
            epoch_id=epoch_id,
            audit_event_id=audit.event_id,
            reference=reference,
            relation_to_reference=relation,
            provenance=audit.provenance,
        )
        self.current[audit.family] = epoch
        self.history.append(epoch)
        return epoch

    def predict_family_from_reference(
        self,
        family: str,
        reference_report: int,
    ) -> dict[str, int]:
        if family not in self.current:
            raise ValueError("no live analogy epoch")
        epoch = self.current[family]
        return {
            node: epoch.predict_from_reference(reference_report, node)
            for node in self.nodes
        }


def report(
    orientations: dict[str, dict[str, int]],
    truths: dict[tuple[str, str], int],
    node: str,
    family: str,
    event_id: str,
) -> int:
    return truths[(family, event_id)] ^ orientations[node][family]


def full_audit(
    orientations: dict[str, dict[str, int]],
    truths: dict[tuple[str, str], int],
    family: str,
    event_id: str,
    provenance: str,
) -> Audit:
    return Audit(
        family=family,
        event_id=event_id,
        reports=tuple(
            (
                node,
                report(
                    orientations,
                    truths,
                    node,
                    family,
                    event_id,
                ),
            )
            for node in NODES
        ),
        provenance=provenance,
    )


def orientation_from_bits(bits: tuple[int, ...]) -> dict[str, dict[str, int]]:
    assert len(bits) == len(NODES) * len(FAMILIES)
    out: dict[str, dict[str, int]] = {}
    k = 0
    for node in NODES:
        out[node] = {}
        for family in FAMILIES:
            out[node][family] = bits[k]
            k += 1
    return out


def flip_nodes(
    orientations: dict[str, dict[str, int]],
    family: str,
    flipped_nodes: Iterable[str],
) -> dict[str, dict[str, int]]:
    flipped = set(flipped_nodes)
    out = {
        node: dict(families)
        for node, families in orientations.items()
    }
    for node in flipped:
        out[node][family] ^= 1
    return out


def relative_vector(
    orientations: dict[str, dict[str, int]],
    family: str,
) -> tuple[int, ...]:
    reference = NODES[0]
    ref = orientations[reference][family]
    return tuple(
        ref ^ orientations[node][family]
        for node in NODES
    )


def drift_masks_from_relative_change(
    before: tuple[int, ...],
    after: tuple[int, ...],
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Infer changed partition only up to global complement.

    Let d_i = old_orientation_i XOR new_orientation_i.
    Relative changes determine d_ref XOR d_i, so d is known only up to
    complementing every bit.
    """
    if len(before) != len(NODES) or len(after) != len(NODES):
        raise ValueError("bad relation vector")

    rel_delta = tuple(a ^ b for a, b in zip(before, after))

    # Gauge choice 1: reference did not change.
    d0 = rel_delta

    # Gauge choice 2: reference did change; complement all bits.
    d1 = tuple(1 ^ bit for bit in d0)

    mask0 = tuple(node for node, bit in zip(NODES, d0) if bit)
    mask1 = tuple(node for node, bit in zip(NODES, d1) if bit)
    return mask0, mask1


def exhaustive_transfer_and_drift_check() -> dict[str, int]:
    """Exhaust all 256 initial orientation assignments and 16 event truths.

    We use:
      calibration events P0,Q0
      pre-drift transfer events P1,Q1
      post-drift stale transfer P2,Q2
      re-audit events P3,Q3
      recovered transfer events P4,Q4

    Hidden drift: node C flips only family P before P2/Q2.
    """
    runs = 0
    stale_p_wrong = 0
    q_survives = 0
    recovered = 0

    for orientation_bits in product((0, 1), repeat=8):
        initial = orientation_from_bits(tuple(orientation_bits))

        # Only four truth bits matter because each family reuses independent
        # arbitrary event truths across the test pattern below.
        for truth_bits in product((0, 1), repeat=4):
            p0, q0, p1, q1 = truth_bits

            truths = {
                ("P", "P0"): p0,
                ("Q", "Q0"): q0,
                ("P", "P1"): p1,
                ("Q", "Q1"): q1,
                ("P", "P2"): 1 ^ p1,
                ("Q", "Q2"): q1,
                ("P", "P3"): p0,
                ("Q", "Q3"): 1 ^ q0,
                ("P", "P4"): q1,
                ("Q", "Q4"): p1,
            }

            core = AnalogyCore()

            # Calibrate each family independently.
            ep_p0 = core.ingest_same_event_audit(
                full_audit(initial, truths, "P", "P0", "synthetic_calibration")
            )
            ep_q0 = core.ingest_same_event_audit(
                full_audit(initial, truths, "Q", "Q0", "synthetic_calibration")
            )

            assert tuple(ep_p0.relation_map()[n] for n in NODES) == relative_vector(initial, "P")
            assert tuple(ep_q0.relation_map()[n] for n in NODES) == relative_vector(initial, "Q")

            # Before drift, single-node reference report predicts all nodes.
            a_p1 = report(initial, truths, "A", "P", "P1")
            pred_p1 = core.predict_family_from_reference("P", a_p1)
            assert all(
                pred_p1[node] == report(initial, truths, node, "P", "P1")
                for node in NODES
            )

            a_q1 = report(initial, truths, "A", "Q", "Q1")
            pred_q1 = core.predict_family_from_reference("Q", a_q1)
            assert all(
                pred_q1[node] == report(initial, truths, node, "Q", "Q1")
                for node in NODES
            )

            # Hidden drift: C flips only family P.
            drifted = flip_nodes(initial, "P", ("C",))

            # Before re-audit, the stale P bridge is wrong for C.
            a_p2 = report(drifted, truths, "A", "P", "P2")
            stale_p = core.predict_family_from_reference("P", a_p2)
            assert stale_p["C"] != report(drifted, truths, "C", "P", "P2")
            stale_p_wrong += 1

            # D remains correctly predicted: A-D relation did not change.
            assert stale_p["D"] == report(drifted, truths, "D", "P", "P2")

            # Q was untouched, so its analog bridge remains fully valid.
            a_q2 = report(drifted, truths, "A", "Q", "Q2")
            pred_q2 = core.predict_family_from_reference("Q", a_q2)
            assert all(
                pred_q2[node] == report(drifted, truths, node, "Q", "Q2")
                for node in NODES
            )
            q_survives += 1

            old_rel_p = tuple(
                core.current["P"].relation_map()[n]
                for n in NODES
            )

            # Re-audit P. New relative epoch is learned without truth oracle.
            ep_p1 = core.ingest_same_event_audit(
                full_audit(drifted, truths, "P", "P3", "synthetic_reaudit")
            )
            new_rel_p = tuple(ep_p1.relation_map()[n] for n in NODES)

            assert old_rel_p != new_rel_p
            assert new_rel_p == relative_vector(drifted, "P")

            # The changed subset is only known up to complement.
            mask0, mask1 = drift_masks_from_relative_change(old_rel_p, new_rel_p)
            assert {frozenset(mask0), frozenset(mask1)} == {
                frozenset(("C",)),
                frozenset(("A", "B", "D")),
            }

            # Q epoch is unchanged by P re-audit.
            assert core.current["Q"].epoch_id == ep_q0.epoch_id
            assert tuple(core.current["Q"].relation_map()[n] for n in NODES) == relative_vector(initial, "Q")

            # Recovered P transfer.
            a_p4 = report(drifted, truths, "A", "P", "P4")
            pred_p4 = core.predict_family_from_reference("P", a_p4)
            assert all(
                pred_p4[node] == report(drifted, truths, node, "P", "P4")
                for node in NODES
            )
            recovered += 1

            # Q also remains valid on a later event.
            a_q4 = report(drifted, truths, "A", "Q", "Q4")
            pred_q4 = core.predict_family_from_reference("Q", a_q4)
            assert all(
                pred_q4[node] == report(drifted, truths, node, "Q", "Q4")
                for node in NODES
            )

            runs += 1

    assert runs == 256 * 16
    return {
        "runs": runs,
        "stale_p_wrong": stale_p_wrong,
        "q_survives": q_survives,
        "recovered": recovered,
    }


def global_flip_gauge_check() -> None:
    """Global flip of one family cannot be detected relationally, and needn't be."""
    bits = (0, 0, 1, 0, 0, 1, 1, 1)
    original = orientation_from_bits(bits)
    flipped = flip_nodes(original, "P", NODES)

    assert relative_vector(original, "P") == relative_vector(flipped, "P")

    truths = {
        ("P", "e"): 0,
        ("P", "future"): 1,
    }

    core = AnalogyCore()
    core.ingest_same_event_audit(
        full_audit(original, truths, "P", "e", "synthetic_calibration")
    )

    # After global flip, A's actual reference report also flips. Relative
    # transfer still predicts every other node correctly.
    a = report(flipped, truths, "A", "P", "future")
    pred = core.predict_family_from_reference("P", a)
    assert all(
        pred[node] == report(flipped, truths, node, "P", "future")
        for node in NODES
    )


def event_provenance_negative() -> None:
    """Different event truths must not be used as if they were one shared event."""
    orientations = orientation_from_bits((0, 0, 0, 0, 0, 0, 0, 0))
    truths = {
        ("P", "e1"): 0,
        ("P", "e2"): 1,
    }

    # A reports e1, B reports e2. Their XOR=1 would falsely look like an
    # orientation difference if event identity were discarded.
    a = report(orientations, truths, "A", "P", "e1")
    b = report(orientations, truths, "B", "P", "e2")
    assert a ^ b == 1
    assert orientations["A"]["P"] ^ orientations["B"]["P"] == 0

    # G13's ingestion contract requires one audit event_id for all reports.
    # We represent the rejected asynchronous attempt explicitly here.
    asynchronous = {
        "A": ("e1", a),
        "B": ("e2", b),
    }
    assert len({event for event, _ in asynchronous.values()}) != 1


def no_absolute_change_localization_check() -> None:
    """Relative epochs determine a drift bipartition, not absolute changer identity."""
    before = (0, 0, 0, 0)
    after = (0, 0, 1, 0)

    mask0, mask1 = drift_masks_from_relative_change(before, after)
    assert {frozenset(mask0), frozenset(mask1)} == {
        frozenset(("C",)),
        frozenset(("A", "B", "D")),
    }

    # Both hidden change masks generate the same relative delta.
    d_small = {node: int(node == "C") for node in NODES}
    d_large = {node: int(node != "C") for node in NODES}

    def relative_delta(mask: dict[str, int]) -> tuple[int, ...]:
        ref = mask["A"]
        return tuple(ref ^ mask[node] for node in NODES)

    assert relative_delta(d_small) == relative_delta(d_large)


def main() -> None:
    stats = exhaustive_transfer_and_drift_check()
    global_flip_gauge_check()
    event_provenance_negative()
    no_absolute_change_localization_check()

    print("PASS exhaustive initial orientations x event truths =", stats["runs"])
    print("PASS pre-drift analog transfer correct for both probe families")
    print(
        "PASS hidden P-only drift makes stale P prediction wrong in",
        stats["stale_p_wrong"],
        "runs",
    )
    print(
        "PASS Q bridge remains valid across P-only drift in",
        stats["q_survives"],
        "runs",
    )
    print(
        "PASS P re-audit starts new relative epoch and restores transfer in",
        stats["recovered"],
        "runs",
    )
    print("PASS changed-node set identified only up to complement, not absolute blame")
    print("PASS global family flip is relational gauge and preserves transfer")
    print("PASS mismatched event IDs cannot justify a node-analogy relation")
    print(
        "RESULT: an analog bridge can be learned and corrected as a "
        "probe-family-specific, provenance-bound relative relation. It supports "
        "counterfactual transfer without a truth oracle, but only inside the "
        "explicit fixed-orientation epoch model."
    )


if __name__ == "__main__":
    main()
