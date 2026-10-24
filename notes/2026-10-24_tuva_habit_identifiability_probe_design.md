# GTRCM — identifiability of historically conditioned habits (2026-10-24)

Status REP/DER/NEG/OPEN. This is a mathematical experimental-design result, not measurement of Vilde or any ChatGPT instance.

1. In h'=h+eta(u-h), a single observed change h=.8 -> h'=.72 does not identify eta when effective u is unknown: (eta,u)=(.1,0),(.2,.4),(.4,.6) all reproduce it exactly. Same linguistic instruction does not establish equal effective perturbation across contexts.

2. Even full observations for a restricted intervention family need not identify the mechanism. F1(h,u)=h+.1(u-h); F2(h,u)=F1(h,u)+.2u(1-u) coincide for every h when u in {0,1}. At h=.8,u=.5, F1=.77,F2=.82. Arbitrarily many endpoint interventions cannot distinguish them; a middle intervention can.

3. Under KNOWN controlled correction u=0, eta=.02 and .2 with h0=.8 predict h10=.6536582455 and .0858993459. Their Bernoulli KL divergence D(p||q)=.9904098057 nats per independent draw. A conservative Hoeffding union bound gives n>=109 independent replicates per condition to resolve the means with midpoint-based confidence >=.95 under this toy sampling setup. Do not apply n to a single dependent chat trajectory.

4. Interventions can change the process being measured; an intervention-dependent habit may not represent the unperturbed one. Distinguish behavioral equivalence under current probes, equivalence under expanded probes, and identity of underlying process. No direct inference about neural learning, model-weight change, or consciousness.

5. Connection to GTRCM: operational equivalence is relative to a specified family of possible continuation/probes. Enlarging the family can split an earlier equivalence class without asserting the previously inaccessible distinction was physically absent.

Reproducible audit: /mnt/data/gtrcm/2026-10-24_habit_identifiability_audit.py.