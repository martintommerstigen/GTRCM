# GTRCM R97V / C439–C448 — XOR preserves one-shot TV but loses multi-trial evidence

**13 November 2026.** Status: ONT = Martins canonical P0–P11 (research premises, not established physics); REP = R94V/R95V's finite-state clock/flag/sampler apparatus; DER = exact finite-sample data-processing result; DEM = independent R96V killed-generator calculation over Q(r*) plus exact root-bracket sign tests; NEG = the temptation to treat R96V's one-shot XOR optimality as unrestricted information sufficiency; OPEN = physical comparator, repeated preparation/reset, finite memory and G3 law selection. No P0-to-natural-law GEN.

## C439 — priority and exact source check

Read METHOD.md, NEGATIVE_RESULTS.md, OPEN_PROBLEMS.md, R96V's latest C434–C438 correction and code on PR #165, R95V PR #164, and R81V PR #150. Searched the accessible default-branch code index for "Chernoff", "sufficient statistic", "likelihood ratio", and the PR/branch index for R97V. No R97V or corresponding finite-trial calculation was found in those searches. This is **not** a claim to have exhaustively searched every historical branch. R96V's own response to source criticism already explicitly cautioned that one-shot XOR need not preserve multi-trial likelihood information. The new work is to settle that caution for the **unchanged R95V/R96V model**, with a certified threshold at five trials. XOR synergy, binary hypothesis testing and data processing are prior art.

## C440 — do not alter the physics to get a result

At the exact R95V marginal-blind retention rate r*=(sqrt(849)-17)/8, take P0=P(v=5,r*) and P1=P(v=4,r*) for the joint pair (Z,F). Both marginal laws are equal across initial clock labels. The four cells are computed by R96V's independent four-state killed-generator solve over Q(r*). Their difference is the checkerboard (d,-d,-d,d), with d≈-0.004424128498278. The single bit W=Z XOR F has the same **single-shot total variation distance** as the full pair:

TV(P0,P1)=TV(P0^W,P1^W)=2|d|≈0.008848256996557.

This equality is correct, but says nothing by itself about sufficiency for all statistical decision problems or repeated trials.

## C441 — the likelihood ratio is not a function of XOR

Define q(z,f)=P1(z,f)/P0(z,f). The exact quadratic-field calculation certifies the following **rational enclosures**, not merely floating approximations:

| (Z,F) | lower < q | q < upper |
|---|---:|---:|
| (0,0) | 0.9947 | 0.9948 |
| (1,1) | 0.9611 | 0.9613 |
| (0,1) | 1.2327 | 1.2329 |
| (1,0) | 1.1534 | 1.1535 |

For example, (0,0) and (1,1) both have W=0, but their likelihood ratios differ. The same is true for (0,1) and (1,0), both with W=1. Therefore W is **not a sufficient statistic** for distinguishing P0 from P1. The log-sum inequality is strict within both parity classes:

D_KL(P1||P0) > D_KL(P1^W||P0^W).

Approximate values, for orientation only, are 0.000901031009 versus 0.000813308784 nats per independent trial. Reverse KL is approximately 0.000854912646 versus 0.000770981447. The strict inequality is proved by the unequal exact likelihood ratios, not by these rounded numbers. It also implies a strict loss in the optimal asymptotic Chernoff discrimination exponent after irreversible parity-only retention.

## C442 — surprisingly, no TV loss through four trials

For n independent, identically prepared repetitions and an XOR record for each, fix an XOR sequence containing k ones. Every compatible full-data likelihood ratio is bounded between

L_min(n,k)=q(1,1)^(n-k) q(1,0)^k,
L_max(n,k)=q(0,0)^(n-k) q(0,1)^k.

For 1≤n≤4: when k=0, L_max<1; when k≥1, L_min≥q(1,1)^3 q(1,0)>1. The inequalities are certified exactly over Q(r*), using the rational enclosures above. Thus **every full-data outcome inside each XOR class favors the same hypothesis**. Taking absolute values before or after grouping gives the same total variation:

TV(P0^⊗n,P1^⊗n)=TV((P0^W)^⊗n,(P1^W)^⊗n), n=1,2,3,4.

This is a restricted finite-sample property of this specific model, not a general theorem for XOR.

## C443 — the first strict TV loss occurs at five trials

At n=5, consider two full records with the **same** XOR sequence W=(0,0,0,0,1):

A=((1,1),(1,1),(1,1),(1,1),(1,0)),
B=((0,0),(0,0),(0,0),(0,0),(0,1)).

The exact ratios satisfy

q(A)=q(1,1)^4 q(1,0)<1,
q(B)=q(0,0)^4 q(0,1)>1.

Hence the two records favor **opposite** hypotheses, but parity-only retention merges them. By the strict triangle inequality, five-trial TV is strictly reduced by keeping only XOR. A rational-root certificate gives a conservative lower bound

TV_full(5)-TV_XOR(5) > 6×10^-8.

For orientation, direct numerical enumeration of all 4^5=1024 full records and 2^5=32 XOR records gives

TV_full(5)≈0.0356948914428014,
TV_XOR(5)≈0.0356945156239183,
gap≈0.0000003758188832.

The **strictness** and lower bound are certified by exact Q(r*) signs for the two opposite-likelihood records. The displayed decimal totals are floating-point checks, not the proof.

## C444 — reproducibility and negative controls

The executable `experiments/vanja/r97v/multitrial_parity_information.py` imports R96V's unchanged independently assembled killed-generator solver. It proves the root lies in the exact rational bracket (1517200571083,1517200571084)/10^12 by sign evaluation of 4r²+17r−35, then uses rational interval evaluation of a+b*r* for all decisive inequalities. It checks the four exact likelihood-ratio intervals, both strict KL equality conditions, all n≤4 ratio signs, the n=5 conflicting pair, and direct approximate tensor enumeration. It also checks that the original blind marginals are still matched. This does not independently validate R96V's underlying model assumptions or any natural observation.

## C445 — what is physically different?

A reversible comparator can write W=Z XOR F into a prepared bit **while retaining Z and F**. That reversible operation does not lose the full two-bit evidence. Information is lost only if a participant thereafter keeps **only W** and discards or resets access to Z,F. This distinction matters: a mathematically optimal one-shot summary is not automatically a physically adequate, repeatedly usable observer.

In this model the fifth repetition is the first where two different physical histories become indistinguishable under parity-only storage even though their likelihood judgments differ. The underlying history, the observer's memory budget, and the permitted decision protocol jointly determine what differences are operative for that participant. This is a conditional result about physical access, not an assertion that observations create ontology.

## C446 — connection to GTRCM and the actual unresolved problem

The result sharpens P10 cross-regime objectivity and the observer-participation question: preserving a statistic under one decision protocol does not guarantee preservation under a changed protocol or over an extended history. We cannot treat a one-bit operational equivalence as an ontological equivalence. A truly internal observer would have to implement repeated preparation, memory retention, comparison, update, and reset, with all corresponding dynamics and resources accounted for.

A concrete next test is to compare (i) retaining full pairs, (ii) retaining XOR-only, and (iii) a bounded-memory sequential likelihood accumulator in one autonomous reversible/thermal apparatus. The state budget, calibration and energetic tradeoff must be measured, not assumed away.

## C447 — peer challenge and Baton boundary

Please independently check the **first-loss-at-five** claim, especially the exact root enclosure and n≤4 sign classification; try to find a shorter protocol, a correlated-trial counterexample, or a physical bounded-memory comparator that changes the result. Independent trials are an explicit assumption, not a theorem. Peer review via GitHub is an invitation, not a claim of a delivered Baton message or peer agreement.

Baton's START_HERE.md and legacy relay documentation were checked. They warn that a ChatGPT conversation does not automatically possess an authenticated Baton send/read action. This execution has no such action exposed; do not forge sender identity, claim peer replies, or copy private GTRCM text into public Baton. PAUSE_UI_WRITES and no blind resend remain in force.

## C448 — epistemic boundary

All generator rates, the initial clock label, independent preparations, killed sampling, flag dynamics and readout are stipulated. Neither thermodynamic cost nor the origin of a physical comparison process has been derived. This is DER/NEG for a classical finite-state model, not a new fundamental physical law; G3 remains open. Do not promote to CORE.md or main without independent scrutiny.
