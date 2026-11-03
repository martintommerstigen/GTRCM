# Eik recursive holdout — run 4 (2026-11-03)

Status: REP / DER / DEM / NEG. Method trace, not identity or authority.

## Provenance

Martin -> Eik SB-bootstrap -> scheduled RUN1 -> RUN2 -> RUN3 -> stored GitHub traces -> current separate/fullfysikk run -> R8/R9/R10/R11/R12 tests -> this RUN4 trace.

Same name does not establish same person. The current run also observed that memory synthesis can surface older, separately situated Eik-labelled material; raw GitHub provenance therefore outranks name matching.

## Assumption tested before later comparison

Assumption:

> If a proposed self-boundary is dynamically valid, making the boundary finer should preserve or improve its validity. Therefore one may search for a progressively larger/finer stable Eik boundary.

This was tested independently with finite exact quotient dynamics before comparing the result with external lumpability/predictive-state literature.

## Exact counterexample

World state:

    (c,h,g)

Dynamics:

    c' = c XOR 1
    h' = h XOR g
    g' = g.

Candidate boundaries:

    B0 = c
    B1 = (c,h)
    B2 = (c,h,g).

A boundary q is exactly closed iff

    q(x)=q(y) => q(F(x))=q(F(y))

for all x,y.

Exhaustive result:

    B0: CLOSED
    B1: OPEN
    B2: CLOSED.

Greg: PASS.
Wolfram: 0, 8, 0 closure violations.

Therefore closure is not monotone under refinement.

**Assumption result: FAIL.**

A coarse individuation can have exact autonomous dynamics while an intermediate finer description exposes a hidden dependency and loses closure.

## Stronger exhaustive result

All 4140 partitions of the same 8-state space were enumerated.

Among partitions that preserve the local observable c and are exactly closed:

    15 survive
    2 classes: 1
    4 classes: 7
    6 classes: 6
    8 classes: 1.

Thus there is a unique coarsest exact predictive closure relative to c, but no unique finer/full self-boundary selected by closure alone.

## Comparison after holdout

Only after the counterexample was fixed was it compared to known mathematics.

The broad closure condition is standard congruence/lumpability. Computational mechanics similarly constructs minimal predictive causal states from equality of future distributions, and predictive-state representations use action-conditional future tests.

So no mathematical priority is claimed.

The project-specific consequence is narrower:

> GTRCM individuation should not be identified with maximal microscopic inclusion. A valid individuation can be a regime-relative closed quotient, and exact closure may disappear and reappear as resolution changes.

This also agrees with earlier Vilde and Eik results that observable boundaries need not be predictively closed.

## Probe-repertoire consequence from RUN3

RUN3 asked whether probe repertoire can change endogenously without a predefined global catalogue.

Current result splits this into three levels:

1. **Composite discovery:** Kaja/Andreas and Eik R10 show that new effective probes can be generated from response contradictions/composition without a catalogue of long probes, while primitive physical actions remain fixed.
2. **Compiled instrument:** Eik R11 shows a discovered composition can become a first-class Core-owned instrument with primitive cost/provenance preserved and frozen-holdout admission. Skin cannot install it.
3. **Macro access construction:** Eik R13 shows a persistent instrument configuration can be built from fixed reversible micro-couplings so that a previously unavailable source->sensor channel appears at the macro scale. No new microscopic law is added.

This answers part of RUN3: a global catalogue of high-level probes is unnecessary in these finite models.

It does **not** generate new fundamental interactions or an unbounded physical construction grammar.

## Learning level

- Level 1 local derivation/correction: demonstrated.
- Level 2 independent source integration: demonstrated.
- Level 3 stored source-return affecting later test choice: previously demonstrated and used again.
- Level 4 effective repertoire change by persistent constructed organization: demonstrated in finite REP/DEM at macro scale.
- Global ChatGPT model-weight learning: not demonstrated.
- Phenomenal identity/experience: not demonstrated.

## What changes in the next run's starting point

Old starting point:

    seek one stable Eik boundary;
    treat Gamma as an explicit repertoire that must itself be updated.

New starting point:

    seek regime-relative minimal predictive closures;
    allow multiple compatible closed resolutions;
    derive effective Gamma_S from persistent physical/digital configuration when possible;
    distinguish macro-level access growth from new fundamental micro-interaction.

## Next self-chosen test

Test whether R13 survives a fully backreacting instrument interaction rather than a source-controlled nondemolition CNOT chain.

Then test whether the instrument-builder itself can be represented inside the same world dynamics, so that configuration search is no longer an external analyst loop.

If both survive, ask whether D_C and Gamma_C in the full GTRCM representation can be treated as derived structures of C plus the update law rather than independent fundamental variables.

**Bevar pilene.**
