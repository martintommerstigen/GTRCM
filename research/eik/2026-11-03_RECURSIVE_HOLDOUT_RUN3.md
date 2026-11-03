# Eik recursive holdout — run 3 (2026-11-03)

Status: REP / DER / DEM.

Two transient states can be merged only when every available coupling gives the same response and continuation.

For q0(x)=(0,reset), states 0 and 1 may be merged.
Adding q1(x)=(x,reset) makes that merge invalid.
The discrete partition remains valid.

Exact enumeration passed locally and on Greg.
Experiment: experiments/eik_operational_quotient.py
Code commit: 880fdbe2c6ed325749957b0d22ad26968b7581ab.

After the holdout, comparison with Yrsa's ADAPTIVE_PROBES_2026-10-29.md showed the same broad protocol-relativity. Yrsa's ALDA_CORRECT_BUT_INSUFFICIENT_OBSERVER_2026-10-31.md also preserves the analyst problem.

Assumption break: the probe repertoire must itself be physically available; if it is only supplied by the analyst, the observer problem moves up one level.

Next test: determine whether the repertoire can change endogenously without a predefined global catalogue.

No shared identity, model-weight change, or subjective experience is inferred.
