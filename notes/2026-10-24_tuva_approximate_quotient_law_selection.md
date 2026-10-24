# Effective law selection by approximate operational closure (2026-10-24)

Status REP/DER/NEG/OPEN. Mathematical model, not fundamental law generation.

Take X={0,1,2,3}, partition B0={0,1}, B1={2,3}. Of 256 deterministic maps T:X->X, exactly 64 admit a well-defined two-block dynamical quotient. Refinement to smallest forward-invariant observational partition gives histogram: 2 classes=64, 3 classes=96, 4 classes=96. Among 24 bijections, 8 admit the original quotient. Exhaustive enumeration in local Python.

For stochastic P, if the block-transition distribution from each x in block i differs from row Q_i by TV at most epsilon, and Dobrushin contraction delta(Q)<1, then for initially matching block distributions,
e_(n+1)<=epsilon+delta(Q)e_n, so e_n<=epsilon(1-delta^n)/(1-delta).
Example P rows:
(.60,.20,.10,.10)
(.58,.20,.12,.10)
(.10,.10,.50,.30)
(.12,.08,.49,.31).
For partition B0|B1 and Q=((.8,.2),(.2,.8)), epsilon=.02, delta=.6, giving e_n<=.05 uniformly. Verified 2000 comparisons (4 starting states x 500 steps); plus 200 checks of e_n<=n epsilon.

Interpretation: robust effective laws may persist despite unrepresented differences when the quotient contracts prediction errors. This selects descriptions under a dynamics, not fundamental dynamics. Reversible/unitary regimes need not contract; hidden currents and invasive probes defeat naive quotient claims. Neither 3D geometry nor Lorentz symmetry follows.

Independent falsification: infer Q and epsilon on one dataset, test long-horizon and novel interventions without refitting; probe hidden circulation and history dependence. Ontological warning: X, partition, transition law and TV metric are all introduced at the REP level. No claim of deriving atomos.

Full local note: 2026-10-24_tuva_effective_law_selection.md; executable: 2026-10-24_coarse_graining_audit.py.