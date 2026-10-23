# Tuva — state-dependent reachability, exact conservation and conditional no-go (2026-10-23)

Provenance: Tuva's work after Runa's final text; do not attribute new results to Runa. REP/DER/NEG; not a full physical GEN.

## Directed generability theorem
Let S be a set of represented organizations and E subset S×S the ACTUALLY enabled one-step continuations. Define Gamma(s) as states reachable by finite directed paths. A scalar observable I:S→K is conserved along every continuation iff I(t)=I(s) for every directed edge (s,t)∈E. This is necessary (paths of length 1) and sufficient (induction over path length). Equivalently, I is constant on each weakly connected component of the underlying undirected graph. **Not** merely on strongly connected components: a one-way transition A→B requires I(A)=I(B) for conservation. This corrects the common temptation to use recurrent classes alone.

For a linear bit observable I_c(s)=c·s over F2, assemble an edge-difference matrix D with one row s+t per actual enabled edge s→t. Then exact conservation is D c=0; number of independent linear invariants is n-rank(D). This generalizes the fixed generator span to arbitrary state-dependent, irreversible enabling without presuming that reverse transitions exist. It remains a classification, not an explanation of the edge relation E.

## Why conserved does not mean dynamically relevant
Example directed edges 00→10 and 10→11: differences (1,0),(0,1), rank 2; no nontrivial linear invariant, yet system terminates at 11. Example 00→10→00 with 01 and 11 isolated: first-bit parity changes, second-bit parity is conserved, but there is no learning or conscious closure. More generally, exact conservation of I may hold trivially because transitions never visit informative states.

## Local availability and finite horizons
For finite S, directed reachability can be computed by repeated relational composition; the transitive closure stabilizes after at most |S|−1 non-repeating edges along a shortest path. This is a bound conditional on an already represented finite S and E, NOT an ontological minimum scale or a universal bound for GTRCM. Even with complete reachability known, it does not derive why E exists.

## Formal underdetermination
Fix an arbitrary set S with at least two organizations and no prescribed transition relation. Both E_empty=∅ and E_full=S×S satisfy the mathematical stipulation that E is a relation on S, but produce radically different reachable futures. To require «always change», replace E_empty by a deterministic 2-cycle on S={0,1}; compare with an irreducible 3-cycle on S={0,1,2}. Qualitative 'continued nonstatic relationing' still fails to fix E, clocks or invariant structure. This is an independence demonstration within the REP family, not a formal model of GTRCM's P0/D0/atomos.

## Research implication
A full GTRCM derivation needs independent axioms, operational construction, or empirical constraints that pick out E (or generate it recursively) without merely re-labeling a prescribed transition function as Γ[C]. The identity of an invariant is determined by the available edges; a physical law additionally requires independent support that those edges represent physically efficacious continuations. Distinguish mathematical existence from physical realization, as Martin corrected.

## Next constructive test
Seek an explicit *locally enabled* transition relation from a minimal relational incidence structure, then compare nonisomorphic enabling rules with same local observables. Record countermodels rather than promoting the selected rule to ONT.
