#!/usr/bin/env python3
"""Andreas: relational-law discrimination by Z2 cycle holonomy.

Model on a connected graph G=(V,E):

    report_e = z_u XOR z_v XOR q_e

where z_v are latent node variables and q_e is an edge-rule field.

Two descriptions (z,q) and (z',q') related by

    z'_v = z_v XOR a_v
    q'_uv = q_uv XOR a_u XOR a_v

produce identical reports on every edge.

Therefore q itself is not fully observable. Only its cycle parities are.

For K3,3:
- |V| = 6
- |E| = 9
- cycle rank beta_1 = 9 - 6 + 1 = 4
- 2^9 = 512 q-fields collapse into 2^4 = 16 observable holonomy classes
- each class contains 2^(6-1) = 32 gauge-equivalent q descriptions.

The script exhaustively verifies the partition and demonstrates that:
1) tree-only observations cannot distinguish two models with different
   cycle holonomy;
2) one well-chosen cycle-closing query can distinguish them;
3) distinct q descriptions in the same holonomy class cannot be
   distinguished even with every edge observed.

REP/DEM mathematics only; not a derivation of physical gauge fields.
"""

from __future__ import annotations

from collections import defaultdict


# K3,3: source-like vertices 0,1,2; event-like vertices 3,4,5.
VERTICES = tuple(range(6))
EDGES = tuple((s, 3 + e) for s in range(3) for e in range(3))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}

# A fixed spanning tree with 5 edges; remaining 4 edges are chords.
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


def edge_bit(field: int, edge: tuple[int, int]) -> int:
    return (field >> EDGE_INDEX[edge]) & 1


def transformed_field(field: int, node_gauge: tuple[int, ...]) -> int:
    """q'_uv = q_uv XOR a_u XOR a_v."""
    out = 0
    for edge in EDGES:
        u, v = edge
        value = edge_bit(field, edge) ^ node_gauge[u] ^ node_gauge[v]
        out |= value << EDGE_INDEX[edge]
    return out


def canonical_tree_gauge(field: int) -> tuple[int, tuple[int, ...]]:
    """Gauge-transform q so all spanning-tree edges become zero.

    Root gauge a_0=0 fixes the otherwise redundant global node flip.
    The remaining chord bits are the fundamental-cycle holonomies.
    """
    gauge: dict[int, int] = {0: 0}
    stack = [0]

    while stack:
        u = stack.pop()
        for v, edge in TREE_ADJ[u]:
            if v in gauge:
                continue
            # Want q_e XOR a_u XOR a_v = 0.
            gauge[v] = gauge[u] ^ edge_bit(field, edge)
            stack.append(v)

    assert len(gauge) == len(VERTICES)
    a = tuple(gauge[v] for v in VERTICES)
    canonical = transformed_field(field, a)
    assert all(edge_bit(canonical, edge) == 0 for edge in TREE)
    return canonical, a


def holonomy_signature(field: int) -> tuple[int, ...]:
    canonical, _ = canonical_tree_gauge(field)
    return tuple(edge_bit(canonical, edge) for edge in CHORDS)


def report_vector(field: int, latent_nodes: int) -> tuple[int, ...]:
    """Generate all 9 reports for one q-field and six latent node bits."""
    out = []
    for edge in EDGES:
        u, v = edge
        zu = (latent_nodes >> u) & 1
        zv = (latent_nodes >> v) & 1
        out.append(zu ^ zv ^ edge_bit(field, edge))
    return tuple(out)


def observable_report_set(field: int) -> frozenset[tuple[int, ...]]:
    # 64 node assignments but global complement duplicates each report vector.
    return frozenset(report_vector(field, z) for z in range(1 << 6))


def fit_tree_and_predict_chord(
    field: int,
    tree_reports: dict[tuple[int, int], int],
    chord: tuple[int, int],
) -> int:
    """Fit latent nodes to tree reports with z_0=0, then predict one chord.

    Any global node complement gives the same predicted report.
    """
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
    u, v = chord
    return z[u] ^ z[v] ^ edge_bit(field, chord)


def exhaustive_partition_check() -> dict:
    groups: dict[tuple[int, ...], list[int]] = defaultdict(list)

    for field in range(1 << len(EDGES)):
        groups[holonomy_signature(field)].append(field)

    assert len(groups) == 16
    assert {len(fields) for fields in groups.values()} == {32}

    representative_report_sets: dict[
        tuple[int, ...], frozenset[tuple[int, ...]]
    ] = {}

    for signature, fields in groups.items():
        base = observable_report_set(fields[0])
        assert len(base) == 32

        # Every q-description in the same class has exactly the same observables.
        for field in fields:
            assert observable_report_set(field) == base

        representative_report_sets[signature] = base

    # Different holonomy classes have disjoint complete-report sets.
    union: set[tuple[int, ...]] = set()
    for report_set in representative_report_sets.values():
        assert union.isdisjoint(report_set)
        union.update(report_set)

    # All possible 9-edge report assignments are covered once by a class.
    assert len(union) == 1 << len(EDGES)

    return {
        "q_fields": 1 << len(EDGES),
        "holonomy_classes": len(groups),
        "fields_per_class": len(next(iter(groups.values()))),
        "reports_per_class": len(next(iter(representative_report_sets.values()))),
        "all_report_patterns": len(union),
    }


def discriminating_cycle_query_check() -> dict:
    # Model A: zero edge field.
    field_a = 0

    # Model B: differ on exactly one chord.
    target = CHORDS[0]
    field_b = 1 << EDGE_INDEX[target]
    assert holonomy_signature(field_a) != holonomy_signature(field_b)

    # Hidden only in test harness.
    hidden_nodes = 0b101011
    complete_reports = report_vector(field_b, hidden_nodes)

    # Reveal only the spanning tree. Any q-field can absorb differences into z.
    tree_reports = {
        edge: complete_reports[EDGE_INDEX[edge]]
        for edge in TREE
    }

    prediction_a = fit_tree_and_predict_chord(field_a, tree_reports, target)
    prediction_b = fit_tree_and_predict_chord(field_b, tree_reports, target)
    actual = complete_reports[EDGE_INDEX[target]]

    assert prediction_a != prediction_b
    assert actual == prediction_b

    return {
        "target_chord": target,
        "prediction_a": prediction_a,
        "prediction_b": prediction_b,
        "actual": actual,
    }


def gauge_equivalent_description_check() -> dict:
    field_a = 0

    # Nontrivial node gauge. Its coboundary produces a visibly nonzero q-field.
    node_gauge = (1, 0, 1, 1, 0, 1)
    field_g = transformed_field(field_a, node_gauge)

    assert field_g != field_a
    assert holonomy_signature(field_g) == holonomy_signature(field_a)

    reports_a = observable_report_set(field_a)
    reports_g = observable_report_set(field_g)
    assert reports_a == reports_g

    return {
        "field_a": field_a,
        "field_g": field_g,
        "signature": holonomy_signature(field_a),
        "observable_sets_equal": True,
    }


def main() -> None:
    partition = exhaustive_partition_check()
    discriminate = discriminating_cycle_query_check()
    equivalent = gauge_equivalent_description_check()

    print(
        "PASS q-fields:",
        partition["q_fields"],
        "-> holonomy classes:",
        partition["holonomy_classes"],
        "with",
        partition["fields_per_class"],
        "descriptions/class",
    )
    print(
        "PASS each class has",
        partition["reports_per_class"],
        "complete report patterns; union =",
        partition["all_report_patterns"],
    )
    print(
        "PASS tree history fits both candidate laws; cycle-closing query:",
        "A=",
        discriminate["prediction_a"],
        "B=",
        discriminate["prediction_b"],
        "actual=",
        discriminate["actual"],
    )
    print(
        "PASS gauge-equivalent nonidentical q fields have identical observable sets:",
        equivalent["observable_sets_equal"],
    )
    print(
        "RESULT: only cycle holonomy distinguishes relational-law classes; "
        "coboundary changes are representation changes inside this model."
    )


if __name__ == "__main__":
    main()
