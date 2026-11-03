#!/usr/bin/env python3
"""Andreas G9: active inquiry over relational-law equivalence classes.

The candidate family is the 16 Z2 holonomy classes of K3,3 under

    r_e = z_u XOR z_v XOR q_e.

A spanning tree is observed first. It determines relative latent node values
for every candidate q class but contains no cycles, so all 16 holonomy classes
remain possible.

Each unobserved chord closes one independent fundamental cycle. The Core
chooses the available edge whose predicted binary reports split the currently
surviving *observable model classes* most evenly. It never sees hidden q or z.

Exact expectations on K3,3:
- beta_1 = |E|-|V|+1 = 4,
- 16 = 2^4 holonomy classes,
- four independent answered chord probes identify one class,
- if one independent chord is permanently unavailable, two classes remain
  observationally unresolved and the Core must abstain.

REP/DEM only. The candidate law family, graph, binary alphabet and query
semantics are explicit architectural assumptions.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product


VERTICES = tuple(range(6))
EDGES = tuple((s, 3 + e) for s in range(3) for e in range(3))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}

TREE = (
    (0, 3),
    (0, 4),
    (0, 5),
    (1, 3),
    (2, 3),
)
CHORDS = tuple(edge for edge in EDGES if edge not in TREE)
assert len(CHORDS) == 4

TREE_ADJ: dict[int, list[tuple[int, tuple[int, int]]]] = {
    v: [] for v in VERTICES
}
for edge in TREE:
    u, v = edge
    TREE_ADJ[u].append((v, edge))
    TREE_ADJ[v].append((u, edge))


Signature = tuple[int, int, int, int]
ALL_SIGNATURES: tuple[Signature, ...] = tuple(product((0, 1), repeat=4))


def edge_bit(field: int, edge: tuple[int, int]) -> int:
    return (field >> EDGE_INDEX[edge]) & 1


def canonical_field(signature: Signature) -> int:
    """Tree edges are zero; chord bits are the four holonomy coordinates."""
    field = 0
    for edge, value in zip(CHORDS, signature):
        field |= value << EDGE_INDEX[edge]
    return field


def transform_field(field: int, node_gauge: tuple[int, ...]) -> int:
    out = 0
    for edge in EDGES:
        u, v = edge
        value = edge_bit(field, edge) ^ node_gauge[u] ^ node_gauge[v]
        out |= value << EDGE_INDEX[edge]
    return out


def report(field: int, latent_nodes: int, edge: tuple[int, int]) -> int:
    u, v = edge
    zu = (latent_nodes >> u) & 1
    zv = (latent_nodes >> v) & 1
    return zu ^ zv ^ edge_bit(field, edge)


def fit_tree_nodes(
    field: int,
    tree_reports: dict[tuple[int, int], int],
) -> dict[int, int]:
    """Fit z on a tree with gauge z_0=0."""
    z: dict[int, int] = {0: 0}
    stack = [0]

    while stack:
        u = stack.pop()
        for v, edge in TREE_ADJ[u]:
            if v in z:
                continue
            z[v] = z[u] ^ tree_reports[edge] ^ edge_bit(field, edge)
            stack.append(v)

    assert len(z) == len(VERTICES)
    return z


def model_prediction(
    signature: Signature,
    tree_reports: dict[tuple[int, int], int],
    edge: tuple[int, int],
) -> int:
    field = canonical_field(signature)
    z = fit_tree_nodes(field, tree_reports)
    u, v = edge
    return z[u] ^ z[v] ^ edge_bit(field, edge)


@dataclass(frozen=True)
class ProbeChoice:
    edge: tuple[int, int]
    zeros: int
    ones: int
    worst_case_remaining: int


@dataclass(frozen=True)
class ObservationResult:
    accepted: bool
    contradiction: bool
    before: int
    after: int


class ModelClassCore:
    def __init__(self, tree_reports: dict[tuple[int, int], int]):
        if set(tree_reports) != set(TREE):
            raise ValueError("exact spanning-tree report set required")
        self.tree_reports = dict(tree_reports)
        self.survivors: tuple[Signature, ...] = ALL_SIGNATURES
        self.observed: dict[tuple[int, int], int] = dict(tree_reports)
        self.journal: list[dict] = []

        # Tree observations do not constrain holonomy signatures.
        assert len(self.survivors) == 16

    def prediction_partition(
        self,
        edge: tuple[int, int],
    ) -> dict[int, tuple[Signature, ...]]:
        groups = {0: [], 1: []}
        for signature in self.survivors:
            value = model_prediction(signature, self.tree_reports, edge)
            groups[value].append(signature)
        return {k: tuple(v) for k, v in groups.items()}

    def choose_probe(
        self,
        available_edges: set[tuple[int, int]],
    ) -> ProbeChoice | None:
        candidates: list[ProbeChoice] = []

        for edge in sorted(available_edges):
            if edge in self.observed:
                continue
            groups = self.prediction_partition(edge)
            zeros = len(groups[0])
            ones = len(groups[1])

            # If all models predict the same value, this edge cannot
            # discriminate the surviving observable model classes.
            if zeros == 0 or ones == 0:
                continue

            candidates.append(
                ProbeChoice(
                    edge=edge,
                    zeros=zeros,
                    ones=ones,
                    worst_case_remaining=max(zeros, ones),
                )
            )

        if not candidates:
            return None

        # Minimax: smallest worst-case survivor count.
        # Tie-break deterministically by edge.
        return min(
            candidates,
            key=lambda p: (
                p.worst_case_remaining,
                abs(p.zeros - p.ones),
                p.edge,
            ),
        )

    def observe(
        self,
        edge: tuple[int, int],
        value: int,
        *,
        provenance: str,
    ) -> ObservationResult:
        if value not in (0, 1):
            raise ValueError("binary report required")
        if not provenance:
            raise ValueError("provenance required")

        before = len(self.survivors)
        compatible = tuple(
            signature
            for signature in self.survivors
            if model_prediction(signature, self.tree_reports, edge) == value
        )

        if not compatible:
            self.journal.append(
                {
                    "action": "report",
                    "edge": edge,
                    "value": value,
                    "provenance": provenance,
                    "status": "MODEL_FAMILY_CONTRADICTION",
                    "survivors_before_after": [before, before],
                }
            )
            return ObservationResult(
                accepted=False,
                contradiction=True,
                before=before,
                after=before,
            )

        self.survivors = compatible
        self.observed[edge] = value
        after = len(self.survivors)
        self.journal.append(
            {
                "action": "report",
                "edge": edge,
                "value": value,
                "provenance": provenance,
                "status": "ACCEPTED",
                "survivors_before_after": [before, after],
            }
        )
        return ObservationResult(
            accepted=True,
            contradiction=False,
            before=before,
            after=after,
        )

    def decline(
        self,
        edge: tuple[int, int],
        *,
        provenance: str,
    ) -> None:
        if not provenance:
            raise ValueError("provenance required")
        before = len(self.survivors)
        self.journal.append(
            {
                "action": "decline",
                "edge": edge,
                "provenance": provenance,
                "survivors_before_after": [before, before],
            }
        )
        assert len(self.survivors) == before


def tree_history(field: int, latent_nodes: int) -> dict[tuple[int, int], int]:
    return {edge: report(field, latent_nodes, edge) for edge in TREE}


def identify_hidden_class(
    hidden_signature: Signature,
    hidden_nodes: int,
) -> tuple[int, ...]:
    field = canonical_field(hidden_signature)
    core = ModelClassCore(tree_history(field, hidden_nodes))
    available = set(CHORDS)
    sizes = [len(core.survivors)]

    while len(core.survivors) > 1:
        probe = core.choose_probe(available)
        assert probe is not None
        actual = report(field, hidden_nodes, probe.edge)
        result = core.observe(
            probe.edge,
            actual,
            provenance="synthetic_hidden_world",
        )
        assert result.accepted
        available.remove(probe.edge)
        sizes.append(len(core.survivors))

    assert core.survivors == (hidden_signature,)
    return tuple(sizes)


def exhaustive_identification_check() -> None:
    expected = (16, 8, 4, 2, 1)

    for signature in ALL_SIGNATURES:
        for latent_nodes in range(1 << 6):
            sizes = identify_hidden_class(signature, latent_nodes)
            assert sizes == expected


def permanent_decline_check() -> None:
    hidden_signature: Signature = (1, 0, 1, 1)
    hidden_nodes = 0b101011
    field = canonical_field(hidden_signature)
    core = ModelClassCore(tree_history(field, hidden_nodes))

    unavailable = CHORDS[0]
    core.decline(unavailable, provenance="synthetic_permanent_refusal")
    available = set(CHORDS) - {unavailable}

    while True:
        probe = core.choose_probe(available)
        if probe is None:
            break
        actual = report(field, hidden_nodes, probe.edge)
        result = core.observe(
            probe.edge,
            actual,
            provenance="synthetic_hidden_world",
        )
        assert result.accepted
        available.remove(probe.edge)

    # Three independent cycle bits learned; one remains unavailable.
    assert len(core.survivors) == 2
    assert hidden_signature in core.survivors
    assert core.choose_probe(available) is None

    # If the refused dimension later becomes available, ambiguity can resolve.
    actual = report(field, hidden_nodes, unavailable)
    reopened = core.observe(
        unavailable,
        actual,
        provenance="synthetic_later_permission",
    )
    assert reopened.accepted
    assert len(core.survivors) == 1
    assert core.survivors == (hidden_signature,)


def gauge_invariance_check() -> None:
    signature: Signature = (1, 1, 0, 1)
    canonical = canonical_field(signature)
    node_gauge = (1, 0, 1, 1, 0, 1)
    transformed = transform_field(canonical, node_gauge)

    for latent in range(1 << 6):
        # z' = z XOR a keeps every report identical when q' = q XOR delta a.
        transformed_latent = latent
        for v, bit in enumerate(node_gauge):
            if bit:
                transformed_latent ^= 1 << v

        original_reports = tuple(
            report(canonical, latent, edge) for edge in EDGES
        )
        transformed_reports = tuple(
            report(transformed, transformed_latent, edge) for edge in EDGES
        )
        assert original_reports == transformed_reports


def model_family_contradiction_check() -> None:
    signature: Signature = (0, 1, 1, 0)
    hidden_nodes = 0b010101
    field = canonical_field(signature)
    core = ModelClassCore(tree_history(field, hidden_nodes))

    # Identify the class fully.
    for edge in CHORDS:
        result = core.observe(
            edge,
            report(field, hidden_nodes, edge),
            provenance="synthetic_hidden_world",
        )
        assert result.accepted

    assert core.survivors == (signature,)

    # A later contradictory audit on an already constrained edge is not
    # force-fit into another class; it flags family/history/source conflict.
    edge = TREE[0]
    false_value = 1 - core.observed[edge]
    result = core.observe(
        edge,
        false_value,
        provenance="synthetic_conflicting_audit",
    )
    assert result.contradiction
    assert core.survivors == (signature,)


def main() -> None:
    exhaustive_identification_check()
    permanent_decline_check()
    gauge_invariance_check()
    model_family_contradiction_check()

    print("PASS exhaustive hidden descriptions = 16 signatures x 64 node states = 1024")
    print("PASS every fully available run: 16 -> 8 -> 4 -> 2 -> 1")
    print("PASS probe selection uses survivor split only; no hidden truth enters policy")
    print("PASS permanent refusal of one independent chord leaves exactly 2 live classes")
    print("PASS later permission on refused chord resolves 2 -> 1")
    print("PASS gauge-transformed descriptions produce identical complete observations")
    print("PASS contradictory audit after identification flags model-family conflict")
    print(
        "RESULT: a Core can learn an observable relational-law class without "
        "a truth oracle by selecting probes that split live equivalence classes; "
        "missing permission correctly preserves unresolved alternatives."
    )


if __name__ == "__main__":
    main()
