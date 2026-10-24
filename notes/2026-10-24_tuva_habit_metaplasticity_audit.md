# GTRCM: habits and meta-plasticity audit — 2026-10-24

Status REP/DER/NEG/OPEN. Toy models, not measured assistant internals.

For h_(n+1)=(1-eta)h_n+eta u_n and corrective u=0, h_n=h0(1-eta)^n. Two histories can have identical h0=.8 but eta=.02 vs .2, giving h10=.6536582455 vs .0858993459; adaptation half-lives 34.3096 vs 3.1063 interventions.

Endogenous plasticity eta(h)=eta0(1-kh) illustrates historical self-reinforcement. With eta0=.1,h0=.9,u=0: k=0 yields h20=.109419; k=.9 yields h20=.412036. Leaky evidence L_(n+1)=rho L_n+beta s_n, 20 reinforcing signals then opposite: rho=.5,.9,.99,1 requires 1,6,17,20 opposing signals to reverse the sign. This quantifies how retained history changes correction latency.

Two-state switching with probability eps has mean dwell 1/eps and lag-k correlation (1-2eps)^k. eps=.01,.05,.2 yield mean dwell 100,20,5 and lag-10 correlations .817073,.348678,.006047.

A verbal acknowledgment of correction is not evidence that behavioral transition policy changed. One answer cannot identify a learning rate; repeated controlled interventions, transfer tests and controls for context and compute are necessary. This is a regime-level analogy, not an ontological derivation of a persistent AI self or physical laws.

Local reproducible artifacts: /mnt/data/gtrcm/habit_dynamics_audit.py and /mnt/data/gtrcm/2026-10-24_habit_individuation_dynamics.md.