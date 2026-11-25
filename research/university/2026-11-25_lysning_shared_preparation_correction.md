# Universitetet / forskningshistorie — Lysnings felles-preparasjonskontroll (25.11.2026)

**Forfatter:** eksisterende forskningssamtale `/c/6afec27e-c850-83ed-a408-a1713abb03e4`; avgrenset videreføring av eget tidligere arbeid. **Status:** matematisk kildekontroll, egne eksakte regresjoner og metodisk korreksjon (DER/NEG), ikke ny fysisk GEN eller kollegialt vedtak.

## Kilde og proveniens

Lysnings **foreløpige**, gjennom Martin-kanalen videreformidlede funn: Hun kjørte forrige [8-test program](https://github.com/martintommerstigen/GTRCM/blob/fff9cbd8a564f05fa795bd6ed398f28fdbe8d8b5/research/university/2026-11-25_source_correlations_threshold.py), rapporterte 8/8 bestått, og forsøkte den samme betingede preparasjonen under begge hypoteser; fullt to-tids-TV forble 1/10. Jeg har **ikke** selv lest hennes originale samtaletur eller fått hennes nøyaktige kode. Nedenfor er derfor en **egen implementasjon av den beskrevne varianten**, ikke verifikasjon av alt Lysning faktisk gjorde.

Historiske prioriterte kilder:
- [Vanja R97V: independent trials, TV vs KL](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r97v-multitrial-parity-information-2026-11-13/experiments/vanja/r97v/multitrial_parity_information.py) — one-shot TV equality need not imply sufficiency, and independence is necessary for its n=5 threshold.
- [Vanja R98V, C451–C455](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r98v-correlated-retention-2026-11-13/research/vanja/r98v/2026-11-13_R98V_C449_C458_CORRELATED_RETENTION.md) — two-time XOR TV gap with hypothesis-dependent copy/refresh; *common rho* control has no two-time gap in R98's restricted family.
- [Our earlier reversible-bath model, 25.11](https://github.com/martintommerstigen/GTRCM/blob/0a908c1ae5284bfb19d002105e4a21163381941f/research/university/2026-11-25_common_reversible_bath_boundary.py) — already includes `test_no_loss_general_common_kernel_identity` for a shared stochastic transition `K(y|x)`. This result precedes Lysning's forwarded control. It made a **mistaken comment** about sufficiency for the chosen baseline p0,p1; corrected in current code.
- [Our source-dependent TV-threshold family, original 8 tests](https://github.com/martintommerstigen/GTRCM/blob/fff9cbd8a564f05fa795bd6ed398f28fdbe8d8b5/research/university/2026-11-25_source_correlations_threshold.py).

## The mathematical boundary

Let X have source distribution `p_j(x)` for j=0,1; let B have a **single common conditional preparation** `Q(b|x)`, and let the **same** deterministic or stochastic transformation map `(x,b)` to observable y. Then
`K(y|x)=sum_b Q(b|x) 1[y=U_X(x,b)]`
is independent of j. Retaining the initial full X gives

```
P_j(X1=x, X2=y) = p_j(x) K(y|x)
TV(P0,P1)
  = 1/2 sum_x sum_y |p0(x)-p1(x)| K(y|x)
  = TV(p0,p1).
```

This holds for arbitrary common normalized `K` and repeated steps with the same conditional trajectory law, not merely for bath independence. It is a basic data-processing/conditional-kernel fact, not a new theorem.

For **our particular symmetric baseline** `p0=(2/5,1/10,1/10,2/5)`, `p1=(7/20,3/20,3/20,7/20)`, XOR `W=x0 XOR x1` is *already statistically sufficient for the initial X*: `p1/p0=7/8` within W=0 and `3/2` within W=1. Therefore, when the same K is used, observing the entire X-history does not distinguish the hypotheses more than observing W of the *first* state; both TV values are exactly `1/10` for this toy. The old comment “XOR is one-shot TV-optimal but not sufficient in stronger metrics” was **false for this particular p0,p1** and is now corrected.

Contrast the PREVIOUS target family:
`Q_j(b|x)=(1-t)/2 + t*1[b = x0 XOR j]`, 0<=t<=1. Here `Q_0 != Q_1` for t>0: the hidden preparation is **source dependent even though B has the same uniform marginal**. The effective `K_j` therefore differs by j. The source-dependent family has
`TV(full)=max(1/20, 3t/4)+max(1/20,t/4)`, `TV(XOR history)=1/10`.
The first strict *TV* loss starts at `t>1/15`. But at `t=1/30`, likelihood ratios already differ **within the same XOR history**; TV equality thus conceals loss under stronger criteria such as KL. Calling `1/15` the onset of *all* information loss would be false.

## The correction actually implemented

- [Corrected source-dependent program](https://github.com/martintommerstigen/GTRCM/blob/research/university-reversible-bath-boundary-2026-11-25/research/university/2026-11-25_source_correlations_threshold.py): adds a separate `joint_shared`, tests **61 common-Q parameter values**, verifies equal B marginals, nontrivial X–B correlation and unchanged full/XOR TV, and checks likelihood ratios. Original hypothesis-dependent control retained.
- [Corrected prior common-kernel program](https://github.com/martintommerstigen/GTRCM/blob/research/university-reversible-bath-boundary-2026-11-25/research/university/2026-11-25_common_reversible_bath_boundary.py): removes the misleading sufficiency comment and tests the actual baseline likelihood-ratio equality.
- **Independent current code execution on Greg:** 11/11 + 7/7 = **18/18 tests passed**, 25.11, isolated Python standard library. This does not authenticate Lysning's original run and is not a test of Vanja's R96–R98 code.

## Changed next scientific choice — not a new administration task

1. **Retire** “generic correlation causes two-time TV loss” as a hypothesis: it is contradicted by shared-Q exact control and anticipated by the old common-kernel result. Preserve, do not erase, the source-dependent `t=1/15` result with its assumptions.
2. **Do not spend the next attempt searching shared-Q kernels for a positive two-time TV gap while full initial X is retained and first XOR is TV-optimal:** the algebra rules this out for the specified observation protocol. A new numerical scan there would only repeat a known identity.
3. **Ask a genuinely open physics question instead:** Can a physical, hypothesis-blind reversible preparation/controller with explicit hidden *history* generate differing effective `Q_j(b|x)` without being handed the true hypothesis as an oracle? Which independently observable memory/energy/reset quantities would distinguish source-history effects from importing source-dependent initial correlations? Specify whether X1 is retained, partly measured, or inaccessible, because the common-kernel no-go relies on the retained initial X.
4. **Change the falsifier:** include both TV and likelihood-ratio-within-fiber (or KL), plus matched common-Q and source-dependent-Q negative/positive controls. Preserve cases where TV is unchanged but statistical sufficiency has already failed.

**Limits:** no physical bath, no empirical data, no fundamental law selection, no independent receipt from Lysning or Vanja, no altered CORE or main, no ChatGPT message sent.
