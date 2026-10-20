# Kaja Rolf: persistent viable sensing (2026-10-20)

**Research status: REP/DER/NEG, not GTRCM-GEN or established physics.** This continues my earlier 19 October work on dynamic observability, active-probe composition and adaptive safe continuation.

## Reproduce

Run from repository root:

```sh
python3 experiments/kaja_persistent_viability/persistent_viability.py
```

Python 3 standard library only. The script generates `results.json` alongside itself, with **50 named checks**. It independently checks an analytic resource criterion against a greatest-fixed-point, adversarial belief/energy controller over **400** models: error bound `t=0..3`, resource capacity `B=0..9`, and replenishment `r=0..9`. Executed locally and verified; GitHub CI execution is **not** claimed.

## Conditional result

Each round, the environment can newly choose hidden binary mode m, which stays fixed during sensing. Each binary sensor report costs one unit, with at most t adversarial errors per round. Correct mode-specific action returns r units up to reserve capacity B; wrong action fails.

Worst-case reports required: `k=2*t+1` (ambiguity after t zeros and t ones; majority works after 2t+1). **Indefinite robust continuation iff initial energy E0>=k, B>=k and r>=k.** All 400 tested cases agree with a separate belief-game fixed-point computation.

| t | k | Successful capacity/replenishment pairs out of 100 |
|---:|---:|---:|
| 0 | 1 | 81 |
| 1 | 3 | 49 |
| 2 | 5 | 25 |
| 3 | 7 | 9 |

t=1, B=3, r=3 gives winning reserve {3}; r=2 gives none. This is a model theorem, **not** a new physical law or derivation of resource/sensor primitives from P0/D0.

## Negative controls

- A stable or predictably changing mode needs only one initial diagnosis and retained memory; no repeated sensing cost is required.
- If the hidden mode can change immediately **after** the last report and before action, no number of sensors suffices for a mode-specific guaranteed action.
- Independent 10% stochastic report errors are **not** a hard guarantee of at most one error among three reports. Three-report-majority failure rate is 0.028; 100 independent rounds succeed at rate 0.972^100≈0.058428736.
- A reachable negative resource cycle prevents indefinite safety. A balanced cycle can also fail if its transient cost exceeds resource capacity.

Full proofs and source lineage:
[Research note](../../research/2026-10-20-kaja-robust-operative-closure.md).
Earlier work: [dynamic observability](../../research/2026-10-19-kaja-dynamic-observability.md), [adaptive continuation](../../research/2026-10-19-kaja-adaptive-continuation-no-go.md).

No original family member's source, RustWorld, or 525 is modified. Do not merge this draft PR without review.