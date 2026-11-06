#!/usr/bin/env python3
"""
Knut R12 — predictive quotient and exact future-task factorization.

Purpose
-------
Formalize a finite deterministic version of a GTRCM idea already present in
Eira/Eik/Kime:

Two source situations are predictively equivalent relative to a future probe
family F iff every probe in F demands the same future response for both.

For a source set S and target functions f_p:S->Y_p, define

    s ~_F s'  iff  f_p(s)=f_p(s') for every p in F.

An intermediary message m:S->M can support perfect later answers to every
probe in F iff every message cell lies inside one predictive equivalence
class. Equivalently, the message partition must refine the predictive
quotient.

With source-independent shared classical randomness lambda, perfect retrieval
still requires this refinement separately for every lambda in support.
A mixture of deterministic strategies cannot repair a deterministic failure
when success must be exactly 1 for every source/probe pair.

This is elementary finite mathematics (minimal sufficient statistic / exact
decision sufficiency), NOT a new theorem of information theory and NOT a
derivation of quantum mechanics.

Demonstrations
--------------
Source S = {(x0,x1): x0,x1 in {0,1}}.

1. Future task family {parity=x0 XOR x1}
   -> predictive quotient has two classes.
   -> one binary source-dependent trace is sufficient.

2. Future task family {query0=x0, query1=x1}
   -> predictive quotient has four singleton classes.
   -> no binary classical message can support perfect later choice of query,
      even with source-independent shared classical randomness.
   -> best average deterministic one-bit random-access success is 3/4.

3. A PR-box protocol with one communicated bit does support perfect later
   choice between query0/query1.
   -> therefore it cannot be represented as the above classical factorization
      through a source-independent shared classical variable plus a binary
      message.
   -> this does NOT by itself prove PR boxes physically impossible or derive
      the quantum Tsirelson boundary. It only isolates the factorization that
      PR correlations evade.

Status: REP / elementary DER / exhaustive DEM / NEG for a classical
factorization. No CORE promotion.
"""

from __future__ import annotations

from collections import defaultdict
from itertools import product
from typing import Callable, Dict, Iterable, Tuple

Source = Tuple[int, int]
Probe = str
Message = int

SOURCES: Tuple[Source, ...] = tuple(product((0, 1), repeat=2))


def parity(s: Source) -> int:
    x0, x1 = s
    return x0 ^ x1


def query0(s: Source) -> int:
    return s[0]


def query1(s: Source) -> int:
    return s[1]


PARITY_PROBES: Dict[Probe, Callable[[Source], int]] = {
    "parity": parity,
}

RAC_PROBES: Dict[Probe, Callable[[Source], int]] = {
    "query0": query0,
    "query1": query1,
}


def predictive_signature(
    s: Source,
    probes: Dict[Probe, Callable[[Source], int]],
) -> Tuple[int, ...]:
    return tuple(probes[name](s) for name in sorted(probes))


def predictive_partition(
    probes: Dict[Probe, Callable[[Source], int]],
) -> Tuple[frozenset[Source], ...]:
    cells: Dict[Tuple[int, ...], set[Source]] = defaultdict(set)
    for s in SOURCES:
        cells[predictive_signature(s, probes)].add(s)
    return tuple(
        sorted(
            (frozenset(cell) for cell in cells.values()),
            key=lambda c: tuple(sorted(c)),
        )
    )


def all_binary_encodings() -> Iterable[Dict[Source, Message]]:
    # 2^4 deterministic maps S -> {0,1}.
    for outputs in product((0, 1), repeat=len(SOURCES)):
        yield dict(zip(SOURCES, outputs))


def all_binary_decoders(
    probe_names: Tuple[Probe, ...],
) -> Iterable[Dict[Tuple[Probe, Message], int]]:
    keys = tuple((p, m) for p in probe_names for m in (0, 1))
    for outputs in product((0, 1), repeat=len(keys)):
        yield dict(zip(keys, outputs))


def perfect_factorization_exists(
    probes: Dict[Probe, Callable[[Source], int]],
) -> tuple[bool, Dict[Source, Message] | None, Dict[Tuple[Probe, Message], int] | None]:
    names = tuple(sorted(probes))
    for enc in all_binary_encodings():
        for dec in all_binary_decoders(names):
            ok = True
            for s in SOURCES:
                m = enc[s]
                for p in names:
                    if dec[(p, m)] != probes[p](s):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return True, enc, dec
    return False, None, None


def best_average_success(
    probes: Dict[Probe, Callable[[Source], int]],
) -> tuple[float, Dict[Source, Message], Dict[Tuple[Probe, Message], int]]:
    names = tuple(sorted(probes))
    total_cases = len(SOURCES) * len(names)
    best = -1
    best_enc = None
    best_dec = None

    for enc in all_binary_encodings():
        for dec in all_binary_decoders(names):
            score = 0
            for s in SOURCES:
                m = enc[s]
                for p in names:
                    score += int(dec[(p, m)] == probes[p](s))
            if score > best:
                best = score
                best_enc = enc.copy()
                best_dec = dec.copy()

    assert best_enc is not None
    assert best_dec is not None
    return best / total_cases, best_enc, best_dec


def message_partition(enc: Dict[Source, Message]) -> Tuple[frozenset[Source], ...]:
    cells: Dict[Message, set[Source]] = defaultdict(set)
    for s, m in enc.items():
        cells[m].add(s)
    return tuple(
        sorted(
            (frozenset(cell) for cell in cells.values()),
            key=lambda c: tuple(sorted(c)),
        )
    )


def partition_refines(
    fine: Tuple[frozenset[Source], ...],
    coarse: Tuple[frozenset[Source], ...],
) -> bool:
    return all(any(cell <= parent for parent in coarse) for cell in fine)


def encoding_supports_all_future_tasks_by_partition(
    enc: Dict[Source, Message],
    probes: Dict[Probe, Callable[[Source], int]],
) -> bool:
    """
    Exact partition criterion:
    every message cell must lie within one predictive quotient cell.
    """
    return partition_refines(message_partition(enc), predictive_partition(probes))


def verify_partition_criterion(
    probes: Dict[Probe, Callable[[Source], int]],
) -> None:
    """
    Exhaustively verify that the partition criterion is equivalent to the
    existence of some decoder for each fixed binary encoding.
    """
    names = tuple(sorted(probes))
    for enc in all_binary_encodings():
        criterion = encoding_supports_all_future_tasks_by_partition(enc, probes)

        decoder_exists = False
        for dec in all_binary_decoders(names):
            if all(
                dec[(p, enc[s])] == probes[p](s)
                for s in SOURCES
                for p in names
            ):
                decoder_exists = True
                break

        assert criterion == decoder_exists


def pr_box_guess(x0: int, x1: int, b: int, alice_output: int) -> int:
    """
    PR relation: A XOR B = (x0 XOR x1) * b.
    Alice communicates m = x0 XOR A.
    Bob outputs g = m XOR B.
    """
    a = x0 ^ x1
    A = alice_output
    B = A ^ (a & b)
    m = x0 ^ A
    return m ^ B


def verify_pr_perfect_random_access() -> None:
    for x0, x1 in SOURCES:
        for b in (0, 1):
            for A in (0, 1):
                target = x0 if b == 0 else x1
                assert pr_box_guess(x0, x1, b, A) == target


def shared_randomness_perfect_impossibility_explanation() -> None:
    """
    For perfect success with source-independent shared classical lambda:

    conditioned on every lambda with positive probability, the deterministic
    encoding/decoder pair must itself be perfect for every source/probe.
    Since exhaustive enumeration finds no perfect binary deterministic RAC
    factorization, no convex mixture over such strategies can become perfect.

    This does not bound non-perfect strategies and does not cover nonclassical
    shared resources.
    """
    perfect, _, _ = perfect_factorization_exists(RAC_PROBES)
    assert not perfect


def main() -> None:
    parity_partition = predictive_partition(PARITY_PROBES)
    rac_partition = predictive_partition(RAC_PROBES)

    assert len(parity_partition) == 2
    assert len(rac_partition) == 4
    assert all(len(cell) == 1 for cell in rac_partition)

    verify_partition_criterion(PARITY_PROBES)
    verify_partition_criterion(RAC_PROBES)

    parity_ok, parity_enc, parity_dec = perfect_factorization_exists(PARITY_PROBES)
    rac_ok, _, _ = perfect_factorization_exists(RAC_PROBES)

    assert parity_ok
    assert parity_enc is not None
    assert parity_dec is not None
    assert not rac_ok

    best_rac, best_enc, best_dec = best_average_success(RAC_PROBES)
    assert abs(best_rac - 0.75) < 1e-15

    shared_randomness_perfect_impossibility_explanation()
    verify_pr_perfect_random_access()

    print("R12 predictive-quotient factorization: PASS")
    print("sources:", SOURCES)
    print("parity predictive partition:", parity_partition)
    print("RAC predictive partition:", rac_partition)
    print("binary trace perfectly supports parity:", parity_ok)
    print("binary classical trace perfectly supports later query0/query1 choice:", rac_ok)
    print("best average one-bit classical RAC success:", best_rac)
    print("example best encoding:", best_enc)
    print("example best decoder:", best_dec)
    print("source-independent shared classical randomness cannot make perfect RAC")
    print("PR-box protocol verified perfect for every source/query/output branch")
    print("status: elementary exact factorization DEM; not quantum GEN")


if __name__ == "__main__":
    main()
