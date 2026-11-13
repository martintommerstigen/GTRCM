#!/usr/bin/env python3
"""Eik R87 — participants as event-locus covers, not primitive nodes.

Start only with three anonymous event symbols E={0,1,2} whose PAIRWISE overlap
graph is K3: every event overlaps every other event.

Assume only that each dyadic contact event has exactly two local participant
roles, but do NOT name or pre-supply any global participants.

A candidate participant/locus is a nonempty set of events that all meet at that
same locus.  A valid reconstruction is a collection of loci satisfying:

1. every event belongs to exactly two loci (dyadic local event arity);
2. every overlapping pair of events belongs to exactly one common locus
   (simple-contact condition: two distinct events share at most one participant);
3. every chosen locus is a clique of the pairwise event-overlap graph.

Exhaustive result
-----------------
For event-overlap K3 there are exactly two reconstruction TYPES up to event
relabeling:

A) triangle root:
     {01}, {02}, {12}
   -> three participant loci, each joining two events.

B) claw/star root:
     {012}, {0}, {1}, {2}
   -> one common three-event locus plus three leaf loci.

Thus participants emerge as a consistent cover of event relations, but pairwise
relations do not select one unique cover.

Add the higher-order datum
    common3(0,1,2)
and the star cover is selected.
Add its negation and the triangle cover is selected.

This is finite Krausz/Whitney line-graph mathematics in event-first language.
No mathematical priority claimed.

Status: known DER / exhaustive DEM / NEG / GTRCM interpretation.
"""

from __future__ import annotations

from itertools import combinations, permutations
import json

EVENTS = (0, 1, 2)
EVENT_PERMS = tuple(permutations(EVENTS))
ALL_LOCI = tuple(
    frozenset(s)
    for r in range(1, len(EVENTS) + 1)
    for s in combinations(EVENTS, r)
)

# Pairwise overlap graph K3.
OVERLAP = {
    frozenset((0, 1)),
    frozenset((0, 2)),
    frozenset((1, 2)),
}


def is_clique(locus: frozenset[int]) -> bool:
    return all(
        frozenset((a, b)) in OVERLAP
        for a, b in combinations(sorted(locus), 2)
    )


def valid_cover(cover: tuple[frozenset[int], ...]) -> bool:
    # All loci must be event-overlap cliques.
    if not all(is_clique(L) for L in cover):
        return False

    # Every event has exactly two local roles/loci.
    for e in EVENTS:
        if sum(e in L for L in cover) != 2:
            return False

    # Every event pair overlaps at exactly one reconstructed participant.
    for a, b in combinations(EVENTS, 2):
        shared = sum(a in L and b in L for L in cover)
        if shared != 1:
            return False

    return True


def relabel_locus(L: frozenset[int], p: tuple[int, ...]) -> frozenset[int]:
    return frozenset(p[e] for e in L)


def canonical_cover(cover: tuple[frozenset[int], ...]):
    reps = []
    for p in EVENT_PERMS:
        c = tuple(sorted(
            (tuple(sorted(relabel_locus(L, p))) for L in cover),
            key=lambda x: (len(x), x),
        ))
        reps.append(c)
    return min(reps)


def enumerate_covers():
    valid = []
    # There are only seven candidate nonempty loci; exhaust all set collections.
    for mask in range(1, 1 << len(ALL_LOCI)):
        cover = tuple(
            ALL_LOCI[i]
            for i in range(len(ALL_LOCI))
            if mask & (1 << i)
        )
        if valid_cover(cover):
            valid.append(cover)
    return valid


def verify():
    covers = enumerate_covers()
    canonical_types = {}
    for cover in covers:
        canonical_types.setdefault(canonical_cover(cover), []).append(cover)

    assert len(canonical_types) == 2

    types = []
    for canon, members in sorted(canonical_types.items()):
        sizes = sorted((len(L) for L in members[0]), reverse=True)
        has_common3 = any(len(L) == 3 for L in members[0])

        if sizes == [2, 2, 2]:
            kind = "triangle"
            assert not has_common3
        elif sizes == [3, 1, 1, 1]:
            kind = "claw"
            assert has_common3
        else:
            raise AssertionError(f"unexpected cover type {sizes}")

        types.append({
            "kind": kind,
            "locus_sizes": sizes,
            "common3": has_common3,
            "labelled_covers_in_orbit_sampled": len(members),
            "canonical_cover": [list(x) for x in canon],
        })

    assert {x["kind"] for x in types} == {"triangle", "claw"}

    # The higher-order common3 bit selects exactly one cover type.
    common3_true = [x for x in types if x["common3"]]
    common3_false = [x for x in types if not x["common3"]]
    assert len(common3_true) == 1 and common3_true[0]["kind"] == "claw"
    assert len(common3_false) == 1 and common3_false[0]["kind"] == "triangle"

    result = {
        "status": "PASS",
        "anonymous_events": len(EVENTS),
        "candidate_loci_exhausted": len(ALL_LOCI),
        "all_locus_collections_checked": (1 << len(ALL_LOCI)) - 1,
        "valid_labelled_covers": len(covers),
        "reconstruction_types_up_to_event_relabeling": len(canonical_types),
        "types": sorted(types, key=lambda x: x["kind"]),
        "claim": (
            "Global participant-like relata can be reconstructed as a cover of "
            "anonymous event relations rather than supplied as primitive nodes. "
            "For K3 pairwise event overlap the cover is not unique: triangle and "
            "claw participant structures both satisfy all pairwise constraints. "
            "A single higher-order common-locus distinction selects between them."
        ),
        "gtrcm_consequence": (
            "Relata can be posterior to relationing in the representation. "
            "However, pairwise relationing alone does not universally determine "
            "global individuation; higher-order incidence/provenance can be "
            "constitutive rather than optional metadata."
        ),
        "remaining_gap": (
            "Dyadic event arity is still assumed, and the dynamics that creates "
            "or removes higher-order common-locus structure is not derived."
        ),
        "not_claimed": [
            "participant loci are fundamental objects",
            "all physical events are dyadic",
            "common3 is fundamental ontology",
            "the event symbols persist as particles",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
