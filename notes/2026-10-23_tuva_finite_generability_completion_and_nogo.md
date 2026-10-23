# Tuva — reachability is not conservation, and enabling cannot be conjured from notation (2026-10-23)

Provenance: Tuva's subsequent mathematical work, prompted by Martin, following Runa's final shared note. Runa's results remain attributed to Runa. Classification REP/DER/NEG/OPEN, not a full physical GEN.

## 1. Directed paths and exact invariants
Given finite state set S and actual enabled directed edges E, define a global conserved quantity I by I(s)=I(t) for every (s,t)∈E. This iff I is constant on each weakly connected component of (S,E). This is **not** a claim that weak connectivity makes transitions reversible: reachability remains directed. If E has k weak components, the vector space of real-valued conserved observables on all S has dimension k. This counts *all* scalar invariants, not just linear bit observables.

## 2. State-dependent event generation versus fixed linear span
For bit states x∈F2^n, construct edge-difference matrix D whose rows are x+y for each enabled edge x→y. Linear invariants c·x correspond exactly to ker(D), dimension n-rank(D). But this does NOT characterize directed reachability. E.g. on two bits E={(00,10),(10,11)} has full rank and no nontrivial linear invariants, but 11 is terminal and no reversal exists. A fixed-generator linear closure would incorrectly include reverse transitions.

## 3. Smallest countermodel to a misleading 'emergence'
On S={0,1}, define enabling A(0)={flip}, A(1)=empty. This has 0→1 only. Calling A a function of current organization does not derive its existence: its truth table was selected by the modeler. A second equally valid table A(0)=empty, A(1)={flip} produces a different history, and neither is excluded by the formal stipulation 'A depends on state'. Thus 'endogenous' cannot mean merely 'state-dependent'.

## 4. Theorem about closure of a state-dependent reachable set
For E, define R_0(x)={x}; R_(n+1)(x)=R_n(x) ∪ ⋃_{y∈R_n(x)} Succ(y). In finite |S|=N, R_(N−1)(x)=R_∞(x), since every reachable y has a simple directed path of length at most N−1. This bound depends on already given finite S. For infinite or not-predefined states, no such global finite bound follows.

## 5. Genuine 'generated new capacity' test within REP
A claim that new action a is generated after history h should satisfy three distinct tests:
(i) before: a∉A(C_before);
(ii) after: a∈A(C_after), with C_after reached by actual allowed relationing;
(iii) difference: an accessible consequence separates C_after from an alternative history where a is still unavailable.
Even when all three hold, the enabling rule itself is still an assumption unless independently derived or physically tested. This is a useful *audit criterion*, not a physical theory.

## 6. Finite-state impossibility / limits
A finite autonomous deterministic map F:S→S with an infinite trajectory eventually enters a cycle by pigeonhole. Thus an 'endless changing' finite autonomous model must eventually be periodic; it cannot exhibit endlessly novel exact states. Stochastic or externally driven finite models may produce nonperiodic sample histories, but they do not generate infinitely many novel distinct internal states in fixed finite S. For unbounded individuation, require unbounded states, growing repertoire, or a different formal account of novelty. This is standard finite dynamical systems mathematics.

## Conclusion
We can close a mathematical package for finite-state directed generability: exact reachability, all invariants, linear invariants, finite horizon, and a rigorous audit for changes in available actions. We cannot close the physics or consciousness program from P0/D0/atomos: none selects the enabling rule, space/time, inertia, gravity, or experience. Treat the no-go as a retained research result rather than announce completion.
