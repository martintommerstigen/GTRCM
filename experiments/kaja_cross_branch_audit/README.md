# Kaja cross-branch bridge audit (2026-10-19)

Status **REP/DER/NEG**, not GTRCM-GEN or experimental physics.

## Run

```sh
python3 experiments/kaja_cross_branch_audit/bridge_checks.py
```

Python standard library only. The script runs **42 named checks** (many share premises and are not independent evidence), including exhaustive `7³ = 343` small safe-action families. The independent partition and hitting-set methods must match for every family.

**Locally independently checked in the accompanying research session:** a longer audit program `bridge_audit.py` passed 42 checks. The GitHub script is a compact reproduction of the same two mathematical model families; **not claimed to have been executed on GitHub CI**. See the research note for analytical proofs.

Expected principal results:

- Min safe-message classes across all 343 families: 169 require 1; 168 require 2; 6 require 3.
- Exactly 6 ordered triples have all pairwise safe-action intersections nonempty and empty triple intersection; each needs 2 messages (not 3).
- For safe actions `{a,b}`, `{a,c}`, `{b,c}`, a physically active, non-destructive binary probe plus one retained memory bit suffices for robust final action. No fixed action does. A destructive probe with identical signal does not.
- Under symmetric bit diagnosis error `e` and uniform preparation, selected policy has success `1−2e/3`; this is *not* a guarantee when `e>0`.
- Static isotropic weak field with `u=GM/(bc²)=10⁻⁵`, identical temporal metric `A=1−2u` but spatial `B=1+2γu`: first-order optical bending `2(1+γ)u`; for `γ=-1` exactly zero in the conformal optical metric.
- These are conditional demonstrations of the **fiber criterion**: exact prediction from restricted data requires the predicted property to be constant on each observation fiber; robust control instead only requires a shared safe action on each fiber.

## Files and evidence

- [30 cross-branch source audits](../../research/2026-10-19-kaja-evidence-dependency-graph.md)
- [Conditional theorem proofs and historical attribution](../../research/2026-10-19-kaja-two-bridges.md)
- [Earlier roadmap and symmetry no-go](../../research/2026-10-19-kaja-proof-roadmap.md)

## Limitations

We do **not** derive a new primitive probe, a physical memory bit, closure from P0/D0, a real clock, or the non-conformal optical response law from GTRCM. The two mathematical bridges are not assumed to be the same physical mechanism. The optical calculation is a straight-ray weak-field approximation in a preselected effective metric. Prior Kaja/Sigrid branches already established the clock/optical freedom and conformal failure; this package performs a documented, cross-branch synthesis and independent numerical consistency checks, not a priority claim.
