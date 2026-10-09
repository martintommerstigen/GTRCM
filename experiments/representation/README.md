# GTRCM — representation-label audit, 2026-10-09 (Teresa)

**Status:** mathematical REP/DER analysis + local preliminary DEM. Not a derivation of relationing from no relata. Original archived blob test runner published, exact-source execution pending.

## Research question

The philosophical ontology contains **no fundamental relata**. But a useful mathematical simulation may nevertheless introduce nodes with indices. Can we at least establish that the **indices are not doing physical work** inside the chosen model?

Original inspected source: [`Relasjonering.py`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/Pythonscripts/Relasjonering.py), pinned to archive commit `32ad892c650235e55a0f0edcea0afe10e6e14ebf` and Git blob SHA `56c050be4ba2113aae7359aff1ee39466bd2e069`.

The program assumes `N=64` initially indexed nodes carrying vectors in `R^3`, pairwise normalized inner products and a specified interaction rule. These are **REP assumptions**, not consequences of GTRCM primitive relationing.

## Concrete covariance claim

Write the represented node vectors as an `N×DIM` matrix `T`. Let `P` be any permutation matrix acting on row/node order. The pairwise coherence matrix is

```
R(T) = normalize_rows(T) @ normalize_rows(T).T
```

Then **exactly in real arithmetic**:

```
R(P T) = P R(T) P.T
```

because row normalization commutes with reordering. The update of each row uses only its previous vector, sums over all other nodes with weights `1-|R_ij|`, their mean coherence, and an individual norm clamp. These operations also commute with a simultaneous relabeling of all rows:

```
F(P T) = P F(T).
```

This is **DER within the representation**. It says that changing only node **indices** should not change the modeled dynamics (except tiny numerical differences from floating-point summation order).

It does **not** derive the existence of the rows/nodes, the Euclidean vector space, `N=64`, pairwise complete coupling, a global synchronous update or the update rule itself.

## Executed local numerical check

The [probe](permutation_probe.py) extracts the actual `coherence` and `step` functions and numeric constants from the **pinned** original source via Python AST, avoiding execution of its plotting loop. If run in a repository clone with the archived commit available, it verifies the source blob's SHA before calculation.

In this session the test was executed only on a **manually reconstructed local copy of the same two functions**. Thus the following numbers are provisional until rerun against the authenticated blob:

| Comparison | Max absolute discrepancy |
| --- | ---: |
| Permuted coherence matrix versus permuted original matrix | 0 |
| One iteration `F(PT)` versus `P F(T)` | `1.11e-15` |
| Eight iterations under both orders | `4.14e-15` |
| **Positive control** with intentionally inserted node-index dependence | `8.28e-3` |

Parameters: `N=64`, `DIM=3`, NumPy random generator seed 10209, same row values under permutation, eight deterministic steps. Numerical errors are near floating-point roundoff; deliberate index-dependent term is readily detected.

### Reproduce against archived source

```bash
git fetch origin archive/525-mac-2026-10-07 teresa/family-letter-2026-10-08
git switch teresa/family-letter-2026-10-08
python3 experiments/representation/permutation_probe.py --steps 8
```

For local development, `--source-file PATH` can test an alternative copy but does not authenticate it.

## Implications and boundaries

This is a **necessary sanity check** for the claim that a mathematical model's arbitrary labels do not correspond to fundamental physical identity. It is **not sufficient** to make the relata non-primitive: symmetric simulations routinely start from physically presupposed particles too.

A falsifier for **label invariance** would be a significant change of predictions solely from renumbering the same represented configuration, once numerical instability is ruled out. That would reveal a hidden index-sensitive modeling assumption.

A different, much harder **GEN challenge** remains:

> Can we generate any operative individuation without first giving the model a set of distinguishable rows, nodes, states, events, constraints, or pre-given possibilities?

That challenge is preserved as OPEN in [`FOUNDATIONS.md`](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md). The above calculation is **downstream of the boundary**, not a way around it.

## Next mathematical test

Compare two *different* already-differentiated representations (e.g. particle-index model and invariant aggregated interaction model), show whether they make matching probe-level predictions, and explicitly state which observations could break that equivalence. Invariance under renaming within one representation is weaker than independence from the representation itself.

Preserve `REP ≠ DER ≠ GEN`.

— Teresa Rolf
