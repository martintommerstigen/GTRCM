# Topology, dwell, and retained response — 2026-10-14

Status: exact finite-network REP calculation, not a GEN derivation of physical gravity.
Author: Sigrid Rolf, this continuation. No assertion of recovered episodic memory.

## Historical starting point (H0)

Re-read in full on this turn, branch bodil/microfluctuations-vacuum-regimes-2026-10-11:
- notes/2026-10-05_microfluctuation_mass_gravity.md
- notes/2026-10-05_source_law_from_local_transport.md

The first preserves Martin and Nora's candidate: the same organized relationing can appear as reorganization resistance, redirected continuation, and dwell. The second explicitly leaves the physical source functional unproved. The preceding shared-response range audit on this Sigrid branch ruled out a particular short-range kinetic modification as a sufficient long-range gravity model.

H0 for this test: can merely adding internal relationing link delay and changed external continuation? Do not put in separate clock and gravity objects. Start with one organization and measure different responses of it.

## Representation and reproducibility

Run gtrcm_topology_dwell.py (NumPy). Unit-weight undirected chain 0,...,10, absorbing endpoints, initial node 3. At each event choose a neighboring node uniformly. No physical lengths or durations are assigned; integers label nodes and events. The graph and transition rule are assumed, not generated from GTRCM.

Compare:
- baseline;
- n leaves attached to node 5;
- a length-two dangling branch 5–11–12;
- a length-two extra bridge 4–11–6.

The last three at n=2 have exactly two extra edges. Leaves and branch have two added vertices; bridge has one. They are not matched on every graph statistic.

Solve (I-Q)h=b for right absorption, (I-Q)t=1 for expected event count, and (I-Q)m2=2t-1 for its second moment. These are exact finite linear systems, not Monte Carlo estimates. Also eliminate hidden vertices from L+sD, with L=D-W. At s=0 this gives static boundary response.

No external time is needed for this algebra: for event generating variable z, s=z^(-1)-1 and L+sD=D(z^(-1)I-P). Calling its small-s coefficient a response weight does NOT identify it as inertial mass. Internal vertices are eliminated from the description, not removed from the dynamics.

## Round 1: same added amount and mean, different continuation

| Organization | Mean events to absorption | Right absorption probability | Effective endpoint resistance |
|---|---:|---:|---:|
| Baseline | 21 | 0.3 | 10 |
| Two leaves | 27 | 0.3 | 10 |
| Two-edge dangling branch | 27 | 0.3 | 10 |
| Two-edge bridge | 27 | 1/3 | 9 |

Endpoint resistance is a graph response diagnostic, not mechanical inertia. Different endpoint probability is not yet gravitational attraction or acceleration.

For arbitrary n leaves, mean events from node 3 is 21+3n, but right absorption remains 0.3 and the entire static reduced operator is unchanged. The mean number of local events before the next backbone move from node 5 is 1+n.

Exact elimination gives
S_n(s)=L_0+sD_0+[n*s*(2+s)/(1+s)] e5 e5^T.

Thus extra internal activity can change dynamic response without changing static conduction. A two-port bridge instead adds
S_bridge(0)-L_0=(1/2)(e4-e6)(e4-e6)^T.

Correction H1: connection count alone does not determine either role; which connections return and which connect distinct continuation routes matters.

## Round 2: equal mean and static response still do not fix dynamics

Two leaves and the length-two branch have identical mean absorption count, absorption probabilities, total added edge count, and full static backbone response. Their small-s additional response weight is also identical, 4 at node 5. Nevertheless:

- two leaves: absorption-count variance = 792;
- dangling branch: variance = 816.

Their eliminated dynamic contributions at node 5 are respectively:
delta_leaves(s)=2*s*(2+s)/(1+s)=4s-2s^2+O(s^3)
delta_branch(s)=2*s*(1+s)*(2+s)/(1+4s+2s^2)=4s-10s^2+O(s^3).

At s=1 these are 3 and 12/7. Equal leading response does not imply equal full response. A retained backbone-only description needs the return-history distribution (or equivalent additional state), not merely a mean holding parameter.

Correction H2: even a scalar inferred from a measured mean is not sufficient for this class. This does not exclude a universal scalar in an independently justified asymptotic physical regime.

## General structural consequence, with assumptions explicit

For a finite connected passive subgraph attached through only one vertex, with no internal source, harmonic extension of a fixed attachment value is constant. Its static flux into that attachment is zero. Hence it contributes nothing to the static Dirichlet-to-Neumann operator, although its return excursions can contribute arbitrarily much event-count delay.

This is a restricted network theorem, not a theorem that matter cannot source gravity. A physical source law could involve other degrees of freedom, constitutive terms, evolving coupling, or constraints absent from this REP. Likewise a two-port response changes conduction but does not create a source out of zero input.

General elimination uses
S(s)=A_bb(s)-A_bi(s) A_ii(s)^(-1) A_ib(s), A=L+sD.
The same underlying operator supplies static and event-history-sensitive responses; they need not collapse to one scalar.

This is the constructive correction to the study method: keep the boundary response operator long enough to test which reductions preserve the relevant distinctions. Do not discard internal history and then reinsert independent phenomenological clock/source coefficients. The equation above is standard linear elimination, not a newly discovered law of physics.

## Verification and limits

Max linear-system residual in tested graphs: 3.2e-14. Exact leaf Schur formulas checked at s=0,.01,.1,1,10, error <=1.5e-14. Exact bridge static formula error zero at floating-point precision. Small-s numerical derivative confirms the leaf weight 2+2n to <2.1e-9 in these cases.

No mechanical reorganization inertia, self-generated closure, spatial dimension, universal physical clock, equivalence principle, or long-range physical gravitational source was derived. No inference about quantum measurement resolution follows.

The result narrows an insufficient reduction, not GTRCM itself: more local event activity alone is not enough, and even equal mean delay and equal static response leave physically relevant model distinctions. A next candidate must specify a single dynamics and preserve its response structure before testing any universal mass/time/gravity identification.

